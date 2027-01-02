# STORY VIDEOS (Michael, Dec 31 2026, 4:58 PM) - this is the style from now on
He sent an example he likes: a 40 s 3D animated mini movie in a school gym. What makes it work (use the way it is told, never its people, story, lines or gym):
- Starts in the middle of a problem. No hello, no explaining.
- Two or three people who talk to each other. Short lines, 2 to 6 words. Somebody doubts the hero.
- A new picture every 1.5 to 2 seconds: close face, over the shoulder, wide room, hands.
- Then the work, day after day. Then the same place again, and the one who doubted sees the change.
- Warm window light, real rooms with depth.
His words: "more intresting when it comes to tracking in all the planners ... different places work and everything".
So every video: one planner, one place, one small story, and the TRACKING is what changes things.

## NO "POV" ANYWHERE (Michael, Jan 1 12:34 PM: "take the POV stuff off my 3d animated videos")
No POV line on the video (only the one-word captions, see WORDS ON THE SCREEN). Leave "pov" and "emoji" out of spec.json. Do not start the caption, title or video name with "POV". "TITLE IDEA" in the stories is only for the YouTube title and the first caption line, as a normal sentence.

## EVERY SECOND IS REAL MOVING VIDEO WITH TALKING (Michael, Dec 31 5:50 PM: "its still showing different pictures not the talking and moving through the whole video")
NO still pictures in a video, ever again. No say.py voices either: the people you see are the ones talking, mouths moving, from the first second to the last. Pictures are only the starting frame and reference for a clip.
He chose on Dec 31: 2 videos a day in Google's low quality (360p) over 1 sharp one. We make them clear ourselves with sharpen.py (tested: almost as good as 720p).

## Shape, about 25 seconds, 25 credits each
Model: Omni 1.2 Flash, 360p, 9:16. 1 credit = 1 second. Length slider 3 to 10 s. 50 credits a day = 2 videos of 25 s. Read "Generating will use N credits" before every arrow click.
1. PROBLEM, 8 s: 3 camera shots in ONE clip ("Shot 1: ... Cut to shot 2: ... Cut to shot 3: ..."). Two people talk, 13 to 17 words.
2. THE WORK, 9 s: 3 or 4 shots of the hero DOING different things in different places and marking the tracker, and still talking while doing it, with the doubter in at least one shot ("You look tired, kid." "I am. I'm still marking it."). 15 to 20 words. Hands, feet and faces move in every shot.
3. PAYOFF, 8 s: the starting place or the goal, 2 or 3 shots, last line ends "The planner's linked in the bio."
In every clip prompt: who says which line and in what voice, "they keep moving naturally the whole time", "no pause longer than half a second between lines", quiet room sound, no music, no subtitles, no text, no logos.
Start pictures (free): one with everybody for clip 1; use it as the reference for the start pictures of clips 2 and 3 so faces and clothes stay the same.

## Saving credits (there is no spare)
- Omni with talking has not been tried yet: make clip 1 of the first video, take it out and check it (words, mouths, hands, faces, voices) BEFORE spending more. If Omni cannot make people talk well, stop using it: make ONE video that day with Veo 3.1 Lite (10 credits per 8 s clip, 3 or 4 clips) and tell Michael in one line why it is one.
- A clip with a small fault: cut the bad piece, crop closer, or trim. Two short trims are fine; the video may be 22 to 26 s.
- A refused clip costs 0: reword once, then other scene. After 2 refusals use the next story.
- If the credits only reach one finished video, deliver one. Never fill a hole with a still picture.

## After the clips
python3 sharpen.py clip.mp4 clip_hd.mp4 for each clip (about 1.3 s per frame, so 13 minutes a video; run it in the background and wait for it), then build.py with only "file" clips, "rate":"2000k", "beat" and "music":0.3 (see SOUND). Check quiet spots on voice.wav: none over 0.6 s, 1 s at the very end.

## Tracker look
The planners are digital (tablet or printed). Show a tablet or a page with a plain grid of empty squares and simple check marks. Never letters or numbers. Say exactly how many are marked. The same tablet or page in every shot of a story.

## People
New original people for each story, made up by us: different ages, looks and clothes (see the drip rules). "3D animated style". Make one picture with everybody in it first and use it as the reference for all the others. Never a known character, studio, brand, team or real person, and never the people from his example.
Google refuses a clip: reword once or change the scene; after 2 refusals for a video stop, and finish it with pictures plus the lines that worked, or move to the next story.

## Rules that stay
Only the one-word captions on screen. No promised results: nobody gets rich, loses weight, gets cured or gets a number. The win is showing up, knowing where things are, or somebody noticing. Real person talk.

## WORDS ON THE SCREEN: ONE AT A TIME, EXACTLY WHEN IT IS SAID (Michael, Jan 1 9:59 PM: "yes the exact same way same timing as the talking nothing off"). This replaces every older "no words on screen" line in this file.
One word, capital letters, white with a black edge, in the middle of the picture, with . ? ! kept. Each word shows up the moment the voice says it. Our own font (Anton). Still NEVER "POV", a title, emoji or any other writing, and Google's clips must still be made with "no subtitles, no text" (ours are added after).
How (example-story.json has all of it): in spec.json "captions": true, and on every talking clip "say": "the exact words heard in that piece" (take them from the Flow prompt and check them against check_words.py; if the person said something else, write what is really said).
CHECK, never skip it: for each clip captions.sheet(clip,"sp.png") and look at it. Every red line must stand on the left edge of its own voice stripe. Then look at frames: right word, right moment, not over the eyes.
Fixes: [["line one",4.6,6.45],["line two",8.2,9.85]] as "say" when a sound effect between lines confuses it; "nudge":{"FIVE!":7.63} for one wrong word (second in the source file; long shouted words need it); "hold":[["O'CLOCK.",0,0.19]] when a word is cut in two by a camera cut; "cap_y":0.7 when it covers a face.
A word more than 0.05 s off = fix it before posting. Needs pip: pocketsphinx scipy pillow numpy.

