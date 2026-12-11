"""The shot board's edits must never move anything outside the line being edited."""

import json
import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "board"))

import cutsheet as cs  # noqa: E402


def make_film(n=60, length=4.0):
    shots = [(i * length, (i + 1) * length, 10.0 if i == 50 else 90.0) for i in range(n)]
    log = [
        dict(start=40.0, end=43.0, level="shot", tags="opera night", what="Marcus laughs at the singer dressed as a tree"),
        dict(start=80.5, end=83.0, level="shot", tags="cafe", what="Éléonore waits alone at a café table"),
        dict(start=36.0, end=60.0, level="scene", tags="Marcus, Julian", what="Opera: Marcus can't stop laughing"),
    ]
    return cs.Film(shots, log, [(120.0, 122.0, "Where can you find a paraplegic?")])


def make_cut():
    words = lambda t, *w: [[x, t + i * 0.5, t + i * 0.5 + 0.4] for i, x in enumerate(w)]
    return dict(
        version=1, title="T", fps=30, film=dict(path="f.mkv", proxy="p.mp4", duration=240.0),
        characters=["Marcus", "Julian"], end=270, cards=[],
        lines=[
            dict(id="a1", chapter="I", text="", f=0, to=120, voice=[0, 110], words=words(0.0, "Marcus", "walks", "into", "the", "grand", "opera", "house"), backups=[dict(src=40.0, end=43.0, what="tree", fit="match")]),
            dict(id="a2", chapter="I", text="", f=120, to=270, voice=[120, 260], words=words(4.0, "Julian", "waits", "in", "his", "chair", "and", "smiles"), backups=[]),
        ],
        clips=[
            dict(id="s001", line="a1", f=0, n=45, src=10.0, what="one", by="agent"),
            dict(id="s002", line="a1", f=45, n=45, src=20.5, what="two", by="agent"),
            dict(id="s003", line="a1", f=90, n=30, src=30.0, what="three", by="agent"),
            dict(id="s004", line="a2", f=120, n=150, src=100.0, what="four", by="agent"),
        ],
    )


def other_lines(cut, line):
    return json.dumps([c for c in cut["clips"] if c["line"] != line], sort_keys=True)


def test_the_fixture_is_in_sync():
    assert cs.broken(make_cut()) == []


def test_broken_reports_a_slid_shot():
    cut = make_cut()
    cut["clips"][1]["f"] -= 5
    assert len(cs.broken(cut)) == 1
    cut = make_cut()
    cut["clips"].pop(1)
    assert cs.broken(cut)


def test_swap_keeps_the_slot_and_remembers_the_first_pick():
    cut, film = make_cut(), make_film()
    cs.swap(cut, film, "s002", src=40.0, end=43.0, what="tree")
    c = cs.clip_of(cut, "s002")
    assert (c["f"], c["n"]) == (45, 45)
    assert c["src"] == pytest.approx(40.08)  # nudged off the film cut
    assert c["was"] == {"src": 20.5, "what": "two"} and c["by"] == "you"
    cs.swap(cut, film, "s002", src=81.0)
    assert c["was"]["src"] == 20.5  # still the agent's pick, not the first swap
    assert "café" in c["what"]  # described from the film log


def test_swap_to_a_moment_near_a_film_cut_stays_inside_that_shot():
    cut, film = make_cut(), make_film()
    cs.swap(cut, film, "s002", src=43.5)
    c = cs.clip_of(cut, "s002")
    assert 40.0 < c["src"] and c["src"] + 1.5 < 44.0


def test_slip_stops_at_the_ends_of_the_film_shot():
    cut, film = make_cut(), make_film()
    cs.slip(cut, film, "s002", 0.5)
    assert cs.clip_of(cut, "s002")["src"] == pytest.approx(21.0)
    cs.slip(cut, film, "s002", 9)
    assert cs.clip_of(cut, "s002")["src"] == pytest.approx(24 - 0.08 - 1.5)
    with pytest.raises(cs.EditError, match="end of this film shot"):
        cs.slip(cut, film, "s002", 0.5)


def test_roll_moves_a_cut_to_the_next_spoken_word():
    cut, film = make_cut(), make_film()
    cs.roll(cut, film, "s002", -1)  # 45 -> the word at 1.0 s
    a, b = cs.clip_of(cut, "s001"), cs.clip_of(cut, "s002")
    assert (a["n"], b["f"], b["n"]) == (30, 30, 60)
    assert b["src"] == pytest.approx(20.08)  # wanted 20.0, held just inside its film shot
    assert cs.broken(cut) == []


def test_roll_refuses_the_first_shot_of_a_line():
    with pytest.raises(cs.EditError, match="opens its line"):
        cs.roll(make_cut(), make_film(), "s001", -1)


def test_remove_lets_a_neighbour_cover_and_moves_nothing_else():
    cut, film = make_cut(), make_film()
    rest = other_lines(cut, "a1")
    chosen = cs.remove(cut, film, "s002")
    assert chosen == "s001" and cs.broken(cut) == [] and other_lines(cut, "a1") == rest
    assert cs.clip_of(cut, "s003")["f"] == 90


