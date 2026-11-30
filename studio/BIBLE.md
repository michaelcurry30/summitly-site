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
| Rep Atlas (YT + IG rep_atlas) | 8097005 | br | anime_ember | Old Testament heroes: David, Daniel, Joseph, Gideon, Samson, Elijah, Jonah, Joshua, Nehemiah |
| Focus Forge (YT + IG focusforge_3030) | 7858926 | bf | anime_gold | Miracles of Jesus (Gospels) |
| animatedstickhabit (YT + IG) | 7993679 | bk | anime_jade | Parables and teachings of Jesus |
| What If Daily (YT + IG whatif.daily.3d) | 7996103 | bw | anime_blue | Beginnings: Creation, Eden, Noah, Babel, Abraham, Isaac, Jacob, Moses and the Exodus |
| Satisfy Lab (YT + IG satisfylabasmr_1) | 8048779 | bt | anime_rose | Women of faith and the early church: Ruth, Esther, Hannah, Deborah, Mary, Martha, Acts, Paul |
Check the LOG below and never repeat a story already told on any channel.

## Bible accuracy (most important rule)
- Tell what the text actually says. Read the passage first (e.g. web search "<book> <chapter> WEB" / biblegateway) and keep the order of events.
- Direct quotes: use the World English Bible (public domain) wording or a very close, plain paraphrase. Never invent quotes, numbers or details.
- If something is tradition or uncertain (e.g. Goliath's exact height), hedge ("about", "the text says").
- No denominational arguments, no politics, no mocking anyone. Respectful, hopeful tone.

## Script (<id>.json) — copy studio/nytoon/bs01.json as the model
`{"id","style":"<channel style from the table>","voice":"am_adam","speed":1.0,"ref":"1 SAMUEL 17","hook":"... *one* word starred","lines":[...]}`
ACTION STYLE (Michael 2026-11-29: "make my videos look like this from now on", after approving the David vs Goliath sample
studio/nytoon/zz02.json): every channel uses an anime_* style (table above): glowing auras, embers, gray bystanders, sweat drops,
auto camera (medium close-ups on the speaker, two-shots, wides, tilted angles, hard cuts) - NOT too close (Michael: "don't zoom that close").
In every script:
- "hero":1 on the main good character of the line (keeps full colour); everyone else is drawn gray automatically.
- "aura":"holy" on God's people at their big moment (gold glow), "aura":"evil" on the villain/enemy (purple glow). Not on ordinary people.
- TALKING: when a character speaks, make that line their exact words (WEB) and add "voice" for that character: young man am_puck,
  villain/giant/king am_onyx, older man bm_george, Jesus am_eric, woman af_heart, young woman af_bella, angel/God's voice bm_fable.
  The narrator (script "voice", am_adam = voice 2, Michael picked it 2026-11-30) tells the rest. Aim for 3-5 spoken lines per video. Mark the speaker "speak":1.
- REALISM (Michael 2026-11-30): the anime_* styles add depth-of-field blur, contact shadows, key light, bloom and film grain automatically.
  Prefer real places over plain backdrops (hills, desert, city, temple, sea, night...) and keep characters on the ground line.
- No "cam" on story lines (the engine frames shots itself); "cam2" only for a deliberate move. Model script: studio/nytoon/zz02.json.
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

## 3D VIDEOS (Michael 2026-11-30: "I want the videos like this on all channels" - replaces the cartoon pipeline)
Realistic 3D humans (motion-captured bodies, Bible clothing, faces with eyes/nose/lips, real fingers), real 3D sets with sun + shadows,
bold 2-word captions (white + coloured last word), CHOSEN end card. Format: "you are there" storytelling or the story told dramatically,
characters SPEAK their exact WEB words in their own voices. Examples: studio/nytoon/jx02 (Jericho, custom), studio/nytoon/f3d01.json (Lazarus, generic).
Setup once per run: `npm install three@0.160.0 --no-save --prefix studio/three3d` (models are in studio/three3d/models). Server on :8766 as usual.
Script studio/nytoon/<id>.json (id = channel prefix + "3d" + 2 digits, e.g. br3d02, bf3d02, bk3d01, bw3d01, bt3d01):
{"id","voice":"am_adam","speed":1.05,"lines":[ 8-10 lines, 25-35 s ]}. Each line:
- "vo": narration, or a character's exact words with "voice" (Jesus am_eric, woman af_heart, young woman af_bella, villain/king am_onyx,
  older man bm_george, young man am_puck, angel/God bm_fable). Narrator = script voice am_adam (voice 2, Michael's pick).
- "set": desert | hills | field | town | house | sea | boat | temple | palace | cave | mountain | river | prison. Add "night":1 for night.
- "cast": [{"c":NAME,"x":m,"z":m,"ry":deg or "face":OTHER_NAME,"anim":..., "at":"word", "dx","dz" (walk by metres), "speak":1}].
  NAMES (costumes ready): JESUS DAVID GOLIATH MOSES NOAH ABRAHAM PETER PAUL JOHN DISCIPLE MARY MARTHA WOMAN RAHAB ESTHER RUTH HANNAH GIRL BOY
  LAZARUS DANIEL JONAH ELIJAH SAMSON JOSEPH KING PHARAOH SOLDIER PRIEST PHARISEE SHEPHERD MAN MAN2 ELDER ANGEL CROWD (CROWD2, SOLDIER2... for more).
  anim: idle walk run nod no sad fear sneak cheer point fall talk. "at":"word" starts it on that spoken word. Keep cast 1-5 per line, x -4..4, z -5..3.
  On "boat" stand on the deck (x -2.5..2.5, z -.6..6). On "cave" the tomb mouth is at x 1.2, z -4.4.
- "shot": wide | medium | close | low | high | aerial, "on": NAME to frame. Cut shot types often (close for speakers).
- "fx": glow (light from heaven on the speaker), flash, shake, storm (boat/sea), rain, stone (cast[0] throws at cast[1]), roll (tomb stone). "hit":"word".
Pipeline: `python3 vo.py <id> && python3 align.py <id>`; stills `node st.mjs "b3d.html?ep=<id>" 1.5,<mid>,<mid>,<end> x` and LOOK at them
(faces visible, nobody blocking the camera, right set); render `node st.mjs "b3d.html?ep=<id>" render out/<id>_v.mp4` (~10 min);
mux `ffmpeg -i out/<id>_v.mp4 -i out/<id>_vo.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart ../../media/bible/<id>.mp4`.
Post exactly as "Posting" (with #Jesus). If a 3D render fails twice, make that slot's video with the cartoon pipeline instead so no slot stays empty.

## Posting (Metricool createScheduledPost)
4 videos a day per channel (Michael 2026-11-30: "4 instead of three, I am in a rush to get views"): 09:00 morning, 12:30 midday, 16:00 afternoon, 19:30 evening. No 3D/Flow videos (Michael keeps his computer off; FLOW.md is retired). America/Chicago. YouTube + Instagram only (never TikTok/Facebook). autoPublish true.
Media: https://raw.githubusercontent.com/michaelcurry30/summitly-site/<commit sha>/media/bible/<id>.mp4
Caption: `<hook without *> ✝️` · blank · one line with the verse reference and a question for comments (e.g. "1 Samuel 17. What giant are you facing?") · blank ·
`✝️ Wear your faith: Chosen clothing → link in bio` · blank · hashtags (Michael 2026-11-30: ALWAYS include #Jesus): Instagram EXACTLY 5 (Instagram's hard limit is 5 since Dec 2025): #Jesus #biblestory #faith #christian + one story tag (#davidandgoliath). YouTube caption: #shorts #Jesus #bible (YouTube shows the first 3 above the title); also put "jesus" in the YouTube tags.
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

## HOOK BANK (Michael 2026-11-29: "titles that will go viral... amazing hook")
Use these IN ORDER for your channel: take the first row whose story is not yet in the LOG. Title = YouTube title (+ " #shorts") and
caption first line. Opener = line 0's voiceover (the first 2 seconds, over the climax scene with a "hit"). Q = the caption question.
Formats that win on Shorts: stakes in numbers ("300 vs an army"), shocking contrast ("Forgiven millions. Wouldn't forgive pennies."),
"nobody tells you" curiosity, a question the viewer must answer. Keep every claim true to the text (check the passage).
Once a channel uses up its rows, write new ones in the same style and add them here.

### Rep Atlas (anime_ember)
| title | opener (first 2 s) | ref | Q |
|---|---|---|---|
| 300 men vs an army too big to count | God cut his army from 32,000 to 300. On purpose. | Judges 7 | Would you go with 300? 🙋 or 😬 |
| Strongest man alive. Undone by a secret. | He tore a lion apart with his bare hands... and lost everything to a haircut. | Judges 14-16 | Who do you trust with your secrets? 🤐 |
| He ran from God. A fish brought him back. | Swallowed alive. Three days inside a fish. | Jonah 1-2 | Ever run from something God asked? 🐋 |
| No swords. The walls just fell. | No ladders. No battering rams. Just a shout. | Joshua 6 | What wall do you need God to knock down? 🧱 |
| A hand appeared and wrote on the wall | A floating hand. Writing on the king's palace wall. | Daniel 5 | Would you have read it to the king? 😳 |
| He never died. He left in a whirlwind. | Chariot of fire. Horses of fire. And he was gone. | 2 Kings 2 | Did you know this was in the Bible? 🔥 |
| He could have killed the king. He didn't. | His enemy was alone in a cave. One swing and it was over. | 1 Samuel 24 | Could you have walked away? 🗡️ |
| Sold by his brothers. Ruled Egypt. | His own brothers sold him as a slave. | Genesis 37-45 | Could you forgive like Joseph? 🤝 |
| A sword in one hand, a brick in the other | They rebuilt the whole city wall in 52 days. Under threat. | Nehemiah 4-6 | What are you building right now? 🏗️ |

### Focus Forge (anime_gold)
| title | opener (first 2 s) | ref | Q |
|---|---|---|---|
| Dead 4 days. Then Jesus said 3 words. | "Lazarus, come out!" | John 11 | Type AMEN if you believe 🙏 |
| Everyone laughed at Jesus. Then she stood up. | They said she was dead. He said she was sleeping. | Mark 5:21-43 | Would you have laughed too? 😶 |
| His friends tore open a roof to reach Jesus | They couldn't get through the door. So they went through the roof. | Mark 2 | Who would tear a roof open for you? 🏠 |
| 2,000 pigs ran into the sea | One man. A legion of demons. Then 2,000 pigs. | Mark 5:1-20 | Did you know this was in the Bible? 🐖 |
| 10 were healed. Only 1 said thank you. | Ten men healed in one moment. Nine never came back. | Luke 17 | Which one would you have been? 1️⃣ or 9️⃣ |
| His first miracle was at a wedding | The wine ran out. His mother looked at him. | John 2 | What's your first miracle story? 🍷 |
| They fished all night. Nothing. Then one command. | The nets started to break. | Luke 5 | Ever tried one more time and it worked? 🎣 |
| He stopped a funeral | A widow was burying her only son. Jesus touched the coffin. | Luke 7 | Type 🙏 if you need a miracle |
| She touched his clothes and was healed | Twelve years sick. One touch. | Mark 5:25-34 | What would you reach out for? ✋ |
| The stone was rolled away | The tomb was sealed. Guards outside. Three days later... | Matthew 28 | Do you believe he rose? ✝️ |

### animatedstickhabit (anime_jade)
| title | opener (first 2 s) | ref | Q |
|---|---|---|---|
| The day Jesus flipped the tables | He made a whip. And the tables went flying. | John 2:13-17 | Did you know Jesus did this? 😳 |
| Let him without sin throw the first stone | They had the stones in their hands. Then Jesus bent down and wrote. | John 8:1-11 | Which side would you have been on? 🪨 |
| Forgiven millions. Wouldn't forgive pennies. | His king forgave a debt he could never pay. Then he choked a man over pocket change. | Matthew 18:21-35 | Who do you need to forgive? 🤝 |
| Same storm. Two houses. One fell. | The rain came down. The floods came up. One house crashed. | Matthew 7:24-27 | Is your house on rock or sand? 🪨🏖️ |
| He left 99 to find one | 99 sheep safe. One lost in the dark. He went anyway. | Luke 15:1-7 | Ever been the one? 🐑 |
| 5 were ready. 5 were locked out. | The door shut. "I don't know you." | Matthew 25:1-13 | Would you be ready tonight? 🪔 |
| He buried his master's money | Three servants. Three bags of money. One dug a hole. | Matthew 25:14-30 | Are you using your gift? 💰 |
| He built bigger barns. He died that night. | He said: relax, eat, drink, be merry. God said: tonight. | Luke 12:13-21 | What are you storing up? 🏚️ |
| Two men prayed. Only one went home right with God. | One bragged. One couldn't even look up. | Luke 18:9-14 | Which prayer sounds like yours? 🙏 |

### What If Daily (anime_blue)
| title | opener (first 2 s) | ref | Q |
|---|---|---|---|
| She looked back once. Pillar of salt. | Fire fell from the sky. They were told: don't look back. | Genesis 19 | Would you have looked back? 👀 |
| The first murder in history | Two brothers. Two offerings. One field. | Genesis 4 | "Am I my brother's keeper?" Yes or no? 🤔 |
| He wrestled God all night | A stranger grabbed him in the dark. They fought until dawn. | Genesis 32 | Have you ever wrestled with God? 🤼 |
| A bush on fire that wouldn't burn up | The bush was on fire, but it did not burn up. Then a voice spoke from it. | Exodus 3 | What would you say back? 🔥 |
| Rivers turned to blood. Then 9 more plagues. | Blood. Frogs. Darkness. Pharaoh still said no. | Exodus 7-12 | Which plague is the scariest? 🐸🩸🌑 |
| One bite changed everything | The only rule in paradise. And she took a bite. | Genesis 3 | Who's more to blame, Adam or Eve? 🍎 |
| Why we don't all speak one language | They built a tower to reach heaven. God came down. | Genesis 11 | Did you know this story? 🗼 |
| Food fell from the sky for 40 years | Every morning, bread on the ground. Every single day. | Exodus 16 | What's your daily bread? 🍞 |
| 40 days on a mountain. They made a golden calf. | Moses came down... and smashed the stone tablets. | Exodus 32 | Why do we forget so fast? 🐂 |
| A baby in a basket on the river | Pharaoh ordered every baby boy thrown in the Nile. One mother had a plan. | Exodus 2 | Would you be that brave? 🧺 |

### Satisfy Lab (anime_rose)
| title | opener (first 2 s) | ref | Q |
|---|---|---|---|
| Singing at midnight. Then the prison shook. | Beaten. Chained. And they started singing. | Acts 16:16-34 | Could you praise in your worst night? 🎶 |
| Chained between soldiers. An angel walked him out. | The night before his trial, the chains fell off. | Acts 12 | Ever had a door open you can't explain? 🚪 |
| Fell asleep in church. Fell three stories. | Paul preached until midnight. One young man was at the window. | Acts 20:7-12 | Be honest, ever fallen asleep in church? 😴 |
| Shipwrecked. Then bitten by a viper. | He survived the storm. Then a snake bit his hand. | Acts 27-28 | What storm are you surviving? 🐍 |
| The first person to see Jesus alive was a woman | She was crying at the empty tomb. Then someone said her name. | John 20 | Did you know it was Mary Magdalene? 💐 |
| She prayed so hard they thought she was drunk | Her lips moved, but no sound came out. | 1 Samuel 1 | What are you praying for right now? 🙏 |
| Blinded on the road. Hunter to apostle. | A light from heaven. He hit the ground. | Acts 9 | Ever had a moment that changed everything? ⚡ |
| Tongues of fire. 3,000 in one day. | A sound like a rushing wind filled the house. | Acts 2 | Type 🔥 if you want that fire |
| She hid the spies on her roof | Soldiers at the door. Two spies under the flax. | Joshua 2 | Would you have hidden them? 🏠 |
| She gave less than everyone. Jesus said she gave the most. | Rich men dropped in bags of money. She dropped in two coins. | Mark 12:41-44 | What's your two coins? 🪙 |

## WHAT'S WORKING (auto-updated weekly)
Updated 2026-11-29 · data 2026-11-22 to 2026-11-29 (America/Chicago) · raw numbers: studio/stats/bible_posts_2026-11-29.csv
Early signal only: 9 Bible reels have Instagram stats (posted 11-28). No YouTube stats yet for any Bible Short (Metricool's
YouTube data stops at 11-25), and What If Daily had no Bible video live yet. Re-check these rules next week.

| rank | id | channel | hook | IG views | avg watch |
|---|---|---|---|---|---|
| top 1 | br01 | Rep Atlas 19:30 | One man against 450 prophets | 162 | 9.4 s |
| top 2 | bt01 | Satisfy Lab 19:30 | She chose loyalty over everything | 155 | 10.9 s |
| top 3 | bb01 | Focus Forge 12:00 | Jesus slept through a deadly storm | 130 | 6.8 s |
| top 4 | bf01 | Focus Forge 19:30 | Peter walked on water, then he sank | 124 | 7.7 s |
| top 5 | bs01 | Rep Atlas 12:00 | A shepherd boy against a giant | 109 | 5.1 s |
| bottom 4 | fk01 | animatedstickhabit 16:00 | Too small for God to notice you? | 106 | 3.7 s |
| bottom 3 | bk01 | animatedstickhabit 19:30 | The son who wasted everything | 78 | 4.7 s |
| bottom 2 | fb01 | Focus Forge 16:00 | Crying out and nobody hears you? | 51 | 4.0 s |
| bottom 1 | fr01 | Rep Atlas 16:00 | Punished for doing the right thing? | 38 | 4.8 s |

Rules for next week:
1. Concrete stakes beat feelings questions. Hooks with numbers or a clear contest ("One man against 450 prophets") got the most
   views; all three "...you?" feelings-question hooks were in the bottom 4 (38-106 views). Never open the title or line 0 with a "you?" question.
2. 19:30 is the best slot (avg 130 views and 8.2 s watch, vs 120 at 12:00 and 65 at 16:00). Give 19:30 each channel's most famous story of the day.
3. Viewers leave after about 4-11 seconds. Lines 0-1 must show the climax on screen, and something must change every 2-3 s. Keep videos at 30-40 s.
4. Shares and saves are close to 0, and real comments are 0 (the 1 comment on each reel is our own store comment). The spoken line just
   before the loop can say "Send this to someone who needs it." The caption question must be answerable with one word or emoji.
5. Big visible miracles get the most likes (storm, walking on water: 7-9% of viewers liked). Show the power moment big on screen.

Story ideas not in the LOG (check the passage first):
- Rep Atlas: the sun stood still (Joshua 10:12-14) · Elijah fed by ravens, the widow's flour and oil (1 Kings 17) · Daniel and the giant statue dream (Daniel 2)
- Focus Forge: mud on a blind man's eyes (John 9) · the coin in the fish's mouth (Matthew 17:24-27) · Jesus heals the cut-off ear (Luke 22:49-51)
- animatedstickhabit: the rich man and Lazarus (Luke 16:19-31) · the sheep and the goats (Matthew 25:31-46) · the mustard seed (Matthew 13:31-32)
- What If Daily: Jacob steals Esau's blessing (Genesis 27) · Jacob's ladder (Genesis 28:10-17) · Moses' raised arms win the battle (Exodus 17:8-13)
- Satisfy Lab: Deborah and Jael (Judges 4) · Stephen sees heaven open (Acts 7:54-60) · Mary and Martha (Luke 10:38-42)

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
| bw04 | What If Daily (sched 2026-11-30 16:00) | Moses and the burning bush | Exodus 3 | A bush on fire that never burned up |
| bw05 | What If Daily (sched 2026-11-30 19:30) | Jacob wrestles until daybreak, renamed Israel | Genesis 32:22-31 | He wrestled all night and would not let go |
| bw06 | What If Daily (sched 2026-12-01 09:00) | Tower of Babel | Genesis 11:1-9 | The day nobody could understand anyone |
| br03 | Rep Atlas (sched 2026-11-29 16:00) | Gideon's 300: trumpets, jars and torches | Judges 7 | 300 men vs an army too big to count |
| br04 | Rep Atlas (sched 2026-11-29 19:30) | Samson and Delilah, the temple pillars | Judges 14-16 | Strongest man alive. Undone by a secret. |
| br05 | Rep Atlas (sched 2026-11-30 09:00) | Jonah runs, the storm, the great fish | Jonah 1-2 | He ran from God. A fish brought him back. |
| bf03 | Focus Forge (sched 2026-11-29 16:00) | Raising of Lazarus | John 11 | Dead 4 days. Then Jesus said 3 words. |
| bf04 | Focus Forge (sched 2026-11-29 19:30) | Jairus' daughter, Talitha cumi | Mark 5:21-43 | Everyone laughed at Jesus. Then she stood up. |
| bf05 | Focus Forge (sched 2026-11-30 09:00) | Paralyzed man lowered through the roof | Mark 2:1-12 | His friends tore open a roof to reach Jesus |
| bt03 | Satisfy Lab (sched 2026-11-29 16:00) | Paul and Silas sing in prison, earthquake, the jailer saved | Acts 16:22-34 | Singing at midnight. Then the prison shook. |
| bt04 | Satisfy Lab (sched 2026-11-29 19:30) | Angel frees Peter from prison, Rhoda at the door | Acts 12:1-17 | Chained between soldiers. An angel walked him out. |
| bt05 | Satisfy Lab (sched 2026-11-30 09:00) | Eutychus falls from the window, Paul raises him | Acts 20:7-12 | Fell asleep in church. Fell three stories. |
| bk03 | animatedstickhabit (sched 2026-11-29 19:30) | Jesus clears the temple, overturns the tables | John 2:13-17 | The day Jesus flipped the tables |
| bk04 | animatedstickhabit (sched 2026-11-30 09:00) | Woman caught in adultery, the first stone | John 8:1-11 | Let him without sin throw the first stone |
| bk05 | animatedstickhabit (sched 2026-11-30 16:00) | Parable of the unforgiving servant | Matthew 18:21-35 | Forgiven millions. Wouldn't forgive pennies. |
| bw07 | What If Daily (sched 2026-12-01 16:00) | Lot's wife looks back, pillar of salt | Genesis 19:15-26 | She looked back once. Pillar of salt. |
