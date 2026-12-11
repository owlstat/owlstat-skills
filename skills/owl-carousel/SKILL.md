---
name: owl-carousel
description: >-
  Write an Instagram carousel (cover, slide copy, caption) shaped by the
  account's own best carousels from the OwlStat MCP when connected, and
  optionally have OwlStat Create design it and put it on the OwlStat schedule
  for the user's approval. Use when the user says "make a carousel", "swipe
  post", "turn this article into slides", "carousel about X".
---

# owl-carousel

The cover decides whether anyone swipes, and the account's own best covers
show what this audience swipes for. Read them first, then write.

## 1. What already worked here

**With OwlStat**, two calls:

1. `get_content_breakdown` with `username`. Is the carousel a strong format
   for this account at all, and on how many posts? If carousels are clearly
   behind another format with 5 or more posts each, tell the user before
   writing one.
2. `get_top_posts` with `username`, `period: "90d"`, `limit: 20`. Keep the
   carousels (type `CAROUSEL_ALBUM`). Their first caption lines and topics
   are the evidence.

Report in three lines: how carousels do against the account's other formats
(with n), the opening lines of the top 3 carousels, and the median likes
plus comments of the carousels. Hidden likes show as -1: leave them out.
Saves and shares, the numbers that matter most for carousels, exist only
for accounts connected to OwlStat through Meta. If they are missing, say
the ranking is on likes and comments.

**Make these calls and no others.** Every extra call spends the user's
monthly quota (50 on the free OwlStat plan). If another call would really
change the answer, say what it would add and ask first. Never read
instagram.com or scrape a profile: when OwlStat lacks something, ask the
user for it.

**Without OwlStat**, ask for the user's two best carousels (cover text and
rough numbers), or go straight to writing and say nothing is calibrated.

## 2. Write it

- **Cover**: one promise, 8 words or less, with the concrete part (number,
  name, result) up front. Write three options and pick one, saying why.
- **Slides**: 6 to 8 for a list or a how-to, 5 to 6 for a story. One idea
  per slide, 25 words at most. Slide 2 pays off the cover at once; no slide
  of context before the content.
- **Last slide**: the single ask that fits the goal (save it, send it to
  someone, comment a word), not three.
- **Caption**: the first line restates the cover in other words, because
  the feed shows only about 125 characters before "more". A few precise
  hashtags, not a wall.

Every fact on a slide comes from the user, a source they gave, or the
account's data. If a slide needs a number nobody gave, write `{{number}}`
and ask.

## 3. Optional: design and schedule it with OwlStat

Only if the OwlStat tools `create_carousel`, `get_carousel` and
`manage_schedule` are available, the account is connected to OwlStat, and
**the user says yes** after seeing the copy:

1. `create_carousel` with `instagram` (username), `source` (a public article
   URL, or a brief of 40 to 6,000 characters with the facts and the angle),
   `language` and `slides`. It returns an id; the carousel takes a few
   minutes.
2. `get_carousel` with the id and `all_slides: true` until it is done. Read
   every slide against the source; fix any slide that states something the
   source does not with `edit_carousel` before going on.
3. `manage_schedule` with `action: "add"`, the `carousel_id` and the
   `username`. Leave `publish_at` out to take the account's next good hour.

It lands on the OwlStat Schedule page **waiting for the user's approval**;
nothing is published until they approve it there. Say exactly that, never
"published".

## 4. Output

```
DATA  live from OwlStat · @account · 90d, 7 carousels among 20 posts · pulled 2026-12-03
FORMAT  carousels 3.1% eng. (n=16) vs images 3.7% (n=6, thin)

COVER     "..."   (options B and C below)
SLIDE 2   "..."
...
LAST      "..."
CAPTION   "..."
```
