"""Between the shot board and ChatCut: build the ChatCut project from the cut sheet, and read hand edits back.

  uv run python tools/board/chatcut.py export [project folder] --chatcut <projectId>   cut sheet -> a new .chatcutproject to import
  uv run python tools/board/chatcut.py pull   [project folder] --chatcut <projectId>   ChatCut's shots -> cut sheet, each back on its words
  uv run python tools/board/chatcut.py proxy  --chatcut <projectId> --to <projectId>   reuse the film's light proxy in the new project
      [--timeline <id>]  (export and pull)

`--chatcut` is the project that holds the media (and, after a first pass, the user's music, dissolves and zooms, which
export keeps). No command changes it: export writes a separate folder, pull writes cut.json.
To repair a picture that slid in ChatCut, run pull and then export.
"""

from __future__ import annotations

import argparse
import copy
import json
import shutil
import sys
import uuid
from collections import Counter
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import checks  # noqa: E402
import cutsheet as cs  # noqa: E402

cc = checks.cc
US = 1_000_000
SAME_S = 0.05  # in-points this close are the same pick
Item = dict[str, Any]
ITEM_LISTS = ("videoItems", "imageItems", "gifItems", "svgItems", "solidItems", "textItems", "motionGraphicItems", "audioItems")


def _items(tl: dict[str, Any]) -> list[Item]:
    return [i for k in ITEM_LISTS for i in tl.get(k, [])]


def _assets(proj: Path, kind: str) -> dict[str, dict[str, Any]]:
    rows = [json.loads(f.read_text(encoding="utf-8")) for f in (proj / "assets" / kind).glob("*.json")]
    return {r["id"]: r for r in rows if "id" in r}


def _stem(asset: dict[str, Any] | None) -> str:
    return Path((asset or {}).get("path", "").replace("\\", "/")).stem


def _film_key(cut: cs.Cut) -> str:
    return Path(cut["film"]["path"]).name


def _picture_track(tl: dict[str, Any], film_ids: set[str]) -> str | None:
    """The track the cut lives on: the one with most film clips, else the lowest video track."""
    uses = Counter(i["trackId"] for i in tl.get("videoItems", []) if i["assetId"] in film_ids)
    if uses:
        return uses.most_common(1)[0][0]
    return next((t["id"] for t in sorted(tl.get("tracks", []), key=lambda t: t["order"]) if t["type"] == "video"), None)


def _placed(cut: cs.Cut, proj: Path, tl: dict[str, Any]) -> list[dict[str, Any]]:
    """The film clips on the picture track, in order."""
    paths, key = cc.asset_paths(proj), _film_key(cut)
    track = _picture_track(tl, {id for id, p in paths.items() if cc.is_film(p, key)})
    return cc.load_spans({"videoItems": [i for i in tl.get("videoItems", []) if i["trackId"] == track]}, paths, key, cut["fps"], "videoItems")


# ---- ChatCut -> cut sheet ----

def _refit(film: cs.Film, row: list[cs.Clip], a: int, b: int, fps: float) -> bool:
    """Lay a line's shots end to end over its slot, stretching or shortening them inside their own film shots."""
    need = b - a - sum(c["n"] for c in row)
    for c in sorted(row, key=lambda c: -cs._room(film, c, fps)):
        if need <= 0:
            break
        more = min(need, cs._room(film, c, fps))
        if more:
            cs._grow(film, c, fps, more, tail=True)
            need -= more
    while need < 0:
        c = max(row, key=lambda c: c["n"])
        if c["n"] <= cs.MIN_FRAMES:
            return False
        c["n"] -= 1
        need += 1
    if need:
        return False
    for c in row:
        c["f"], a = a, a + c["n"]
    return True


