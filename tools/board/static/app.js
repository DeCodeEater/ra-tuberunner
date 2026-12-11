// The shot board's page. Every edit is made and checked by the server (cutsheet.py); this file only shows the result.
import { CutPlayer } from "/player.js";

const $ = (s, root = document) => root.querySelector(s);
const make = (tag, props = {}, ...kids) => {
  const n = Object.assign(document.createElement(tag), props);
  n.append(...kids.filter((k) => k != null && k !== false));
  return n;
};
const clock = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
const still = (t) => `/thumb?t=${(Math.round(t * 2) / 2).toFixed(1)}`;

const S = { cut: null, clips: [], problems: [], approved: [], picked: null, playing: null, tab: "backups", options: [], scrolled: 0 };
let fps = 30, player;

async function ask(url, body) {
  const res = await fetch(url, body ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {});
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || "The board didn't answer. Is its window still open?");
  return data;
}

let toastTimer;
function toast(text) {
  const t = $("#toast");
  t.textContent = text; t.hidden = false;
  clearTimeout(toastTimer); toastTimer = setTimeout(() => (t.hidden = true), 4000);
}

// ---- storyboard ----

const lineOf = (id) => S.cut.lines.find((l) => l.id === id);
const clipOf = (id) => S.clips.find((c) => c.id === id);
const issues = (id) => S.problems.filter((p) => p.clips.includes(id));

function wordsUnder(c) {
  const l = lineOf(c.line);
  return l.words.filter(([, a]) => { const f = Math.max(Math.round(a * fps), l.f); return f >= c.f && f < c.f + c.n; }).map((w) => w[0]).join(" ");
}

function hit(c) {
  const want = $("#filter").value;
  return want === "all" || (want === "check" && issues(c.id).length) || (want === "flag" && c.flag != null) || (want === "you" && c.by === "you");
}

function shotCard(c) {
  const bad = issues(c.id);
  const worst = bad.some((p) => p.level === "fix") ? "fix" : "look";
  return make("button", { className: `shot${hit(c) ? " hit" : ""}`, title: [c.what, ...bad.map((p) => p.text)].filter(Boolean).join("\n") },
    make("span", { className: "pic" },
      make("img", { src: still(c.src + c.n / fps / 2), alt: c.what || "Film shot", loading: "lazy", decoding: "async" }),
      c.flag != null ? make("span", { className: "mark flag", textContent: "Nothing fits" }) : bad.length ? make("span", { className: `mark ${worst}`, textContent: worst === "fix" ? "Fix" : "Check" }) : null,
      c.by === "you" && make("span", { className: "mark you", textContent: "Yours" }),
      make("span", { className: "len", textContent: (c.n / fps).toFixed(1) })),
    make("span", { className: "under", textContent: wordsUnder(c) }));
}

