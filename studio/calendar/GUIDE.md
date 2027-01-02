# CALENDAR HABIT VIDEOS (Michael, Dec 30 2026)
Words: since Jan 1, 2027 9:59 PM every video has one-word captions timed to the voice, see WORDS ON THE SCREEN in STORIES.md. Ignore older "no words" lines here.
**READ STORIES.md FIRST. It is the newest wish (Dec 31, 4:58 PM) and wins over anything different below:** story videos with several people, one planner and one place each. The Flow steps, build, check, sheet and word rules below still apply. The "Next" and "More POV ideas" lists at the bottom are only spare ideas now.
2 videos a day, each 26 to 30 seconds (aim for 28 to 30), with him doing DIFFERENT productive things in each one (Michael, Dec 31 4:37 PM). This replaces the old 16 s + 16 s + 8 s plan. 3D animated look, self-improvement, tracking in every video.
Since Jan 1, 2027 the daily run posts both videos itself on Only 1 Works (YouTube + Instagram), see POSTING in STORIES.md. They still go in the Google Sheet too.

- Google Sheet: 1vr_EuGV1zTFQaxHR3IJtcMw1cx5jA-S5ELN9iFThNMM, tab "Videos" (Date made | Video | Download | Length | YouTube title | Caption | Post on | Posted?)
- Google Drive folder for the mp4s: 1HmK5KWLuPIoa7ugr-T83bXVtJS5ppE-9
- Flow project (his Chrome, chewakamichael@gmail.com): https://flow.google.com/project/b34511fc-7f7e-4333-a1d9-9452bbe04091
- Flow does NOT work in the online/cloud browser: Google answers "unusual activity". Do not try it there.
- Budget: 50 free credits a day, back at 1:17 PM Central. Veo 3.1 Lite 8 s = 10 credits, pictures = 0. Two talking clips per video = 40 credits; the last 10 = one remake, or a third clip (an act in motion) when nothing failed. Never upgrade or pay.

## OLD CHARACTER, DO NOT USE (Michael wants new people every video, see STORIES.md)
Original character: young man about 20, warm brown skin, short dark curly hair, big brown eyes, mustard yellow hoodie, grey sweatpants, white socks.
Reference picture in the project: "Tired young man looking at calen..." (first one made). Never name a film studio or known character in a prompt.

## Flow steps (Claude in Chrome)
1. Prompt chip (bottom right of prompt box) > Image, 9:16, x1. "+" > search the reference > Add to prompt > type picture prompt > Enter (about 30 s).
   Picture 2 uses picture 1 as its reference so the room matches. Open "+" again to see the picture large. Fix anything wrong now, pictures are free.
2. Click the finished picture > Animate > settings chip > model Veo 3.1 - Lite (it opens on Omni 360p, change it), 9:16, 8 s, 10 credits > prompt > arrow.
3. Picture prompts end: "He has exactly two arms and two hands. No text, no numbers, no letters, no logos." Calendar = plain grid of squares, say exactly which have a red X.
   Clip prompts: say what he does, then: speaks in a warm, relaxed young American male voice, natural and honest: "..." (14 to 18 words so it fills 8 s), natural blinking,
   "The calendar stays exactly the same", "no lights or objects appear", "Quiet room sound, no music. No subtitles, no captions, no text on screen, no logos."
