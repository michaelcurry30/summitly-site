# STORY VIDEOS (Michael, Dec 31 2026, 4:58 PM) - this is the style from now on
He sent an example he likes: a 40 s 3D animated mini movie in a school gym. What makes it work (use the way it is told, never its people, story, lines or gym):
- Starts in the middle of a problem, on a close-up of a face. No hello, no explaining.
- Two or three people who talk to each other. Short lines, 2 to 6 words. Somebody doubts the hero.
- A new picture every 1.5 to 2 seconds: close face, over the shoulder, wide room, hands.
- Then the work, day after day. Then the same place again, and the one who doubted sees the change.
- Warm window light, real rooms with depth.
His words: "more intresting when it comes to tracking in all the planners ... different places work and everything".
So every video: one planner, one place, one small story, and the TRACKING is what changes things.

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
python3 sharpen.py clip.mp4 clip_hd.mp4 for each clip (about 1.3 s per frame, so 13 minutes a video; run it in the background and wait for it), then build.py with only "file" clips, "rate":"2000k", "music":0.22. Check quiet spots on voice.wav: none over 0.6 s, 1 s at the very end.

## JAN 1 ONLY
Video A = fix number 05 (coffee shop to bakery stand): its first and last clips are good (media/flow/st1_20261231_c1.mp4 use 0.2 to 5.25 s with the crop from example-story.json, and c2.mp4 use 0 to 1.45 and 4.36 to 7.25). Make only the middle with Omni: 10 s from st1_woman_kneading_dough_in_kitchen.webp (in the Flow project as "Woman kneading dough in kitchen"), shots: kneading at night, marking a square on the bus, icing cupcakes, carrying boxes; Sam: "You look tired, kid." Nia: "I am tired. I'm still marking it." Sam: "What if nobody buys it?" Nia: "Then I'll bake a better one." The line "One square at a time" (c2, 2.5 to 4.3) needs moving pictures too: use the wide shot 1.45 to 2.9 slowed a little or leave the line out. Put the new file in the 05 row of the Sheet (new link, new length, date stays) and call it the moving version. 10 credits.
Video B = the next story, 25 credits. The 15 left are for remakes.
Then delete this JAN 1 part.

## Tracker look
The planners are digital (tablet or printed). Show a tablet or a page with a plain grid of empty squares and simple check marks. Never letters or numbers. Say exactly how many are marked. The same tablet or page in every shot of a story.

## People
New original people for each story, made up by us: different ages, looks and clothes, one clear clothing color each. "3D animated style". Make one picture with everybody in it first and use it as the reference for all the others. Never a known character, studio, brand, team or real person, and never the people from his example.
Google refuses a clip: reword once or change the scene; after 2 refusals for a video stop, and finish it with pictures plus the lines that worked, or move to the next story.

## Rules that stay
Only the "POV: ..." line on screen, the whole time, never on a face, no word captions. No promised results: nobody gets rich, loses weight, gets cured or gets a number. The win is showing up, knowing where things are, or somebody noticing. Real person talk.

In the stories below "Pictures" are only ideas for what happens in the work clip; "Clip 2" is the payoff clip. Stories without a WORK CLIP line: write one the same way.

## Stories (two a day from the top, always two different planners and places; move to Made; write new ones when under 6 are left)
2 FIT & STRONG | apartment stairs, then a park hill | POV: you tracked it instead of quitting
 People: Marcus, 35, big build, orange t-shirt; his daughter Zoe, 8, purple jacket.
 Clip 1: Marcus out of breath halfway up the stairs, Zoe waiting on top. Zoe: "Dad, are you stopping again?" Marcus: "Just today. Tomorrow I'm writing it down."
 Pictures: 10-minute walk in the rain; shoes by the door; marks a square on the fridge page; stretching beside Zoe; carrying groceries up; grid half full; morning walk.
 WORK CLIP: Zoe: "Is that rain?" Marcus: "It's ten minutes. I can do ten." Zoe: "Did you mark it?" Marcus: "You mark it." (walk in the rain, fridge page, stretching together, groceries up the stairs)
 Clip 2: both on top of a park hill at sunset. Zoe: "You didn't stop!" Marcus: "I didn't miss a square. The planner's linked in the bio."