const drawn = new Map(); // line id -> what its row was drawn from, so an edit redraws only its own line
function drawStory() {
  const byLine = Map.groupBy(S.clips, (c) => c.line), story = $("#story"), filter = $("#filter").value;
  if (!story.firstChild) {
    for (const name of [...new Set(S.cut.lines.map((l) => l.chapter))]) {
      const ok = make("button", { onclick: () => edit("approve", { chapter: name, on: !S.approved.includes(name) }) });
      const sec = make("section", { className: "chapter" }, make("h2", {}, name, make("small"), ok));
      sec.dataset.chapter = name;
      for (const l of S.cut.lines.filter((l) => l.chapter === name)) {
        const row = make("div", { className: "row" }, make("time", { textContent: clock(l.f / fps) }), make("div", { className: "shots" }));
        row.dataset.line = l.id;
        sec.append(row);
      }
      story.append(sec);
      $("#chapters").append(make("button", { textContent: name, onclick: () => sec.scrollIntoView({ behavior: "smooth" }) }));
    }
  }
  for (const row of story.querySelectorAll(".row")) {
    const clips = byLine.get(row.dataset.line) || [];
    const key = JSON.stringify([clips, clips.map((c) => issues(c.id)), filter]);
    if (drawn.get(row.dataset.line) === key) continue;
    drawn.set(row.dataset.line, key);
    row.hidden = filter !== "all" && !clips.some(hit);
    row.classList.toggle("dim", filter !== "all");
    $(".shots", row).replaceChildren(...clips.map((c) => { const b = shotCard(c); b.dataset.id = c.id; return b; }));
  }
  for (const sec of story.querySelectorAll(".chapter")) {
    const ids = new Set(S.cut.lines.filter((l) => l.chapter === sec.dataset.chapter).map((l) => l.id)), mine = S.clips.filter((c) => ids.has(c.line));
    const n = { check: mine.filter((c) => issues(c.id).length).length, flag: mine.filter((c) => c.flag != null).length, you: mine.filter((c) => c.by === "you").length };
    $("small", sec).textContent = [`${mine.length} shots`, n.check && `${n.check} to check`, n.flag && `${n.flag} where nothing fits`, n.you && `${n.you} changed by you`].filter(Boolean).join(" · ");
    const done = S.approved.includes(sec.dataset.chapter), b = $("h2 button", sec);
    b.textContent = done ? "Approved ✓" : "Approve chapter"; b.classList.toggle("done", done);
    sec.hidden = ![...sec.querySelectorAll(".row")].some((r) => !r.hidden);
  }
  [...$("#chapters").children].forEach((b) => (b.textContent = b.textContent.replace(/ ✓$/, "") + (S.approved.includes(b.textContent.replace(/ ✓$/, "")) ? " ✓" : "")));
  mark();
}

function mark() {
  for (const b of document.querySelectorAll(".shot.picked, .shot.playing")) b.classList.remove("picked", "playing");
  document.querySelector(`.shot[data-id="${S.playing}"]`)?.classList.add("playing");
  document.querySelector(`.shot[data-id="${S.picked}"]`)?.classList.add("picked");
}

// ---- choosing ----

function pick(id, { seek = true } = {}) {
  const c = clipOf(id);
  if (!c) return;
  S.picked = id;
  if (seek) { player.pause(); player.seek(c.f / fps + 0.01); }
  mark();
  $(`.shot[data-id="${id}"]`)?.scrollIntoView({ block: "nearest" });
  $("#flag").classList.toggle("on", c.flag != null);
  $("#flagnote").hidden = c.flag == null; $("#flagnote").value = c.flag || "";
  $("#notes").replaceChildren(...issues(id).map((p) => make("li", { textContent: p.text })));
  $("#filmtime").value = c.src;
  loadOptions();
}

let asked = 0;
async function loadOptions() {
  if (!S.picked) return;
  const turn = ++asked, q = new URLSearchParams({ id: S.picked, tab: S.tab });
  $("#filmclock").textContent = clock(+$("#filmtime").value) + " in the film";
  if (S.tab === "film") q.set("t", $("#filmtime").value);
  if (S.tab === "search") q.set("q", $("#query").value);
  try {
    const rows = await ask(`/api/options?${q}`);
    if (turn === asked) { S.options = rows; drawOptions(); }
  } catch (e) { toast(e.message); }
}

function drawOptions() {
  const none = { backups: "No backups for this line. Browse the film around this moment, or search for what you want to see.", film: "Nothing here.",
    search: $("#query").value.trim() ? "Nothing matches all of those words. Try fewer." : "Type what you want to see. It searches the shot descriptions, scene notes and what's said in the film." };
  $("#strip").replaceChildren(...(S.options.length ? S.options.map((m, i) => {
    const b = make("button", { className: `option${m.warn.length ? " off" : ""}${m.now ? " now" : ""}`, title: m.what || "" },
      make("span", { className: "pic" }, make("img", { src: still(m.thumb), alt: m.what || "Film shot", loading: "lazy" }),
        i < 9 && make("span", { className: "key", textContent: i + 1 }), make("span", { className: "len", textContent: clock(m.in) })),
      make("span", { className: "why", textContent: m.now ? "In use now" : m.warn.join(", ") }),
      make("span", { className: "what", textContent: m.first ? `First pick: ${m.what}` : m.what || "" }));
    b.onclick = () => take(i);
    b.onmouseenter = () => peek(m); b.onmouseleave = () => peek(null);
    return b;
  }) : [make("p", { textContent: none[S.tab] })]));
  if (S.tab !== "film") $("#strip").scrollLeft = 0;
}

