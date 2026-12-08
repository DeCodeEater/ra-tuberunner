#!/usr/bin/env python3
"""Generate background music (BGM) via Google's Gemini Interactions API (Lyria 3.5).

Uses only the Python standard library (plus optional local ffmpeg/ffprobe for
post-generation audio metrics). Reads GEMINI_API_KEY from the environment:

    uv run --env-file .env python tools/music/generate_bgm.py --help
"""

from __future__ import annotations

import argparse
import base64
import contextlib
import datetime as dt
import io
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import wave
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

DEFAULT_INTERACTIONS_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
DEFAULT_API_REVISION = "2026-05-20"
DEFAULT_MODEL = "lyria-3.5"
DEFAULT_TIMEOUT_S = 300.0
DEFAULT_RETRIES = 2
MAX_IMAGES = 10
MAX_RESPONSE_BYTES = 128 * 1024 * 1024

MODEL_COSTS_USD: dict[str, float] = {
    "lyria-3.5": 0.08,
    "lyria-3-pro-preview": 0.08,
    "lyria-3-clip-preview": 0.04,
}

IMAGE_MIME_BY_SUFFIX: dict[str, str] = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".webp": "image/webp",
}

AUDIO_FORMAT_MIME: dict[str, str] = {
    "mp3": "audio/mp3",
    "wav": "audio/wav",
}

MIME_TO_EXT: dict[str, str] = {
    "audio/mpeg": ".mp3",
    "audio/mp3": ".mp3",
    "audio/wav": ".wav",
    "audio/x-wav": ".wav",
    "audio/wave": ".wav",
    "audio/ogg": ".ogg",
    "audio/ogg_opus": ".ogg",
}

_DATA_URL_RE = re.compile(r"data:[a-zA-Z0-9.+/-]+;base64,[A-Za-z0-9+/=_-]+", re.IGNORECASE)
_KEY_RE = re.compile(r"(?:AQ\.[A-Za-z0-9._-]{12,}|AIza[A-Za-z0-9_-]{20,}|\b(?:tp|sk)-[A-Za-z0-9_-]{12,}\b)")
_HEADING_RE = re.compile(r"^##\s+Prompt\s+([A-Za-z0-9_-]+)\b(.*)$", re.IGNORECASE)
_FENCE_START_RE = re.compile(r"^```[A-Za-z0-9_-]*\s*$")
_FENCE_END_RE = re.compile(r"^```\s*$")
_EBUR128_I_RE = re.compile(r"^\s*I:\s*(-?[0-9]+(?:\.[0-9]+)?)\s+LUFS", re.MULTILINE)
_EBUR128_LRA_RE = re.compile(r"^\s*LRA:\s*(-?[0-9]+(?:\.[0-9]+)?)\s+LU", re.MULTILINE)
_EBUR128_PEAK_RE = re.compile(r"^\s*Peak:\s*(-?[0-9]+(?:\.[0-9]+)?)\s+dBFS", re.MULTILINE)


@dataclass(frozen=True)
class InteractionAudioResult:
    audio_bytes: bytes
    mime_type: str
    text_blocks: list[str]
    interaction_id: str | None


def sanitize_error_text(text: Any, extra_secrets: Sequence[str] = ()) -> str:
    """Redact API keys and inline base64 payloads from error messages."""
    cleaned = _DATA_URL_RE.sub("<redacted-data-url>", str(text or ""))
    cleaned = _KEY_RE.sub("<redacted-key>", cleaned)
    for secret in extra_secrets:
        if secret:
            cleaned = cleaned.replace(str(secret), "<redacted-key>")
    return cleaned.strip()[:600]


def get_api_key(explicit: str | None = None) -> str:
    """Resolve Gemini API key from explicit override or environment."""
    key = (explicit or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "").strip()
    if not key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Put it in .env (gitignored) and run with: "
            "uv run --env-file .env python tools/music/generate_bgm.py ..."
        )
    return key


