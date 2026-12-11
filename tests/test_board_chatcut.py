"""Building the ChatCut project from the cut sheet, and reading hand edits back onto their words."""

import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "board"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import chatcut as x  # noqa: E402
import checks  # noqa: E402
import cutsheet as cs  # noqa: E402
from test_board_checks import good_cut  # noqa: E402
from test_board_cutsheet import make_film  # noqa: E402


@pytest.fixture
def proj(tmp_path):
    p = tmp_path / "project.chatcutproject"
    (p / "timelines").mkdir(parents=True)
    (p / "project.json").write_text(json.dumps(dict(projectId="old", name="Old", timelines=[])))
    for kind, id, path, us in [("video", "film", "D:/Movies/f.mkv", 240e6), ("video", "card", "C:/out/card_two.mp4", 2.5e6),
                               ("audio", "va1", "C:/vo/a1.wav", 3.6e6), ("audio", "va2", "C:/vo/a2.wav", 4.6e6), ("audio", "bed", "C:/m/bed.wav", 60e6)]:
        (p / "assets" / kind).mkdir(parents=True, exist_ok=True)
        (p / "assets" / kind / f"{id}.json").write_text(json.dumps(dict(id=id, path=path, duration=us, width=1920, height=1040)))
    return p


def empty():
    return dict(id="t", name="T", compositionWidth=1920, compositionHeight=1080, tracks=[], relations=[], pixelTransitionItems=[],
                videoItems=[], imageItems=[], audioItems=[], markers=[])


def spots(tl):
    return [(i["startFrame"], i["durationFrames"], i["sourceIn"]) for i in tl["videoItems"] if i["assetId"] == "film"]


def built(cut, proj):
    """A ChatCut timeline as it looks after a first export and some finishing: dissolves, a zoom, music, an end card."""
    tl, _ = x.export(cut, proj, empty())
    v = tl["videoItems"]
    track = v[0]["trackId"]
    tl["pixelTransitionItems"] = [dict(id=f"d{k}", trackId=track, outgoingItemId=a["id"], incomingItemId=b["id"], durationFrames=6) for k, (a, b) in enumerate(zip(v, v[1:]))]
    v[1]["transform"] = dict(width=3000, height=1600, left=-500, top=-200)
    music, mark = x._track(tl, "audio", "Music bed"), x._track(tl, "video", "WaterMark")
    tl["audioItems"].append({**x._blank("audio", "bed", music), "durationFrames": 400, "volume": {"level": -12}})
    tl["imageItems"] = [{**x._blank("image", "end", track), "startFrame": 250, "durationFrames": 100},
                        {**x._blank("image", "wm", mark), "startFrame": 30, "durationFrames": 300}]
    return tl


def test_from_an_empty_project_everything_lands_on_the_cut_sheet(proj):
    cut = good_cut()
    tl, notes = x.export(cut, proj, empty())
    assert notes == [] and spots(tl) == [(c["f"], c["n"], round(c["src"] * 1e6)) for c in cut["clips"]]
    assert [(i["startFrame"], i["durationFrames"]) for i in tl["audioItems"]] == [(0, 108), (120, 138)]
    assert tl["videoItems"][0]["transform"] == dict(height=1040, left=0, top=20, width=1920)
    assert [(t["type"], t["locked"]) for t in tl["tracks"]] == [("video", False), ("audio", True)]
    assert checks.check_chatcut(cut, proj, tl)[0] == []


def test_a_missing_voice_stops_the_export(proj):
    (proj / "assets" / "audio" / "va2.json").unlink()
    with pytest.raises(cs.EditError, match="a2"):
        x.export(good_cut(), proj, empty())


def test_export_repairs_a_slide_and_keeps_the_finishing(proj):
    cut = good_cut()
    tl = built(cut, proj)
    looks = [i["transform"] for i in tl["videoItems"]]
    for i in tl["videoItems"][2:]:
        i["startFrame"] -= 25
    before = copy.deepcopy(tl)
    new, _ = x.export(cut, proj, tl)
    assert tl == before  # the project it reads from is never changed
    assert checks.check_chatcut(cut, proj, new)[1]["on_words"] == 1
    assert len(new["pixelTransitionItems"]) == 5 and [i["transform"] for i in new["videoItems"]] == looks
    end, mark = sorted(new["imageItems"], key=lambda i: -i["startFrame"])
    assert end["startFrame"] == 270 and mark["startFrame"] + mark["durationFrames"] == 270


def test_a_swapped_shot_keeps_its_dissolves_but_not_the_old_zoom(proj):
    cut = good_cut()
    tl = built(cut, proj)
    tl["videoItems"][1]["speed"] = dict(mode="constant", rate=0.5)
    cs.swap(cut, make_film(), "s002", 180.5, 183.0)
    new, _ = x.export(cut, proj, tl)
    it = new["videoItems"][1]
    assert it["sourceIn"] == 180_500_000 and "speed" not in it and it["transform"]["width"] == 1920
    assert len(new["pixelTransitionItems"]) == 5