// Hovering a choice plays it on the big screen, without touching the cut.
let peekTimer;
function peek(m) {
  const v = $("#peek");
  clearTimeout(peekTimer);
  v.classList.remove("on"); $("#peeknote").hidden = true; v.pause();
  if (!m || player.playing) return;
  peekTimer = setTimeout(() => {
    v.currentTime = m.in;
    v.onseeked = () => { v.classList.add("on"); $("#peeknote").hidden = false; v.play().catch(() => {}); };
  }, 120);
}

function take(i) {
  const m = S.options[i];
  if (m) edit("swap", { id: S.picked, src: m.in, end: m.end, what: m.what || "" }, true);
}

async function edit(op, args, replay = false) {
  try {
    const r = await ask("/api/edit", { op, args });
    took(r);
    if (replay && r.chosen) watchPicked();
  } catch (e) { toast(e.message); }
}

function took(r) {
  peek(null);
  Object.assign(S, { clips: r.clips.sort((a, b) => a.f - b.f), problems: r.problems, approved: r.approved });
  $("#undo").disabled = !r.undo;
  player.setClips(S.clips);
  drawStory();
  if (r.chosen) pick(r.chosen, { seek: false }); else if (S.picked && clipOf(S.picked)) pick(S.picked, { seek: false });
}

function watchPicked() {
  const c = clipOf(S.picked);
  player.play(Math.max(0, c.f / fps - 1), (c.f + c.n) / fps + 0.6);
}

// ---- player ----

function shotChanged(i) {
  S.playing = S.clips[i]?.id ?? null;
  mark();
  if (player.playing && performance.now() - S.scrolled > 4000) $(`.shot[data-id="${S.playing}"]`)?.scrollIntoView({ block: "nearest", behavior: "smooth" });
}

let shownLine = null;
function timeChanged(t, i) {
  const f = t * fps, l = S.cut.lines.find((l) => f >= l.f && f < l.to);
  $("#time").textContent = `${clock(t)} / ${clock(S.cut.end / fps)}`;
  if (document.activeElement !== $("#scrub")) $("#scrub").value = t;
  $("#play").textContent = player.playing ? "Pause" : "Play";
  const card = S.cut.cards.find((k) => f >= k.f && f < k.f + k.n);
  $("#cardtitle").hidden = !card; if (card) $("#cardtitle").textContent = card.title;
  if (l !== shownLine) {
    shownLine = l;
    $("#said").replaceChildren(...(l ? l.words.flatMap(([w]) => [make("span", { textContent: w }), " "]) : []));
    for (const b of $("#chapters").children) b.classList.toggle("here", b.textContent.replace(/ ✓$/, "") === l?.chapter);
  }
  if (!l) return;
  const c = S.clips[i], spans = $("#said").children;
  l.words.forEach(([, a, b], k) => {
    const wf = Math.max(Math.round(a * fps), l.f), next = l.words[k + 1]?.[1] ?? b + 0.2;
    spans[k].className = t >= a && t < next ? "now" : c && wf >= c.f && wf < c.f + c.n ? "here" : "";
  });
}

function toggle() {
  peek(null);
  if (!player.playing) return player.play();
  player.pause();
  if (S.playing) pick(S.playing, { seek: false });
}

function step(by) {
  const k = S.clips.findIndex((c) => c.id === (player.playing ? S.playing : S.picked ?? S.playing));
  const c = S.clips[Math.min(S.clips.length - 1, Math.max(0, k + by))];
  if (c) pick(c.id);
}

// ---- start ----

