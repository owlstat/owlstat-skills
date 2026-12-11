---
name: owl-reel
description: >-
  Write an Instagram Reel (three opening lines, the script, on-screen text
  and a timed shot list) built on what already worked on this account, using
  the account's own top reels from the OwlStat MCP when connected. Use when
  the user says "write a reel", "reel script", "hook for this video", "turn
  this into a reel", or brings an idea and wants it shot-ready.
---

# owl-reel

Hook formulas from the internet are averages of other people's audiences.
This account's best reels already show what its audience stops for. Start
there, then write.

## 1. What already worked here

**With OwlStat**, one call: `get_reels_analytics` with `username`,
`limit: 30`, `sort: "recent"`, then rank those 30 yourself by likes plus
comments. Do not use `sort: "most_engaging"`: it ranks the account's whole
history, and an account's hits from two years ago say little about what its
audience stops for now. If the user ran `owl-audit` in this conversation,
reuse that instead and spend no call.

**Make these calls and no others.** Every extra call spends the user's
monthly quota (50 on the free OwlStat plan). If another call would really
change the answer, say what it would add and ask first. Never read
instagram.com or scrape a profile: when OwlStat lacks something, ask the
user for it.

From the top reels, pull three things and show them to the user in three
lines:

- **Opening lines that worked**: the first caption line of the top 5. For
  reels it is the closest the data gets to the spoken hook. Say that it is a
  proxy.
- **What they are about**: topic, series, who is on camera.
- **Baseline**: median likes plus comments, and median views over the reels
  that have views. Views of 0 or N/A are not collected, not zero; hidden
  likes show as -1. Leave both out.

**Without OwlStat**, ask for the user's 3 best and 3 worst recent reels (the
first line and the rough numbers). If they have none yet, say the hooks
below are untested against their audience.

## 2. The idea

Ask for the one thing the reel is about, if it is not clear: what happened,
what changed, what the viewer gets. One reel, one idea. If the user brings
three, write the strongest and list the other two as next reels.

## 3. Three opening lines

Write three, each a different approach, and each said out loud in under 3
seconds (about 8 words):

1. **Like the winners**: same structure as the account's best opening line,
   new content.
2. **The concrete one**: leads with a number, a price, a place or a name.
3. **The tension one**: a claim the viewer half disagrees with, or a cost
   someone paid.

Grade each in one line on three checks, pass or fail, with the reason:
concrete (does a noun or number do the work?), front-loaded (is the point in
the first 4 words?), earned (does the rest of the reel pay it off?). Pick
one and say why.

Kill on sight: greetings, "in this video", "did you know", "stop
scrolling", and any line that would fit any account in the niche.

## 4. The script

- Total length: match the account's own best performers if the data shows
  their length; otherwise aim under 30 seconds.
- Spoken script line by line, at about 2.5 words per second, with a running
  timecode.
- A visual change at least every 3 seconds. Mark each change.
- On-screen text for the first frame: the hook in 6 words or less, readable
  without sound.
- One ask at the end, or none. The last line should make a second watch
  make sense (it answers or repeats the first).

## 5. Output

```
DATA  live from OwlStat · @account · last 30 reels · pulled 2026-12-03
BASE  median 245 interactions · median views 6.0K (8 reels with views)
WHAT WORKS HERE  series "One shop, one dish" (3 of top 5) · owner on camera

HOOKS
  A  "..."   concrete PASS · front-loaded PASS · earned PASS   <- pick
  B  "..."   concrete PASS · front-loaded FAIL (point at word 7)
  C  "..."   ...

SCRIPT  ~24s
  0:00  [close-up, product]       "..."        TEXT: "..."
  0:03  [cut: hands at work]      "..."
  ...
CAPTION FIRST LINE  "..."  (the feed shows about 125 characters)
MEASURE  next week, against the 245 median
```

Never invent a number, a result or a customer for the script. If the reel
needs a fact the user has not given, write `{{fact}}` and ask.
