"""tools/watch/join.py: the part files join into WATCH.md, the film log and cuts.csv without an agent retyping them."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "watch"))

import join  # noqa: E402

WATCH = """# Watch log

## Cast sheet

| name | look | seen |
|---|---|---|
| Dek | young hunter, braids | yes |
| Thia / Tessa | synthetic, legs missing | yes |

## Key answers

Written by the finish stage.
"""


def part_md(n, beats, moments=(), checked=True):
    lines = [f"# Part {n:02d}", "", "- watched: 2026-12-13", f"- checked: {'2026-12-13' if checked else ''}", "",
             "## Beats", "", "| start | end | what | who | dialogue | shots | meaning | tag |", "|---|---|---|---|---|---|---|---|"]
    lines += [f"| {s} | {e} | {w} | {who} | | | | [observed] |" for s, e, w, who in beats]
    if moments:
        lines += ["", "## Candidate moments", "", "| time | what | type | why | needs | hook | picture |", "|---|---|---|---|---|---|---|"]
        lines += [f"| {t} | {w} | shock | it hits | nothing | yes | clear |" for t, w in moments]
    return "\n".join(lines) + "\n"


def make_project(tmp_path, kind="shorts"):
    proj = tmp_path / "projects" / kind / "film"
    watch = proj / "media" / "watch"
    watch.mkdir(parents=True)
    (proj / "WATCH.md").write_text(WATCH, encoding="utf-8")
    (watch / "parts.json").write_text(json.dumps([
        dict(part=1, start=0.0, end=100.0), dict(part=2, start=100.0, end=200.0), dict(part=3, start=200.0, end=300.0)]))
    (watch / "part_01.md").write_text(part_md(1, [
        (0, 40, "Dek lands on the planet", "Dek"),
        (40, 100, "Dek meets the robot", "Dek, Thia (legs only)")], moments=[("45–50", "Thia talks")]), encoding="utf-8")
    (watch / "part_02.md").write_text(part_md(2, [
        (100, 150, "Bud chases them, unclear: depends on an earlier part", "Bud"),
        (150, 200, "Fight in the grass, face unclear", "Dek and Tessa")], moments=[("190–195", "Grass attack")]),
        encoding="utf-8")
    return proj, watch


def test_join_writes_block_and_keeps_the_rest(tmp_path):
    proj, watch = make_project(tmp_path)
    assert join.main([str(proj)]) == 0
    text = (proj / "WATCH.md").read_text(encoding="utf-8")
    assert "## Key answers" in text and "Written by the finish stage." in text
    assert text.count(join.BEGIN) == 1 and "Dek meets the robot" in text
    assert text.index("Dek lands") < text.index("Fight in the grass")
    assert "| 03 | 200.0–300.0 | no | no | 0 |" in text
    # Running again replaces the block instead of adding a second one.
    (watch / "part_01.md").write_text((watch / "part_01.md").read_text(encoding="utf-8").replace("lands", "crashes"),
                                      encoding="utf-8")
    join.main([str(proj)])
    text = (proj / "WATCH.md").read_text(encoding="utf-8")
    assert text.count(join.BEGIN) == 1 and "Dek crashes" in text and "Dek lands" not in text


def test_review_lists_only_what_needs_judgment(tmp_path):
    proj, watch = make_project(tmp_path)
    join.main([str(proj)])
    review = (watch / "review.md").read_text(encoding="utf-8")
    names = review.split("## Names not on the cast sheet")[1].split("##")[0]
    assert "Bud: 100.0" in names and "Thia" not in names and "Tessa" not in names and "Dek" not in names
    depends = review.split("## Depends on an earlier part")[1].split("##")[0]
    unclear = review.split("## Unclear")[1].split("##")[0]
    assert "Bud chases" in depends and "Bud chases" not in unclear and "Fight in the grass" in unclear
    assert "Thia talks" in review and "Grass attack" in review
    assert "- Not watched: 03" in review


def test_gaps_and_bad_rows_fail(tmp_path):
    proj, watch = make_project(tmp_path)
    (watch / "part_03.md").write_text(part_md(3, [(200, 250, "Dek climbs", "Dek"), (260, 240, "bad", "Dek")]),
                                      encoding="utf-8")
    assert join.main([str(proj)]) == 1
    review = (watch / "review.md").read_text(encoding="utf-8")
    assert "no beats for 250.0–300.0 s" in review and "bad times" in review


def test_cuts_csv(tmp_path):
    proj, watch = make_project(tmp_path)
    (watch / "part_01_shots.tsv").write_text("n\tstart\tend\tlen\n1\t0\t30\t30\n2\t30\t100\t70\n")
    (watch / "part_02_shots.tsv").write_text("n\tstart\tend\tlen\n1\t100\t150\t50\n2\t150\t200\t50\n")
    (watch / "part_02_extra_cuts.tsv").write_text(
        "time\tsource\tnote\n120.0\trecheck\tdark\n150.2\twatch\tsame as 150\n175.5\twatch\tnew\n")
    join.main([str(proj)])
    cuts = [float(x) for x in (proj / "cuts.csv").read_text().split()]
    # 0 starts the stretch; 100 joins part 01's end, so it is a cut; 150.2 is the same cut as 150.
    assert cuts == [30.0, 100.0, 120.0, 150.0, 175.5]
    assert "5 hard cuts (1 from recheck, 3 from shots, 1 from watch)" in (proj / "WATCH.md").read_text(encoding="utf-8")


def test_film_log_merges_continued_scenes_and_checks_cover(tmp_path):
    proj, watch = make_project(tmp_path, kind="long")
    (watch / "part_01.tsv").write_text(
        "start\tend\tlevel\ttags\twhat\n0\t40\tscene\tcrash site\tDek lands\n40\t100\tscene\twreck, day\tDek finds Thia\n"
        "45\t48\tshot\twreck\tThia's face close\n")
    (watch / "part_02.tsv").write_text(
        "100\t150\tscene\twreck, night\tcontinued: Bud arrives\n160\t200\tscene\tgrass\tFight\n")
    assert join.main([str(proj)]) == 1  # 150–160 has no scene row
    log = (proj / "media" / "film_log.tsv").read_text(encoding="utf-8").splitlines()
    assert log[0] == "start\tend\tlevel\ttags\twhat"
    assert "40.0\t150.0\tscene\twreck, day, night\tDek finds Thia; Bud arrives" in log
    assert len(log) == 5
    review = (watch / "review.md").read_text(encoding="utf-8")
    assert "no scene row for 150.0–160.0 s" in review
    assert not (proj / "cuts.csv").exists()


def test_darkness_from_luma(tmp_path):
    proj, watch = make_project(tmp_path)
    (watch / "luma.tsv").write_text("time\tluma\n" + "".join(f"{t}\t{10 if 150 <= t < 200 else 90}\n" for t in range(0, 200, 5)))
    join.main([str(proj)])
    dark = (proj / "WATCH.md").read_text(encoding="utf-8").split("## Darkness")[1]
    assert "| 150.0 | 200.0 | 10 | 10/10 |" in dark and "| 0.0 |" not in dark