3 STUDY & SUCCESS | back row of a classroom, then a library | POV: you were always the one who forgot
 People: Leo, 17, messy red hair, blue sweater; Ms. Ortiz, 50, teacher, glasses, yellow cardigan.
 Clip 1: empty desk, Ms. Ortiz holds out her hand. Ms. Ortiz: "Leo. The essay was today." Leo, close: "Today? I really thought it was Friday."
 Pictures: writes all due dates on one page; marks a square; library at night; quizzing with a friend; early bus with a book; page nearly full; bag packed by the door.
 WORK CLIP: Friend: "You're in the library? On purpose?" Leo: "Every due date is on one page now." Friend: "Who are you?" Leo: "Quiz me." (writing dates, library, cards with a friend, early bus)
 Clip 2: Leo puts the paper on her desk first. Ms. Ortiz: "You're early." Leo: "I know. I finally wrote it all down. The planner's linked in the bio."
4 HOME & FAMILY BINDER | messy hallway at 7 AM, then the same hallway | POV: every morning used to look like this
 People: Dana, 38, mom, white shirt; Theo, 10, red hoodie; Grandpa Joe, 70, green vest.
 Clip 1: shoes flying, Theo with one shoe. Theo: "Mom, where's my form?" Dana: "Which form?" Grandpa: "Every. Single. Morning."
 Pictures: puts papers in one binder; Theo marks a chore square; lunches the night before; shoes in a row; Grandpa labels a hook with a picture; page nearly full.
 WORK CLIP: Theo: "I did my square!" Dana: "Shoes too?" Theo: "Shoes too." Grandpa: "I labeled the hooks. With drawings." (binder, chore square, lunches at night, shoes in a row)
 Clip 2: calm hallway, everyone ready. Grandpa: "Why is it so quiet?" Dana: "We wrote it down. The planner's linked in the bio."
5 MONEY MASTERY | break room at work, then the car | POV: you finally wrote down where it goes
 People: Andre, 29, warehouse worker, grey work shirt; Kim, 45, coworker, teal jacket.
 Clip 1: Andre looks at a vending machine, then his wallet. Kim: "Payday was two days ago." Andre: "I know. I don't even know where it went."
 Pictures: every receipt on the table; writes in the tracker; coffee made at home; marks a no-spend square; cooks with a friend; grid half full; lunch box in the fridge.
 WORK CLIP: Kim: "You kept every receipt?" Andre: "Every one. That's eleven coffees, Kim." Kim: "Eleven?" Andre: "So now I make it at home." (receipts, tracker, coffee, cooking)
 Clip 2: same break room, Andre opens his lunch box. Kim: "No vending machine?" Andre: "I can finally see where it goes. The planner's linked in the bio."
6 CALM MIND JOURNAL | parked car after work, then a porch | POV: you said "I'm fine" all week
 People: Elena, 31, nurse in plain navy scrubs; her brother Rafa, 27, brown jacket.
 Clip 1: Elena sits still in the parked car, Rafa taps the window. Rafa: "You've been out here twenty minutes." Elena: "I'm fine. I just need a second."
 Pictures: writes a page on the bed; colors one mood square; tea by the window; phone in a drawer; short walk; mood page half colored; lamp off on time.
 WORK CLIP: Rafa on the phone: "What are you doing?" Elena: "Writing one honest sentence." Rafa: "Just one?" Elena: "One a day. Then I color the square." (bed, mood page, tea, short walk)
 Clip 2: porch, both with mugs. Rafa: "How are you, really?" Elena: "Tired. But I can say it now. The planner's linked in the bio."
7 DAILY HABIT BUILDER | bus stop at 6 AM, all seasons | POV: day 1 and day 66 looked the same outside
 People: Owen, 22, mustard hoodie; Mrs. Lee, 68, long red coat, always at the stop.
 Clip 1: cold bus stop, Owen half asleep with a book. Mrs. Lee: "New hobby?" Owen: "One page a day." Mrs. Lee: "We'll see."
 Pictures: rain and umbrella, reading; marks a square; snow; blossoms; grid half full; reading on the bus; grid one short.
 WORK CLIP: Mrs. Lee: "It's raining." Owen: "Still one page." Mrs. Lee: "It's snowing!" Owen: "Still one page." Mrs. Lee: "Read it to me then." (rain, snow, blossoms, marking the square)
 Clip 2: sunny stop, Owen closes the finished book and hands it to her. Mrs. Lee: "You finished it?" Owen: "One square a day. The planner's linked in the bio."
8 BUSINESS BUILDER | garage at night, then a driveway | POV: your first customer was your neighbor
 People: Tariq, 19, fixes bikes, blue cap without a logo; Mr. Hall, 65, neighbor, plaid shirt.
 Clip 1: a bike in pieces, one lamp. Mr. Hall: "You fix bikes now?" Tariq: "I fixed one." Mr. Hall: "One's a start."
 Pictures: writes a to-do page; tightens a wheel; marks a square; hands a bike to a kid; cleans tools; grid half full; opens the garage at sunrise.
 Clip 2: driveway with a row of bikes. Mr. Hall: "All of these came in this week?" Tariq: "I wrote every one down. The planner's linked in the bio."
