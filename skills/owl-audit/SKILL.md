---
name: owl-audit
description: >-
  Audit an Instagram account's recent posts against its own median: which
  posts were real outliers, which formats and topics carry the account, what
  to stop making. Pulls the numbers from the OwlStat MCP when it is connected,
  otherwise works from data the user pastes. Use when the user asks "what's
  working on my Instagram", "audit my posts", "why did this flop", "read my
  analytics", or names an account and wants a post-mortem.
---

# owl-audit

A post is good or bad only against the same account on a normal day. 400
likes is a flop for one account and a record for another, so every number in
this audit is a multiple of the account's own median.

## 1. Get the data

**With OwlStat** (tools named `get_top_posts`, `get_reels_analytics`,
`get_content_breakdown`; the prefix depends on the client). Three calls, in
this order:

1. `get_top_posts` with `username`, `period: "90d"`, `limit: 50`. Feed posts
   and reels together, with likes, comments and format.
2. `get_reels_analytics` with `username`, `limit: 50`, `sort: "recent"`.
   Adds views for the reels that have them.
3. `get_content_breakdown` with `username`. Averages per format.

**Make these calls and no others.** Every extra call spends the user's
monthly quota (50 on the free OwlStat plan). If another call would really
change the answer, say what it would add and ask first. Never read
instagram.com or scrape a profile: when OwlStat lacks something, ask the
user for it.

If a call says the account is not found, it is not in the user's OwlStat
workspace yet: tell them to add it there (or offer `manage_workspace` with
`action: "add"`, and call it only after they say yes), then stop. If a call
returns an error that says not to repeat it, do not repeat it.

The free OwlStat plan has 50 calls a month and 30 days of history, so this
audit costs 3 calls and may only see 30 days even when you ask for 90. Say
which window you actually got.

**Without OwlStat**, ask for the last 20 to 30 posts with, for each: date,
format, likes, comments, views if it is a reel, and the first line of the
caption. Screenshots of Insights are fine. Fewer than 10 posts is not an
audit; say so and do it anyway as a first look.

## 2. Read the numbers honestly

These rules come from what the data actually contains. Break them and the
audit lies.

- **Hidden likes show as -1.** Leave that post out of like-based figures.
- **Views of 0 or N/A mean not collected**, not zero views. OwlStat does not
  have views for every reel of a public account. Never average them in.
- **Reach, saves and shares** exist only for accounts connected to OwlStat
  through Meta. For any other account the "Reach" line in `get_top_posts` is
  the view count, so call it views.
- **Engagement rate** in OwlStat is interactions over followers. Use it to
  compare accounts, not posts of the same account: for that, the multiple
  over the median is cleaner.

## 3. Compute the outliers

Write the posts to a TSV (columns `account, date, format, likes, comments,
views, url, hook`, where `hook` is the first line of the caption) and run the
script that ships with this skill:

```bash
python3 outliers.py posts.tsv --top 5
```

It takes the median of likes plus comments, ranks every post by its multiple
over that median, adds a views multiple where views exist, and groups by
format. If the script is not available, compute the same by hand and show the
working.

## 4. Find what separates the top from the bottom

Put the top five and the bottom five side by side and look, in this order:

1. **The first line.** For reels it is the closest thing to the spoken hook
   that the data has. Is the top five concrete (a number, a name, a place, a
   change) and the bottom five generic?
2. **Format.** Use the format medians, and ignore any format with fewer than
   five posts.
3. **Topic or series.** A recurring series that keeps landing is the most
   useful thing an audit can find.
4. **Who is in it.** Face, guest, customer, nobody.
5. **Day and hour last**, and only if 1 to 4 show nothing.

Every claim carries its evidence and its sample size. With 30 posts a
pattern can be real; with 8 it is a guess and you say it is a guess.

## 5. Output

Start with the data line, always, because it tells the user how far to trust
everything under it:

```
DATA  live from OwlStat · @account · pulled 2026-12-03 · 90d asked, 20 posts returned
```

or `DATA  pasted by you, not verified` or `DATA  none, nothing below is measured`.

Then:

```
MEDIAN  412 interactions per post · views median 5.6K (12 reels with views)

TOP 5 BY MULTIPLE
  2.2x  carousel  Nov 8   "Which of our 6 shops is nearest to you?"  link
  ...
BOTTOM 5
  0.2x  carousel  Nov 18  "Too much is never enough"  link
  ...

WHAT THE DATA SAYS
1. Claim. Evidence with numbers. n=.
2. ...

KEEP   one line
STOP   one line
TRY    one line, a test with a way to measure it next week
```

Three findings at most. If the data supports only one, write one.

Hand the findings to `owl-plan` for next week and to `owl-reel` or
`owl-carousel` for the next post.
