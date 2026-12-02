import json

from uzstt.data.commonvoice import convert

HEADER = "client_id\tpath\tsentence_id\tsentence\tsentence_domain\tup_votes\tdown_votes\n"


def _tsv(path, rows):
    path.write_text(HEADER + "".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")


def test_convert(tmp_path):
    cv = tmp_path / "uz"
    cv.mkdir()
    _tsv(
        cv / "train.tsv",
        [
            ("spk1", "common_voice_uz_1.mp3", "s1", "O'zbekiston go'zal", "", "2", "0"),
            ("spk2", "common_voice_uz_2.mp3", "s2", "Bu test gapi", "", "2", "0"),
            ("spk3", "common_voice_uz_3.mp3", "s3", "Ўзбекистон", "", "0", "0"),
            ("spk4", "common_voice_uz_4.mp3", "s4", "", "", "2", "0"),
        ],
    )
    _tsv(cv / "test.tsv", [("spk9", "common_voice_uz_9.mp3", "s9", "Bu test gapi", "", "2", "0")])
    (cv / "clip_durations.tsv").write_text(
        "clip\tduration[ms]\ncommon_voice_uz_1.mp3\t3600\n", encoding="utf-8"
    )

    out = tmp_path / "manifests" / "cv_train.jsonl"
    stats = convert(cv, "train", out)

    rows = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines()]
    assert [r["id"] for r in rows] == ["cv-common_voice_uz_1", "cv-common_voice_uz_3"]
    assert rows[0]["text"] == "Oʻzbekiston goʻzal"
    assert rows[0]["duration"] == 3.6
    assert rows[0]["audio"] == "../uz/clips/common_voice_uz_1.mp3"
    assert rows[1]["text"] == "Oʻzbekiston"  # kirill lotinga o'tkazildi
    assert stats["skipped_excluded"] == 1  # test gapi o'qitishga tushmadi
    assert stats["skipped_empty"] == 1
    assert stats["hours"] == 0.0


def test_min_upvotes(tmp_path):
    cv = tmp_path / "uz"
    cv.mkdir()
    _tsv(
        cv / "train.tsv",
        [("s", "a.mp3", "1", "salom", "", "0", "0"), ("s", "b.mp3", "2", "dunyo", "", "3", "0")],
    )
    stats = convert(cv, "train", tmp_path / "m.jsonl", min_upvotes=2)
    assert stats["written"] == 1 and stats["skipped_votes"] == 1