4. Get the clips out: open each clip, fetch the <video> src (credentials:'omit') to an ArrayBuffer, push {name:'cal_<YYYYMMDD>_v<1|2>s<1|2>.mp4',type:'video/mp4',buf} to window.__files,
   go back with the in-page arrow (not a reload). Add a fixed button whose onclick does window.__gh=window.open('https://github.com/michaelcurry30/summitly-site/upload/main/media/flow','ghup'+Date.now()),
   click it for real. In the GitHub tab add a message listener (origin https://flow.google.com) that puts the files into input[type=file] with DataTransfer + change.
   postMessage from the Flow tab, wait 10 s, "Commit changes". Then git pull here.

## OLD WAY, DO NOT USE (still pictures; he does not want them)
1. Talking clip 1 (about 7 s): the hook that answers the POV line. 2. Three act shots (2 to 3 s each). 3. Talking clip 2 (about 7 s): the lesson, ends "My planners are linked in the bio." Put 1 or 2 more act shots before or in the middle of it, so there are 4 to 6 acts and 26 to 30 s in total.
- Act shots are free 9:16 pictures with camera movement (build.py "image" clips). Every picture prompt starts "3D animated style. The same young man from the reference, mustard yellow hoodie, ..." and ends "He has exactly two arms and two hands. No text, no numbers, no letters, no logos." Use the reference picture each time.
- Let his voice run over the act shots ("voice" + "mute" in build.py) so there is never more than about 3 s without talking.
- Acts must fit what he is saying and not repeat inside a video or from the video before. Acts to rotate: make the bed, write in a notebook, read, stretch, wash dishes, fold laundry, water plants, pack a bag, cook a simple meal, sweep the floor, tidy the desk, walk in a sunny park, tie shoes, fill a water bottle, put the phone in a drawer, study with a laptop (blank screen), lay out clothes, push-ups, take out the trash, plan tomorrow in a planner, wipe the counter, carry groceries, play guitar practice, paint.
- If Google refuses the talking clips (2 refusals for a video, then stop): finish the video with act shots and lines he already said in older clips in media/flow (that is how 04 was made). Check the lines make sense together, do not use the same old line again within 2 weeks, and tell Michael.
- Made so far with old lines: 04 uses all of 01's lines.

## Lessons from Dec 31 (read before spending credits)
- Never write "movie style" in a prompt: use "3D animated style". Google refused 6 clips ("interests of third-party content providers"); refused clips cost 0 credits. Reword ONCE or use another idea and another picture; after 2 refusals for a video, stop and deliver what passed. Do not keep trying to get past it.
- Pictures that worked: low coffee table at night / morning, sunny hallway with green door, kitchen.
- The search box in the "+" picker finds the reference: "man holding green planner".
- Settings go back to Omni 360p on every clip: set Veo 3.1 - Lite each time.
- If X marks or numbers grow on the calendar, studio/calendar/fix_calendar.py puts the clean first-frame calendar back (needs v.npy, see the top; check the patch corners fit).

## Build and check
- pip install pocketsphinx (--break-system-packages) if missing. python3 check_words.py clip.mp4 "his words" : every word right, and the speech times.
- 4 frames a second contact sheet of each clip, look at every frame: two arms, two hands, same face and clothes, X marks do not change, nothing pops up, no text. Cut the end if he does something odd after talking.
- spec.json + python3 build.py spec.json. Words on screen: NONE (no POV line since Jan 1). "low" sits on his hoodie, "high" at the top; never over his face.
- Look at the finished video again (2 frames a second), check the words again, 26 to 30 s long, under 7.4 MB (set "rate":"1750k" in the spec). Look closely at the first and last frame of every act shot: the POV line must not touch his eyes or mouth (dishes and reading: "high"; bed and stretching: "low").
- Clip fails: remake it with the last 10 credits, or use the act shot plan above. Never deliver one with a mistake.

## Words
Real person talk, short. Never "free", no invented results or numbers, no medical or money promises. Last line always sends to the planners: "My planners are linked in the bio."
Product: all 7 digital planners (Daily Habit Builder, Calm Mind Journal, Business Builder, Home & Family Binder, Fit & Strong, Money Mastery, Study & Success; 356 pages) in one bundle, $19.99, https://changinghabits4good.gumroad.com/l/bsutdd (check the price on the page now and then).
Sheet caption = one normal hook sentence (never "POV") + one-line lesson, blank line, "📒 All 7 of my digital habit planners, $19.99: <link>", blank line, 5 hashtags. Title ends " 📅 #shorts", under 60 characters.
Column I "YouTube tags (copy and paste)": 12 comma-separated tags per video, topic words first (no # signs), always end with calendar habit, 3d animation, digital planner.
Download cell formula: =HYPERLINK("https://drive.google.com/uc?export=download&id=<file id>","⬇ Tap to download")

## Made
01 stop waiting for motivation (bedroom) | 02 missed a day but didn't quit (kitchen) | 03 just 5 minutes (coffee table, night then morning) | short 01 motivation quit on day 3 (sunny hallway), replaced by 04 the same idea at 28 s (hallway; acts: bed, writing, marking the X, reading, stretching, dishes)

## Next (take from the top, move to Made; new place and new acts every video; the two lines are for the 2 talking clips, pick 4 to 6 acts that fit; add more ideas when under 4 are left)
05 TITLE IDEA: you put your phone in another room | couch at night, then couch in the morning | "I didn't need more discipline. I needed my phone in the other room." / "One small change, one more X on the wall. My planners are linked in the bio."
06 TITLE IDEA: you planned tomorrow tonight | bed with lamp, then sunny kitchen table | "Two minutes before bed, I write down three things for tomorrow. Just three." / "So when I wake up I'm not guessing. My planners are linked in the bio."
07 TITLE IDEA: you did it tired | gym bag by the door on a rainy evening, then bathroom mirror morning | "I was tired. I went anyway, and I did half. Half still gets an X." / "Showing up tired is the whole trick. My planners are linked in the bio."
08 TITLE IDEA: you stopped starting over on Monday | messy desk on a grey day, then tidy desk in sun | "Every time I slipped I'd say, I'll restart Monday. I've had a lot of Mondays." / "Now I restart the same day. That's it. My planners are linked in the bio."
09 TITLE IDEA: day 30 looked different | balcony at sunset, then room with full calendar | "Thirty days ago I almost didn't bother drawing the first one." / "Now I just don't want an empty square. My planners are linked in the bio."
10 TITLE IDEA: you picked one habit, not ten | whiteboard full of blank notes, then one calendar | "I used to try changing everything at once. It lasted about four days." / "So I picked one thing and one calendar. My planners are linked in the bio."

## More POV ideas (one line each; write a second line and pick acts to make a 30 s video)
S1 TITLE IDEA: it's 10 pm and you almost forgot | hallway calendar at night, marks today's square | "Almost forgot. Ten minutes still counts. My planners are linked in the bio."
S2 TITLE IDEA: your only goal is one X | sunny desk, calendar on the wall | "I'm not chasing perfect. Just one X today. My planners are linked in the bio."
S3 TITLE IDEA: you don't feel like it | rainy window, calendar beside it | "Don't feel like it? Me neither. Do two minutes. My planners are linked in the bio."
S4 TITLE IDEA: the row is getting longer | morning kitchen, a full week of X marks | "Seven days. Nothing fancy. I just kept showing up. My planners are linked in the bio."
S5 TITLE IDEA: new month, clean page | living room, empty calendar being hung up | "New page. Same guy. One square at a time. My planners are linked in the bio."
S6 TITLE IDEA: you were about to skip | shoes by the door at dusk | "I was about to skip. Then I saw the row. My planners are linked in the bio."
