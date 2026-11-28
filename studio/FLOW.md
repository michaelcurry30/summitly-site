> RETIRED 2026-11-28: Michael chose all-cartoon posting (computer stays off). The daily 3D task is disabled. Kept for reference only.

# CHOSEN 3D SHORTS (Google Flow, free) — Michael 2026-11-28

Michael wants videos that look like his reference clips: high-end 3D animated-film look (expressive faces, warm cinematic light).
They are made FREE in Google Flow on his Google account (chewakamichael@gmail.com) in his Chrome (Claude in Chrome tools).
NEVER pay, upgrade, or enter payment details. Never type passwords; if Flow or GitHub is logged out, stop and tell Michael.

Daily plan: ONE 3D video per channel per day, posted at 16:00 America/Chicago on YouTube + Instagram (the cartoons post at 09:00 and 19:30,
so each channel gets 3 a day). Example finished videos: media/bible/fk01.mp4 (5 clips + 3 stills), fb01.mp4 and fr01.mp4 (stills only).

## Budget
- Images (Nano Banana 2.1): 0 credits, unlimited in practice. Use them for most shots.
- Video clips (Veo 3.1 Lite, Frames mode, 720p, 8 s): 10 credits each. 50 free credits a day, refreshed daily at 1:17 PM Chicago.
  So 5 clips a day in total: give each of the 5 videos ONE clip, for its most dramatic action moment (the miracle, the throw, the fall...).
- Free users may be blocked from video generation 8-11 AM Chicago (peak hours). Run after 1:20 PM.
- If a clip fails ("Audio generation failed") the credits are refunded; Settings (gear) > "Return silent videos" must stay ON.

## Flow UI (flow.google.com, project "Nov 28 - 13:15" or a new project)
- Prompt bar at the bottom. The chip on its right ("Nano Banana 2.1 ..." or "Video · 720p · 8s") opens settings: Image | Video, Frames | Ingredients,
  9:16 (always vertical), model, x1. Escape closes it.
- Image with a character reference: click "+" left of the prompt -> asset picker -> type in its search box (e.g. "reaching" finds the Jesus
  reference "Man reaching out to crowd", "Boy sitting" finds the CHOSEN-hoodie boy) -> "Add to prompt" -> type prompt -> Enter.
  The reference clears after each submit, so add it again for every image.
- Video from an image: settings Video + Frames, click "Start" -> picker "Select a frame image" -> search -> "Add to prompt" -> motion prompt -> Enter.
- Prompt style that works: start with "High-end 3D animated feature film still, expressive stylized characters, cinematic warm golden light,
  teal sky." (images) or "3D animated feature film style." (clips) + one clear action + "Vertical composition, no text." Clips: describe the
  movement, "natural lifelike motion", camera move, "No text."
- Keep characters consistent: same description words every time (e.g. Bartimaeus "thin, short grey beard, pale cloudy eyes, patched brown cloak");
  Jesus ALWAYS uses the "reaching" reference image.
- Reuse the hoodie boy shots for the modern opening/ending (media/flow/fk01_boy_night*.{jpg,mp4}, fk01_boy_dawn.jpg) or make new ones with the
  "Boy sitting" reference.

## Getting files from Flow into the workspace (the workspace cannot reach Google directly)
1. Images: in the Flow tab, `fetch(<img src up to '='> + '=s0')` gives the full-size JPEG blob (tiles: img elements whose src contains /asb/,
   newest first).
2. Videos: install a hook in the Flow tab first (blocks the real download so nothing lands on Michael's computer):
   `URL.createObjectURL` wrapper that pushes video blobs to window.__blobs, and HTMLAnchorElement.prototype.click returning early for blob:/download
   links. Then open the clip (click tile), click the download icon (top right), choose "720p Original size"; the mp4 blob lands in window.__blobs.
3. Hand-off: inject a fixed button into the Flow page whose onclick does
   `window.__gh=window.open('https://github.com/michaelcurry30/summitly-site/upload/main/media/flow/<id>','ghupX')`, and CLICK it with the
   computer tool (a real click is needed or the popup is blocked). In the new tab add a `message` listener that builds Files from
   `e.data.__files` ([{name,type,buf:ArrayBuffer}]) into the page's input[type=file] (DataTransfer) and dispatches `change`.
   Then from the Flow tab `window.__gh.postMessage({__files}, 'https://github.com')`, wait for the upload, click "Commit changes".
4. `git pull` in /home/claude/summitly-site; files are in media/flow/<id>/.

## Build
- Script `studio/nytoon/<id>.json` like fb01.json: {"id","voice":"am_michael","speed":1.0,"ref","style":<channel style from BIBLE.md>,
  "lines":[{"vo","shot","title"(line 1 only),"gap"(optional),"from"(clip start sec, optional)}], "shots":{shot: "flow/<id>/<file>"}}.
  10 lines, ~35-40 s: line 0 modern hook (hoodie boy at night), lines 1-8 the story (Bible-accurate, WEB wording), last line "...You're chosen."
- `python3 vo.py <id> && python3 align.py <id> && python3 build_flow.py <id>` (server on :8766 must be running) -> media/bible/<id>.mp4.
  build_flow.py cuts every shot to its narration line (clips sped to fit, stills get alternating Ken Burns moves), converts to WebM for the
  page, adds captions in the channel's style, verse title, cut flashes, CHOSEN end card, sound.
- Look at 4 stills from the result before posting (`node st.mjs "bible.html?ep=<id>" 5,15,25,35 x`).
- Id prefixes for 3D videos: fr (Rep Atlas), fb (Focus Forge), fk (animatedstickhabit), fw (What If), ft (Satisfy) + 2 digits.
- Commit media/bible/<id>.mp4, media/flow/<id>/, studio/nytoon/<id>.json, t/<id>.json (never out/). Post exactly like BIBLE.md "Posting",
  at 16:00, with youtubeData.isAiGeneratedContent true and instagramData.isAiGenerated true. Add a LOG row in BIBLE.md.
