import json

from uzstt.pseudolabel.agreement import Config, decide, disagreement, main

CFG = Config()


def test_disagreement():
    assert disagreement("bir ikki uch", "bir ikki uch") == 0
    assert disagreement("bir ikki uch toʻrt", "bir ikki uch") == 0.25
    assert disagreement("", "") == 0


def test_accept_when_teachers_agree_after_normalization():
    d = decide(
        "x",
        {"a": "Oʻzbekiston bogʻlari", "b": "o'zbekiston bog'lari", "c": "ЎЗБЕКИСТОН БОҒЛАРИ"},
        duration=1.5,
        cfg=CFG,
    )
    assert d.bucket == "accept"
    assert d.text == "Oʻzbekiston bogʻlari"


def test_review_and_medoid():
    hyps = {
        "a": "bugun havo juda yaxshi boʻldi",
        "b": "bugun havo juda yaxshi boʻldi",
        "c": "bugun havo juda yomon boʻldi",
    }
    d = decide("x", hyps, duration=3.0, cfg=CFG)
    assert d.bucket == "review"
    assert d.teacher in ("a", "b")
    assert d.disagreement == 0.2


def test_reject_when_far_apart():
    d = decide("x", {"a": "bugun havo yaxshi", "b": "ertaga dars yoʻq"}, duration=2.0, cfg=CFG)
    assert d.bucket == "reject"


def test_reject_empty():
    d = decide("x", {"a": "", "b": ""}, duration=2.0, cfg=CFG)
    assert d.bucket == "reject" and "empty" in d.flags


def test_hallucination_flags():
    rep = "salom dunyo yaxshi " * 4
    d = decide("x", {"a": rep, "b": rep}, duration=10.0, cfg=CFG)
    assert "repetition" in d.flags and d.bucket == "review"

    fast = " ".join(["soʻz"] * 60)
    d = decide("x", {"a": fast, "b": fast}, duration=4.0, cfg=CFG)
    assert "too_fast" in d.flags


def test_cli(tmp_path, capsys):
    manifest = tmp_path / "seg.jsonl"
    manifest.write_text(
        "\n".join(
            json.dumps({"id": i, "audio": f"seg/{i}.wav", "text": "", "duration": 2.0})
            for i in ("s1", "s2", "s3")
        ),
        encoding="utf-8",
    )
    t1, t2 = tmp_path / "t1.jsonl", tmp_path / "t2.jsonl"
    t1.write_text(
        '{"id": "s1", "hyp": "salom dunyo"}\n{"id": "s2", "hyp": "bir ikki uch toʻrt besh"}\n',
        encoding="utf-8",
    )
    t2.write_text(
        '{"id": "s1", "text": "Salom, dunyo!"}\n{"id": "s2", "text": "bir ikki uch toʻrt olti"}\n',
        encoding="utf-8",
    )
    out, ls = tmp_path / "out.jsonl", tmp_path / "review.json"
    assert (
        main(
            [
                "--manifest",
                str(manifest),
                "--teacher",
                f"a={t1}",
                "--teacher",
                f"b={t2}",
                "--out",
                str(out),
                "--labelstudio",
                str(ls),
            ]
        )
        == 0
    )
    rows = {r["id"]: r for r in map(json.loads, out.read_text(encoding="utf-8").splitlines())}
    assert rows["s1"]["bucket"] == "accept"
    assert rows["s2"]["bucket"] == "review"
    assert "s3" not in rows  # o'qituvchilar natijasi yo'q
    tasks = json.loads(ls.read_text(encoding="utf-8"))
    assert [t["data"]["id"] for t in tasks] == ["s2"]
    summary = json.loads(capsys.readouterr().err.strip().splitlines()[-1])
    assert summary["missing_teacher_output"] == 1
