"""Find movies to recap and pre-screen them against Gate 0 (TMDB + Wikidata).

Gate 0 lives in niches/movie-recaps/COPYRIGHT_SAFETY.md. What this tool covers:

- G0.1 release window: checked. Discover mode only returns films at least --min-age-months
  past their primary release; lookup and scan mark each film PASS or FAIL.
- G0.2 studio risk tier: pre-screened. Each film is tiered from its TMDB production companies
  plus its Wikidata "distributed by" (P750) list, taking the riskiest match (stricter wins).
  Films whose companies match no rule are tagged "unknown". Confirm the tier by hand and
  write it in BRIEF.md before starting work.
- G0.3 trailer inventory: partly. Official YouTube trailer links are listed; noting which
  shots appear in them (MEDIA_NOTES.md) is still manual.

Modes:

    # Find proven hits to recap
    uv run python tools/research/discover_movies.py discover --genre sci-fi,thriller \\
        --min-rating 7 --min-revenue 50000000 --max-risk moderate

    # Check specific titles ("Title (Year)" or "Title Year"; --year applies to all)
    uv run python tools/research/discover_movies.py lookup "John Carter (2012)" "Prisoners"

    # Check every movie file in a folder (title + year parsed from file names)
    uv run python tools/research/discover_movies.py scan "D:/Movies/Movies"

Needs TMDB_API_KEY in the environment: a free TMDB v3 API key or v4 read access token
(themoviedb.org > Settings > API). Wikidata needs no key. Reports are written as Markdown +
JSON to niches/<niche>/research/discovery/ (gitignored).

This product uses the TMDB API but is not endorsed or certified by TMDB.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from fetch_competitor_scripts import DEFAULT_NICHE, research_dir

TMDB_API = "https://api.themoviedb.org/3"
TMDB_MOVIE_URL = "https://www.themoviedb.org/movie/{id}"
WIKIDATA_SPARQL = "https://query.wikidata.org/sparql"
USER_AGENT = "youtube-script-researcher/0.1 (discover_movies.py; personal research script)"
DEFAULT_MIN_AGE_MONTHS = 6  # G0.1 says 3-6 months; use the strict end
WIKIDATA_BATCH = 25
WIKIDATA_PAUSE = 1.0  # seconds between SPARQL batches, to stay polite to the public endpoint
DETAIL_WORKERS = 8  # parallel TMDB detail requests; TMDB allows ~40 requests/s
VIDEO_EXTENSIONS = {".mkv", ".mp4", ".avi", ".m4v", ".mov", ".wmv", ".ts"}

TIERS = ("moderate", "high", "extreme")  # least to most risky
UNKNOWN = "unknown"

SORT_KEYS = {
    "revenue": ("revenue.desc", lambda f: f.revenue),
    "popularity": ("popularity.desc", lambda f: f.popularity),
    "rating": ("vote_average.desc", lambda f: f.rating),
    "votes": ("vote_count.desc", lambda f: f.votes),
}

GENRE_ALIASES = {
    "sci-fi": "science fiction",
    "scifi": "science fiction",
    "sf": "science fiction",
    "rom-com": "romance",
    "romcom": "romance",
    "doc": "documentary",
}

# (tier, label, pattern). Matched against lowercased company names; first match per name wins,
# so riskier rules come first. Sources: COPYRIGHT_SAFETY.md G0.2 plus current corporate owners
# (Disney owns the 20th Century Fox / Searchlight catalog; Miramax is part-owned by Paramount).
_RISK_RULE_SOURCE: tuple[tuple[str, str, str], ...] = (
    ("extreme", "Japanese studio (CODA)", r"\b(toho|toei|studio ghibli|ghibli|kadokawa|shochiku)\b"),
    (
        "extreme",
        "Disney",
        r"\b(walt disney|disney|marvel studios|marvel entertainment|lucasfilm|pixar|touchstone pictures"
        r"|hollywood pictures|buena vista|20th century|twentieth century|fox|searchlight|blue sky studios)\b",
    ),
    (
        "high",
        "Warner Bros. Discovery",
        r"\b(warner bros|warner brothers|warner home|new line cinema|hbo|dc films|dc studios"
        r"|dc entertainment|castle rock)\b",
    ),
    (
        "high",
        "Universal",
        r"\b(universal|focus features|illumination|dreamworks animation|working title)\b",
    ),
    (
        "high",
        "Sony Pictures",
        r"\b(sony|columbia pictures|tristar|tri-star|screen gems|affirm films|stage 6 films)\b",
    ),
    ("high", "Paramount", r"\b(paramount|nickelodeon movies|mtv films|miramax)\b"),
    (
        "moderate",
        "Independent / genre distributor",
        r"\b(lionsgate|lions gate|summit entertainment|roadside attractions|a24|neon|ifc films"
        r"|ifc midnight|magnet releasing|magnolia pictures|blumhouse|bleecker street|stx|stxfilms"
        r"|open road films|entertainment one|eone|vertical entertainment|saban films|rlje films"
        r"|shudder|well go usa|cj entertainment|showbox|studiocanal|gaumont|path[eé]|europacorp"
        r"|wild bunch)\b",
    ),
)
RISK_RULES = tuple((tier, label, re.compile(pattern)) for tier, label, pattern in _RISK_RULE_SOURCE)

Fetcher = Callable[[str, dict[str, str]], Any]  # (url, headers) -> parsed JSON


# --------------------------------------------------------------------------- HTTP


def http_get_json(url: str, headers: dict[str, str], retries: int = 3) -> Any:
    """GET a URL and parse JSON, retrying on 429 / 5xx / network errors."""
    for attempt in range(retries + 1):
        try:
            with urlopen(Request(url, headers=headers), timeout=30) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            if exc.code == 401:
                raise SystemExit("TMDB rejected the key (HTTP 401). Check TMDB_API_KEY.") from exc
            if attempt < retries and (exc.code == 429 or exc.code >= 500):
                wait = float(exc.headers.get("Retry-After") or 2**attempt)
                time.sleep(min(wait, 30))
                continue
            raise
        except URLError:
            if attempt < retries:
                time.sleep(2**attempt)
                continue
            raise
    raise RuntimeError("unreachable")


def is_bearer_token(key: str) -> bool:
    """TMDB v4 read access tokens are JWTs; v3 API keys are 32 hex characters."""
    return key.startswith("eyJ") and key.count(".") == 2


class Tmdb:
    def __init__(self, key: str, fetch: Fetcher = http_get_json) -> None:
        self.key = key
        self.fetch = fetch

    def get(self, path: str, **params: Any) -> Any:
        query = {k: v for k, v in params.items() if v is not None}
        headers = {"Accept": "application/json", "User-Agent": USER_AGENT}
        if is_bearer_token(self.key):
            headers["Authorization"] = f"Bearer {self.key}"
        else:
            query["api_key"] = self.key
        return self.fetch(f"{TMDB_API}{path}?{urlencode(query)}", headers)

    def details(self, tmdb_id: int) -> dict[str, Any]:
        return self.get(f"/movie/{int(tmdb_id)}", append_to_response="videos,external_ids")

    def genre_ids(self) -> dict[str, int]:
        data = self.get("/genre/movie/list", language="en-US")
        return {g["name"].lower(): g["id"] for g in data.get("genres", [])}


# --------------------------------------------------------------------------- data


@dataclass
class Film:
    tmdb_id: int
    title: str
    year: int | None = None
    release_date: str | None = None
    rating: float = 0.0
    votes: int = 0
    popularity: float = 0.0
    revenue: int = 0
    budget: int = 0
    runtime: int | None = None
    genres: list[str] = field(default_factory=list)
    original_language: str = ""
    overview: str = ""
    imdb_id: str | None = None
    production_companies: list[str] = field(default_factory=list)
    wikidata_studios: list[str] = field(default_factory=list)  # distributed by (P750) + production company (P272)
    trailers: list[str] = field(default_factory=list)
    age_months: int | None = None
    window_ok: bool = False
    risk_tier: str = UNKNOWN
    risk_reasons: list[str] = field(default_factory=list)
    local_file: str | None = None
    notes: list[str] = field(default_factory=list)

    @property
    def label(self) -> str:
        return f"{self.title} ({self.year})" if self.year else self.title


def subtract_months(day: date, months: int) -> date:
    total = day.year * 12 + (day.month - 1) - months
    year, month = divmod(total, 12)
    month += 1
    for dom in (day.day, 30, 29, 28):
        try:
            return date(year, month, dom)
        except ValueError:
            continue
    raise ValueError(f"cannot subtract {months} months from {day}")


def months_between(earlier: date, later: date) -> int:
    months = (later.year - earlier.year) * 12 + (later.month - earlier.month)
    if later.day < earlier.day:
        months -= 1
    return months


def parse_date(value: str | None) -> date | None:
    try:
        return date.fromisoformat(value) if value else None
    except ValueError:
        return None


def official_trailers(videos: dict[str, Any] | None) -> list[str]:
    """YouTube trailer URLs, official ones first."""
    results = (videos or {}).get("results", [])
    trailers = [v for v in results if v.get("site") == "YouTube" and v.get("type") == "Trailer" and v.get("key")]
    trailers.sort(key=lambda v: (not v.get("official", False), v.get("published_at") or ""))
    return [f"https://www.youtube.com/watch?v={v['key']}" for v in trailers]


def film_from_details(d: dict[str, Any], today: date, min_age_months: int) -> Film:
    release = parse_date(d.get("release_date"))
    age = months_between(release, today) if release else None
    return Film(
        tmdb_id=int(d["id"]),
        title=d.get("title") or d.get("original_title") or "?",
        year=release.year if release else None,
        release_date=release.isoformat() if release else None,
        rating=float(d.get("vote_average") or 0.0),
        votes=int(d.get("vote_count") or 0),
        popularity=float(d.get("popularity") or 0.0),
        revenue=int(d.get("revenue") or 0),
        budget=int(d.get("budget") or 0),
        runtime=d.get("runtime") or None,
        genres=[g["name"] for g in d.get("genres", [])],
        original_language=d.get("original_language") or "",
        overview=(d.get("overview") or "").strip(),
        imdb_id=d.get("imdb_id") or (d.get("external_ids") or {}).get("imdb_id") or None,
        production_companies=[c["name"] for c in d.get("production_companies", []) if c.get("name")],
        trailers=official_trailers(d.get("videos")),
        age_months=age,
        window_ok=age is not None and age >= min_age_months,
    )


# --------------------------------------------------------------------------- risk tier


def classify_risk(companies: list[str], original_language: str = "") -> tuple[str, list[str]]:
    """Return (tier, reasons) for the riskiest company match. Stricter wins."""
    hits: list[tuple[str, str, str]] = []  # (tier, label, company)
    for name in companies:
        lowered = name.lower()
        for tier, label, pattern in RISK_RULES:
            if pattern.search(lowered):
                hits.append((tier, label, name))
                break
    if original_language == "ja":
        hits.append(("extreme", "Japanese-language film", "check whether a CODA studio holds the rights"))
    if not hits:
        return UNKNOWN, ["no listed studio matched; check the distributor by hand"]
    top = max(TIERS.index(tier) for tier, _, _ in hits)
    grouped: dict[str, list[str]] = {}
    for tier, label, name in hits:
        if TIERS.index(tier) == top and name not in grouped.setdefault(label, []):
            grouped[label].append(name)
    reasons = [f"{label}: {', '.join(names)}" for label, names in grouped.items()]
    return TIERS[top], reasons


def tier_allowed(tier: str, max_risk: str | None, include_unknown: bool) -> bool:
    if max_risk is None:
        return True
    if tier == UNKNOWN:
        return include_unknown
    return TIERS.index(tier) <= TIERS.index(max_risk)


_IMDB_ID = re.compile(r"^tt\d{5,10}$")


def wikidata_distributors(
    imdb_ids: list[str], fetch: Fetcher = http_get_json, retries: int = 2
) -> tuple[dict[str, list[str]], set[str]]:
    """Map IMDb ID -> Wikidata 'distributed by' (P750) and 'production company' (P272) labels.

    Both are read because either can be missing: Interstellar lists neither Paramount nor
    Warner Bros. as distributor, and TMDB omits them from its production companies.
    Returns (found, failed_ids). A batch that still fails after retries only marks its own IDs.
    """
    ids = sorted({i for i in imdb_ids if i and _IMDB_ID.match(i)})
    found: dict[str, list[str]] = {}
    failed: set[str] = set()
    headers = {"Accept": "application/sparql-results+json", "User-Agent": USER_AGENT}
    for start in range(0, len(ids), WIKIDATA_BATCH):
        batch = ids[start : start + WIKIDATA_BATCH]
        values = " ".join(f'"{i}"' for i in batch)
        query = (
            "SELECT ?imdb ?distLabel WHERE { "
            f"VALUES ?imdb {{ {values} }} "
            "?film wdt:P345 ?imdb . ?film wdt:P750|wdt:P272 ?dist . "
            'SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } }'
        )
        url = f"{WIKIDATA_SPARQL}?{urlencode({'query': query, 'format': 'json'})}"
        data = None
        for attempt in range(retries + 1):
            try:
                data = fetch(url, headers)
                break
            except (HTTPError, URLError, TimeoutError, ValueError) as exc:
                if attempt == retries:
                    print(f"warning: Wikidata batch of {len(batch)} failed ({exc})", file=sys.stderr)
                else:
                    time.sleep(2 ** (attempt + 1))
        if data is None:
            failed.update(batch)
            continue
        for row in data.get("results", {}).get("bindings", []):
            imdb = row.get("imdb", {}).get("value")
            label = row.get("distLabel", {}).get("value")
            if imdb and label and not re.fullmatch(r"Q\d+", label):
                bucket = found.setdefault(imdb, [])
                if label not in bucket:
                    bucket.append(label)
        if start + WIKIDATA_BATCH < len(ids):
            time.sleep(WIKIDATA_PAUSE)
    return found, failed


def apply_risk(films: list[Film], wikidata_fetch: Fetcher | None = http_get_json) -> None:
    """Fill Wikidata studios and risk tier for each film in place.

    TMDB production companies often omit the distributor (Split, Get Out and M3GAN list Blumhouse
    but not Universal), so a Moderate tier counts only when Wikidata confirmed the studios.
    Without that it becomes Unknown. High and Extreme matches stand on TMDB data alone.
    """
    found: dict[str, list[str]] = {}
    failed: set[str] = set()
    if wikidata_fetch is not None:
        found, failed = wikidata_distributors([f.imdb_id for f in films if f.imdb_id], wikidata_fetch)
    for film in films:
        film.wikidata_studios = found.get(film.imdb_id or "", [])
        film.risk_tier, film.risk_reasons = classify_risk(
            film.production_companies + film.wikidata_studios, film.original_language
        )
        if wikidata_fetch is None:
            why = "Wikidata check skipped"
        elif film.imdb_id in failed:
            why = "Wikidata unavailable"
            film.notes.append("Wikidata unavailable: distributors and studios not checked")
        elif not film.wikidata_studios:
            why = "no Wikidata distributor/studio data"
        else:
            continue
        if film.risk_tier == "moderate":
            film.risk_tier = UNKNOWN
            film.risk_reasons = [f"Moderate from TMDB only ({why}); confirm the distributor"] + film.risk_reasons


# --------------------------------------------------------------------------- discover


def resolve_genres(names: list[str], available: dict[str, int]) -> list[int]:
    ids = []
    for raw in names:
        name = GENRE_ALIASES.get(raw.strip().lower(), raw.strip().lower())
        if name not in available:
            raise SystemExit(f"Unknown genre {raw!r}. Available: {', '.join(sorted(available))}, sci-fi")
        ids.append(available[name])
    return ids


def split_csv(value: str | None) -> list[str]:
    return [part.strip() for part in (value or "").split(",") if part.strip()]


def build_discover_params(
    args: argparse.Namespace, genre_ids: list[int], exclude_ids: list[int], today: date
) -> dict[str, Any]:
    latest = subtract_months(today, args.min_age_months)
    if args.to_year:
        latest = min(latest, date(args.to_year, 12, 31))
    params: dict[str, Any] = {
        "sort_by": SORT_KEYS[args.sort][0],
        "include_adult": "false",
        "include_video": "false",
        "vote_average.gte": args.min_rating,
        "vote_count.gte": args.min_votes,
        "primary_release_date.lte": latest.isoformat(),
    }
    if args.from_year:
        params["primary_release_date.gte"] = f"{args.from_year}-01-01"
    if genre_ids:
        params["with_genres"] = ("," if args.genre_match == "all" else "|").join(map(str, genre_ids))
    if exclude_ids:
        params["without_genres"] = ",".join(map(str, exclude_ids))
    if args.language:
        params["with_original_language"] = args.language
    return params


def discover(tmdb: Tmdb, args: argparse.Namespace, today: date, wikidata_fetch: Fetcher | None) -> list[Film]:
    available = tmdb.genre_ids() if (args.genre or args.exclude_genre) else {}
    genre_ids = resolve_genres(split_csv(args.genre), available)
    exclude_ids = resolve_genres(split_csv(args.exclude_genre), available)
    params = build_discover_params(args, genre_ids, exclude_ids, today)

    ids: list[int] = []
    for page in range(1, args.pages + 1):
        data = tmdb.get("/discover/movie", page=page, **params)
        ids.extend(int(r["id"]) for r in data.get("results", []))
        if page >= int(data.get("total_pages") or 0):
            break
    print(f"discover: {len(ids)} candidates from TMDB, fetching details...", file=sys.stderr)

    with ThreadPoolExecutor(max_workers=DETAIL_WORKERS) as pool:
        all_details = list(pool.map(tmdb.details, dict.fromkeys(ids)))
    films = [film_from_details(d, today, args.min_age_months) for d in all_details]
    films = [f for f in films if f.revenue >= args.min_revenue and f.window_ok]
    apply_risk(films, wikidata_fetch)
    films = [f for f in films if tier_allowed(f.risk_tier, args.max_risk, args.include_unknown)]
    films.sort(key=SORT_KEYS[args.sort][1], reverse=True)
    return films[: args.limit]


# --------------------------------------------------------------------------- lookup / scan

_YEAR = re.compile(r"(?<!\d)(19[0-9]{2}|20[0-9]{2})(?!\d)")


def parse_title_year(text: str) -> tuple[str, int | None]:
    """'Edge.Of.Tomorrow.2014.1080p.x265' -> ('Edge Of Tomorrow', 2014).

    Uses the last plausible year that isn't at the very start, so 'Blade Runner 2049 2017'
    and '1917 (2019)' parse correctly.
    """
    cleaned = re.sub(r"[._\[\]()]+", " ", text)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    current_year = date.today().year + 1
    match = None
    for m in _YEAR.finditer(cleaned):
        if m.start() > 0 and int(m.group(1)) <= current_year:
            match = m
    if match is None:
        return cleaned, None
    title = cleaned[: match.start()].strip(" -")
    return title, int(match.group(1))


def lookup_title(tmdb: Tmdb, query: str, year: int | None, today: date, min_age_months: int) -> Film | None:
    data = tmdb.get("/search/movie", query=query, primary_release_year=year, include_adult="false")
    results = data.get("results", [])
    if not results and year is not None:  # the file's year may be a re-release or off by one
        results = tmdb.get("/search/movie", query=query, include_adult="false").get("results", [])
    if not results:
        return None
    return film_from_details(tmdb.details(int(results[0]["id"])), today, min_age_months)


def lookup_many(
    tmdb: Tmdb,
    queries: list[tuple[str, int | None, str | None]],
    args: argparse.Namespace,
    today: date,
    wikidata_fetch: Fetcher | None,
) -> tuple[list[Film], list[str]]:
    films: list[Film] = []
    missing: list[str] = []
    for title, year, local in queries:
        film = lookup_title(tmdb, title, year, today, args.min_age_months)
        if film is None:
            missing.append(local or (f"{title} ({year})" if year else title))
            continue
        film.local_file = local
        films.append(film)
    apply_risk(films, wikidata_fetch)
    films = [f for f in films if tier_allowed(f.risk_tier, args.max_risk, args.include_unknown)]
    order = {tier: i for i, tier in enumerate((*TIERS, UNKNOWN))}
    films.sort(key=lambda f: (not f.window_ok, order[f.risk_tier], -f.revenue))
    return films, missing


def scan_folder(folder: Path, recursive: bool) -> list[tuple[str, int | None, str]]:
    pattern = "**/*" if recursive else "*"
    items = []
    for path in sorted(folder.glob(pattern)):
        if path.is_file() and path.suffix.lower() in VIDEO_EXTENSIONS and "sample" not in path.stem.lower():
            title, year = parse_title_year(path.stem)
            items.append((title, year, str(path)))
    return items


# --------------------------------------------------------------------------- output


def money(value: int) -> str:
    if value <= 0:
        return "n/a"
    if value >= 1_000_000_000:
        return f"${value / 1_000_000_000:.2f}B"
    if value >= 1_000_000:
        return f"${value / 1_000_000:.0f}M"
    return f"${value / 1_000:.0f}K"


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def render_markdown(films: list[Film], heading: str, criteria: list[str], missing: list[str], min_age: int) -> str:
    lines = [f"# {heading}", ""]
    lines += [f"- {c}" for c in criteria]
    lines += [
        "",
        "Gate 0 pre-screen only. G0.1 is checked against the release date; the G0.2 tier is matched "
        "from company names, so confirm the distributor and write the tier in BRIEF.md; G0.3 still needs "
        "the trailer shots noted in MEDIA_NOTES.md.",
        "",
        "| # | Film | Rating (votes) | Box office | Budget | Runtime | Released | G0.1 | Risk tier | Why | Trailers |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for i, f in enumerate(films, 1):
        window = "PASS" if f.window_ok else f"FAIL (<{min_age} mo)"
        lines.append(
            "| "
            + " | ".join(
                [
                    str(i),
                    f"[{_cell(f.label)}]({TMDB_MOVIE_URL.format(id=f.tmdb_id)})",
                    f"{f.rating:.1f} ({f.votes:,})",
                    money(f.revenue),
                    money(f.budget),
                    f"{f.runtime} min" if f.runtime else "n/a",
                    f.release_date or "n/a",
                    window,
                    f.risk_tier.upper(),
                    _cell("; ".join(f.risk_reasons)),
                    str(len(f.trailers)),
                ]
            )
            + " |"
        )
    if not films:
        lines.append("| | No films matched. | | | | | | | | | |")
    lines += ["", "## Films", ""]
    for i, f in enumerate(films, 1):
        lines.append(f"### {i}. {f.label}")
        lines.append("")
        lines.append(f"- Genres: {', '.join(f.genres) or 'n/a'} | Language: {f.original_language or 'n/a'}")
        if f.imdb_id:
            lines.append(f"- IMDb: https://www.imdb.com/title/{f.imdb_id}/")
        lines.append(f"- Production: {', '.join(f.production_companies) or 'n/a'}")
        lines.append(f"- Distributors + studios (Wikidata): {', '.join(f.wikidata_studios) or 'none listed'}")
        if f.trailers:
            lines.append(f"- Trailers: {', '.join(f.trailers[:3])}")
        if f.local_file:
            lines.append(f"- Local file: `{f.local_file}`")
        for note in f.notes:
            lines.append(f"- Note: {note}")
        if f.overview:
            lines.append(f"- Premise: {f.overview}")
        lines.append("")
    if missing:
        lines += ["## Not found on TMDB", ""] + [f"- {m}" for m in missing] + [""]
    lines.append("_This product uses the TMDB API but is not endorsed or certified by TMDB._")
    return "\n".join(lines) + "\n"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "results"


def write_report(films: list[Film], markdown: str, out_dir: Path, name: str, today: date) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    base = out_dir / f"{today.isoformat()}-{slugify(name)}"
    base.with_suffix(".md").write_text(markdown, encoding="utf-8")
    base.with_suffix(".json").write_text(
        json.dumps([asdict(f) for f in films], indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return base.with_suffix(".md")


# --------------------------------------------------------------------------- CLI


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--niche", default=DEFAULT_NICHE, help="Write output under niches/<niche>/research/discovery")
    common.add_argument("--output-dir", type=Path, help="Override the output folder")
    common.add_argument("--max-risk", choices=TIERS, help="Drop films riskier than this tier")
    common.add_argument(
        "--include-unknown", action="store_true", help="Keep films whose tier is unknown when --max-risk is set"
    )
    common.add_argument("--min-age-months", type=int, default=DEFAULT_MIN_AGE_MONTHS, help="G0.1 release window")
    common.add_argument("--no-wikidata", action="store_true", help="Skip the Wikidata distributor check")

    sub = parser.add_subparsers(dest="mode", required=True)

    d = sub.add_parser("discover", parents=[common], help="Find high-performing films to recap")
    d.add_argument("--genre", help="Comma-separated genres, e.g. sci-fi,thriller")
    d.add_argument("--genre-match", choices=("any", "all"), default="any")
    d.add_argument("--exclude-genre", help="Comma-separated genres to drop, e.g. animation,documentary")
    d.add_argument("--min-rating", type=float, default=7.0)
    d.add_argument("--min-votes", type=int, default=1000)
    d.add_argument("--min-revenue", type=int, default=0, help="Worldwide box office in USD")
    d.add_argument("--from-year", type=int)
    d.add_argument("--to-year", type=int)
    d.add_argument("--language", help="Original language code, e.g. en, ko")
    d.add_argument("--sort", choices=tuple(SORT_KEYS), default="revenue")
    d.add_argument("--pages", type=int, default=5, help="TMDB pages to scan (20 films each)")
    d.add_argument("--limit", type=int, default=25, help="Films in the final shortlist")

    lk = sub.add_parser("lookup", parents=[common], help="Check specific titles")
    lk.add_argument("titles", nargs="+", help='"Title (Year)", "Title Year" or "Title"')
    lk.add_argument("--year", type=int, help="Release year for every title given")

    sc = sub.add_parser("scan", parents=[common], help="Check every movie file in a folder")
    sc.add_argument("folder", type=Path)
    sc.add_argument("--recursive", action="store_true")
    return parser


def main(argv: list[str] | None = None, fetch: Fetcher = http_get_json, today: date | None = None) -> int:
    args = build_arg_parser().parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    key = os.environ.get("TMDB_API_KEY", "").strip()
    if not key:
        print(
            "TMDB_API_KEY is not set. Get a free key at https://www.themoviedb.org/settings/api "
            "and set it in your environment (never commit it).",
            file=sys.stderr,
        )
        return 2
    today = today or date.today()
    tmdb = Tmdb(key, fetch)
    wikidata_fetch = None if args.no_wikidata else fetch
    criteria = [f"Run: {today.isoformat()}", f"Release window: at least {args.min_age_months} months old"]
    if args.max_risk:
        criteria.append(f"Max risk tier: {args.max_risk}" + (" (unknown kept)" if args.include_unknown else ""))
    missing: list[str] = []

    if args.mode == "discover":
        films = discover(tmdb, args, today, wikidata_fetch)
        criteria += [
            f"Genres: {args.genre or 'any'} (match {args.genre_match})"
            + (f", excluding {args.exclude_genre}" if args.exclude_genre else ""),
            f"Min rating {args.min_rating}, min votes {args.min_votes:,}, min box office {money(args.min_revenue)}",
            f"Sorted by {args.sort}, top {args.limit} of {args.pages} TMDB pages",
        ]
        heading = "Movie discovery"
        name = f"discover-{args.genre or 'all'}"
    elif args.mode == "lookup":
        queries = []
        for raw in args.titles:
            title, year = parse_title_year(raw)
            queries.append((title, args.year or year, None))
        films, missing = lookup_many(tmdb, queries, args, today, wikidata_fetch)
        heading = "Movie lookup"
        name = "lookup-" + "-".join(q[0] for q in queries[:3])
    else:
        if not args.folder.is_dir():
            print(f"Not a folder: {args.folder}", file=sys.stderr)
            return 2
        queries = scan_folder(args.folder, args.recursive)
        print(f"scan: {len(queries)} movie files found", file=sys.stderr)
        films, missing = lookup_many(tmdb, queries, args, today, wikidata_fetch)
        criteria.append(f"Folder: {args.folder}")
        heading = "Local library scan"
        name = f"scan-{args.folder.name}"

    markdown = render_markdown(films, heading, criteria, missing, args.min_age_months)
    out_dir = args.output_dir or research_dir(args.niche, "discovery")
    path = write_report(films, markdown, out_dir, name, today)
    print(markdown)
    print(f"Saved: {path} (+ .json)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
