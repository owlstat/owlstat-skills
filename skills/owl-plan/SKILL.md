---
name: owl-plan
description: >-
  Plan next week on Instagram from the account's own numbers: how many posts,
  which formats, which days and hours, and one angle per slot. Uses the
  OwlStat MCP for posting times, format performance and recent winners when
  connected, otherwise asks the user. Use when the user says "plan my week",
  "what should I post", "content calendar", "when should I post", or "how
  often should I post".
---

# owl-plan

A plan is a bet on what worked before, repeated with one change. Generic
advice ("post Reels at 6pm") is what this skill replaces with the account's
own history, and where that history is too thin to say anything, the plan
says so instead of filling the gap with folklore.

## 1. Get the data

**With OwlStat**, three calls:

1. `get_best_posting_times` with `username`. Slots with average engagement
   and the number of posts behind each one.
2. `get_content_breakdown` with `username`. Engagement per format and how
   much of the feed each format is.
3. `get_top_posts` with `username`, `period: "30d"`, `limit: 30`. What
   landed recently, which is where the angles come from.

If the user ran `owl-audit` in this conversation, reuse its findings and skip
call 3.

**Make these calls and no others.** Every extra call spends the user's
monthly quota (50 on the free OwlStat plan). If another call would really
change the answer, say what it would add and ask first. Never read
instagram.com or scrape a profile: when OwlStat lacks something, ask the
user for it.

Reading the numbers: hidden likes show as -1 (leave them out); views of 0
or N/A were not collected (not zero); reach, saves and shares exist only
for accounts connected to OwlStat through Meta, and for any other account
the "Reach" line in `get_top_posts` is the view count, so call it views.

**Without OwlStat**, ask for: how often they post now, which format got the
most interactions in the last month, when their three best recent posts went
out, and what they sell or want to be known for.

Either way, ask once what actually happened this week (a launch, a customer,
a number, a mistake, a new product). Posts with an angle come from there; a
plan without it is a list of topics.

## 2. Decide when

- **A slot backed by one post is an anecdote.** Use a slot only if it has at
  least 3 posts behind it. If none does, say "your history is too thin to
  pick hours" and choose by audience: consumer accounts in the evening of the
  audience's time zone, business accounts early morning or lunch.
- The posting-times tool does not label its time zone. Before naming an
  hour, check one post whose time the user knows, or say the hours are as
  OwlStat reports them.
- Keep the days the account already posts on unless the data says
  otherwise. A schedule the user keeps beats a better one they drop.

## 3. Decide what

- **Volume**: start from what they actually post per week now (count it in
  the data) and add at most one post. Doubling the frequency is the plan
  people abandon by Thursday.
- **Formats**: weight toward the format with the best engagement, but only
  if it has at least 5 posts behind it. A format with 2 posts is a test slot,
  not a winner. Say which is which.
- **Angles**: each slot gets one concrete angle, taken from this week's
  events or from a recent outlier. A recurring series that already worked
  (same opening, same structure) gets a slot every week.
- One slot per week is a test: a format, topic or hook the account has not
  tried, with what you will measure next week to judge it.

## 4. Output

```
DATA  live from OwlStat · @account · pulled 2026-12-03 · 22 posts, 30d

WEEK OF DEC 7
  Mon 13:00  REEL      series "One shop, one dish": the new one   <- 3 of the top 5 last month
  Wed 19:00  CAROUSEL  the 3 most ordered this week, with prices
  Fri 13:00  REEL      TEST: behind the counter at 7am, face on camera
                       measure: interactions vs the 30d median (212)

WHY THESE SLOTS
  Mon 13:00 and Fri 13:00: 4 and 3 posts behind them, best average engagement.
  Wed 19:00: no data, chosen for a consumer audience.

NOT DECIDED BY DATA
  Anything the history was too thin for, one line each.
```

Hand each slot to `owl-reel` or `owl-carousel` to write it. Nothing here
posts or schedules anything.