function wire() {
  $("#story").addEventListener("click", (e) => { const b = e.target.closest(".shot"); if (b) pick(b.dataset.id); });
  $("#story").addEventListener("dblclick", (e) => { if (e.target.closest(".shot")) player.play(); });
  for (const kind of ["wheel", "pointerdown"]) $("#story").addEventListener(kind, () => (S.scrolled = performance.now()), { passive: true });
  $("#play").onclick = toggle; $("#prev").onclick = () => step(-1); $("#next").onclick = () => step(1);
  $("#scrub").max = S.cut.end / fps; $("#scrub").oninput = (e) => player.seek(+e.target.value);
  $("#scrub").onchange = (e) => { e.target.blur(); const c = S.clips[player.find(+e.target.value)]; if (c && !player.playing) pick(c.id, { seek: false }); };
  $("#filter").onchange = () => { drawStory(); $("#filter").blur(); };
  $("#undo").onclick = undo;
  for (const b of $("#tabs").children) b.onclick = () => openTab(b.dataset.tab);
  $("#filmtime").max = S.cut.film.duration;
  let wait;
  const later = () => { clearTimeout(wait); wait = setTimeout(loadOptions, 180); };
  $("#filmtime").oninput = later; $("#query").oninput = later;
  for (const b of $("#tools").querySelectorAll("[data-op]")) b.onclick = () => {
    const c = clipOf(S.picked);
    if (!c) return toast("Click a shot in the storyboard first.");
    const extra = { slip: { by: +b.dataset.by }, roll: { words: +b.dataset.words }, split: { frame: Math.round(player.time * fps) }, remove: {} }[b.dataset.op];
    if (b.dataset.op === "split" && !(extra.frame > c.f && extra.frame < c.f + c.n)) extra.frame = c.f + Math.round(c.n / 2);
    player.pause();
    edit(b.dataset.op, { id: c.id, ...extra }, b.dataset.op !== "split");
  };
  $("#flag").onclick = flag;
  $("#flagnote").onchange = (e) => edit("flag", { id: S.picked, note: e.target.value });
  $("#flagnote").onkeydown = (e) => { if (e.key === "Enter") e.target.blur(); };
  const typing = (e) => e.target.matches("input[type=text], input[type=search], select");
  addEventListener("keydown", (e) => {
    if (e.key === "Escape") { e.target.blur?.(); return; }
    if (typing(e) || e.altKey || e.metaKey) return;
    if (e.ctrlKey) { if (e.key.toLowerCase() === "z") { e.preventDefault(); undo(); } return; }
    const act = { " ": toggle, ArrowLeft: () => step(-1), ArrowRight: () => step(1), f: flag, "/": () => openTab("search") }[e.key] ?? (/^[1-9]$/.test(e.key) ? () => take(e.key - 1) : null);
    if (act) { e.preventDefault(); act(); }
  }, true);
  addEventListener("keyup", (e) => { if (e.key === " " && !typing(e)) e.preventDefault(); }, true); // Space plays; it never presses a focused button
}

function openTab(tab) {
  S.tab = tab;
  for (const b of $("#tabs").children) b.setAttribute("aria-selected", b.dataset.tab === tab);
  $("#filmtime").hidden = $("#filmclock").hidden = tab !== "film"; $("#query").hidden = tab !== "search";
  if (tab === "film" && S.picked) $("#filmtime").value = clipOf(S.picked).src;
  loadOptions();
  if (tab === "search") $("#query").focus();
}

function flag() {
  const c = clipOf(S.picked);
  if (!c) return toast("Click a shot in the storyboard first.");
  edit("flag", { id: c.id, note: c.flag == null ? "" : null }).then(() => { if (clipOf(c.id)?.flag === "") $("#flagnote").focus(); });
}

async function undo() {
  try { const r = await ask("/api/undo", {}); took(r); } catch (e) { toast(e.message); }
}

const r = await ask("/api/cut");
S.cut = r.cut; fps = r.cut.fps;
document.title = `${r.cut.title} · Shot board`; $("#title").textContent = r.cut.title;
player = new CutPlayer($("#voice"), [...document.querySelectorAll("#screen video:not(#peek)")], fps);
player.onshot = shotChanged; player.ontime = timeChanged;
wire();
took(r);
if (S.clips.length) pick(S.clips[0].id);
window.board = { S, player }; // for tests and troubleshooting
