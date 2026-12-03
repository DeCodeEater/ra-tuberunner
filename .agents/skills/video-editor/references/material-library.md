# Screening Dashboard & Asset Library

Two lightweight, read-only/non-invasive companion tools operate strictly on `timeline.json` and plain directories, without binding to proprietary databases or cross-machine fragile `mtime_ns` file locks.

## 1. Local Screening Dashboard (`dashboard.py`)

Supports two non-intrusive review modes:

```bash
# Mode A: Zero-server, generates a self-contained static review page review.html for a single work directory
python3 scripts/dashboard.py build <work_dir> --out <work_dir>/out/review.html

# Mode B: Read-only local server (strictly binds 127.0.0.1, GET/HEAD only, path-traversal blocking + Range streaming)
python3 scripts/dashboard.py serve --root <projects_or_library_dir> [--port 0] [--open]
```

- **Film view**: Displays the video player synced with clickable subtitle/shot timelines, `EDIT_PLAN.md`, and `check.json` QC status.
- **Asset library view**: Audition BGM / SFX / voice samples from `catalog.json` and browse footage notes cached across projects.

## 2. Cross-Project Material & Asset Library (`library.py`)

Manages BGM, SFX, voices, fonts, images, and themes via a single flat, extensible `catalog.json`, and caches analysis notes and transcripts under `<lib>/materials/<slug>-<bytes>/` (indexed by filename and byte size so moving across machines never invalidates cache, with API keys automatically redacted):

```bash
python3 scripts/library.py list <lib_dir> [--kind bgm|sfx|voice|font|image|theme]
python3 scripts/library.py find <lib_dir> <query>
python3 scripts/library.py cache-save <lib_dir> --source <video> --from-dir <work_dir>
python3 scripts/library.py cache-restore <lib_dir> --source <video> --to-dir <work_dir>
python3 scripts/library.py audit timeline.json --library <lib_dir> [--out audit.json]  # reads VIDEO_RECAP_LIBRARY_DIR if --library is omitted
```

- **Compliance & License Audit (`audit`)**: Scans every asset and voice referenced by `timeline.json`, flagging unregistered assets (`unregistered`), unclear or restricted licensing (`license_unknown` / `restricted`), and unconfirmed voice-cloning consent (`consent_unknown` / `denied`), prompting you to resolve rights before delivery.
- **Channel Series Presets**: Save recurring aspect ratios, subtitle styles, BGM, and themes as plain JSON presets and merge them directly into new projects' `timeline.json` without needing an environment-variable translation layer.
