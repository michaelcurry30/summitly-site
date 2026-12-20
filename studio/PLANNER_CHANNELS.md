# PLANNER CHANNELS (restored 2026-12-13) — 3 videos a day on each of 3 channels

Michael (2026-12-13) went back to the habit-planner setup: Gumroad store https://changinghabits4good.gumroad.com
(store name "Changing Habits Planners": 7 planners at $2.99, duos $4.99, Fresh Start Trio $7.99, Habit & Life Bundle $11.99,
Ultimate Bundle $12.99). Posts at 09:00, 16:00 and 21:00 America/Chicago on every channel. This file overrides
CTA.md / BIBLE.md / WHATIF.md / SATISFY.md / BHC.md / NEONDROP.md for these 3 channels.

| channel | Metricool blogId | YouTube | Instagram | format |
|---|---|---|---|---|
| Animated Stick Habit | 7993679 | "Animated Stick Habit" @animatedstickhabit (UCP9jaAyuVRZD-7T7ZldKXVA) | animatedstickhabit | FOURPANEL_BIBLE.md (neon four-panel, Michael wants it to KEEP this look) |
| Only 1 Works (YouTube only) | 8097005 (YouTube provider ONLY) | "Only 1 Works" @only1works.habits (UCXL4qy2pJKIHhdmuB6DEZiQ, 48 subs) | (none: 8097005 IG is Daily Discipline) | FOURPANEL_BIBLE.md, made by the Animated Stick Habit task |
| Daily Discipline (Instagram only) | 8097005 (Instagram provider ONLY) | NOT on YouTube (Michael 2026-12-19) | dailydiscipline.daily (ex rep_atlas/zevraathletics) | VS_BIBLE.md GLOW: Motivation vs Discipline series |
| One Habit Away | 7858926 | "One Habit Away" @onehabitaway.habits (UCc11X5RnLJFjK3pGdEoBBeg, ex ZEVRA Training) | onehabitaway.habits (ex cozywrapshop) | VS_BIBLE.md STICK: white stick X vs Y |

2026-12-19: Michael chose his 3 BIGGEST accounts. CozyWrap videos are STOPPED (task disabled). Quiet Progress (7996103),
Habit Dojo (8048779, its YouTube still shows "Daily Discipline" until a rename is allowed ~Dec 27) get NO posts now.

## Honesty: there is NO free product in the store right now
Never say "free" (no "free habit tracker", "free tracker in bio"). Use one of these CTAs (rotate):
- "📒 HABIT TRACKER · LINK IN BIO"
- "📒 START TONIGHT · TRACKER IN BIO"
- "📒 DAY ONE STARTS NOW · LINK IN BIO"
- "📒 SMALL STEPS ADD UP · TRACKER IN BIO"
- "📒 GO GET YOUR PLANNER · LINK IN BIO"
Quiet Progress cta (lowercase style): "habit tracker · link in bio" / "small steps add up · tracker in bio" / "start tonight · tracker in bio".
Quiet Progress watermark: false. Override any queue spec whose cta contains "free".

## Captions
Line 1 hook + emoji, line 2 the lesson, line 3: `📒 <short verb phrase tied to the topic> with my digital habit planners → link in bio`
(topic → product table in CTA.md still applies for the first comment), then 4–5 hashtags.
YouTube: title "<hook> #shorts" (< 60 chars), description = caption with "→ https://changinghabits4good.gumroad.com" in place of "→ link in bio",
type short, privacy public, madeForKids false, isAiGeneratedContent false (animation, no realistic people), category EDUCATION.
Instagram: REEL, showReelOnFeed true. First comment: `📒 <one line> with the <Product> (digital planner, instant download): <product link>`.

## Posting
Media URL: https://raw.githubusercontent.com/michaelcurry30/summitly-site/<commit sha>/media/<file>.mp4 (commit + push first).
Before posting, call getBrandSettings and post only to the networks that brand has connected (on 2026-12-13: 7993679 IG+YT,
8048779 IG only, 7996103 none). If a brand has nothing connected, still make and commit the video, skip posting,
and say so in the final message.
