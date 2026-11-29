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
emphasised words yourself add `"hl":["giant","faith"]` to a line. with 8-10 lines, ~30-40 s (see GROWTH RULES under Posting):
- line 0: teaser of the story's CLIMAX in the first 2 seconds, with scene + cast + a "hit" (never a slow "Ever feel like...?" opener).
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
3 cartoon videos a day per channel (Michael 2026-11-28): 09:00 morning, 16:00 afternoon, 19:30 evening. No 3D/Flow videos (Michael keeps his computer off; FLOW.md is retired). America/Chicago. YouTube + Instagram only (never TikTok/Facebook). autoPublish true.
Media: https://raw.githubusercontent.com/michaelcurry30/summitly-site/<commit sha>/media/bible/<id>.mp4
Caption: `<hook without *> ✝️` · blank · one line with the verse reference and a question for comments (e.g. "1 Samuel 17. What giant are you facing?") · blank ·
`✝️ Wear your faith: Chosen clothing → link in bio` · blank · hashtags: Instagram EXACTLY 4-5 (Instagram's hard limit is 5 since Dec 2025): #biblestory #jesus #faith #christian + one story tag (#davidandgoliath). YouTube caption: #shorts #bible #biblestory (YouTube shows the first 3 above the title).
First comment: `✝️ Shop the Chosen collection (tees, hoodies, hats & more): <store link>`.
YouTube: type short, title "<hook> #shorts" (under 60 chars, curiosity, no clickbait lies), madeForKids false, category EDUCATION, tags: fill up to ~450 characters (YouTube's max is 500): story name, every character, book + chapter, "bible story", "bible stories animated", "animated bible", "bible cartoon", "christian shorts", "jesus", "faith", "god", "bible", "chosen", and 3-4 search phrases people type ("story of david and goliath", "david and goliath for kids"...). notifySubscribers true.

## GROWTH RULES (Michael 2026-11-29: videos stuck at 20-100 views; "do anything you know to make it go viral")
Views on Shorts/Reels come from people WATCHING TO THE END and replaying. Tags help only a little. So every video:
1. FIRST 2 SECONDS = the most dramatic moment of the story, not a slow intro. Line 0 is a punchy teaser of the climax with a "hit"
   (e.g. "A teenager. A sling. A nine-foot giant." with Goliath on screen), or a shocking question ("What if God told you to kill your own son?").
   No "Ever feel like...?" openers and no empty bedroom at the start any more.
2. SHORTER: 8-10 lines, 30-40 seconds total. Cut every line that doesn't move the story. Something happens on screen every 2-3 seconds.
3. LOOP: the last line ends on a phrase that flows back into line 0 (e.g. ends "...and that's why a teenager..." so the replay feels seamless).
   The Chosen application line stays, but max one short sentence before the loop line.
4. CURIOSITY: line 1 or 2 asks or promises something answered only at the end ("Watch what happens when the stone lands.").
5. COMMENTS: the caption question must be easy to answer in one word or emoji ("Would you have stepped up? 🙋 or 😬").
6. Pick the most famous, dramatic stories first (David & Goliath, Daniel in the lions' den, Jonah, Red Sea, Lazarus, water into wine,
   feeding 5,000, Samson, Noah, Esther, Prodigal Son, Good Samaritan, Paul's shipwreck) before lesser-known ones.
7. The weekly stats task's "WHAT'S WORKING" section overrides these when the numbers say otherwise.
Instagram: REEL, showReelOnFeed true, isAiGenerated true.
THUMBNAIL (Michael 2026-11-29: "stop making the thumbnail the same"): never 400 ms / the opening frame. Pick the single most dramatic
frame of THIS story (the main character's face big on screen mid-action: the stone hitting, the sea splitting, the lion's mouth shut...),
usually the "hit" word of the climax line. Look at that still first (`node st.mjs "bible.html?ep=<id>" <sec> x`), make sure faces are
visible and not covered by captions, then set videoCoverMilliseconds to that time in ms. Every video's cover must look different.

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
| bw01 | What If Daily (sched 2026-11-29 16:00) | Noah and the flood, the rainbow covenant | Genesis 6-9 | One family, one ark, one promise |
| bw02 | What If Daily (sched 2026-11-29 19:30) | Abraham offers Isaac, God provides a ram | Genesis 22 | The hardest test Abraham ever faced |
| bw03 | What If Daily (sched 2026-11-30 09:00) | Crossing the Red Sea | Exodus 14 | Trapped between an army and the sea |
