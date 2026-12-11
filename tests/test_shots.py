import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents" / "skills" / "video-editor" / "scripts"))

from shots import picture_times, shot_rows  # noqa: E402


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
