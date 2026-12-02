"""Bir nechta modelning natijalarini solishtirib, har bir audio bo'lagiga qaror chiqaradi.

Ish tartibi::

    1. Audio bo'laklari manifesti (text bo'sh bo'lishi mumkin):
       {"id": "yt-0001", "audio": "seg/yt-0001.wav", "text": "", "duration": 6.2}

    2. Har bir o'qituvchi modelni uzbench bilan ishga tushiring:
       uzbench run --manifest segments.jsonl --provider gigaam --name gigaam --results-dir teachers
       uzbench run --manifest segments.jsonl --provider omnilingual --name omni --results-dir teachers
       uzbench run --manifest segments.jsonl --provider nemo --opt model=idrock/piyola-v2 --name piyola --results-dir teachers

    3. Solishtiring:
       python -m uzstt.pseudolabel.agreement --manifest segments.jsonl \\
           --teacher gigaam=teachers/gigaam.hyp.jsonl \\
           --teacher omni=teachers/omni.hyp.jsonl \\
           --teacher piyola=teachers/piyola.hyp.jsonl \\
           --out labeled.jsonl --labelstudio review.json

Natija (``bucket``):

* ``accept`` — modellar deyarli bir xil: avtomatik qabul
* ``review`` — biroz farq bor: odam tekshiradi (Label Studio)
* ``reject`` — juda farq qiladi yoki shubhali: tashlab yuboriladi
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from uzbench.manifest import load_manifest, read_jsonl
from uzbench.metrics import edit_distance
from uznorm import normalize, normalize_for_wer


@dataclass
class Config:
    accept: float = 0.05  # eng katta juftlik farqi shundan kichik bo'lsa — accept
    review: float = 0.35  # shundan kichik bo'lsa — review, aks holda reject
    max_words_per_sec: float = 5.0  # bundan tez = gallyutsinatsiya ehtimoli
    min_words_per_sec: float = 0.5  # bundan sekin = ko'p so'z tushib qolgan
    min_duration_for_rate: float = 3.0
    repeat_ngram: int = 3  # bir xil 3 so'zlik ketma-ketlik...
    repeat_times: int = 3  # ...3 martadan ko'p takrorlansa — shubhali


@dataclass
class Decision:
    id: str
    bucket: str
    text: str
    teacher: str | None
    disagreement: float
    flags: list[str] = field(default_factory=list)
    candidates: dict[str, str] = field(default_factory=dict)


def disagreement(a: str, b: str) -> float:
    """Ikki normalizatsiya qilingan matn orasidagi simmetrik farq (0..1)."""
    wa, wb = a.split(), b.split()
    longest = max(len(wa), len(wb))
    return edit_distance(wa, wb) / longest if longest else 0.0


def _has_repetition(words: list[str], n: int, times: int) -> bool:
    if len(words) < n * times:
        return False
    grams = Counter(tuple(words[i : i + n]) for i in range(len(words) - n + 1))
    return max(grams.values()) >= times


def decide(item_id: str, hyps: dict[str, str], duration: float | None, cfg: Config) -> Decision:
    norm = {t: normalize_for_wer(h) for t, h in hyps.items()}
    teachers = list(norm)
    if len(teachers) < 2:
        raise ValueError("kamida 2 ta o'qituvchi model kerak")

    pair = {(a, b): disagreement(norm[a], norm[b]) for i, a in enumerate(teachers) for b in teachers[i + 1 :]}
    worst = max(pair.values())

    # Boshqalarga eng yaqin natija (medoid) tanlanadi
    def total(t: str) -> float:
        return sum(v for (a, b), v in pair.items() if t in (a, b))

    best = min(teachers, key=total)
    words = norm[best].split()

    flags = []
    if not words:
        flags.append("empty")
    if _has_repetition(words, cfg.repeat_ngram, cfg.repeat_times):
        flags.append("repetition")
    if duration and duration >= cfg.min_duration_for_rate and words:
        rate = len(words) / duration
        if rate > cfg.max_words_per_sec:
            flags.append("too_fast")
        elif rate < cfg.min_words_per_sec:
            flags.append("too_slow")

    if "empty" in flags or worst > cfg.review:
        bucket = "reject"
    elif worst <= cfg.accept and not flags:
        bucket = "accept"
    else:
        bucket = "review"

    return Decision(
        id=item_id,
        bucket=bucket,
        text=normalize(hyps[best]),
        teacher=best,
        disagreement=round(worst, 4),
        flags=flags,
        candidates=dict(hyps),
    )


def labelstudio_tasks(decisions: list[Decision], audio: dict[str, str]) -> list[dict]:
    """Label Studio uchun import fayli. Belgilash interfeysi (Labeling config)::

    <View>
      <Audio name="audio" value="$audio"/>
      <Text name="candidates" value="$candidates"/>
      <TextArea name="transcription" toName="audio" editable="true" maxSubmissions="1" rows="3"/>
    </View>
    """
    tasks = []
    for d in decisions:
        tasks.append(
            {
                "data": {
                    "id": d.id,
                    "audio": audio[d.id],
                    "candidates": "\n".join(f"{t}: {h}" for t, h in d.candidates.items()),
                    "disagreement": d.disagreement,
                    "flags": ", ".join(d.flags),
                },
                "predictions": [
                    {
                        "model_version": f"agreement:{d.teacher}",
                        "result": [
                            {
                                "from_name": "transcription",
                                "to_name": "audio",
                                "type": "textarea",
                                "value": {"text": [d.text]},
                            }
                        ],
                    }
                ],
            }
        )
    return tasks


def _load_hyps(path: Path) -> dict[str, str]:
    out = {}
    for row in read_jsonl(path):
        text = row.get("hyp", row.get("text"))
        if text is not None:
            out[str(row["id"])] = text
    return out


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Bir nechta model natijalarini solishtirish")
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--teacher", action="append", required=True, help="nom=natijalar.jsonl (kamida 2 ta)")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--labelstudio", type=Path, help="review bo'laklari uchun Label Studio import fayli")
    p.add_argument("--accept", type=float, default=Config.accept)
    p.add_argument("--review", type=float, default=Config.review)
    args = p.parse_args(argv)

    cfg = Config(accept=args.accept, review=args.review)
    teachers = {}
    for spec in args.teacher:
        name, _, path = spec.partition("=")
        if not path:
            raise SystemExit(f"--teacher nom=fayl ko'rinishida bo'lishi kerak: {spec!r}")
        teachers[name] = _load_hyps(Path(path))
    if len(teachers) < 2:
        raise SystemExit("kamida 2 ta --teacher kerak")

    items = load_manifest(args.manifest)
    decisions: list[Decision] = []
    seconds: Counter[str] = Counter()
    missing = 0
    for it in items:
        hyps = {t: h[it.id] for t, h in teachers.items() if it.id in h}
        if len(hyps) < len(teachers):
            missing += 1
            continue
        d = decide(it.id, hyps, it.duration, cfg)
        decisions.append(d)
        seconds[d.bucket] += it.duration or 0

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        for d in decisions:
            f.write(json.dumps(d.__dict__, ensure_ascii=False) + "\n")
    if args.labelstudio:
        audio = {it.id: it.audio for it in items}
        review = [d for d in decisions if d.bucket == "review"]
        args.labelstudio.write_text(
            json.dumps(labelstudio_tasks(review, audio), ensure_ascii=False, indent=1), encoding="utf-8"
        )

    counts = Counter(d.bucket for d in decisions)
    summary = {
        b: {"segments": counts.get(b, 0), "hours": round(seconds.get(b, 0) / 3600, 2)}
        for b in ("accept", "review", "reject")
    }
    summary["missing_teacher_output"] = missing
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