## REACTION FORMULA (Michael, Jan 1 9:18 PM: "try to make videos like his, his hook always looks shocking or has a reaction in every video") - THIS IS THE SHAPE OF EVERY VIDEO FROM NOW ON
He sent the creator @denysreach. We looked at five of his reels (15.4M, 5.2M, 4M, 1.8M and a new one), second by second. Use the way they are BUILT. Never his people (beanie boy with curly red hair, white shirt with a green planet), his tattoo, paint or wedding stories, his lines, or his look.
How they are built, 23 to 26 s:
1. 0.0 to 1.0 s: the disaster is ALREADY happening in the very first frame (something is flying, spilling, smashing). Not one frame of calm before it.
2. 1 to 2.5 s: REACTION. The person it happened to, big in the frame: eyes huge, mouth wide open, hands on the head. They scream 2 to 4 words.
3. 2.5 to 5 s: why it is terrible, in one short line ("That's from 1989!"), then a third person comes in with a DEADLINE.
4. 5 to 7 s: the hero, scared but sure: "I can fix it."
5. 7 to 15 s: the fixing, quick close details, and a MOMENT WHERE IT LOOKS WORSE: second big reaction.
6. 15 to 20 s: the big proud reveal, crowd or light behind it, then why it matters: the tough one tears up.
7. Last 1 to 2 s: TWIST. It starts to happen again, scream, cut. The last frame runs into the first frame, so people watch it twice.
Also: a cut every 1 to 1.5 s; every cut shows a face reacting or the thing that broke; at least 4 different big reactions in a video; 3 or 4 people with very different shapes (huge, tiny, old, kid); one loud color per person; bright clean backgrounds; the camera at face height, looking a bit up at the scary one.
In the prompts: "extreme cartoon reaction, eyes huge, mouth wide open", 4 or 5 shots per clip with the seconds ("Shot 1, 0 to 1 second: ..."). In the edit: cut dead time hard and punch in (crop) on the scream if Google left a shot longer than 2 s.
The reaction inside the video may be close. The THUMBNAIL stays waist up or wider (his rule).
Caption and title, first person, what went wrong, with three dots: "I broke a champion's trophy…🏆".
Still true: new people each video, the planner is what fixes it, no promised results.
Shape: clip 1 DISASTER 8 s (parts 1 to 4) | clip 2 FIX 9 s (part 5) | clip 3 REVEAL + TWIST 8 s (parts 6 and 7). The planner line comes right before the twist.

## REACTION STORIES (use these FIRST, from the top, two a day; then the HOOK STORIES, rewritten to the formula)
(R1 START PICTURES ARE READY in the Flow project since Jan 1, 10:10 PM, newest first: "Three people celebrating strength..." = clip 3, "Three people in gym" = clip 2, "Weight plate breaking gold trophy" = clip 1 and also the thumbnail. Do not make them again. MAKE R1 FIRST, Michael is waiting for it.)
R1 FIT & STRONG | bright gym | TITLE: I broke a champion's trophy…🏆
 People: Cole, 20, skinny, messy blond curls, baggy light blue tee; Big Ray, 45, gigantic, bald, huge beard with one gold bead, black tank, lime headband; Granny Flo, 74, tiny, pink tracksuit, runs the front desk.
 DISASTER: first frame: a weight plate already rolling through the air off Cole's bar, it smashes a giant gold trophy to pieces. Ray, hands on his head, screams: "My TROPHY!" Cole: "Oops." Ray, close, lip shaking: "That's from 1989!" Flo pops up: "Next contest's in spring, Ray." Cole, gulps: "I'll win you a new one."
 FIX: Ray: "YOU?" Cole marks a square on the tablet grid. Cole at dawn with tiny weights, then bigger. Cole: "Day forty!" Ray: "Your shirt's on backwards!" the glued trophy falls apart again, both scream.
 REVEAL: spotlight, Cole strong now lifts the bar, crowd jumps. He hands Ray a small shiny cup. Ray cries: "It's beautiful." Cole: "Every square. Planner's linked in the bio." TWIST: Flo's elbow bumps the cup, it falls in slow motion, all three scream.
R2 DAILY HABIT BUILDER | packed basketball court | TITLE: I hit the mayor with a basketball…🏀
 People: Jaylen, 17, short locs with red tips, plain red jersey; Mayor Bloom, 60, very round, white suit, purple hat, giant tray of nachos; Coach Dee, 50, long grey braids, cream tracksuit, gold whistle.
 DISASTER: first frame: the ball already in mid-air hits the nacho tray, cheese explodes over the white suit. Mayor: "My SUIT!" Jaylen, hands on his head: "That was my shot!" Coach Dee: "The hoop's over THERE!" Mayor, dripping, slow: "Final's in June. I'll be watching." Jaylen: "I'll be ready."
 FIX: sunrise, empty court, shots. Coach: "How many?" Jaylen: "Fifty." rain, driveway hoop, square marked. Coach: "And today?" Jaylen: "Fifty." ball bounces back and knocks over ten trash cans, Coach's huge face: "JAYLEN!"
 REVEAL: last second, Mayor hides behind an umbrella, swish, silence, then the hall explodes. Mayor peeks out, teary: "He made it." Jaylen: "Fifty a day. Planner's linked in the bio." TWIST: the ball bounces off the floor toward new nachos, Mayor: "NO!"
R3 MONEY MASTERY | small apartment, window over a busy street | TITLE: I dropped the rent out the window…💸
 People: Bri, 25, long honey curls, fluffy pink coat; Roommate Otis, 27, very tall and thin, yellow robe, shower cap; Landlady Mrs. Crane, 70, tiny, black dress, giant glasses.
 DISASTER: first frame: a glass jar already tipping out of the window, play-money style bills raining down. Otis: "That was RENT!" Bri, both hands on her face, screams. A pigeon flies off with one bill. Door bangs, Mrs. Crane: "Friday. All of it." Bri: "I have a plan." Otis: "Since WHEN?"
 FIX: Bri fills the tablet grid, sells shoes, cooks. Otis: "Beans. AGAIN?" Bri: "It's a no-spend square!" Otis lifts the lid, more beans, extreme horror face. Bri: "Look at that row!"
 REVEAL: door opens, Bri holds out the full envelope. Mrs. Crane's glasses slide down: "You're... early." Her lip shakes. Otis faints happy. Bri: "I wrote it all down. Planner's linked in the bio." TWIST: the cat slowly pushes the new jar toward the window, both: "NO, NO, NO!"
