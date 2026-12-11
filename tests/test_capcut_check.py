"""Tests for capcut_check.py: mapping upscaled-export clips back to film time, and the swap list."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / ".agents" / "skills" / "video-editor" / "scripts"))

from capcut_check import _map_to_film, _swap_list  # noqa: E402
from check import _check_copyright_cuts  # noqa: E402

FILM = "C:/film.mkv"
TOPAZ = "C:/Short_Topaz.mp4"


def _clip(cid, ts, src_in, dur, source=FILM):
    return {"id": cid, "source": source, "in": src_in, "out": src_in + dur, "duration": dur, "timeline_start": ts, "speed": 1.0}


# Old cut: c1 = film 100-102 at 0-2 s, c2 = film 50-51.5 at 2-3.5 s, c3 = film 300-301 at 3.5-4.5 s.
BASE = [_clip("c1", 0.0, 100.0, 2.0), _clip("c2", 2.0, 50.0, 1.5), _clip("c3", 3.5, 300.0, 1.0)]


def test_trimmed_old_clip_maps_to_topaz_offset():
    # c1 trimmed to its last 1.8 s: still inside the old cut, so the upscaled export has it at 0.2-2.0 s.
    rows = _swap_list([_clip("c1", 0.0, 100.2, 1.8)], BASE)
    assert rows[0]["from_old"] == "c1"
    assert (rows[0]["topaz_in"], rows[0]["topaz_out"]) == (0.2, 2.0)


def test_new_footage_stays_on_film():
    rows = _swap_list([_clip("c9", 0.0, 700.0, 1.0)], BASE)
    assert rows[0]["from_old"] is None


def test_topaz_clip_spanning_old_cut_splits_into_film_spans():
    spans = _map_to_film(_clip("t1", 1.0, 1.0, 2.0, source=TOPAZ), BASE)  # old Short 1.0-3.0 s
    assert [(s["via"], s["in"], s["out"]) for s in spans] == [("c1", 101.0, 102.0), ("c2", 50.0, 51.0)]
    assert all(s["source"] == FILM for s in spans)


def test_mapped_topaz_clip_is_checked_against_film_neighbour():
    # Upscaled c1 (film 100-102) followed by a new film clip at 102.5: 0.5 s apart, so they count as one 3 s clip.
    spans = _map_to_film(_clip("t1", 0.0, 0.0, 2.0, source=TOPAZ), BASE) + [_clip("n1", 2.0, 102.5, 1.0)]
    _, runs, _ = _check_copyright_cuts(spans)
    assert len(runs) == 1 and abs(runs[0]["run_src_s"] - 3.0) < 1e-9