def parse_bgm_prompt_variants(markdown_text: str) -> dict[str, dict[str, str]]:
    """Extract `## Prompt <ID>...` sections and their first fenced code block from BGM_PROMPT.md."""
    variants: dict[str, dict[str, str]] = {}
    lines = markdown_text.splitlines()
    i = 0
    while i < len(lines):
        match = _HEADING_RE.match(lines[i].strip())
        if not match:
            i += 1
            continue
        variant_id = match.group(1).upper()
        title = lines[i].strip().lstrip("#").strip()
        i += 1
        prompt_lines: list[str] | None = None
        while i < len(lines):
            stripped = lines[i].strip()
            if stripped.startswith("## "):
                break
            if _FENCE_START_RE.match(stripped):
                i += 1
                collected: list[str] = []
                while i < len(lines) and not _FENCE_END_RE.match(lines[i].strip()):
                    collected.append(lines[i])
                    i += 1
                if i < len(lines) and _FENCE_END_RE.match(lines[i].strip()):
                    i += 1
                prompt_lines = collected
                break
            i += 1
        if prompt_lines is not None:
            prompt_text = "\n".join(prompt_lines).strip()
            if prompt_text:
                variants[variant_id] = {"id": variant_id, "title": title, "prompt": prompt_text}
    return variants


def load_prompt_from_bgm_markdown(path: Path, variant: str = "A") -> tuple[str, str]:
    """Load a specific variant's prompt text from a project's BGM_PROMPT.md."""
    if not path.is_file():
        raise FileNotFoundError(f"BGM prompt file not found: {path}")
    variants = parse_bgm_prompt_variants(path.read_text(encoding="utf-8"))
    if not variants:
        raise ValueError(f"No `## Prompt <ID>` fenced code blocks found in {path}")
    wanted = variant.strip().upper()
    if wanted not in variants:
        available = ", ".join(sorted(variants))
        raise ValueError(f"Variant {variant!r} not found in {path}. Available variants: {available}")
    entry = variants[wanted]
    return entry["prompt"], entry["title"]


def build_interaction_payload(
    *,
    model: str,
    prompt: str,
    image_paths: Sequence[Path] = (),
    audio_format: str = "mp3",
) -> dict[str, Any]:
    """Build the JSON request body for POST /v1beta/interactions."""
    clean_prompt = prompt.strip()
    if not clean_prompt:
        raise ValueError("Prompt must not be empty")
    if len(image_paths) > MAX_IMAGES:
        raise ValueError(f"At most {MAX_IMAGES} reference images are supported (got {len(image_paths)})")

    fmt = audio_format.strip().lower()
    if fmt not in AUDIO_FORMAT_MIME:
        raise ValueError(f"Unsupported format {audio_format!r}; choose from: {', '.join(AUDIO_FORMAT_MIME)}")

    if image_paths:
        input_value: Any = [{"type": "text", "text": clean_prompt}]
        for img_path in image_paths:
            if not img_path.is_file():
                raise FileNotFoundError(f"Reference image not found: {img_path}")
            mime = IMAGE_MIME_BY_SUFFIX.get(img_path.suffix.lower())
            if not mime:
                supported = ", ".join(sorted(IMAGE_MIME_BY_SUFFIX))
                raise ValueError(f"Unsupported image extension {img_path.suffix!r} for {img_path}; supported: {supported}")
            encoded = base64.b64encode(img_path.read_bytes()).decode("ascii")
            input_value.append({"type": "image", "mime_type": mime, "data": encoded})
    else:
        input_value = clean_prompt

    payload: dict[str, Any] = {
        "model": model,
        "input": input_value,
    }
    if fmt == "wav":
        payload["response_format"] = {"type": "audio", "mime_type": AUDIO_FORMAT_MIME["wav"]}
    return payload


def _iter_content_blocks(response_json: dict[str, Any]) -> list[dict[str, Any]]:
    """Collect model output content blocks from Interactions API `steps` or legacy `outputs`."""
    blocks: list[dict[str, Any]] = []
    steps = response_json.get("steps")
    if isinstance(steps, list):
        for step in steps:
            if not isinstance(step, dict):
                continue
            step_kind = step.get("type") or step.get("step_type")
            if step_kind and step_kind != "model_output":
                continue
            content = step.get("content")
            if isinstance(content, list):
                blocks.extend(item for item in content if isinstance(item, dict))
            elif isinstance(content, dict) and isinstance(content.get("parts"), list):
                blocks.extend(item for item in content["parts"] if isinstance(item, dict))

    outputs = response_json.get("outputs")
    if not blocks and isinstance(outputs, list):
        blocks.extend(item for item in outputs if isinstance(item, dict))

    return blocks