def test_film_sound_and_stray_film_clips_are_left_out(proj):
    tl = built(good_cut(), proj)
    over = x._track(tl, "video", "Over")
    tl["videoItems"].append({**x._blank("video", "film", over), "startFrame": 60, "durationFrames": 30, "sourceIn": 5_000_000})
    tl["audioItems"].append({**x._blank("audio", "film", tl["audioItems"][0]["trackId"]), "durationFrames": 30})
    new, notes = x.export(good_cut(), proj, tl)
    assert len(spots(new)) == 6 and all(i["assetId"] != "film" for i in new["audioItems"]) and len(notes) == 2


def test_a_card_goes_on_the_picture_track_with_its_sting(proj):
    cut = good_cut()
    cut["lines"][1].update(f=150, to=300, voice=[150, 290])
    cut["end"], cut["cards"] = 300, [dict(f=120, n=30, title="II", file="out/card_two.mp4")]
    for c in cut["clips"][3:]:
        c["f"] += 30
    first, notes = x.export(cut, proj, empty())
    card = next(i for i in first["videoItems"] if i["assetId"] == "card")
    assert notes == [] and (card["startFrame"], card["durationFrames"]) == (120, 30) and card["trackId"] == first["videoItems"][0]["trackId"]
    sting = {**x._blank("audio", "card", first["audioItems"][0]["trackId"]), "startFrame": 100, "durationFrames": 40}
    first["audioItems"].append(sting)
    first["relations"] = [dict(id="r", kind="media-link", itemIds=[card["id"], sting["id"]])]
    card["startFrame"] = 100
    new, _ = x.export(cut, proj, first)
    assert next(i for i in new["audioItems"] if i["assetId"] == "card")["startFrame"] == 120


def test_flags_become_markers(proj):
    cut = good_cut()
    cut["clips"][1]["flag"] = "needs the car"
    tl, _ = x.export(cut, proj, empty())
    assert [(m["startFrame"], m["note"]) for m in tl["markers"]] == [(45, "Nothing fits: needs the car")]


def test_pull_after_export_changes_nothing(proj):
    cut = good_cut()
    new, notes = x.pull(cut, make_film(), proj, built(cut, proj))
    assert new == cut and notes == []


def test_pull_puts_slid_shots_back_and_keeps_a_hand_swap(proj):
    cut = good_cut()
    tl = built(cut, proj)
    v = tl["videoItems"]
    v[4]["sourceIn"] = 180_500_000
    for i in v[2:]:
        i["startFrame"] -= 40
    new, notes = x.pull(cut, make_film(), proj, tl)
    assert cs.broken(new) == [] and [c["line"] for c in new["clips"]] == ["a1"] * 3 + ["a2"] * 3
    assert new["clips"][4]["src"] == 180.5 and new["clips"][4]["by"] == "you" and len(notes) == 1


def test_pull_covers_a_deleted_shot_inside_its_line(proj):
    cut = good_cut()
    cut["clips"][1]["src"] = 20.1
    tl = built(cut, proj)
    del tl["videoItems"][2]
    for i in tl["videoItems"][2:]:
        i["startFrame"] -= 30
    new, _ = x.pull(cut, make_film(), proj, tl)
    assert cs.broken(new) == [] and [c["id"] for c in new["clips"]] == ["s001", "s002", "s004", "s005", "s006"]
    assert [c for c in new["clips"] if c["line"] == "a2"] == [c for c in cut["clips"] if c["line"] == "a2"]


def test_pull_keeps_a_line_that_was_emptied(proj):
    cut = good_cut()
    tl = built(cut, proj)
    del tl["videoItems"][3:]
    new, notes = x.pull(cut, make_film(), proj, tl)
    assert new == cut and "no shots left" in notes[0]


def test_pull_refuses_another_films_timeline(proj):
    cut = good_cut()
    tl = built(cut, proj)
    tl["videoItems"] = []
    with pytest.raises(cs.EditError):
        x.pull(cut, make_film(), proj, tl)


def test_write_makes_a_project_and_never_replaces_another_folder(proj, tmp_path):
    tl, _ = x.export(good_cut(), proj, empty())
    out = tmp_path / "new.chatcutproject"
    x.write(out, proj, tl, "New")
    x.write(out, proj, tl, "New")
    folder, file = checks.cc.resolve(str(out), None)
    assert json.loads(file.read_text(encoding="utf-8")) == tl
    assert json.loads((folder / "project.json").read_text(encoding="utf-8"))["projectId"] != "old"
    (tmp_path / "keep").mkdir()
    with pytest.raises(cs.EditError):
        x.write(tmp_path / "keep", proj, tl, "New")


def test_only_outside_proxies_are_linked(proj, tmp_path):
    for name, path in (("aa", "D:/p.mp4"), ("bb", None)):
        (proj / "cache" / "proxy" / name).mkdir(parents=True)
        (proj / "cache" / "proxy" / name / "info.json").write_text(json.dumps(dict(externalProxyPath=path)))
    assert x.link_proxy(proj, tmp_path / "to") == 1 and (tmp_path / "to/cache/proxy/aa/info.json").is_file()
