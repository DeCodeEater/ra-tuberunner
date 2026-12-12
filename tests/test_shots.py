import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents" / "skills" / "edit-checks" / "scripts"))

import shutil  # noqa: E402
import subprocess  # noqa: E402

import numpy as np  # noqa: E402
import pytest  # noqa: E402

from shots import layout_change, picture_end, picture_times, recheck_spikes, shot_rows  # noqa: E402


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="needs ffmpeg")
def test_picture_end_stops_where_the_video_stops_not_the_sound(tmp_path):
    clip = tmp_path / "tail.mkv"
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=64x36:r=24:d=2",
                    "-f", "lavfi", "-i", "anullsrc=r=8000:cl=mono", "-t", "5", "-c:v", "libx264", "-c:a", "aac",
                    str(clip)], check=True)
    assert picture_end(clip, 5.0, 24.0) == pytest.approx(2.0, abs=0.05)
    assert picture_end(clip, 1.5, 24.0) == 1.5


def _frames(n, cut_at=None, flash_at=None, seed=0):
    rng = np.random.default_rng(seed)
    a, b = rng.integers(0, 4000, 2304), rng.integers(0, 4000, 2304)
    out = []
    for i in range(n):
        f = (b if cut_at is not None and i >= cut_at else a).astype(float)
        if flash_at is not None and flash_at <= i < flash_at + 4:
            f = f * 3 + 5000  # the same picture, much brighter
        out.append(f + rng.normal(0, 20, 2304))
    return np.array(out)


def test_layout_change_ignores_brightness_and_spikes_on_a_cut():
    d, _ = layout_change(_frames(48, flash_at=10))
    assert d.max() < 0.1
    d, _ = layout_change(_frames(48, cut_at=24))
    assert d.argmax() == 23 and d[23] > 0.8 and np.delete(d, 23).max() < 0.1


def test_recheck_finds_the_cut_and_skips_shot_edges_and_black_frames():
    fps = 24.0
    d, sd = layout_change(_frames(48, cut_at=24))
    t = 100 + np.arange(1, 48) / fps
    found = recheck_spikes(t, d, sd / 256, fps, lo=100, hi=102)
    assert [round(x[0], 3) for x in found] == [101.0]
    assert recheck_spikes(t, d, sd / 256, fps, lo=100.9, hi=102) == []
    assert recheck_spikes(t, d, np.zeros_like(sd), fps, lo=100, hi=102) == []


def test_recheck_skips_spikes_that_have_close_neighbours():
    fps, d = 24.0, np.full(48, 0.02)
    d[20], d[23] = 0.9, 0.8  # two big changes 3 frames apart: a flicker, not a clean cut
    t = np.arange(48) / fps
    assert recheck_spikes(t, d, np.full(48, 50.0), fps, lo=0, hi=2) == []


def test_short_shots_are_kept_and_range_has_no_gaps():
    rows = shot_rows([12.4, 12.9, 10.0, 99.0], 10.0, 16.0)
    assert rows == [(1, 10.0, 12.4), (2, 12.4, 12.9), (3, 12.9, 16.0)]


def test_every_shot_gets_a_picture_inside_it():
    shots = [(1, 0.0, 0.2), (2, 0.2, 3.2), (3, 3.2, 15.2)]
    pics = picture_times(shots)
    assert [n for n, _ in pics] == [1, 2, 3, 3, 3, 3]
    assert all(shots[n - 1][1] < t < shots[n - 1][2] for n, t in pics)


def test_range_without_cuts_is_one_shot():
    assert shot_rows([], 5.0, 8.0) == [(1, 5.0, 8.0)]