def extract_interaction_audio(response_json: dict[str, Any]) -> InteractionAudioResult:
    """Extract decoded audio bytes, mime type, and any text blocks from an Interaction response."""
    blocks = _iter_content_blocks(response_json)
    audio_b64: str | None = None
    mime_type = "audio/mpeg"
    text_blocks: list[str] = []

    for block in blocks:
        btype = str(block.get("type") or "").lower()
        if btype == "audio" and isinstance(block.get("data"), str) and block["data"].strip():
            audio_b64 = block["data"].strip()
            mime_type = str(block.get("mime_type") or mime_type).lower()
        elif isinstance(block.get("inline_data"), dict):
            inline = block["inline_data"]
            inline_mime = str(inline.get("mime_type") or "").lower()
            inline_data = inline.get("data")
            if inline_mime.startswith("audio/") and isinstance(inline_data, str) and inline_data.strip():
                audio_b64 = inline_data.strip()
                mime_type = inline_mime
        elif btype == "text" and isinstance(block.get("text"), str) and block["text"].strip():
            text_blocks.append(block["text"].strip())
        elif not btype and isinstance(block.get("text"), str) and block["text"].strip():
            text_blocks.append(block["text"].strip())

    if not audio_b64:
        status = response_json.get("status")
        detail = f" (status={status})" if status else ""
        raise RuntimeError(f"Lyria response did not contain an audio content block{detail}")

    try:
        audio_bytes = base64.b64decode(audio_b64, validate=False)
    except Exception as exc:
        raise RuntimeError(f"Failed to decode base64 audio payload: {exc}") from exc

    validate_audio_bytes(audio_bytes, mime_type)
    interaction_id = response_json.get("id")
    return InteractionAudioResult(
        audio_bytes=audio_bytes,
        mime_type=mime_type,
        text_blocks=text_blocks,
        interaction_id=str(interaction_id) if interaction_id else None,
    )


def validate_audio_bytes(audio_bytes: bytes, mime_type: str) -> None:
    """Verify the decoded bytes look like valid audio (WAV or MP3/compressed)."""
    if len(audio_bytes) < 64:
        raise RuntimeError(f"Returned audio payload is unexpectedly small ({len(audio_bytes)} bytes)")
    mime = mime_type.lower()
    if "wav" in mime:
        if audio_bytes[:4] != b"RIFF" or audio_bytes[8:12] != b"WAVE":
            raise RuntimeError("Returned WAV payload is missing RIFF/WAVE header")
        try:
            with wave.open(io.BytesIO(audio_bytes), "rb") as wf:
                if wf.getnframes() <= 0 or wf.getframerate() <= 0:
                    raise RuntimeError("Returned WAV has zero audio frames")
        except wave.Error as exc:
            raise RuntimeError(f"Returned WAV payload is corrupt: {exc}") from exc
    elif "mp3" in mime or "mpeg" in mime:
        has_id3 = audio_bytes[:3] == b"ID3"
        has_sync = len(audio_bytes) >= 2 and audio_bytes[0] == 0xFF and (audio_bytes[1] & 0xE0) == 0xE0
        if not (has_id3 or has_sync):
            raise RuntimeError("Returned MP3 payload is missing ID3 tag and MPEG frame sync")


