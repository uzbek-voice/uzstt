"""Mozilla Common Voice (o'zbekcha) -> manifest (JSONL).

Common Voice papkasi tuzilishi::

    uz/
      clips/*.mp3
      train.tsv  dev.tsv  test.tsv  validated.tsv  other.tsv ...
      clip_durations.tsv   (yangi versiyalarda)

Foydalanish::

    python -m uzstt.data.commonvoice --cv-dir /data/cv-corpus-25.0/uz --split train \\
        --out data/manifests/cv25_train.jsonl

Diqqat:

* O'qitish uchun ``train`` (yoki ``validated``) ishlating. ``dev``/``test`` ni o'qitishga
  qo'shmang — ``--exclude dev test`` shu bo'laklardagi gaplarni avtomatik chiqarib tashlaydi.
* Audio MP3 formatida. O'qitishdan oldin 16 kHz mono WAV/FLAC ga o'tkazish kerak.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from collections.abc import Iterator
from pathlib import Path

from uznorm import normalize

LICENSE = "CC0-1.0"


def _read_tsv(path: Path) -> Iterator[dict[str, str]]:
    with open(path, encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)


def _durations(cv_dir: Path) -> dict[str, float]:
    path = cv_dir / "clip_durations.tsv"
    if not path.exists():
        return {}
    out = {}
    for row in _read_tsv(path):
        ms = row.get("duration[ms]") or row.get("duration")
        if row.get("clip") and ms:
            out[row["clip"]] = int(ms) / 1000
    return out


def convert(
    cv_dir: Path,
    split: str,
    out: Path,
    *,
    exclude: tuple[str, ...] = ("dev", "test"),
    min_upvotes: int = 0,
) -> dict[str, float]:
    """``<cv_dir>/<split>.tsv`` ni manifestga yozadi. Statistikani qaytaradi."""
    excluded_sentences: set[str] = set()
    for name in exclude:
        if name == split:
            continue
        path = cv_dir / f"{name}.tsv"
        if path.exists():
            excluded_sentences |= {normalize(r["sentence"]) for r in _read_tsv(path)}

    durations = _durations(cv_dir)
    out.parent.mkdir(parents=True, exist_ok=True)
    stats = {"written": 0, "skipped_excluded": 0, "skipped_votes": 0, "skipped_empty": 0, "hours": 0.0}
    with open(out, "w", encoding="utf-8") as f:
        for row in _read_tsv(cv_dir / f"{split}.tsv"):
            text = normalize(row.get("sentence") or "")
            if not text:
                stats["skipped_empty"] += 1
                continue
            if text in excluded_sentences:
                stats["skipped_excluded"] += 1
                continue
            if int(row.get("up_votes") or 0) < min_upvotes:
                stats["skipped_votes"] += 1
                continue
            clip = row["path"]
            audio = cv_dir / "clips" / clip
            item = {
                "id": "cv-" + Path(clip).stem,
                "audio": os.path.relpath(audio, out.parent),
                "text": text,
                "domain": "read",
                "source": "commonvoice",
                "license": LICENSE,
                "speaker": row.get("client_id", ""),
            }
            if clip in durations:
                item["duration"] = durations[clip]
                stats["hours"] += durations[clip] / 3600
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
            stats["written"] += 1
    stats["hours"] = round(stats["hours"], 2)
    return stats


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--cv-dir", type=Path, required=True, help="Common Voice'ning uz papkasi")
    p.add_argument("--split", default="train", help="train, validated, dev, test, other ...")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument(
        "--exclude", nargs="*", default=["dev", "test"], help="gaplari chiqarib tashlanadigan bo'laklar"
    )
    p.add_argument("--min-upvotes", type=int, default=0)
    args = p.parse_args(argv)
    stats = convert(
        args.cv_dir, args.split, args.out, exclude=tuple(args.exclude), min_upvotes=args.min_upvotes
    )
    print(json.dumps(stats, ensure_ascii=False), file=sys.stderr)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
