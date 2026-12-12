"""Antigravity size limits for rules, skills, agents and playbooks (AGENTS.md, "Size limits")."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

READ_LINES = 800
READ_BYTES = 46_080  # 45 KiB per file read
RULE_BYTES = 24_000
SKILL_BODY_BYTES = 24_000
SKILL_BODY_LINES = 500
NAME_CHARS = 64
DESCRIPTION_CHARS = 1_024


def _tracked(*patterns: str) -> list[Path]:
    out = subprocess.run(
        ["git", "ls-files", "--", *(f":(glob){p}" for p in patterns)], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout
    return [ROOT / p for p in out.splitlines() if p and "node_modules" not in p]


# Files agents read as instructions or playbooks. Project logs (WATCH.md etc.) are read by range.
AGENT_READ = _tracked(
    "AGENTS.md",
    ".agents/*.md",
    ".agents/**/*.md",
    ".claude/agents/*.md",
    "niches/*/*.md",
    "niches/*/channels/*/*.md",
    "niches/*/channels/*/brand/*.md",
)
SKILLS = _tracked(".agents/skills/*/SKILL.md")
AGENTS = _tracked(".agents/agents/*.md", ".claude/agents/*.md")
RULES = sorted((ROOT / ".agents" / "rules").glob("*.md"))


def _split(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    return (m.group(1), text[m.end():]) if m else ("", text)


def _field(frontmatter: str, key: str) -> str:
    m = re.search(rf"^{key}:\s*(.*?)(?=^[A-Za-z_]+:|\Z)", frontmatter, re.S | re.M)
    return m.group(1).strip().strip("\"'") if m else ""


def _id(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def test_files_found():
    assert SKILLS and AGENTS and AGENT_READ and RULES


@pytest.mark.parametrize("path", AGENT_READ, ids=_id)
def test_fits_one_read(path: Path):
    data = path.read_bytes()
    assert len(data) <= READ_BYTES, f"{len(data)} bytes > {READ_BYTES}: split the file"
    assert data.count(b"\n") <= READ_LINES, f"more than {READ_LINES} lines: split the file"


def test_rule_file_under_truncation():
    size = (ROOT / "AGENTS.md").stat().st_size
    assert size <= RULE_BYTES, f"AGENTS.md is {size} bytes; Antigravity truncates rules at {RULE_BYTES}"


@pytest.mark.parametrize("path", RULES, ids=_id)
def test_rule_frontmatter(path: Path):
    """Antigravity silently drops a rule without a valid trigger."""
    frontmatter, _ = _split(path)
    assert _field(frontmatter, "trigger") in {"always_on", "model_decision", "glob", "manual"}
    assert _field(frontmatter, "description")
    assert path.stat().st_size <= RULE_BYTES


@pytest.mark.parametrize("path", SKILLS, ids=_id)
def test_skill_body(path: Path):
    _, body = _split(path)
    assert len(body.encode("utf-8")) <= SKILL_BODY_BYTES
    assert body.count("\n") < SKILL_BODY_LINES


@pytest.mark.parametrize("path", SKILLS + AGENTS, ids=_id)
def test_name_and_description(path: Path):
    fm, _ = _split(path)
    name, desc = _field(fm, "name"), _field(fm, "description")
    assert name and desc, "frontmatter needs name and description"
    assert len(name) <= NAME_CHARS
    assert len(desc) <= DESCRIPTION_CHARS