def request_lyria_generation(
    *,
    api_key: str,
    payload: dict[str, Any],
    endpoint: str = DEFAULT_INTERACTIONS_URL,
    api_revision: str = DEFAULT_API_REVISION,
    timeout_s: float = DEFAULT_TIMEOUT_S,
    retries: int = DEFAULT_RETRIES,
) -> dict[str, Any]:
    """POST a Lyria generation request to the Gemini Interactions API with retry on transient errors."""
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Api-Revision": api_revision,
        "x-goog-api-key": api_key,
    }
    req = urllib.request.Request(endpoint, data=body, headers=headers, method="POST")

    last_err: Exception | None = None
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout_s) as resp:
                raw = resp.read(MAX_RESPONSE_BYTES + 1)
            if len(raw) > MAX_RESPONSE_BYTES:
                raise RuntimeError(f"Lyria API response exceeded {MAX_RESPONSE_BYTES // (1024 * 1024)} MB limit")
            try:
                parsed = json.loads(raw.decode("utf-8"))
            except json.JSONDecodeError as exc:
                snippet = sanitize_error_text(raw[:300].decode("utf-8", errors="replace"), (api_key,))
                raise RuntimeError(f"Lyria API returned invalid JSON: {exc}: {snippet}") from exc
            if not isinstance(parsed, dict):
                raise RuntimeError("Lyria API returned unexpected non-object JSON payload")
            return parsed
        except urllib.error.HTTPError as exc:
            err_body = ""
            with contextlib.suppress(Exception):
                err_body = exc.read().decode("utf-8", errors="replace")
            detail = sanitize_error_text(err_body, (api_key,))
            is_free_tier_zero_quota = exc.code == 429 and (
                "limit: 0" in err_body.lower() or "free tier" in err_body.lower()
            )
            if is_free_tier_zero_quota:
                raise RuntimeError(
                    "Lyria API HTTP 429 (Free Tier has 0 quota for Lyria). "
                    f"Enable Paid Tier billing in Google AI Studio (https://ai.dev/rate-limit): {detail}"
                ) from exc
            if exc.code in {429, 500, 502, 503, 504} and attempt < retries:
                last_err = RuntimeError(f"Lyria API HTTP {exc.code}: {detail}")
                time.sleep(2.0 * (attempt + 1))
                continue
            if exc.code in {401, 403}:
                raise RuntimeError(
                    f"Lyria API auth/permission error (HTTP {exc.code}). "
                    f"Confirm GEMINI_API_KEY is valid and Paid Tier billing is enabled for Lyria: {detail}"
                ) from exc
            raise RuntimeError(f"Lyria API HTTP {exc.code}: {detail}") from exc
        except (urllib.error.URLError, TimeoutError, socket.timeout) as exc:
            msg = sanitize_error_text(getattr(exc, "reason", exc), (api_key,))
            last_err = RuntimeError(f"Lyria API network/timeout error: {msg}")
            if attempt < retries:
                time.sleep(2.0 * (attempt + 1))
                continue
            raise last_err from exc

    assert last_err is not None
    raise last_err


