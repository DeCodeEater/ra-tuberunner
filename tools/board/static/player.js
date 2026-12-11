// Plays a cut straight from one film file. The voice is the clock. Three video elements take turns: while one is on
// screen, the next two shots are already parked on their first frame, so a cut is only a change of which one shows.

const keyOf = (c) => `${c.id}:${c.src}`;

export class CutPlayer {
  constructor(voice, videos, fps) {
    Object.assign(this, { voice, videos, fps, clips: [], cur: -1, shown: null, stopAt: null });
    this.stats = { cuts: 0, late: 0, lateMs: [], startMs: [], rescued: 0 };
    this.onshot = () => {};
    this.ontime = () => {};
    for (const v of videos) { v.muted = true; v.key = null; }
    this.beat = 0;
    const loop = () => { requestAnimationFrame(loop); this.beat = performance.now(); this.tick(); };
    requestAnimationFrame(loop);
    // Browsers sometimes pause frame callbacks while sound keeps playing; this timer keeps the picture with the voice.
    setInterval(() => { if (performance.now() - this.beat > 100) { this.stats.rescued++; this.tick(); } }, 50);
  }

  get playing() { return !this.voice.paused; }
  get time() { return this.voice.currentTime; }

  setClips(clips) {
    this.clips = clips;
    this.cur = -2; // show the current shot again: it may have changed under the playhead
  }

  find(t) {
    const f = t * this.fps + 0.01;
    let lo = 0, hi = this.clips.length - 1;
    while (lo <= hi) {
      const m = (lo + hi) >> 1, c = this.clips[m];
      if (f < c.f) hi = m - 1; else if (f >= c.f + c.n) lo = m + 1; else return m;
    }
    return -1;
  }

  async play(from, to) {
    if (from != null) this.seek(from);
    this.stopAt = to ?? null;
    await this.voice.play();
  }

  pause() { this.voice.pause(); this.stopAt = null; }

  seek(t) { this.voice.currentTime = Math.max(0, t); this.cur = -2; }

  tick() {
    const t = this.time;
    if (this.stopAt != null && t >= this.stopAt) this.pause();
    const i = this.find(t);
    if (i !== this.cur) this.show(i, t);
    else if (this.shown) this.keepUp(t);
    if (i >= 0 || this.playing) this.park(i, t);
    this.ontime(t, i);
  }

  keepUp(t) {
    const v = this.shown, c = this.clips[this.cur];
    if (!c || v.seeking) return;
    if (this.playing && v.paused) v.play().catch(() => {});
    if (!this.playing && !v.paused) v.pause();
    const want = c.src + t - c.f / this.fps;
    if (Math.abs(v.currentTime - want) > 0.25) v.currentTime = want;
  }

  show(i, t) {
    const jumped = this.cur === -2;
    this.cur = i;
    this.onshot(i);
    const c = this.clips[i];
    if (!c) { this.front(null); return; }
    const want = c.src + t - c.f / this.fps;
    let v = this.videos.find((x) => x.key === keyOf(c));
    if (!v) { v = this.spare([i]); v.key = keyOf(c); v.currentTime = want; }
    else if (Math.abs(v.currentTime - want) > 0.12) v.currentTime = want;
    if (this.playing && !jumped) this.stats.cuts++;
    if (!v.seeking && v.readyState >= 2) { this.front(v); return; }
    const asked = performance.now(), counts = this.playing && !jumped, key = v.key;
    if (counts) this.stats.late++;
    const ready = () => {
      if (v.key !== key) return;
      if (v.seeking || v.readyState < 2) { v.addEventListener("canplay", ready, { once: true }); return; }
      if (counts) this.stats.lateMs.push(Math.round(performance.now() - asked));
      if (this.clips[this.cur] && keyOf(this.clips[this.cur]) === key) this.front(v);
    };
    v.addEventListener("seeked", ready, { once: true });
  }

  front(v) {
    const old = this.shown;
    this.shown = v;
    for (const x of this.videos) x.classList.toggle("front", x === v);
    if (old && old !== v) old.pause();
    if (v && this.playing) {
      const at = performance.now(), parked = v.currentTime;
      v.play().catch(() => {});
      const moved = (now, frame) => {
        if (frame.mediaTime > parked + 0.02) this.stats.startMs.push(Math.round(performance.now() - at));
        else if (this.shown === v && this.playing) v.requestVideoFrameCallback(moved);
      };
      v.requestVideoFrameCallback?.(moved);
    }
  }

  // Load the next two shots into the elements that aren't needed right now.
  park(i, t) {
    const next = i >= 0 ? i + 1 : this.clips.findIndex((c) => c.f > t * this.fps);
    if (next < 0) return;
    for (const k of [next, next + 1]) {
      const c = this.clips[k];
      if (!c || this.videos.some((v) => v.key === keyOf(c))) continue;
      const v = this.spare([i, next, next + 1]);
      if (!v) return;
      v.pause();
      v.key = keyOf(c);
      v.currentTime = c.src;
    }
  }

  spare(keep) {
    const keys = keep.map((k) => this.clips[k] && keyOf(this.clips[k]));
    return this.videos.find((v) => v !== this.shown && !keys.includes(v.key)) ?? this.videos.find((v) => v !== this.shown);
  }
}
