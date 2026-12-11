---
name: owl-profile
description: >-
  Score an Instagram account out of 100: half on what a visitor sees (name
  field, bio, link, pinned posts), half on what the numbers say (growth,
  engagement trend, posting rhythm, format fit, standing against peers), then
  rewrite the parts that lost the most points. Pulls the numbers from the
  OwlStat MCP when connected. Use when the user says "score my profile",
  "rate my Instagram", "fix my bio", "why am I not growing", or "how healthy
  is my account".
---

# owl-profile

A profile can read well and be dying, or read badly and grow anyway. So the
score has two halves that are read separately: **the page** (50 points,
judged from the text) and **the numbers** (50 points, measured). An item
with no data is not scored, and the total says so.

## 1. Get the data

**With OwlStat**, two calls, three if the user names peers:

1. `get_account_stats` with `username`, `period: "90d"`. Name field, bio,
   followers, posts.
2. `get_growth_summary` with `username`, `period: "90d"`. Follower change,
   engagement change over the period, posts per week.
3. Optional: `compare_accounts` with the user's account and 2 to 4 peers of
   similar size, `period: "30d"`.

The free OwlStat plan keeps 30 days of history: if the 90 days are not
there, score growth and trend on what is, and say the window.

**Make these calls and no others.** Every extra call spends the user's
monthly quota (50 on the free OwlStat plan). If another call would really
change the answer, say what it would add and ask first. Never read
instagram.com or scrape a profile: when OwlStat lacks something, ask the
user for it.

Reading the numbers: hidden likes show as -1 (leave them out); views of 0
or N/A were not collected (not zero); reach, saves and shares exist only
for accounts connected to OwlStat through Meta, and for any other account
the "Reach" line in `get_top_posts` is the view count, so call it views.

Different OwlStat tools compute engagement rate over different windows, so
they can disagree. Take every number in this skill from the calls above and
name the source next to it.

Ask the user for what OwlStat does not have: where the link in bio points,
the names of the highlights, and which posts are pinned. A screenshot of the
top of the profile is enough.

**Without OwlStat**, ask for that screenshot plus follower count now and 90
days ago (or their best guess, marked as a guess), and how many posts they
published in the last 30 days.

## 2. The rubric

### The page, 50 points

| item | pts | full marks | zero |
| --- | --- | --- | --- |
| Name field | 10 | Name plus the words someone would search to find this ("Lisbon dentist", "vegan bakery"). This field is searchable. | Name only, or emoji. |
| Bio, first line | 12 | Says who it is for and what they get, in their words. | A list of adjectives or roles. |
| Bio, the rest | 8 | One proof (a number, a client, an award) or one concrete offer. | Empty, or keyword soup. |
| Link | 10 | Goes to one thing that matches the bio's promise, and the bio says why to tap it. | No link, or a menu of 12 links with no lead. |
| Pinned and highlights | 10 | Pinned posts do different jobs (best result, who we are, the offer); highlights are named for what a newcomer wants. | Nothing pinned, highlights named "2023" or "Misc". |

### The numbers, 50 points

| item | pts | full marks | half | zero |
| --- | --- | --- | --- | --- |
| Follower growth, 90d | 12 | Up 3% or more | Between 0% and 3% | Down |
| Engagement trend | 12 | Flat or up against the previous period | Down less than 20% | Down 20% or more |
| Posting rhythm | 10 | 3 or more posts a week | 1 to 3 a week | Less than 1 a week |
| Format fit | 8 | The format with the best engagement (on 5+ posts) is at least 40% of the feed | Under 40% | Unknown or fewer than 5 posts per format: not scored |
| Against peers | 8 | Engagement rate above the median of 2 to 4 peers of similar size | Within 20% of it | More than 20% below. No peers given: not scored |

These thresholds are this pack's judgement, not an Instagram rule. They
reward an account that is moving, posting and holding its audience; adjust
them if the user's goal is different (a local shop does not need 3% growth a
quarter to be healthy), and say that you did.

Format fit needs `get_content_breakdown`, one more call; only make it if the
user wants the full score.

## 3. Output

```
DATA  live from OwlStat · @account · 90d · pulled 2026-12-03

SCORE  54/92 scored (59/100 scaled) · "against peers" not scored, no peers given

THE PAGE  31/50
  name field        4/10   brand name only, no searchable words
  bio first line    8/12   ...
  ...
THE NUMBERS  23/42 scored
  growth 90d        6/12   +0.9% (108 followers, from 107)          get_growth_summary
  engagement trend  0/12   -40% vs previous period                  get_growth_summary
  posting rhythm    0/10   0.7 posts a week                         get_growth_summary
  ...

FIX FIRST (biggest points per minute of work)
  1. Name field: "OwlStat | Instagram analytics"   +6
  2. ...
```

Then rewrite, in that order: the name field, the bio (two versions), the
link line. For the numbers, give one concrete change per item that lost
points, not a lecture.

When the page scores high and the numbers low, the profile is not the
problem: send the user to `owl-audit`. When the numbers are fine and the
page is weak, the fix is the rewrite above and it takes five minutes.