def pull(cut: cs.Cut, film: cs.Film, proj: Path, tl: dict[str, Any]) -> tuple[cs.Cut, list[str]]:
    """The cut sheet with the shots that are in ChatCut now. A shot keeps the line it was planned for, wherever it slid;
    footage added in ChatCut joins the line of the shots around it."""
    work, fps, notes = copy.deepcopy(cut), cut["fps"], []
    pairs = checks.match_shots(cut["clips"], _placed(cut, proj, tl), fps)
    if not any(c for _, c in pairs):
        raise cs.EditError("None of the cut sheet's shots are on that ChatCut timeline. Check the project and timeline.")
    order = [l["id"] for l in cut["lines"]]
    owner: list[str | None] = [c["line"] if c else None for _, c in pairs]
    known = [i for i, o in enumerate(owner) if o]
    for i, (s, c) in enumerate(pairs):
        if c:
            continue
        before = next((owner[j] for j in reversed(known) if j < i), order[0])
        after = next((owner[j] for j in known if j > i), order[-1])
        lo, hi = sorted((order.index(before), order.index(after)))
        mid = (s["timeline_start"] + s["duration"] / 2) * fps
        owner[i] = min(order[lo:hi + 1], key=lambda k: abs((cs.line_of(cut, k)["f"] + cs.line_of(cut, k)["to"]) / 2 - mid))

    number = max(int(c["id"][1:]) for c in cut["clips"])
    for l in work["lines"]:
        old = cs.in_line(work, l["id"])
        now = [p for p, o in zip(pairs, owner) if o == l["id"]]
        at = cs.clock(l["f"] / fps)
        if not now:
            notes.append(f"{at}  Line {l['id']} has no shots left in ChatCut; kept the cut sheet's.")
            continue
        same = [c["id"] if c else None for _, c in now] == [c["id"] for c in old]
        if same and all(abs(s["in"] - c["src"]) < SAME_S and abs(round(s["duration"] * fps) - c["n"]) <= 1 for (s, _), c in zip(now, old)):
            continue
        row, kept = [], {c["id"]: c for c in old}
        for s, c in now:
            n, src = max(1, round(s["duration"] * fps)), round(s["in"], 4)
            if c:
                row.append({**kept[c["id"]], "n": n, "src": src})
            else:
                number += 1
                row.append(dict(id=f"s{number:03d}", line=l["id"], f=0, n=n, src=src, what=film.describe(src + n / fps / 2), by="you"))
        if not _refit(film, row, l["f"], l["to"], fps):
            notes.append(f"{at}  Line {l['id']}'s shots in ChatCut can't fill its {(l['to'] - l['f']) / fps:.1f} s; kept the cut sheet's.")
            continue
        for c in row:
            first = kept.get(c["id"])
            if first and abs(first["src"] - c["src"]) >= SAME_S:
                cs._touched(c)
                c["was"] = first.get("was", {"src": first["src"], "what": first.get("what", "")})
        gone = [c for c in old if c["id"] not in {x["id"] for x in row}]
        new = [c for c in row if c["id"] not in kept]
        if gone or new:
            notes.append(f"{at}  Line {l['id']}: {len(new)} shot{'s' * (len(new) != 1)} added, {len(gone)} removed.")
        work["clips"] = sorted([c for c in work["clips"] if c["line"] != l["id"]] + row, key=lambda c: c["f"])
    return work, notes


# ---- cut sheet -> ChatCut ----

def _track(tl: dict[str, Any], type: str, name: str, **kw: Any) -> str:
    t = dict(hidden=False, id=str(uuid.uuid4()), locked=False, muted=False, name=name, order=len(tl["tracks"]), type=type, **kw)
    tl["tracks"].append(t)
    return t["id"]


def _blank(type: str, asset: str, track: str) -> Item:
    both = dict(assetId=asset, id=str(uuid.uuid4()), trackId=track, type=type, startFrame=0, durationFrames=0, sourceIn=0, fadeInDurationFrames=0, fadeOutDurationFrames=0)
    return {**both, "volume": {}} if type == "audio" else {**both, "composite": {}, "crop": {"enabled": False}, "keepAspectRatio": True}


def _fitted(asset: dict[str, Any], tl: dict[str, Any]) -> dict[str, float]:
    """Whole picture inside the frame, centred."""
    w, h = tl["compositionWidth"], tl["compositionHeight"]
    k = min(w / asset.get("width", w), h / asset.get("height", h))
    fw, fh = asset.get("width", w) * k, asset.get("height", h) * k
    return dict(height=fh, left=(w - fw) / 2, top=(h - fh) / 2, width=fw)


