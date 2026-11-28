# CHOSEN BIBLE SHORTS — all 5 channels (Michael, 2026-11-27)

Every channel posts short animated Bible stories as CARTOONS (Michael 2026-11-28: "i didnt want them all looking the same",
wanted them like his reference clips: expressive cartoon faces, thick outlines, shading, rich scenery). Each channel has its
OWN LOOK, set with "style" in the script JSON (engine: studio/nytoon/bible_toon.js). bb01/bs01 were the old sketch style; don't copy their look.
Sample of the new look: media/bible/bs01b_sample.mp4 (Rep Atlas style), script studio/nytoon/bs01b.json: copy THIS file's structure.
They promote Michael's Christian clothing brand **Chosen** (black clothes, white lettering).
Planner toons, art videos, Gumroad, Nah-You, Skool and courses are RETIRED: never mention them.

Store (bio link): https://wearchosenclothing.com

## Channels (each has its own series so no two channels tell the same story)
| channel | Metricool blogId | id prefix | "style" (REQUIRED) | series (pick stories ONLY from this list's theme) |
|---|---|---|---|---|
| Rep Atlas (YT + IG rep_atlas) | 8097005 | br | bold | Old Testament heroes: David, Daniel, Joseph, Gideon, Samson, Elijah, Jonah, Joshua, Nehemiah |
| Focus Forge (YT + IG focusforge_3030) | 7858926 | bf | gold | Miracles of Jesus (Gospels) |
| animatedstickhabit (YT + IG) | 7993679 | bk | story | Parables and teachings of Jesus |
| What If Daily (YT + IG whatif.daily.3d) | 7996103 | bw | cine | Beginnings: Creation, Eden, Noah, Babel, Abraham, Isaac, Jacob, Moses and the Exodus |
| Satisfy Lab (YT + IG satisfylabasmr_1) | 8048779 | bt | soft | Women of faith and the early church: Ruth, Esther, Hannah, Deborah, Mary, Martha, Acts, Paul |
Check the LOG below and never repeat a story already told on any channel.

## Bible accuracy (most important rule)
- Tell what the text actually says. Read the passage first (e.g. web search "<book> <chapter> WEB" / biblegateway) and keep the order of events.
- Direct quotes: use the World English Bible (public domain) wording or a very close, plain paraphrase. Never invent quotes, numbers or details.
- If something is tradition or uncertain (e.g. Goliath's exact height), hedge ("about", "the text says").
- No denominational arguments, no politics, no mocking anyone. Respectful, hopeful tone.

## Script (<id>.json) — copy studio/nytoon/bs01.json as the model
`{"id","style":"<channel style from the table>","voice":"am_michael","speed":1.0,"ref":"1 SAMUEL 17","hook":"... *one* word starred","lines":[...]}`
Styles: bold = bright colours, thick lines, white caps + glowing keyword; gold = golden-sunset grade, gold word-pop captions;
story = sepia storybook paper, serif captions with the spoken word highlighted; cine = dark teal-orange cinematic, white caps + gold script line;
soft = pastel + sparkles, coloured pill captions. Captions emphasise capitalised names (God, David...) automatically; to choose the
emphasised words yourself add `"hl":["giant","faith"]` to a line. with 10-12 lines, ~45-55 s:
- line 0: modern hook to the viewer ("Ever feel like...?") — no scene/cast needed (bedroom at night, guy in the CHOSEN hoodie).
- lines 1..n-2: the story. Each line: `{"vo", "scene", "cast":[...], "cam":[zoom,cx,cy], "fx":[...], "title"}`.
  Put `"title":"<BOOK CH:V>"` on line 1. Scenes, cast names, poses and fx are listed at the top of studio/nytoon/bible_story.js.
  Feet sit on y≈1400 (default); x between 150 and 930; s 0.7-0.85 (a giant up to 1.15). Max 3 people per line. Vary the camera:
  wide [1,540,860], medium [1.4,x,800], close-up [1.7-2,x,720]. Talking characters use pose "talk" or "speak":1. A lying figure's head is
  ~0.75*s*1000 px to the LEFT of x, so put it at x≥850.
- last line: modern application ("Whatever giant you're facing today...") — bright morning bedroom, guy waves.
ACTION + TALKING (Michael 2026-11-28: "talk with their mouths moving, more action, movement at the perfect moment"). EVERY story line needs movement:
- Whoever's words are being quoted gets `"speak":1` (or pose "talk"): their mouth moves on each word, head bobs, hands gesture.
- Put at least one timed action on most story lines: `"act":"<action>","at":"<word from that line's vo>"` (several: `"acts":[{"act":..,"at":..},..]`).
  Actions: jump, throw (+ "to":"<word when it lands>", "tx","ty" target point; draws a flying stone/object), strike, fall, raise, point, shake,
  kneel, bow, turn, nod, appear (pops in, e.g. an angel), recoil, cheer, shout, run. Sounds for them are added automatically by bible_sfx.py.
- Big moments: line `"hit":"<word>"` = camera punch + shake + flash + impact sound on that word. Camera moves: `"cam2":[z,cx,cy],"cam2at":"<word>"`.
- Use pose "walk" with "dx" for people moving across the screen. Everyone blinks and breathes automatically.
- Full example with all of this: studio/nytoon/bs01b.json (David throws the stone on "slung", it lands on "struck", Goliath falls on "fell").
No JS to write: every id without its own function uses the generic story() engine. Never edit bible.html, bible_eps.js or bible_story.js in a scheduled run.

## Pipeline (studio/nytoon/, server: `cd studio && python3 -m http.server 8766 &`)
1. `python3 vo.py <id> && python3 align.py <id>`
2. stills: `node st.mjs "bible.html?ep=<id>" 2,<3 middle times>,<end+1> x` → /tmp/nt_<t>.jpg; look at them (faces not hidden, people on screen).
3. `node st.mjs "bible.html?ep=<id>" render out/<id>_v.mp4`
4. `python3 bible_sfx.py <id> && python3 ../bhc/sound.py "$(cat out/<id>_sfx.json)" out/<id>.wav out/<id>_vo.wav`
5. `ffmpeg -i out/<id>_v.mp4 -i out/<id>.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../../media/bible/<id>.mp4`

## Posting (Metricool createScheduledPost)
3 a day per channel (Michael 2026-11-28): morning cartoon at 09:00, afternoon 3D Google Flow video at 16:00, evening cartoon at 19:30 (see FLOW.md; made by the separate "3D Flow" task). America/Chicago. YouTube + Instagram only (never TikTok/Facebook). autoPublish true.
Media: https://raw.githubusercontent.com/michaelcurry30/summitly-site/<commit sha>/media/bible/<id>.mp4
Caption: `<hook without *> ✝️` · blank · one line with the verse reference and a question for comments (e.g. "1 Samuel 17. What giant are you facing?") · blank ·
`✝️ Wear your faith: Chosen clothing → link in bio` · blank · 5-7 hashtags (#bible #biblestories #jesus #faith #christian #shorts + one story tag).
First comment: `✝️ Shop the Chosen collection (tees, hoodies, hats & more): <store link>`.
YouTube: type short, title "<hook> #shorts", madeForKids false, category EDUCATION, tags 8-12 (bible story, <names>, <book>, christian, faith, jesus, chosen), notifySubscribers true.
Instagram: REEL, showReelOnFeed true, isAiGenerated true. videoCoverMilliseconds 400.

## LOG
| id | channel | story | ref | hook |
|---|---|---|---|---|
| bb01 | Focus Forge (posted 2026-11-28 12:00) | Jesus calms the storm | Mark 4:35-41 | Jesus slept through a deadly storm |
| bs01 | Rep Atlas (posted 2026-11-28 12:00) | David and Goliath | 1 Samuel 17 | A shepherd boy against a giant |
| br01 | Rep Atlas (sched 2026-11-28 19:30) | Elijah and the prophets of Baal on Mount Carmel | 1 Kings 18:20-39 | One man against 450 prophets |
| br02 | Rep Atlas (sched 2026-11-29 12:00) | Shadrach, Meshach and Abednego in the fiery furnace | Daniel 3 | Three men who refused to bow |
| bf01 | Focus Forge (sched 2026-11-28 19:30) | Jesus walks on water, Peter sinks | Matthew 14:22-33 | Peter walked on water, then he sank |
| bf02 | Focus Forge (sched 2026-11-29 12:00) | Feeding of the five thousand | John 6:1-14 | Five loaves, two fish, five thousand people |
| bt01 | Satisfy Lab (sched 2026-11-28 19:30) | Ruth stays with Naomi | Ruth 1 | She chose loyalty over everything |
| bt02 | Satisfy Lab (sched 2026-11-29 12:00) | Esther goes before the king | Esther 4-5 | A queen who risked her life |
| fk01 | animatedstickhabit 3D (sched 2026-11-28 16:00) | Let the little children come to me | Mark 10:13-16 | Too small for God to notice you? |
| fb01 | Focus Forge 3D (sched 2026-11-28 16:00) | Blind Bartimaeus healed | Mark 10:46-52 | Crying out and nobody hears you? |
| fr01 | Rep Atlas 3D (sched 2026-11-28 16:00) | Daniel in the lions' den | Daniel 6 | Punished for doing the right thing? |
| bk01 | animatedstickhabit (sched 2026-11-28 19:30) | The prodigal son | Luke 15:11-32 | The son who wasted everything |
| bk02 | animatedstickhabit (sched 2026-11-29 12:00) | The good Samaritan | Luke 10:25-37 | Who is my neighbor? |
