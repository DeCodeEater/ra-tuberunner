# Automated Music Generation (`generate_bgm.py`)

**Who reads this:** anyone generating background music (BGM) for a project across any niche or channel.
**What it does:** calls Google's Gemini Interactions API (`lyria-3.5` by default, or `lyria-3-clip-preview` for 30 s previews) to generate 44.1 kHz stereo MP3 or WAV music tracks directly from an inline prompt, a text file, or a project's `BGM_PROMPT.md`. Writes each take plus a `.meta.json` sidecar (prompt, model, interaction id, returned lyrics/structure text, and local `ffprobe`/`ffmpeg` loudness metrics) for G3.3 audit logging.

Uses only the Python standard library (zero extra Python dependencies).

## Pricing & Terms

Lyria models require a **Paid Tier** Gemini API key (no Free Tier):

| Model | Duration | Format | Cost |
|---|---|---|---|
| `lyria-3.5` *(default)* | Full song (~2–3 min, controlled by prompt/timestamps) | MP3 (default) or WAV | $0.08 per generation |
| `lyria-3-clip-preview` | Fixed 30 s clip | MP3 | $0.04 per generation |

- Paid Tier API requests are not used to train or improve Google products.
- Every generated track contains Google's inaudible SynthID audio watermark.
- Record the `.meta.json` details and your Gemini API Terms commercial-use status in the project's Gate 3 (G3.3) log.

## Setup

1. Put your Google AI Studio API key in the gitignored root `.env`:
   ```text
   GEMINI_API_KEY=<your-ai-studio-key>
   LYRIA_MODEL=lyria-3.5
   ```
2. Always run through `uv run --env-file .env` so secrets stay out of shell history and tracked files.

## Usage

### Preview without spending money (`--dry-run`)

```bash
uv run --env-file .env python tools/music/generate_bgm.py \
  --from-bgm-prompt niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/the-thing/BGM_PROMPT.md \
  --variant A --takes 2 --dry-run
```

### Generate takes from a project's `BGM_PROMPT.md`

```bash
uv run --env-file .env python tools/music/generate_bgm.py \
  --from-bgm-prompt niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/the-thing/BGM_PROMPT.md \
  --variant A --takes 2
```

By default, `--from-bgm-prompt` writes to `<project>/media/bgm/take_a1.mp3`, `take_a2.mp3` (auto-incrementing if earlier takes exist, unless `--overwrite` is passed), alongside `take_a1.meta.json`, `take_a2.meta.json`.

### Generate from an inline prompt (MP3 or WAV)

```bash
uv run --env-file .env python tools/music/generate_bgm.py \
  --prompt "Dark ambient non-percussive synth drone, steady low tension, clean midrange. Instrumental. 2 minutes 30 seconds." \
  --format wav \
  --out niches/movie-recaps/channels/ra-movie-recaps/projects/long/my-film/media/bgm/bed.wav
```

### Fast 30-second prompt check (`lyria-3-clip-preview`)

```bash
uv run --env-file .env python tools/music/generate_bgm.py \
  --model lyria-3-clip-preview \
  --prompt "Cold icy dark hybrid electronic pulse, ticking suspense, instrumental only." \
  --out-dir media/bgm --prefix test_
```

### Reference images (multimodal mood guidance)

Pass up to 10 JPG, PNG, or WebP frames with repeated `--image` flags:

```bash
uv run --env-file .env python tools/music/generate_bgm.py \
  --from-bgm-prompt .../BGM_PROMPT.md --variant A \
  --image .../media/keyframe_01.jpg --image .../media/keyframe_02.jpg
```

## Prompting Tips (Instrumental BGM under Narration)

- State `Instrumental.` explicitly and use positive wording (avoid naming instruments you do not want).
- Use `[mm:ss]` section markers (for example `[00:00]`, `[00:35]`, `[01:05]`, `[01:27]`) to control drops, peaks, and breakdowns on `lyria-3.5`.
- Ask for clean sub bass and wide pads/strings so the 300 Hz–3 kHz vocal pocket stays open.
- Check the `.meta.json` `returned_text` field and listen to every take before editing: Lyria can occasionally add vocal chops even on instrumental prompts.

## Tests

```bash
uv run pytest tests/test_generate_bgm.py
```

Offline unit tests mock the Interactions API and make zero network requests.