def write_bytes_atomic(dest: Path, data: bytes) -> Path:
    """Write binary file atomically so partial renders never clobber existing takes."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=dest.parent,
            prefix=f".{dest.stem}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            tmp_path = Path(handle.name)
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, dest)
    finally:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)
    return dest


def write_json_atomic(dest: Path, payload: Any) -> Path:
    raw = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return write_bytes_atomic(dest, raw)


def probe_audio_metrics(audio_path: Path) -> dict[str, Any]:
    """Measure local duration, stream specs, and EBU R128 loudness when ffprobe/ffmpeg are available."""
    metrics: dict[str, Any] = {}
    if shutil.which("ffprobe"):
        res = subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "a:0",
                "-show_entries",
                "stream=codec_name,sample_rate,channels,bit_rate:format=duration",
                "-of",
                "json",
                str(audio_path),
            ],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
        )
        if res.returncode == 0:
            with contextlib.suppress(json.JSONDecodeError, ValueError, TypeError):
                info = json.loads(res.stdout)
                fmt = info.get("format") or {}
                streams = info.get("streams") or []
                stream = streams[0] if streams else {}
                if fmt.get("duration") is not None:
                    metrics["duration_s"] = round(float(fmt["duration"]), 3)
                if stream.get("codec_name"):
                    metrics["codec"] = str(stream["codec_name"])
                if stream.get("sample_rate"):
                    metrics["sample_rate_hz"] = int(stream["sample_rate"])
                if stream.get("channels"):
                    metrics["channels"] = int(stream["channels"])
                if stream.get("bit_rate"):
                    metrics["bit_rate_kbps"] = round(int(stream["bit_rate"]) / 1000.0, 1)

    if shutil.which("ffmpeg"):
        res = subprocess.run(
            [
                "ffmpeg",
                "-hide_banner",
                "-nostats",
                "-i",
                str(audio_path),
                "-af",
                "ebur128=peak=true",
                "-f",
                "null",
                "-",
            ],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
        if res.returncode == 0:
            stderr = res.stderr or ""
            summary_idx = stderr.rfind("Summary:")
            summary = stderr[summary_idx:] if summary_idx != -1 else stderr
            m_i = _EBUR128_I_RE.search(summary)
            m_lra = _EBUR128_LRA_RE.search(summary)
            m_pk = _EBUR128_PEAK_RE.search(summary)
            if m_i:
                metrics["integrated_lufs"] = float(m_i.group(1))
            if m_lra:
                metrics["lra_lu"] = float(m_lra.group(1))
            if m_pk:
                metrics["true_peak_dbfs"] = float(m_pk.group(1))

    return metrics


def resolve_take_paths(
    *,
    out_file: Path | None,
    out_dir: Path,
    prefix: str,
    extension: str,
    takes: int,
    overwrite: bool,
) -> list[Path]:
    """Determine destination file paths without clobbering existing takes unless --overwrite."""
    if takes < 1:
        raise ValueError("--takes must be at least 1")
    ext = extension if extension.startswith(".") else f".{extension}"

    if out_file is not None:
        if takes > 1:
            raise ValueError("--out can only be used with --takes 1; use --out-dir and --prefix for multiple takes")
        if out_file.exists() and not overwrite:
            raise FileExistsError(f"Output file already exists (pass --overwrite to replace): {out_file}")
        return [out_file]

    paths: list[Path] = []
    idx = 1
    while len(paths) < takes:
        candidate = out_dir / f"{prefix}{idx}{ext}"
        if overwrite or not candidate.exists():
            paths.append(candidate)
        idx += 1
    return paths


def estimate_cost_usd(model: str, takes: int) -> float | None:
    unit = MODEL_COSTS_USD.get(model)
    return round(unit * takes, 4) if unit is not None else None


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate background music tracks via Google Lyria 3.5 (Gemini Interactions API)."
    )
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--prompt", help="Inline text prompt for Lyria.")
    src.add_argument("--prompt-file", type=Path, help="Path to a plain-text prompt file.")
    src.add_argument(
        "--from-bgm-prompt",
        type=Path,
        help="Path to a project BGM_PROMPT.md file containing `## Prompt <ID>` fenced blocks.",
    )

    parser.add_argument(
        "--variant",
        default="A",
        help="Variant letter/ID to extract when using --from-bgm-prompt (default: A).",
    )
    parser.add_argument(
        "--image",
        action="append",
        type=Path,
        default=[],
        help="Optional reference image path (repeatable, up to 10 images).",
    )
    parser.add_argument(
        "--model",
        default=os.environ.get("LYRIA_MODEL") or DEFAULT_MODEL,
        help=f"Lyria model ID (default: env LYRIA_MODEL or {DEFAULT_MODEL}; e.g. lyria-3.5, lyria-3-clip-preview).",
    )
    parser.add_argument(
        "--format",
        choices=("mp3", "wav"),
        default="mp3",
        help="Audio output format (default: mp3; wav supported by lyria-3.5).",
    )
    parser.add_argument(
        "--takes",
        type=int,
        default=1,
        help="Number of independent takes to generate (default: 1).",
    )
    parser.add_argument(
        "--out",
        type=Path,
        help="Explicit output audio path (requires --takes 1).",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        help="Directory for generated takes (default: <project>/media/bgm with --from-bgm-prompt, else current dir).",
    )
    parser.add_argument(
        "--prefix",
        help="Filename prefix inside --out-dir (default: take_<variant> with --from-bgm-prompt, else bgm_).",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing files instead of auto-incrementing or failing.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT_S,
        help=f"HTTP timeout in seconds per take (default: {int(DEFAULT_TIMEOUT_S)}).",
    )
    parser.add_argument(
        "--retries",
        type=int,
        default=DEFAULT_RETRIES,
        help=f"Retry count on transient 429/5xx/network errors (default: {DEFAULT_RETRIES}).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Resolve prompt, target paths, and estimated cost without calling the Gemini API.",
    )
    parser.add_argument(
        "--no-metrics",
        action="store_true",
        help="Skip local ffprobe/ffmpeg loudness inspection after saving.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    source_prompt_file: Path | None = None
    variant_label: str | None = None
    variant_title: str | None = None

    if args.prompt is not None:
        prompt_text = args.prompt.strip()
    elif args.prompt_file is not None:
        if not args.prompt_file.is_file():
            parser.error(f"Prompt file not found: {args.prompt_file}")
        source_prompt_file = args.prompt_file
        prompt_text = args.prompt_file.read_text(encoding="utf-8").strip()
    else:
        source_prompt_file = args.from_bgm_prompt
        variant_label = args.variant.strip().upper()
        try:
            prompt_text, variant_title = load_prompt_from_bgm_markdown(args.from_bgm_prompt, variant=variant_label)
        except (FileNotFoundError, ValueError) as exc:
            parser.error(str(exc))

    if not prompt_text:
        parser.error("Resolved prompt is empty.")

    if args.out_dir is not None:
        out_dir = args.out_dir
    elif args.from_bgm_prompt is not None:
        out_dir = args.from_bgm_prompt.resolve().parent / "media" / "bgm"
    else:
        out_dir = Path(".")

    if args.prefix is not None:
        prefix = args.prefix
    elif variant_label is not None:
        prefix = f"take_{variant_label.lower()}"
    else:
        prefix = "bgm_"

    try:
        payload = build_interaction_payload(
            model=args.model,
            prompt=prompt_text,
            image_paths=args.image,
            audio_format=args.format,
        )
        planned_paths = resolve_take_paths(
            out_file=args.out,
            out_dir=out_dir,
            prefix=prefix,
            extension=f".{args.format}",
            takes=args.takes,
            overwrite=args.overwrite,
        )
    except (FileNotFoundError, FileExistsError, ValueError) as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 2

    est_cost = estimate_cost_usd(args.model, args.takes)
    cost_str = f"${est_cost:.2f} USD" if est_cost is not None else "unknown pricing"
    endpoint = os.environ.get("GEMINI_INTERACTIONS_URL") or DEFAULT_INTERACTIONS_URL
    api_revision = os.environ.get("GEMINI_API_REVISION") or DEFAULT_API_REVISION

    if args.dry_run:
        summary = {
            "dry_run": True,
            "endpoint": endpoint,
            "api_revision": api_revision,
            "model": args.model,
            "format": args.format,
            "takes": args.takes,
            "estimated_cost_usd": est_cost,
            "variant": variant_label,
            "variant_title": variant_title,
            "images": [str(p) for p in args.image],
            "planned_outputs": [str(p) for p in planned_paths],
            "prompt": prompt_text,
        }
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    try:
        api_key = get_api_key()
    except RuntimeError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 2

    print(
        f"[LYRIA] model={args.model} format={args.format} takes={args.takes} "
        f"est_cost={cost_str}"
    )

    created: list[dict[str, Any]] = []
    for take_idx, planned_path in enumerate(planned_paths, start=1):
        print(f"[LYRIA] Generating take {take_idx}/{args.takes} -> {planned_path} ...")
        t0 = time.monotonic()
        try:
            response_json = request_lyria_generation(
                api_key=api_key,
                payload=payload,
                endpoint=endpoint,
                api_revision=api_revision,
                timeout_s=args.timeout,
                retries=args.retries,
            )
            result = extract_interaction_audio(response_json)
        except Exception as exc:
            print(f"[ERROR] Take {take_idx} failed: {sanitize_error_text(exc, (api_key,))}", file=sys.stderr)
            return 1
        elapsed_s = round(time.monotonic() - t0, 2)

        actual_ext = MIME_TO_EXT.get(result.mime_type, planned_path.suffix or f".{args.format}")
        dest_path = planned_path if args.out is not None else planned_path.with_suffix(actual_ext)
        write_bytes_atomic(dest_path, result.audio_bytes)

        metrics = {} if args.no_metrics else probe_audio_metrics(dest_path)
        meta_path = dest_path.with_suffix(".meta.json")
        meta = {
            "tool": "tools/music/generate_bgm.py",
            "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "elapsed_s": elapsed_s,
            "model": args.model,
            "api_revision": api_revision,
            "interaction_id": result.interaction_id,
            "source_prompt_file": str(source_prompt_file) if source_prompt_file else None,
            "variant": variant_label,
            "variant_title": variant_title,
            "prompt": prompt_text,
            "images": [p.name for p in args.image],
            "output_file": dest_path.name,
            "mime_type": result.mime_type,
            "bytes": len(result.audio_bytes),
            "estimated_cost_usd": MODEL_COSTS_USD.get(args.model),
            "returned_text": result.text_blocks,
            "audio_metrics": metrics,
            "watermark": "SynthID (embedded by Google Lyria)",
            "g3_3_note": (
                "Generated via Gemini API Paid Tier (not used to train or improve Google products). "
                "Confirm your Google Gemini API Terms commercial/monetization eligibility for G3.3."
            ),
        }
        write_json_atomic(meta_path, meta)
        created.append({"audio": str(dest_path), "meta": str(meta_path), "metrics": metrics})

        dur = f"{metrics['duration_s']:.2f}s" if "duration_s" in metrics else "n/a"
        lufs = f"{metrics['integrated_lufs']:.1f} LUFS" if "integrated_lufs" in metrics else "n/a"
        print(
            f"[DONE] {dest_path} ({len(result.audio_bytes):,} bytes, {dur}, {lufs}, {elapsed_s:.1f}s) "
            f"+ {meta_path.name}"
        )
        if result.text_blocks:
            preview = " ".join(" ".join(result.text_blocks).split())[:140]
            print(f"[INFO] Model returned text/structure ({len(result.text_blocks)} block(s)): {preview}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