def export(cut: cs.Cut, proj: Path, base: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    """A timeline with every shot, card and voice line where the cut sheet has it. The rest of `base` is kept."""
    if cs.broken(cut):
        raise cs.EditError("The cut sheet itself is out of sync: " + cs.broken(cut)[0])
    tl, fps, notes = copy.deepcopy(base), cut["fps"], []
    videos, sounds, key = _assets(proj, "video"), _assets(proj, "audio"), _film_key(cut)
    film_ids = {id for id, a in videos.items() if cc.is_film(a.get("path", ""), key)}
    if not film_ids:
        raise cs.EditError(f"{key} isn't in that ChatCut project's media. Add it there first.")
    v1 = _picture_track(tl, film_ids) or _track(tl, "video", "Picture")

    # the picture: clips keep the look and dissolves they had in ChatCut; a swapped shot inherits its slot's dissolves
    old = {i["id"]: i for i in tl["videoItems"] if i["assetId"] in film_ids and i["trackId"] == v1}
    spans = _placed(cut, proj, base)
    held = {c["id"]: s["item_id"] for s, c in checks.match_shots(cut["clips"], spans, fps) if c}
    rest = [c for c in cut["clips"] if c["id"] not in held and c.get("was")]
    free = [s for s in spans if s["item_id"] not in held.values()]
    slots = {c["id"]: s["item_id"] for s, c in checks.match_shots([{**c, "src": c["was"]["src"]} for c in rest], free, fps) if c}
    looks = Counter(json.dumps({k: i[k] for k in ("transform", "crop", "composite") if k in i}, sort_keys=True) for i in old.values())
    film_id = Counter(i["assetId"] for i in old.values()).most_common(1)[0][0] if old else sorted(film_ids)[0]
    look = json.loads(looks.most_common(1)[0][0]) if looks else dict(transform=_fitted(videos[film_id], tl))
    picture, slowed = [], 0
    for c in sorted(cut["clips"], key=lambda c: c["f"]):
        it = copy.deepcopy(old[held[c["id"]]]) if c["id"] in held else {**_blank("video", film_id, v1), **copy.deepcopy(look)}
        it["id"] = held.get(c["id"]) or slots.get(c["id"]) or it["id"]
        if "speed" in it and abs(it["sourceIn"] / US - c["src"]) >= SAME_S:
            del it["speed"]  # a speed curve is tied to the footage it was drawn on
            slowed += 1
        it.update(startFrame=c["f"], durationFrames=c["n"], sourceIn=round(c["src"] * US))
        picture.append(it)
    if slowed:
        notes.append(f"{slowed} speed change{'s' * (slowed != 1)} dropped, because the shot under {'them' if slowed != 1 else 'it'} changed.")
    over = [i for i in tl["videoItems"] if i["assetId"] in film_ids and i["trackId"] != v1]
    if over:
        notes.append(f"{len(over)} film clip{'s' * (len(over) != 1)} on other tracks left out (at {', '.join(cs.clock(i['startFrame'] / fps) for i in over)}): the cut sheet doesn't have them.")

    # chapter cards go on the picture track, so ChatCut sees no empty slot there to close up
    spare = [i for i in tl["videoItems"] if i["assetId"] not in film_ids]
    sources, moved = {_stem(a): id for id, a in videos.items()}, {}
    for k in cut.get("cards", []):
        hit = min(spare, key=lambda i: abs(i["startFrame"] - k["f"]), default=None)
        if hit and abs(hit["startFrame"] - k["f"]) < 10 * fps:
            spare.remove(hit)
        elif id := sources.get(Path(k.get("file", "")).stem):
            hit = {**_blank("video", id, v1), "transform": _fitted(videos[id], tl)}
        else:
            notes.append(f"No chapter card in ChatCut for \"{k['title']}\" at {cs.clock(k['f'] / fps)}: that spot is black.")
            continue
        moved[hit["id"]] = k
        hit.pop("speed", None)
        hit.update(startFrame=k["f"], durationFrames=k["n"], sourceIn=0, trackId=v1)
        picture.append(hit)
    tl["videoItems"] = sorted(picture + spare, key=lambda i: i["startFrame"])

    # sound: the voice on its words, card stings with their cards, no sound from the film
    for r in tl.get("relations", []):
        card = next((moved[i] for i in r["itemIds"] if i in moved), None)
        for i in tl["audioItems"]:
            if card and i["id"] in r["itemIds"]:
                i.pop("speed", None)
                i.update(startFrame=card["f"], durationFrames=card["n"], sourceIn=0)
    loud = [i for i in tl["audioItems"] if i["assetId"] in film_ids]
    if loud:
        notes.append(f"{len(loud)} piece{'s' * (len(loud) != 1)} of the film's own sound left out.")
    tl["audioItems"] = [i for i in tl["audioItems"] if i["assetId"] not in film_ids]
    stems = {_stem(a): id for id, a in sounds.items()}
    ours = {stems[l["id"]]: l for l in cut["lines"] if l["id"] in stems}
    missing = [l["id"] for l in cut["lines"] if l["id"] not in stems]
    if missing:
        raise cs.EditError(f"The voice for {len(missing)} lines isn't in that ChatCut project's media: {', '.join(missing[:8])}")
    spoken = [i for i in tl["audioItems"] if i["assetId"] in ours]
    voice_track = Counter(i["trackId"] for i in spoken).most_common(1)[0][0] if spoken else _track(tl, "audio", "Narration", audioDucking={"role": "anchor"})
    level = Counter(json.dumps(i.get("volume", {})) for i in spoken).most_common(1)
    for id, l in ours.items():
        parts = [i for i in spoken if i["assetId"] == id]
        by = l["voice"][0] - min((i["startFrame"] for i in parts), default=0)
        for i in parts:
            i["startFrame"] += by
        if not parts:
            whole = round(sounds[id].get("duration", (l["voice"][1] - l["voice"][0]) / fps * US) / US * fps)
            tl["audioItems"].append({**_blank("audio", id, voice_track), "startFrame": l["voice"][0], "durationFrames": max(1, whole),
                                     "volume": json.loads(level[0][0]) if level else {}})
        elif by:
            notes.append(f"The voice for line {l['id']} moved back by {abs(by) / fps:.1f} s.")
    tl["audioItems"].sort(key=lambda i: i["startFrame"])

    # an end card on the picture track follows the last shot
    ends = sorted((i for k in ("imageItems", "gifItems") for i in tl.get(k, []) if i["trackId"] == v1), key=lambda i: i["startFrame"])
    t = cut["end"]
    for i in ends:
        i["startFrame"], t = t, t + i["durationFrames"]
    if ends:  # the watermark stops where the end card starts
        for i in tl["imageItems"]:
            if i["trackId"] != v1 and i["startFrame"] < cut["end"] < i["startFrame"] + i["durationFrames"]:
                i["durationFrames"] = cut["end"] - i["startFrame"]

    # dissolves only between shots that are still neighbours
    row = sorted((i for i in _items(tl) if i["trackId"] == v1), key=lambda i: i["startFrame"])
    beside = {a["id"]: b["id"] for a, b in zip(row, row[1:])}
    size = {i["id"]: i["durationFrames"] for i in row}
    before = tl.get("pixelTransitionItems", [])
    kept = [x for x in before if x["trackId"] != v1 or beside.get(x["outgoingItemId"]) == x["incomingItemId"]
            and x["durationFrames"] < min(size[x["outgoingItemId"]], size[x["incomingItemId"]])]
    tl["pixelTransitionItems"] = kept
    if len(kept) < len(before):
        notes.append(f"{len(before) - len(kept)} of {len(before)} transitions left out: their two shots no longer touch.")

    ids = {i["id"] for i in _items(tl)}
    tl["relations"] = [r for r in tl.get("relations", []) if all(i in ids for i in r["itemIds"])]
    used = {i["trackId"] for i in _items(tl)}
    tl["tracks"] = [t for t in sorted(tl["tracks"], key=lambda t: (t["type"] == "audio", t["order"])) if t["id"] in used]
    for n, t in enumerate(tl["tracks"]):
        t.update(order=n, locked=t["id"] != v1)  # only the picture is open, so a stray drag can't move the voice or music
    flags = [c for c in cut["clips"] if "flag" in c]
    tl["markers"] = [dict(color="red", durationFrames=c["n"], id=str(uuid.uuid4()), name=None, note=f"Nothing fits: {c['flag']}".rstrip(": "), startFrame=c["f"], target={"kind": "timeline"}) for c in flags]
    tl["durationFrames"] = max(i["startFrame"] + i["durationFrames"] for i in _items(tl))
    tl["id"], tl["name"] = str(uuid.uuid4()), "From the shot board"
    return tl, notes


def write(out: Path, proj: Path, tl: dict[str, Any], name: str) -> None:
    """Save the timeline as a project folder of its own, with the media records of the project it was built from."""
    if out.exists():
        if not (out.name.endswith(".chatcutproject") and (out / "project.json").is_file()):
            raise cs.EditError(f"{out} isn't a ChatCut project, so it wasn't replaced.")
        shutil.rmtree(out)
    (out / "timelines").mkdir(parents=True)
    shutil.copytree(proj / "assets", out / "assets")
    project = json.loads((proj / "project.json").read_text(encoding="utf-8"))
    project.update(projectId=str(uuid.uuid4()), name=name, timelines=[{"resourcePath": f"timelines/{tl['id']}.json"}])
    (out / "timelines" / f"{tl['id']}.json").write_text(json.dumps(tl, ensure_ascii=False), encoding="utf-8")
    (out / "project.json").write_text(json.dumps(project, ensure_ascii=False), encoding="utf-8")


def link_proxy(proj: Path, to: Path) -> int:
    """Point the new project at the proxies made outside ChatCut, so it doesn't encode the film again."""
    n = 0
    for info in (proj / "cache" / "proxy").glob("*/info.json"):
        if json.loads(info.read_text(encoding="utf-8")).get("externalProxyPath"):
            spot = to / "cache" / "proxy" / info.parent.name
            spot.mkdir(parents=True, exist_ok=True)
            shutil.copy2(info, spot / "info.json")
            n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("action", choices=["export", "pull", "proxy"])
    ap.add_argument("project", nargs="?", type=Path, help="Project folder with a cut.json (default: the one changed last)")
    ap.add_argument("--chatcut", required=True, help="ChatCut project id or folder")
    ap.add_argument("--timeline", help="Timeline id (or its start) when the ChatCut project has several")
    ap.add_argument("--to", help="proxy: the newly imported ChatCut project")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    proj, tl_path = cc.resolve(args.chatcut, args.timeline)
    if args.action == "proxy":
        if not args.to:
            ap.error("proxy needs --to <projectId>")
        print(f"Linked {link_proxy(proj, cc.resolve(args.to, None)[0])} proxy file(s). Reopen the project in ChatCut.")
        return 0
    if args.project:
        root = args.project.resolve()
    else:
        from board import projects
        root = next(iter(projects()), None)
        if root is None:
            raise SystemExit("No project has a cut.json yet.")
    store, tl = cs.Store(root), json.loads(tl_path.read_text(encoding="utf-8"))
    cut = store.cut
    try:
        if args.action == "pull":
            new, notes = pull(cut, store.film, proj, tl)
            changed = new["clips"] != cut["clips"]
            if changed:
                keep = root / "media" / "board" / "cut-before-pull.json"
                keep.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(store.path, keep)
                store.replace(new)
            print("\n".join([*notes, f"cut.json updated; the version before is {keep}" if changed else "Nothing to update: the cut sheet already has these shots."]))
            return 0
        out = root / "media" / "board" / "to_chatcut.chatcutproject"
        new_tl, notes = export(cut, proj, tl)
        write(out, proj, new_tl, f"{cut['title']} (shot board)")
    except cs.EditError as e:
        raise SystemExit(str(e)) from None
    print("\n".join(notes))
    problems, facts = checks.check_chatcut(cut, out, new_tl)
    code = checks.report(problems, f"\n{facts['shots']} shots, {facts['lines']} voice lines, {len(new_tl['pixelTransitionItems'])} transitions. "
                                   f"{facts['on_words']:.0%} of the picture plays over its own line.")
    print(f"\nImport this folder into a new, empty ChatCut project, once:\n{out}")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
