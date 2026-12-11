"""The shot board's checks, on the faults they exist to catch, and its local-only server."""

import http.client
import json
import sys
import threading
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "board"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import board as bd  # noqa: E402
import checks  # noqa: E402
import cutsheet as cs  # noqa: E402
from test_board_cutsheet import make_cut, make_film  # noqa: E402


def good_cut():
    """Like make_cut, but also inside the cutting rules."""
    cut = make_cut()
    cut["lines"][0]["text"], cut["lines"][1]["text"] = "Marcus walks into the grand opera house", "Julian waits in his chair and smiles"
    src = [10.0, 20.5, 30.0, 100.2, 60.5, 140.2]
    cut["clips"] = [dict(id=f"s{i + 1:03d}", line="a1" if i < 3 else "a2", f=f, n=n, src=src[i], what="Marcus and Julian", by="agent")
                    for i, (f, n) in enumerate([(0, 45), (45, 45), (90, 30), (120, 50), (170, 50), (220, 50)])]
    return cut


def kinds(cut):
    return {(p["level"], p["kind"]) for p in checks.check_cut(cut, make_film())}


def test_a_good_cut_has_no_findings():
    assert checks.check_cut(good_cut(), make_film()) == []


@pytest.mark.parametrize("fault, expected", [
    (lambda c: c["clips"][4].update(f=160), ("fix", "gap")),
    (lambda c: c["clips"][3].update(f=100), ("fix", "sync")),
    (lambda c: c["clips"][3].update(src=31.5), ("fix", "copyright")),
    (lambda c: c["clips"][5].update(src=10.2), ("look", "repeat")),
    (lambda c: c["clips"][5].update(src=201.0), ("look", "dark")),
    (lambda c: c["clips"][5].update(src=142.5), ("look", "flash")),
    (lambda c: [x.update(what="An empty street") for x in c["clips"]], ("look", "person")),
])
def test_each_fault_is_caught(fault, expected):
    cut = good_cut()
    fault(cut)
    assert expected in kinds(cut)


def chatcut(tmp_path, cut, slide=0):
    proj = tmp_path / "project.chatcutproject"
    for kind, id, path in [("video", "film", "D:/Movies/f.mkv"), ("audio", "a1", "C:/vo/a1.wav"), ("audio", "a2", "C:/vo/a2.wav")]:
        (proj / "assets" / kind).mkdir(parents=True, exist_ok=True)
        (proj / "assets" / kind / f"{id}.json").write_text(json.dumps({"id": id, "path": path}))
    item = lambda asset, f, n, src=0.0, track="v1", **kw: dict(id=f"{asset}{f}{track}", assetId=asset, startFrame=f, durationFrames=n, sourceIn=round(src * 1e6), trackId=track, **kw)
    return proj, dict(
        tracks=[dict(id="v1", hidden=False, muted=False), dict(id="vo", muted=False)],
        videoItems=[item("film", c["f"] - (slide if c["f"] >= 120 else 0), c["n"], c["src"]) for c in cut["clips"]],
        audioItems=[item("a1", 0, 110, track="vo"), item("a2", 120, 140, track="vo")], item=item)


def test_chatcut_in_sync_passes_and_a_slid_picture_is_caught(tmp_path):
    cut = good_cut()
    proj, tl = chatcut(tmp_path, cut)
    problems, facts = checks.check_chatcut(cut, proj, tl)
    assert problems == [] and facts["on_words"] == 1 and facts["wrong_line"] == 0
    proj, tl = chatcut(tmp_path, cut, slide=30)
    del tl["videoItems"][2]  # deleting a one-second shot in ChatCut slides everything after it
    problems, facts = checks.check_chatcut(cut, proj, tl)
    slid = [p for p in problems if p["kind"] == "slid"]
    assert len(slid) == 1 and "1.0 s early (3 shots)" in slid[0]["text"]


def test_chatcut_film_sound_muted_and_missing_voice(tmp_path):
    cut = good_cut()
    proj, tl = chatcut(tmp_path, cut)
    tl["audioItems"] = [tl["item"]("a1", 0, 110, track="vo", volume={"level": -60}), tl["item"]("film", 30, 45, 10.0, track="vo")]
    found = " ".join(p["text"] for p in checks.check_chatcut(cut, proj, tl)[0] if p["level"] == "fix")
    assert "line a1 is muted" in found and "line a2 is missing" in found and "film's own sound" in found


def test_byte_range():
    assert bd.byte_range("bytes=0-99", 1000) == (0, 99)
    assert bd.byte_range("bytes=900-", 1000) == (900, 999)
    assert bd.byte_range("bytes=-100", 1000) == (900, 999)
    assert bd.byte_range("bytes=0-", 10**9) == (0, bd.CHUNK - 1)
    assert bd.byte_range("bytes=1000-", 1000) is None and bd.byte_range("junk", 1000) is None


def test_server_edits_the_cut_and_only_answers_its_own_page(tmp_path):
    (tmp_path / "media" / "shotmap").mkdir(parents=True)
    (tmp_path / "media" / "board" / "thumbs").mkdir(parents=True)
    (tmp_path / "media" / "board" / "thumbs" / "times.txt").write_text("0\n0.5")
    (tmp_path / "media" / "board" / "narration.m4a").write_bytes(b"voice")
    (tmp_path / "film.mp4").write_bytes(b"0123456789")
    (tmp_path / "media" / "shotmap" / "shots.csv").write_text("start,end,mean_luma,min_luma\n" + "".join(f"{i * 4},{i * 4 + 4},90,80\n" for i in range(60)))
    cut = good_cut()
    cut["film"]["proxy"] = str(tmp_path / "film.mp4")
    (tmp_path / "cut.json").write_text(json.dumps(cut), encoding="utf-8")
    server = bd.serve(tmp_path, 0)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    port = server.server_address[1]

    def call(method, path, body=None, **headers):
        c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        c.request(method, path, json.dumps(body) if body is not None else None, {"Content-Type": "application/json", **headers})
        r = c.getresponse()
        return r.status, r.read()

    try:
        assert call("GET", "/film", Range="bytes=2-4") == (206, b"234")
        status, body = call("POST", "/api/edit", {"op": "approve", "args": {"chapter": "I"}})
        assert status == 200 and json.loads(body)["approved"] == ["I"]
        status, body = call("POST", "/api/edit", {"op": "roll", "args": {"id": "s001", "words": 1}})
        assert status == 409 and "opens its line" in json.loads(body)["error"]
        assert call("POST", "/api/edit", {"op": "approve", "args": {"chapter": "I"}}, Origin="https://example.com")[0] == 403
        assert call("GET", "/api/cut", Host="example.com")[0] == 403
        assert call("GET", "/../../../AGENTS.md")[0] == 404
    finally:
        server.shutdown()
        server.server_close()
