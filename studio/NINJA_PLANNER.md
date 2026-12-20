# NINJA PLANNER SHORTS (Only 1 Works, Metricool brand 8097005, Instagram + YouTube) — 2026-12-19

Michael wants Only 1 Works to post the BLUE (cyan-headband) STICK NINJA videos he had before, about habits and
TRACKING them, so viewers get the habit planner. Reference build: `studio/stick-late-snack/` (15.8 s, sent to and
approved for posting by Michael). Older examples of the same template: stick-track-money, stick-no-zero, stick-twenty-second.

## Recipe (5 scenes: hook / problem / roof WORD CUT / fix = TRACKING it / payoff, then endCardPlanner)
1. Kokoro voice model (needed once per machine):
   `mkdir -p /home/claude/tts && cd /home/claude/tts && curl -sSL -C - -o kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx && curl -sSL -C - -o voices.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin`
   (retry with -C - if the connection resets).
2. `mkdir studio/stick-<topic>`; copy `variant.js` from stick-late-snack; `ln -s ../kit kit`; copy and edit
   `spec.py` (title, cut word, cutsize ~120-150, kick, ninout, heads[6], envs, keys, js scene drawers) and `sound.json`
   (6 vo lines: hook, problem, ninja one-word line (who NINJA), the TRACKING fix, payoff, end line).
   End line is always like "Day one starts now. Grab the habit planner, link in bio." NEVER "free".
   The fix scene must show the ninja TRACKING the habit (checking off a planner / tracker), the lesson = track it.
3. `python3 kit/sound/mix.py measure stick-<topic>` → re-time vo t values so gaps are 0.25-0.35 s, no overlaps.
4. `python3 gen_short.py stick-<topic>` (writes index.html + final sound.json; ec chips already say HABIT PLANNER, no free).
5. `node render.mjs stick-<topic>`; `node kit/check_overlap.mjs stick-<topic> --step 0.0333` must print OK
   (fixes: smaller cutsize, kick=.7, ninout=-.2 makes the ninja line fade before the scene change);
   `python3 kit/sound/mix.py mix stick-<topic>` QC OK.
6. Contact sheet at 4 fps of out/stick-<topic>-sound.mp4: the ninja always has 2 arms + 2 legs, text matches the
   scene (no "kitchen" text over a bedroom), nothing covers words, no "free" anywhere. Fix and re-render if not.
7. cp to media/stick-<topic>.mp4, add the topic to README.md's ninja list, commit only that + the project folder, push.