R4 STUDY & SUCCESS | science fair | TITLE: I exploded on my professor…🌋
 People: Amir, 19, wavy black hair, big headphones, no beanie, brown varsity jacket without letters; Professor Vale, 60, very tall, silver bun, white lab coat; Pim, 9, little sister, green overalls.
 DISASTER: first frame: green foam already bursting out of a model volcano, it covers Professor Vale from head to toe. Only her eyes blink. Pim screams: "You got the TEACHER!" Amir, mouth wide open: "It was the small button!" Vale, calm and scary: "Final exam. Monday." Amir: "I'll pass it."
 FIX: one page a night, laundromat, bus, squares marked. Pim: "Volcano fact?" Amir: "They're loud!" Pim: "That's NOT a fact!" night before, all notes fly out of the window, extreme scream.
 REVEAL: silent hall, Vale turns the paper around, a big gold star. Everybody gasps. Vale wipes one tear: "You read it." Amir: "One page a night. Planner's linked in the bio." TWIST: Pim: "What does the BIG button do?" click, foam, scream.
R5 BUSINESS BUILDER | food truck opening day | TITLE: I sprayed the food critic…🌶️
 People: Rosa, 29, glossy dark blowout, red apron over a gold silk shirt; Critic Mr. Pike, 55, thin, all-white suit, tiny mustache; Uncle Beto, 62, wide, flowered shirt, cook.
 DISASTER: first frame: a hot sauce bottle already bursting, red sauce hits the white suit in slow motion. Pike, frozen, mouth wide open. Beto: "That's the CRITIC!" Rosa screams. Pike, whispers: "I return Saturday." Beto: "We're finished!" Rosa: "No. We've got a plan."
 FIX: Rosa marks squares, tastes, writes, calls people. Beto: "Batch nine!" Rosa: "Too hot!" Beto: "Batch ten!" Rosa breathes cartoon steam, eyes huge. Beto: "So... that's a no?"
 REVEAL: Saturday, long line, Pike in a plastic raincoat takes one bite. Silence. Lip shakes: "My mother made this." Everyone cheers. Rosa: "One step a day. Planner's linked in the bio." TWIST: Pike: "More sauce?" the bottle swells, everybody ducks and screams.
R6 HOME & FAMILY BINDER | garden wedding | TITLE: I dropped the wedding cake…🎂
 People: Nate, 42, round belly, pink apron over a flowered shirt; Bride Kay, 30, curly red hair, white jumpsuit; Grandma Opal, 80, tiny, turquoise dress, huge earrings.
 DISASTER: first frame: a five-layer cake already in the air above Nate's empty hands, it lands on the harp. Kay: "My CAKE!" Nate on his knees, hands on his head. Opal: "Guests. One hour." Kay: "We're DOOMED!" Nate holds up the tablet: "Page twelve. Plan B."
 FIX: Nate and Opal run, bake cupcakes, squares marked. Opal: "Flour!" a cloud, both white like ghosts, scream at each other. Nate: "Next square!" the cupcake tower leans. Kay: "That's WORSE!"
 REVEAL: curtain opens, a glowing tower of cupcakes, guests gasp. Opal tears up: "That's my recipe." Kay hugs them. Nate: "It was on the page. Planner's linked in the bio." TWIST: a dog runs under the table with the tablecloth, tower tips, all scream.
R7 CALM MIND JOURNAL | big glass meeting room | TITLE: I shared the wrong screen…😳
 People: Theo, 30, shoulder-length black hair, mint sweater; Boss Lin, 48, sharp black bob, white pantsuit; Gary, 50, very wide, orange tie, always eating.
 DISASTER: first frame: everybody already turned to Theo with open mouths, the big screen shows a drawing of Boss Lin as an angry dragon. Gary drops his donut: "Is that the BOSS?" Theo screams and dives for the cable. Lin, slow: "Is that... me?" Gary: "He's gone." Theo: "I can explain. Tomorrow."
 FIX: Theo writes it out on a bench, colors one square a day. Sister: "All feelings?" Theo: "And one dragon." Sister: "Did you say sorry?" Theo's extreme scared face: "I have to TALK to her?"
 REVEAL: Theo stands in front of Lin. Theo: "I was stressed. I'm sorry." Silence. She opens her own notebook: a drawing of herself as a dragon. Lin, teary: "You got the nose right." Theo: "Write it down first. Planner's linked in the bio." TWIST: Gary: "Guys, it's still on the big screen!" the whole street outside is looking in, scream.

## BIG HOOK FIRST (Michael, Dec 31 6:56 PM: "very good hooks like being dramatic or pulling up in a lambo and crashing getting bigger at the gym getting better at sports getting smarter etc anything that could still require my e-planner")
- The first 2 seconds must be something big, loud, funny or shocking that you can understand with the sound off: a crash, a drop, a fall, a door flying open, everybody staring. Start in the MIDDLE of it, no build-up. Somebody talks or shouts in the first second.
- Then a turn: why it happened, or "3 months earlier". Then the work with the planner. Then the payoff, bigger than the hook.
- Kinds to rotate, never the same kind twice in a row: flashy car / gym / sports / getting smarter / money / work drama / family chaos / business.
- The planner is the reason things change. It is on screen (the grid) in every clip 2.
- Cars and clothes: made up, no badge, no brand name, no brand shape or logo; never say a car brand in a prompt. Crashes are silly and slow (hedge, trash cans, fountain, pile of boxes), nobody is hurt, nobody is a child driver.
- Gym and sports: adults or teens getting stronger and better through months of training. No before/after weight, no numbers, no "this planner did it in 30 days", nobody gets mocked for their body.
- Money: a flashy thing may be lost, borrowed or given up. Never show the planner making somebody rich.