def test_remove_refuses_the_only_shot_and_gaps_nobody_can_cover():
    cut = make_cut()
    with pytest.raises(cs.EditError, match="only shot"):
        cs.remove(cut, make_film(), "s004")
    with pytest.raises(cs.EditError, match="enough footage"):
        cs.remove(cut, make_film(n=240, length=1.0), "s002")


def test_split_lands_on_a_word_and_selects_the_second_half():
    cut, film = make_cut(), make_film()
    new = cs.split(cut, film, "s004", 180)
    a, b = cs.clip_of(cut, "s004"), cs.clip_of(cut, new)
    assert b["f"] == 180 and a["n"] + b["n"] == 150 and cs.broken(cut) == []
    cut["clips"][2]["n"] = 20
    with pytest.raises(cs.EditError, match="too short"):
        cs.split(cut, film, "s003", 100)


def test_random_edits_never_break_sync():
    film, rng = make_film(), random.Random(7)
    cut = make_cut()
    for _ in range(1500):
        c = rng.choice(cut["clips"])
        rest = other_lines(cut, c["line"])
        op = rng.choice([
            lambda: cs.swap(cut, film, c["id"], rng.uniform(0, 238)), lambda: cs.slip(cut, film, c["id"], rng.uniform(-2, 2)),
            lambda: cs.roll(cut, film, c["id"], rng.choice([-1, 1])), lambda: cs.remove(cut, film, c["id"]),
            lambda: cs.split(cut, film, c["id"], c["f"] + rng.randrange(1, max(2, c["n"]))),
        ])
        try:
            op()
        except cs.EditError:
            pass
        assert cs.broken(cut) == []
        assert other_lines(cut, c["line"]) == rest
        assert all(x["n"] >= cs.MIN_FRAMES and 0 <= x["src"] <= 240 - x["n"] / 30 for x in cut["clips"])


def test_warnings_name_reuse_short_shots_dark_shots_and_close_neighbours():
    cut, film = make_cut(), make_film()
    c = cs.clip_of(cut, "s002")
    assert cs.warnings(cut, film, c, 100.5) == ["used at 0:04"]
    assert cs.warnings(cut, film, c, 201.0) == ["dark"]
    assert cs.warnings(cut, film, c, 43.2)[0].startswith("only 0.7 s")
    assert cs.warnings(cut, film, c, 12.0) == ["too close to the shot before"]
    assert cs.warnings(cut, film, c, 13.0) == []


def test_search_reads_descriptions_places_scenes_and_dialogue():
    film = make_film()
    assert film.search("tree")[0]["src"] == 40.0
    assert film.search("marcus opera")[0]["src"] == 40.0
    assert film.search("eleonore cafe")[0]["src"] == 80.5  # accents don't matter
    assert film.search("paraplegic")[0]["what"].startswith("“Where can you find")
    assert film.search("helicopter") == [] and film.search("  ") == []


def test_store_saves_undoes_and_notices_outside_changes(tmp_path):
    (tmp_path / "media" / "shotmap").mkdir(parents=True)
    (tmp_path / "media" / "shotmap" / "shots.csv").write_text("start,end,mean_luma,min_luma\n" + "".join(f"{i * 4},{i * 4 + 4},90,80\n" for i in range(60)))
    (tmp_path / "cut.json").write_text(json.dumps(make_cut()), encoding="utf-8")
    s = cs.Store(tmp_path)
    s.do("swap", dict(id="s002", src=60.0))
    assert json.loads((tmp_path / "cut.json").read_text(encoding="utf-8"))["clips"][1]["by"] == "you"
    assert s.undo() and cs.clip_of(s.cut, "s002")["src"] == 20.5 and not s.undo()
    s.do("flag", dict(id="s003", note="need a wide shot"))
    other = make_cut()
    other["title"] = "changed by an agent"
    (tmp_path / "cut.json").write_text(json.dumps(other), encoding="utf-8")
    assert s.fresh()["title"] == "changed by an agent" and not s.undo()


def test_store_refuses_an_edit_that_breaks_sync(tmp_path, monkeypatch):
    (tmp_path / "media" / "shotmap").mkdir(parents=True)
    (tmp_path / "media" / "shotmap" / "shots.csv").write_text("start,end,mean_luma,min_luma\n0,240,90,80\n")
    (tmp_path / "cut.json").write_text(json.dumps(make_cut()), encoding="utf-8")
    s = cs.Store(tmp_path)
    monkeypatch.setitem(cs.EDITS, "swap", lambda cut, film, id: cs.clip_of(cut, id).update(n=1) or id)
    with pytest.raises(cs.EditError, match="out of sync"):
        s.do("swap", dict(id="s002"))
    assert cs.broken(json.loads((tmp_path / "cut.json").read_text(encoding="utf-8"))) == []