9 STUDY & SUCCESS | night shift front desk, then a graduation lawn | POV: you studied on your break
 People: Grace, 41, hotel desk clerk, burgundy vest; Ben, 25, coworker, black tie.
 Clip 1: quiet lobby at 2 AM, Grace with a textbook. Ben: "You're going back to school? Now?" Grace: "Fifteen minutes a night. That's my plan."
 Pictures: note cards by the bell; marks a square; bus at dawn; kitchen table study; grid half full; asleep on a book, smiling; grid full.
 Clip 2: green lawn, plain gown, Ben with flowers. Ben: "Fifteen minutes a night?" Grace: "Every square. The planner's linked in the bio."
10 HOME & FAMILY BINDER | dark living room in a storm | POV: the power went out and you were ready
 People: Dad Will, 40, green sweater; Ivy, 7, pajamas with stars.
 Clip 1: lights go out. Ivy: "Dad?" Will: "It's okay. We planned this one." He pulls out the binder.
 Pictures (the days before): flashlight on a shelf; Ivy marks a checklist square; water bottles; blankets in a box; page full; card game by lantern.
 Clip 2: blanket fort with a lantern. Ivy: "Can the power go out again tomorrow?" Will laughs: "It's all in the planner. Linked in the bio."
11 FIT & STRONG | office with a broken elevator | POV: you took the stairs once and wrote it down
 People: Priya, 33, office worker, pink blouse; Greg, 50, coworker, grey suit.
 Clip 1: closed elevator, Greg groans. Greg: "Nine floors? No way." Priya, close: "I'll do two. Then I'll write it down."
 Pictures: hand on the rail; marks a square at her desk; flat shoes; walking lunch; grid half full; water bottle; passing the open elevator.
 Clip 2: elevator open, Priya at the stairs, Greg stops the door. Greg: "It's fixed, you know." Priya: "I know. The planner's linked in the bio."
12 MONEY MASTERY | kitchen table with one jar | POV: you both stopped guessing
 People: Jay, 30, and Tasha, 30, a couple, rust sweater and white tee.
 Clip 1: a pile of envelopes. Tasha: "I thought you paid that one." Jay: "I thought you did." Both look at each other.
 Pictures: sorting envelopes; writing dates on one page; marking a square together; cooking at home; Sunday check with coffee; page nearly full; empty table.
 Clip 2: same table, one plate of pancakes. Tasha: "What's due this week?" Jay: "Already checked. The planner's linked in the bio."
13 CALM MIND JOURNAL | locker room before a swim meet | POV: your head was louder than the crowd
 People: Mia, 16, swim team, plain teal warm-up; Coach Ruth, 55, whistle, white polo.
 Clip 1: Mia on a bench, hands shaking. Coach: "Where are you right now?" Mia: "Everywhere. All at once." Coach: "Write it down."
 Pictures: writing on a bench; early pool alone; colors a mood square; dinner with family; page half colored; breathing on the edge of the pool.
 Clip 2: same bench, crowd outside. Coach: "Where are you now?" Mia, small smile: "Right here. The planner's linked in the bio."
14 DAILY HABIT BUILDER | grandpa's workshop | POV: he tracked everything on the wall
 People: Eli, 14, striped shirt; Grandpa Amos, 78, brown apron.
 Clip 1: a wall full of old paper grids. Eli: "What are all these?" Amos: "Every day I didn't feel like it." Eli: "And you came anyway?"
 Pictures: sanding wood together; Eli marks his first square; sweeping up; wrong cut, both laugh; grid half full; the shape of a small boat; varnish.
 Clip 2: a small wooden boat on a lake. Amos: "So. How many days?" Eli: "I didn't count. I just didn't skip. The planner's linked in the bio."

## Made
Video 05 = story 1, Business Builder, coffee shop to market stand (Dec 31). Spec: example-story.json. It came out well: copy how it is built.

## Lessons from story 1 (made with stills in the middle: he did not like that)
- Both clips passed the first time with new people and 2 or 3 shots written into one clip prompt.
- Show one picture twice: first the whole picture, then a close-up of the hands or the tablet (zoom 1.8 to 2). That gives a new shot every 1.2 to 2 s from fewer pictures.
- Odd things near a cut (a mug or an extra arm popping in): cut that piece out, use "crop" to go closer, or lay the voice over a picture ("voice").
- Check the POV line on close-up faces: a big face gets "low".
- Michael can also ask for the videos himself any time ("make my videos"): same steps, right away.