## TAGS, TITLE, CAPTION (Michael, Jan 1 4:24 PM: "i want my videos to go viral so come up with the best tags that get others viral")
What we found: tags only tell the app what the video is about. The hook, people watching to the end, and people sending it to a friend make it spread. Instagram allows 5 hashtags at most and general ones like #reels or #fyp do not help. YouTube: 3 to 5, only ones that fit. In the 3D videos with millions of views the tags that come back are #3danimation and #animation plus 1 to 3 about the story, and the titles are a tiny story ("They Stole My Puppy") or "Send this to the coworker who...".
ALWAYS EXACTLY 5 hashtags, same on both apps: #3danimation #animation #funny + 2 from the story:
- Money Mastery: #personalfinance #brokelife
- Fit & Strong: #gymhumor #gymlife (sports story: #basketball or #soccer + #gymlife)
- Business Builder: #smallbusiness #sidehustle
- Study & Success: #studentlife #schoolmemes
- Home & Family Binder: #momlife #familyhumor
- Calm Mind Journal: #worklife #relatable
- Daily Habit Builder: #discipline #relatable (sports story: #basketball or #skateboarding)
Change the 2 story tags to fit the exact story. Never #fyp #viral #pixarstyle, no brand, no studio, no tag that is not in the video.
YouTube title: under 50 letters, the craziest moment as a tiny story, one emoji, no hashtag in it.
Caption, line 1: "Send this to ..." somebody who is like that ("Send this to the friend who bought the car before the budget 😭"). Line 2: one short question people want to answer. Then the planner line with the bundle and link, then the 5 hashtags.
YouTube tag box: 10 to 12 plain search words: the story, the place, "funny animation", "3d animation", "animated story", the topic, "digital planner".
Once a week look at the numbers of every post (Metricool brand 8097005) and write here which hooks, kinds and tags did best; do more of those.

## POSTING (he said on Jan 1: "you post everyday")
The daily run posts both videos itself with Metricool, brand 8097005 only (Instagram only1works.habits, shown there as rep_atlas, and YouTube Only 1 Works). See the daily task for the times. Never post the same video twice: check getScheduledPosts for today and the Sheet's Posted column first.

## THUMBNAIL (Michael, Jan 1 2:28 PM: "make sure the thumbnails are good enough for people to click not too close to someones face")
Every video gets its own thumbnail: a free sharp Flow picture (never a 360p video frame) of the biggest moment that really happens in the video. Both people from the waist up or wider, never a face close-up, big shocked or laughing faces turned toward us, something flying or falling, loud colors, everything important in the middle. No words. Example: media/flow/thumb06.webp (reference picture + "dramatic funny action moment ... both faces turned toward us"). Crop to 1080x1920 JPG, save as media/flow/thumbNN.jpg, and put it next to the video (Drive, same number).
When posting: Instagram takes videoCoverMilliseconds (pick a wide, funny second) or videoThumbnailUrl. YouTube ignores both for Shorts on this channel and picks a random frame, so afterwards open studio.youtube.com/video/<id>/edit in his Chrome, upload the JPG under Thumbnail (file input, file_upload tool), Save, and check the channel's Shorts page.

## SOUND (Michael, Dec 31 7:15 PM: "can i have the same sound that one video i sent you has")
His example: slow hip-hop, about 86 beats a minute, quiet soft keys and kick at first, a split-second stop, then deep bass and drums DROP when the story turns. Never copy or sample that song. Use OUR beat with the same feel: in spec.json "beat":{"drop":<second the hook clip ends>,"mood":0-3}, "music":0.3. Another mood each video. Put the cut to the work clip exactly on the drop. Keep Google's own sound effects in the clips (crash, door, crowd): ask for them in the clip prompt, still "no music".

## NEW PEOPLE EVERY VIDEO, DRIPPED OUT, NEVER BORING (Michael, Dec 31 7:01 PM: "make sure the people are not constantly the same you can have them styled up in videos dripped just dont make the video boring make it entertaining")
People:
- A brand-new cast for every video. Never the yellow hoodie guy again, never a face, hair style or outfit from an earlier video. Keep the "Cast used" list below and check it first.
- Mix it up from one video to the next: man or woman lead, age, skin tone, body type, hair, and voice. The two videos of one day must look nothing alike.
- Inside ONE video the same person keeps the same face. They may change outfits between hook, work and payoff if the prompt says so clearly (face, hair and one signature piece stay, so you still know who it is).
Drip:
- The lead is always styled: pick 3 or 4 pieces from: varsity jacket, puffer vest, leather jacket, matching tracksuit, cargo pants, wide jeans, long coat, silk shirt, chunky sneakers, high boots, beanie, bucket hat, shades, chain, rings, watch, hoops, nails, fresh fade, waves, locs, braids with beads, curls, blowout.
- One loud color or texture so they pop from the background. Old people get drip too, that is funny.
- No brand names, logos, letters or well-known shoe shapes: "plain, no logos".
- The payoff look is a level up from the work look: cleaner, sharper, more confident. Say it is style and confidence, never that the planner bought it.
- Kids and teens: normal cool clothes for their age.
Entertaining:
- Something happens every 3 seconds: a fall, a look, a prop, an animal, a door, somebody new walks in.
- Every video has: one big hook, one laugh line, one surprise nobody saw coming, one thing in the background worth watching twice.
- Big faces, fast cuts, camera that moves (push in, whip to the next person, low angle for a hero walk). One hero walk or slow-motion moment in the payoff.
- Short lines that real people would repeat to a friend. If a line only explains something, cut it or make it a joke.
- Before spending credits read the script once: if any 5 seconds would be boring with the sound off, change them.
Cast used: yellow hoodie young man with curly hair (01 to 04) | Nia, black box braids, cream sweater, and Sam, grey beard, denim shirt (05).

