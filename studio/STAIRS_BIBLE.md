# STAIRS BIBLE (2026-12-20): One Habit Away's ONLY style now ("Discipline vs Distraction" staircase)

Michael sent a screen recording on 2026-12-20 and said "I want this type of video to replace the other one just make sure they
walk normally not fast legs". It is OUR OWN version of that idea, never a copy: white stick figure DISCIPLINE climbs a dark
staircase to a light; purple figure DISTRACTION stands near the top and throws 4 temptations, each lands in front of him with a
label, he shoves it off the stairs; then he pushes DISTRACTION off, reaches the light, arms up; two-line lesson + CTA.
No alcohol, gambling, smoking, drugs, real brands or real people. Never the old "X vs Y" STICK style on One Habit Away again.

## Make one
1. Pick the next entry of stairs_queue.json not in STAIRS_DONE.txt (or write a new spec: hook, sub, 4 items, lesson1, lesson2, cta).
   Props available: phone tv food snooze game soda monday notif shop couch later candy (4 different per video; labels 2-3 words,
   CAPS). Never reuse the same 4-prop combo or the same hook+sub pair. CTA rotates (never "free"): "track your habits · link in bio",
   "get the habit planner · link in bio", "small steps add up · planner in bio", "day one starts now · link in bio".
2. mkdir stairs-NN; write stairs-NN/spec.json; python3 make_stairs.py stairs-NN stairs-NN/spec.json
3. node render.mjs stairs-NN && python3 kit/sound/mix.py stairs-NN (QC must say OK). 1080x1920, 30 fps, 20 s.
4. DOUBLE CHECK: ffmpeg 4 fps contact sheet of out/stairs-NN-sound.mp4 and look at every tile: both figures have 2 arms and
   2 legs, walking is calm (one stride per second, never fast legs; the template already does this: don't speed it up), no label
   covers a figure or another label, text spelled right, props don't cover him, lesson + CTA visible at the end.
5. cp out/stairs-NN-sound.mp4 ../media/stairs-NN.mp4; append "stairs-NN | <hook> | <4 props>" to STAIRS_DONE.txt; commit media +
   stairs-NN/ + STAIRS_DONE.txt; push.
