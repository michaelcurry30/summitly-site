# PLANNER CHANNELS (restored 2026-12-13) — 3 videos a day on each of 3 channels

Michael (2026-12-13) went back to the habit-planner setup: Gumroad store https://changinghabits4good.gumroad.com
(store name "Changing Habits Planners"; since 2026-12-20 the ONLY product for sale is the Ultimate Bundle, all 7 planners, $14.99:
https://changinghabits4good.gumroad.com/l/bsutdd; see CTA.md). Posts at 09:00, 16:00 and 21:00 America/Chicago on every channel. This file overrides
CTA.md / BIBLE.md / WHATIF.md / SATISFY.md / BHC.md / NEONDROP.md for these 3 channels.

| channel | Metricool blogId | YouTube | Instagram | format |
|---|---|---|---|---|
| Animated Stick Habit | 7993679 | "Animated Stick Habit" @animatedstickhabit (UCP9jaAyuVRZD-7T7ZldKXVA) | animatedstickhabit | FOURPANEL_BIBLE.md (neon four-panel, Michael wants it to KEEP this look) |
| Quiet Progress (was Only 1 Works) | 8097005 (Instagram + YouTube, ONE post, same video) | UCXL4qy2pJKIHhdmuB6DEZiQ (48 subs; rename to "Quiet Progress" after ~Jan 2, name-change limit) | only1works.habits (rename to Quiet Progress after ~Jan 2) | QUIET_BIBLE.md glowing purple metaphors, watermark @quietprogress, pfp media/pfp2/quietprogress-pfp.png (Michael 2026-12-20) |
| One Habit Away | 7858926 | "One Habit Away" @onehabitaway.habits (UCc11X5RnLJFjK3pGdEoBBeg, ex ZEVRA Training) | onehabitaway.habits (ex cozywrapshop) | VS_BIBLE.md STICK: white stick X vs Y |

2026-12-19: Michael chose his 3 BIGGEST accounts. CozyWrap videos are STOPPED (task disabled). Habit Dojo (8048779) gets NO posts.
2026-12-20 19:57 Michael: "i dont want anything on youtube posting to quietprogress": the original Quiet Progress YouTube (7996103,
@quietprogress.habits) gets NO videos. Quiet Progress videos go only to 8097005 (IG only1works.habits + YT UCXL4qy2). 7996103 is used ONLY for Pinterest.

## Pinterest (connected 2026-12-20 on brand 7996103: account summitly_1, profile name "Quiet Progress | Habit Tracker & Digital Planners")
2 pins a day (11:00 and 20:00 America/Chicago). Make them with studio/pinmaker/make_qpin.py from a spec like studio/pinmaker/qpins.json
(1000x1500, glowing purple, product + real Gumroad price in the footer, never "free"). Each pin: SEO pin title (keyword first, < 100 chars),
2-3 sentence keyword description + 5 hashtags, pinLink = https://changinghabits4good.gumroad.com/l/bsutdd (the only product), footer "Ultimate Bundle · 7 planners · $14.99", board = Habit Trackers /
Break Bad Habits / Productivity & Focus Tips / Budget & Money Planners / Printable Planners. Posted with createScheduledPost on 7996103,
providers [pinterest], pinterestData {boardId: board name, pinTitle, pinLink, pinNewFormat true, isAiGenerated false}.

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


Rule (Michael 2026-12-19): every channel posts the SAME video to its Instagram and its YouTube at the same time. Daily Discipline / Motivation vs Discipline is stopped.