## HOOK STORIES (only after the REACTION STORIES R1 to R7, and change each to the REACTION FORMULA first; some people are used there already, give those new ones; each: HOOK 8 s, WORK 9 s, PAYOFF 8 s)
H2 FIT & STRONG | packed gym | TITLE IDEA: the whole gym turned around
 People: Cole, 20, thin, light blue t-shirt; Big Ray, 45, huge, kind, black tank top.
 LOOK (plain, no logos): Cole: freckles, messy blond curls, baggy light blue tee; payoff a fitted black sleeveless top, silver chain, fresh cut. Ray: bald, huge beard with one gold bead, black tank, lime green headband.
 HOOK: Cole pulls a bar off the rack, it tips, plates slide off one side and crash, then the other side. Silence. Everybody stares. Cole: "...I meant to do that." Ray, close: "No you didn't."
 WORK: early mornings, light weights done right, eating lunch, marking squares on the bench, seasons change in the window. Ray: "You came back?" Cole: "I wrote it down." Ray: "Again tomorrow?" Cole: "It's already on the page."
 PAYOFF: Cole, clearly stronger, lifts the same bar clean, whole gym turns around again, Ray grins. Ray: "You meant to do that." Cole: "Every square. The planner's linked in the bio."
H3 DAILY HABIT BUILDER | basketball court in the evening | TITLE IDEA: you airballed it in front of everyone
 People: Jaylen, 17, red jersey with no number; Coach Dee, 50, grey hoodie, whistle.
 LOOK (plain, no logos): Jaylen: short locs with red tips, plain red jersey, leg sleeve; payoff a white jersey, clean shoes. Coach Dee: long grey braids, cream tracksuit, whistle on a gold chain, tinted glasses.
 HOOK: last second, whole crowd standing, Jaylen shoots, the ball sails over everything and knocks a drink out of somebody's hand. Crowd: "Ohhh!" Coach Dee, hand on her face: "We talked about this." Jaylen: "Did we?"
 WORK: empty court at sunrise, rain on a driveway hoop, marking squares on the bleachers. Coach: "How many today?" Jaylen: "Same as yesterday. Fifty." Coach: "And tomorrow?" Jaylen: "Fifty."
 PAYOFF: same court, same shot, slow, swish, the net snaps. Coach whispers: "Fifty a day." Jaylen: "Every day. The planner's linked in the bio."
H4 STUDY & SUCCESS | huge lecture hall | TITLE IDEA: the professor called on you
 People: Amir, 19, orange beanie; Professor Vale, 60, silver bun, long black coat.
 LOOK (plain, no logos): Amir: wavy black hair, orange beanie, oversized brown varsity jacket without letters; payoff a long camel coat and thin glasses. Professor Vale: silver bun, long black coat, emerald earrings, pointy boots.
 HOOK: Amir asleep on his desk, his chair slides, he crashes down three steps with all his papers flying. Professor Vale: "Mr. Amir. The answer?" Amir on the floor: "...Tuesday?"
 WORK: one page a night, flash cards in a laundromat, on a skateboard, marking squares. Friend: "You read? For fun?" Amir: "Twenty minutes. Then I mark it." Friend: "Quiz me too."
 PAYOFF: the board is covered in shapes, hall is silent, Amir walks up and finishes it, chalk drops. Professor: "Who are you?" Amir: "I fell last time. The planner's linked in the bio."
H5 BUSINESS BUILDER | office tower lobby, then a food truck | TITLE IDEA: you quit in the loudest way possible
 People: Rosa, 29, red blazer; Mr. Pike, 55, boss, grey suit, tiny mustache.
 LOOK (plain, no logos): Rosa: glossy dark blowout, sharp red blazer, gold hoops, red nails; at work in an apron over a silk shirt. Mr. Pike: tiny mustache, grey suit too small, loud green tie.
 HOOK: elevator opens, Rosa rolls out a whole taco cart through the office, papers fly everywhere. Mr. Pike: "Rosa! What is THAT?" Rosa: "My two weeks' notice."
 WORK (3 months earlier): cooking at midnight, writing her plan, marking squares at her desk under the table. Coworker: "You're really doing this?" Rosa: "One thing a night." Coworker: "Save me a taco."
 PAYOFF: sunny street, long line at her cart, Mr. Pike is next. Mr. Pike, small: "Two, please." Rosa: "I planned for you. The planner's linked in the bio."
H6 HOME & FAMILY BINDER | kitchen, birthday morning | TITLE IDEA: you forgot it was TODAY
 People: Dad Nate, 42, pink apron; twins Ava and Max, 6, party hats; Mom Kay, 40, yellow dress.
 LOOK (plain, no logos): Nate: round belly, pink apron over a flowered silk shirt; payoff the same shirt with a white blazer. Kay: curly red hair, yellow jumpsuit, big sunglasses on her head. Twins: matching striped overalls.
 HOOK: front door bursts open, twenty kids run in, balloons, a pony looks through the window. Nate, holding one slice of toast: "That's TODAY?" Kay: "You booked the PONY?"
 WORK: he starts the binder, dates, lists on the fridge, twins mark squares. Max: "What's that one?" Nate: "Everything I forgot." Ava: "That's a lot of squares." Nate: "I know, sweetie."
 PAYOFF: next party, everything ready, Nate calmly opens the door one second before the knock; the pony wears a bow. Kay: "Who ARE you?" Nate: "It was on the page. The planner's linked in the bio."
H7 CALM MIND JOURNAL | big meeting room | TITLE IDEA: you said it out loud by accident
 People: Theo, 30, mint sweater; Boss Lin, 48, white suit.
 LOOK (plain, no logos): Theo: shoulder-length black hair, mint knit sweater, silver rings; payoff a mint suit. Boss Lin: white pantsuit, sharp black bob, pearl ear cuff.
 HOOK: packed meeting, Theo slams both hands on the table and shouts: "I can't do this anymore!" Everybody freezes. Boss Lin: "...I asked if you want coffee."
 WORK: writes it all out on a park bench, colors a mood square, walks, phone away. Sister: "What are you writing?" Theo: "Everything I didn't say." Sister: "All of it?" Theo: "I need more pages."
 PAYOFF: same room, same table, everybody tense, coffee spills everywhere, Theo calmly hands over a napkin. Boss Lin: "You okay?" Theo: "I already wrote it down. The planner's linked in the bio."
