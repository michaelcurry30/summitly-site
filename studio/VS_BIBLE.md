# VS BIBLE (2026-12-19): "X vs Y" comparison videos, the new style on all 3 planner channels

Michael sent reference grids on 2026-12-19 and asked for these two looks (our own characters, never copies):
- **STICK** (One Habit Away, brand 7858926): white glowing stick figures on near-black, spaced IBM Plex Mono captions,
  left person = the bad habit, right person = the good habit. Reference build: `vs-monday/` (WAITS FOR MONDAY vs STARTS TODAY).
- **GLOW** (Daily Discipline, brand 8097005): soft glowing cartoon characters, purple = the weak side (Motivation, Overthinker,
  Snoozer...), yellow = the strong side (Discipline, Doer...). Night-blue room. Reference build: `glow-alarm/`
  (MOTIVATION vs DISCIPLINE at 7:00 AM). Michael does NOT like the old ninja/dojo videos: never make them again.

Animated Stick Habit keeps its neon four-panel videos (FOURPANEL_BIBLE.md), not these.

Every video: 1080x1920, 30 fps, 14–17 s, no voice-over, sound.json (sfx from kit/sound/sfx only + calm music, gain -6),
page contract from studio/render.mjs (STAGE_W/H, DURATION, FPS, ready, seek(t)), deterministic (no Math.random without a seed).

## Story shape (both styles)
1. Frame 0 already readable: top hook ("SAME GOAL. DIFFERENT START." / "7:00 AM."), both labels over both characters.
2. 0–2.5 s set-up: both characters in the same situation.
3. 2.5–12 s split: the weak side stalls (scrolling, snoozing, "5 more min" bubble, waiting) while the strong side does the
   habit step by step with a visible counter (bricks, push-ups, pages, glasses of water, days, $ saved).
4. ~12 s payoff: weak side notices / is still stuck; strong side finishes (arms up).
5. Last 3 s: two-line lesson (line 2 in yellow), then the CTA (from PLANNER_CHANNELS.md, never "free").

## Topic ideas (never repeat one; log each in VS_DONE.txt as "<project> | <style> | <channel> | <hook>")
Perfectionist vs Action Taker · Starter vs Finisher · Scroller vs Reader · Snoozer vs Early Riser · Spender vs Saver ·
Overthinker vs Doer · "Tomorrow" vs Today · Soda vs Water · Skips gym vs Shows up · Excuses vs Results · Complains vs Plans ·
Phone in bed vs Book in bed · All or nothing vs 1% a day · Quits on day 3 vs Day 30 · Busy vs Productive · Waits for mood vs Has a routine.

## Drawing rules (Michael: "I don't want anything off")
- Every figure ALWAYS has exactly 2 arms and 2 legs. Side views: draw the far arm/leg in the darker shade (STICK: #b9bac2,
  GLOW: YD colour in glow-alarm) so both are visible. Never let a limb vanish, overlap a label, or leave the frame.
- Characters stand on the floor, not inside furniture. Counters/labels never cover a character or the clock.
- Text: Montserrat 800/900 (MS/MX) or IBM Plex Mono, spelled right, inside 80 px side margins.
- Nothing appears from nowhere: fade or pop props in with an sfx.

## Build
cp -r vs-monday (or glow-alarm) <new-project>; (cd <new-project> && ln -sfn ../kit kit); edit index.html + sound.json;
node render.mjs <p> --scale 0.5 -> look at out/<p>-x0.5-sheet.jpg; fix; node render.mjs <p>; python3 kit/sound/mix.py <p> (QC OK);
then extract 4 frames per second of out/<p>-sound.mp4 into a contact sheet and check EVERY tile by the drawing rules.
cp out/<p>-sound.mp4 ../media/<p>.mp4; commit only media file + project folder + VS_DONE.txt; push; post per PLANNER_CHANNELS.md
(caption hook = "<X> vs <Y> <emoji>", YouTube title "<X> vs <Y> #shorts").