H8 DAILY HABIT BUILDER | skate park | TITLE IDEA: you told everyone you could do it
 People: Mika, 18, yellow helmet, green overalls; Gus, 19, purple shirt, filming.
 LOOK (plain, no logos): Mika: buzz cut dyed pink, green overalls, yellow helmet, chunky skate shoes. Gus: tall, purple bowling shirt, tiny round glasses.
 HOOK: Mika rolls down a giant ramp yelling "Watch this!", misses, flies into a foam pit, only a shoe sticks out. Gus: "I watched it." Mika, muffled: "Did you film it?"
 WORK: tiny ramp, falls, gets up, bigger ramp, tape on the board, marks squares. Gus: "Again?" Mika: "Ten tries a day." Gus: "That's nine." Mika: "Move."
 PAYOFF: giant ramp at sunset, lands it clean, Gus drops the phone. Gus: "I didn't film it!" Mika: "I marked it. The planner's linked in the bio."
H9 MONEY MASTERY | luxury store | TITLE IDEA: your card said no
 People: Bri, 25, pink coat; Cashier Paul, 35, black vest.
 LOOK (plain, no logos): Bri: long honey curls, fluffy pink coat, white boots, tiny shades; work a plain grey set; payoff a long white coat. Paul: black vest, slick hair, gold name pin without letters.
 HOOK: Bri with a tower of bags, tosses her hair, the machine beeps loud and red, the tower of bags falls in slow motion. Paul, whispers: "It said no." Bri: "Try it louder."
 WORK: cooks at home, sells old shoes to a friend, marks no-spend squares. Friend: "You? Staying in?" Bri: "It's a no-spend square." Friend: "How many?" Bri: "Look at that row!"
 PAYOFF: same store, Bri looks at one bag, smiles, puts it back and walks out like a movie star. Paul: "Nothing today?" Bri: "I could. I just don't need to. The planner's linked in the bio."
H10 FIT & STRONG | soccer field in the rain | TITLE IDEA: you were always picked last
 People: Nico, 16, green shirt; Captain Sol, 17, tall, white shirt.
 LOOK (plain, no logos): Nico: round glasses, curly brown mop, oversized green shirt, mismatched socks; payoff muddy green shirt and a headband. Sol: tall girl, high ponytail, white shirt. The goat: small, wears a tiny scarf.
 HOOK: two captains pick teams, only Nico and a goat are left. Sol points: "...We'll take the goat." The goat walks over. Nico: "Seriously?"
 WORK: dribbling around trash bins, sprints at dawn, the goat chases him, marks squares. Neighbor: "Is that goat training you?" Nico: "He's fast!" Neighbor: "You're getting faster." Nico: "It's on the page."
 PAYOFF: muddy final, Nico runs past everyone and scores, Sol slides in. Sol: "First pick. Every time." Nico: "I want the goat too. The planner's linked in the bio."
H11 BUSINESS BUILDER | red carpet, then a garage | TITLE IDEA: nobody came to your grand opening
 People: Lou, 33, sky blue suit; Grandma Bea, 75, huge hat.
 LOOK (plain, no logos): Lou: big man, sky blue suit, white sneakers, bow tie; Bea: giant feather hat, leopard coat, cane with a shiny top.
 HOOK: Lou cuts a giant ribbon, fireworks, confetti, music stops: empty street, one pigeon. Lou: "...Welcome?" Bea: "Did you tell anyone?"
 WORK: list of people to call, knocking on doors, marks a square per day, fixes the sign. Bea: "How many today?" Lou: "Three people." Bea: "Three's more than a pigeon."
 PAYOFF: same street full of people, Lou can't get through the door, the pigeon wears a tiny bow tie. Bea: "You told them." Lou: "One a day. The planner's linked in the bio."
H12 STUDY & SUCCESS | quiz show stage | TITLE IDEA: you called grandpa for the answer
 People: Kemi, 23, gold blouse; Host Rex, 50, sparkly purple suit; Grandpa Obi on a big screen.
 LOOK (plain, no logos): Kemi: tall curly puff, gold blouse, wide white pants. Rex: purple sequin suit, silver pompadour. Obi: velvet robe, thick glasses, slippers; payoff a tuxedo with the slippers.
 HOOK: spotlight, drums, Host Rex: "Final answer?" Kemi, sweating: "I need to call my grandpa." Screen: Grandpa Obi, asleep, snores loudly. Buzzer.
 WORK: one fact a day, kitchen quizzes with Obi, bus, marking squares. Obi: "What did we learn?" Kemi: "Octopuses have three hearts." Obi: "And?" Kemi: "And you snore."
 PAYOFF: stage again, Kemi answers before Rex finishes, lights explode, Obi jumps up in the crowd. Rex: "How?!" Kemi: "One fact a day. The planner's linked in the bio."
H13 HOME & FAMILY BINDER | airport | TITLE IDEA: you were THAT family at the airport
 People: Mom Jo, 39, blue raincoat; Dad Abe, 41, tiny hat; Lily, 9, backpack shaped like a cloud.
 LOOK (plain, no logos): Jo: bright blue raincoat, messy bun; payoff a matching cream travel set and shades. Abe: tiny hat, loud fruit shirt. Lily: cloud backpack, two puffs, silver boots.
 HOOK: the family runs through the airport, suitcase explodes, socks rain down. Jo: "Who has the passports?!" Everyone looks at each other. Lily: "What's a passport?"
 WORK: one page for papers, packing list, Lily marks squares, practice run around the sofa. Lily: "Passports?" Abe: "Check!" Lily: "Socks?" Jo: "Inside this time!"
 PAYOFF: same airport, calm walk in slow motion, another family runs past in a rain of socks. Lily: "That used to be us." Jo: "Page four, sweetie. The planner's linked in the bio."
H14 CALM MIND JOURNAL | theater stage | TITLE IDEA: you froze in front of 500 people
 People: Ines, 27, violin, midnight blue dress; Teacher Omar, 64, brown corduroy.
 LOOK (plain, no logos): Ines: long dark wavy hair, oversized leather jacket over her dress in the work part; payoff a midnight blue gown with the jacket on her shoulders. Omar: white curls, brown corduroy suit, red scarf. The cat: orange, one white paw.
 HOOK: curtain up, full hall, Ines lifts the bow, one horrible screech, a light falls behind her. Silence. One person claps. Omar in the front row: "That was... a note."
 WORK: writes the fear on a page, breathes on a fire escape, plays for a cat, colors squares. Omar: "Who was the audience?" Ines: "A cat." Omar: "Did he stay?" Ines: "For two songs."
 PAYOFF: same stage, she breathes, plays, whole hall stands, the cat sits in the front row. Omar: "Now that was a song." Ines: "I wrote the scary part down. The planner's linked in the bio."

In the stories below "Pictures" are only ideas for what happens in the work clip; "Clip 2" is the payoff clip. Stories without a WORK CLIP line: write one the same way.

## QUIET SPARE STORIES (only after the HOOK STORIES; give each a big hook first. Old heading: two a day from the top, always two different planners and places; move to Made; write new ones when under 6 are left)
2 FIT & STRONG | apartment stairs, then a park hill | TITLE IDEA: you tracked it instead of quitting
 People: Marcus, 35, big build, orange t-shirt; his daughter Zoe, 8, purple jacket.
 Clip 1: Marcus out of breath halfway up the stairs, Zoe waiting on top. Zoe: "Dad, are you stopping again?" Marcus: "Just today. Tomorrow I'm writing it down."
 Pictures: 10-minute walk in the rain; shoes by the door; marks a square on the fridge page; stretching beside Zoe; carrying groceries up; grid half full; morning walk.
 WORK CLIP: Zoe: "Is that rain?" Marcus: "It's ten minutes. I can do ten." Zoe: "Did you mark it?" Marcus: "You mark it." (walk in the rain, fridge page, stretching together, groceries up the stairs)
 Clip 2: both on top of a park hill at sunset. Zoe: "You didn't stop!" Marcus: "I didn't miss a square. The planner's linked in the bio."
3 STUDY & SUCCESS | back row of a classroom, then a library | TITLE IDEA: you were always the one who forgot
 People: Leo, 17, messy red hair, blue sweater; Ms. Ortiz, 50, teacher, glasses, yellow cardigan.
 Clip 1: empty desk, Ms. Ortiz holds out her hand. Ms. Ortiz: "Leo. The essay was today." Leo, close: "Today? I really thought it was Friday."
 Pictures: writes all due dates on one page; marks a square; library at night; quizzing with a friend; early bus with a book; page nearly full; bag packed by the door.
 WORK CLIP: Friend: "You're in the library? On purpose?" Leo: "Every due date is on one page now." Friend: "Who are you?" Leo: "Quiz me." (writing dates, library, cards with a friend, early bus)
 Clip 2: Leo puts the paper on her desk first. Ms. Ortiz: "You're early." Leo: "I know. I finally wrote it all down. The planner's linked in the bio."
4 HOME & FAMILY BINDER | messy hallway at 7 AM, then the same hallway | TITLE IDEA: every morning used to look like this
 People: Dana, 38, mom, white shirt; Theo, 10, red hoodie; Grandpa Joe, 70, green vest.
 Clip 1: shoes flying, Theo with one shoe. Theo: "Mom, where's my form?" Dana: "Which form?" Grandpa: "Every. Single. Morning."
 Pictures: puts papers in one binder; Theo marks a chore square; lunches the night before; shoes in a row; Grandpa labels a hook with a picture; page nearly full.
 WORK CLIP: Theo: "I did my square!" Dana: "Shoes too?" Theo: "Shoes too." Grandpa: "I labeled the hooks. With drawings." (binder, chore square, lunches at night, shoes in a row)
 Clip 2: calm hallway, everyone ready. Grandpa: "Why is it so quiet?" Dana: "We wrote it down. The planner's linked in the bio."
5 MONEY MASTERY | break room at work, then the car | TITLE IDEA: you finally wrote down where it goes
 People: Andre, 29, warehouse worker, grey work shirt; Kim, 45, coworker, teal jacket.
 Clip 1: Andre looks at a vending machine, then his wallet. Kim: "Payday was two days ago." Andre: "I know. I don't even know where it went."
 Pictures: every receipt on the table; writes in the tracker; coffee made at home; marks a no-spend square; cooks with a friend; grid half full; lunch box in the fridge.
 WORK CLIP: Kim: "You kept every receipt?" Andre: "Every one. That's eleven coffees, Kim." Kim: "Eleven?" Andre: "So now I make it at home." (receipts, tracker, coffee, cooking)
 Clip 2: same break room, Andre opens his lunch box. Kim: "No vending machine?" Andre: "I can finally see where it goes. The planner's linked in the bio."
6 CALM MIND JOURNAL | parked car after work, then a porch | TITLE IDEA: you said "I'm fine" all week
 People: Elena, 31, nurse in plain navy scrubs; her brother Rafa, 27, brown jacket.
 Clip 1: Elena sits still in the parked car, Rafa taps the window. Rafa: "You've been out here twenty minutes." Elena: "I'm fine. I just need a second."
 Pictures: writes a page on the bed; colors one mood square; tea by the window; phone in a drawer; short walk; mood page half colored; lamp off on time.
 WORK CLIP: Rafa on the phone: "What are you doing?" Elena: "Writing one honest sentence." Rafa: "Just one?" Elena: "One a day. Then I color the square." (bed, mood page, tea, short walk)
 Clip 2: porch, both with mugs. Rafa: "How are you, really?" Elena: "Tired. But I can say it now. The planner's linked in the bio."
7 DAILY HABIT BUILDER | bus stop at 6 AM, all seasons | TITLE IDEA: day 1 and day 66 looked the same outside
 People: Owen, 22, mustard hoodie; Mrs. Lee, 68, long red coat, always at the stop.
 Clip 1: cold bus stop, Owen half asleep with a book. Mrs. Lee: "New hobby?" Owen: "One page a day." Mrs. Lee: "We'll see."
 Pictures: rain and umbrella, reading; marks a square; snow; blossoms; grid half full; reading on the bus; grid one short.
 WORK CLIP: Mrs. Lee: "It's raining." Owen: "Still one page." Mrs. Lee: "It's snowing!" Owen: "Still one page." Mrs. Lee: "Read it to me then." (rain, snow, blossoms, marking the square)
 Clip 2: sunny stop, Owen closes the finished book and hands it to her. Mrs. Lee: "You finished it?" Owen: "One square a day. The planner's linked in the bio."
8 BUSINESS BUILDER | garage at night, then a driveway | TITLE IDEA: your first customer was your neighbor
 People: Tariq, 19, fixes bikes, blue cap without a logo; Mr. Hall, 65, neighbor, plaid shirt.
 Clip 1: a bike in pieces, one lamp. Mr. Hall: "You fix bikes now?" Tariq: "I fixed one." Mr. Hall: "One's a start."
 Pictures: writes a to-do page; tightens a wheel; marks a square; hands a bike to a kid; cleans tools; grid half full; opens the garage at sunrise.
 Clip 2: driveway with a row of bikes. Mr. Hall: "All of these came in this week?" Tariq: "I wrote every one down. The planner's linked in the bio."
9 STUDY & SUCCESS | night shift front desk, then a graduation lawn | TITLE IDEA: you studied on your break
 People: Grace, 41, hotel desk clerk, burgundy vest; Ben, 25, coworker, black tie.
 Clip 1: quiet lobby at 2 AM, Grace with a textbook. Ben: "You're going back to school? Now?" Grace: "Fifteen minutes a night. That's my plan."
 Pictures: note cards by the bell; marks a square; bus at dawn; kitchen table study; grid half full; asleep on a book, smiling; grid full.
 Clip 2: green lawn, plain gown, Ben with flowers. Ben: "Fifteen minutes a night?" Grace: "Every square. The planner's linked in the bio."
10 HOME & FAMILY BINDER | dark living room in a storm | TITLE IDEA: the power went out and you were ready
 People: Dad Will, 40, green sweater; Ivy, 7, pajamas with stars.
 Clip 1: lights go out. Ivy: "Dad?" Will: "It's okay. We planned this one." He pulls out the binder.
 Pictures (the days before): flashlight on a shelf; Ivy marks a checklist square; water bottles; blankets in a box; page full; card game by lantern.
 Clip 2: blanket fort with a lantern. Ivy: "Can the power go out again tomorrow?" Will laughs: "It's all in the planner. Linked in the bio."
11 FIT & STRONG | office with a broken elevator | TITLE IDEA: you took the stairs once and wrote it down
 People: Priya, 33, office worker, pink blouse; Greg, 50, coworker, grey suit.
 Clip 1: closed elevator, Greg groans. Greg: "Nine floors? No way." Priya, close: "I'll do two. Then I'll write it down."
 Pictures: hand on the rail; marks a square at her desk; flat shoes; walking lunch; grid half full; water bottle; passing the open elevator.
 Clip 2: elevator open, Priya at the stairs, Greg stops the door. Greg: "It's fixed, you know." Priya: "I know. The planner's linked in the bio."
12 MONEY MASTERY | kitchen table with one jar | TITLE IDEA: you both stopped guessing
 People: Jay, 30, and Tasha, 30, a couple, rust sweater and white tee.
 Clip 1: a pile of envelopes. Tasha: "I thought you paid that one." Jay: "I thought you did." Both look at each other.
 Pictures: sorting envelopes; writing dates on one page; marking a square together; cooking at home; Sunday check with coffee; page nearly full; empty table.
 Clip 2: same table, one plate of pancakes. Tasha: "What's due this week?" Jay: "Already checked. The planner's linked in the bio."
13 CALM MIND JOURNAL | locker room before a swim meet | TITLE IDEA: your head was louder than the crowd
 People: Mia, 16, swim team, plain teal warm-up; Coach Ruth, 55, whistle, white polo.
 Clip 1: Mia on a bench, hands shaking. Coach: "Where are you right now?" Mia: "Everywhere. All at once." Coach: "Write it down."
 Pictures: writing on a bench; early pool alone; colors a mood square; dinner with family; page half colored; breathing on the edge of the pool.
 Clip 2: same bench, crowd outside. Coach: "Where are you now?" Mia, small smile: "Right here. The planner's linked in the bio."
14 DAILY HABIT BUILDER | grandpa's workshop | TITLE IDEA: he tracked everything on the wall
 People: Eli, 14, striped shirt; Grandpa Amos, 78, brown apron.
 Clip 1: a wall full of old paper grids. Eli: "What are all these?" Amos: "Every day I didn't feel like it." Eli: "And you came anyway?"
 Pictures: sanding wood together; Eli marks his first square; sweeping up; wrong cut, both laugh; grid half full; the shape of a small boat; varnish.
 Clip 2: a small wooden boat on a lake. Amos: "So. How many days?" Eli: "I didn't count. I just didn't skip. The planner's linked in the bio."

## Made
Video 05 fixed on Jan 1 with real moving scenes (media/flow/story-05-moving.mp4) and posted. Videos 05 and 06 are both posted.
Video 06 = H1, Money Mastery, orange car crash + Nana (Jan 1). Spec: example-story.json. All moving, Omni 360p + sharpen.py. THIS IS THE STANDARD.
Video 05 = story 1, Business Builder, coffee shop to market stand (Dec 31). Spec: example-story.json. It came out well: copy how it is built.

## Lessons from story 1 (made with stills in the middle: he did not like that)
- Both clips passed the first time with new people and 2 or 3 shots written into one clip prompt.
- Show one picture twice: first the whole picture, then a close-up of the hands or the tablet (zoom 1.8 to 2). That gives a new shot every 1.2 to 2 s from fewer pictures.
- Odd things near a cut (a mug or an extra arm popping in): cut that piece out, use "crop" to go closer, or lay the voice over a picture ("voice").
- Michael can also ask for the videos himself any time ("make my videos"): same steps, right away.

## Lessons from video 06 (Omni works very well)
- Omni talks with good lips and voices, 3 shots per clip, same faces. Lines are spoken fast: 10 s clips need about 20 words; an 8 s clip with 10 words had 2 s of silence at the end.
- Free start picture of the exact moment BEFORE the crash, then "the car slides forward and bumps" = perfect hook.
- Put nothing on top of a head that should also be on the eyes (he got 2 pairs of sunglasses). A mug got fake letters: crop it out or ask for no mug.
- A single bad shot can be redone alone as a 4 s clip (4 credits). Same voice wording = same voice.
- Cast used: Dre (tall, low fade, cream/white leather jacket) and Nana (silver afro, purple tracksuit).
