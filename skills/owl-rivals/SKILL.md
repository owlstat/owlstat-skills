---
name: owl-rivals
description: >-
  Study 2 to 4 competitor or peer Instagram accounts with real numbers: who
  is growing, who engages, which of their posts were outliers against their
  own median, and what the user's account can take from it. Uses the OwlStat
  MCP when connected, otherwise works from what the user pastes. Use when the
  user says "analyze my competitors", "compare me with @x", "what is working
  for @x", "benchmark my account", or "who should I learn from".
---

# owl-rivals

A big account's average post beats a small account's best one, so raw
numbers across accounts mostly measure size. This skill compares accounts on
rates, and looks inside each competitor for the posts that beat **that
account's own** median. Those are the ideas worth studying.

## 1. Pick the accounts

The user's account plus 2 to 4 others. Good picks are a size band up (where
they want to be) and peers of similar size in the same niche or city. A
global giant teaches little: its numbers are driven by fame, not by format.

If the user gives no names, ask once. Do not guess competitors.

## 2. Get the data

**With OwlStat**:

1. `compare_accounts` with `usernames` (the user's account first, up to 5),
   `period: "30d"`, `metric: "engagement_rate"`. One call for followers,
   growth, engagement rate and posting frequency side by side.
2. `get_top_posts` for each competitor, `period: "90d"`, `limit: 20`.

**Make these calls and no others.** Every extra call spends the user's
monthly quota (50 on the free OwlStat plan). If another call would really
change the answer, say what it would add and ask first. Never read
instagram.com or scrape a profile: when OwlStat lacks something, ask the
user for it.

That is 1 + N calls: say the cost before running it with 4 competitors.

Every account must be in the user's OwlStat workspace. If one is not found,
say which, and offer to add it with `manage_workspace` (`action: "add"`),
calling it only after the user agrees. A newly added account has no history
yet: its numbers start from the day it was added.

**Without OwlStat**, ask the user for each account: followers, posts in the
last 30 days, and the likes and comments of their last 12 posts with the
first caption line. Public profiles show all of this.

## 3. Read the numbers honestly

- Engagement rate falls as accounts grow. Compare it only between accounts
  within roughly 3x of each other in followers, and say so when the set is
  wider than that.
- **Accounts that hide likes** (likes shown as -1) break OwlStat's
  engagement rate for that account: it is computed on comments alone and
  comes out near zero. When any account in the set hides likes, compare all
  of them on comments per 10K followers instead, and say so.
- Hidden likes appear as -1: skip those posts. Views of 0 or N/A are not
  collected, not zero.
- Reach, saves and shares are not available for competitors (only for
  accounts connected through Meta). Do not report them as zero and do not
  estimate them.
- Growth over 30 days on an account added recently is incomplete. Check the
  date OwlStat started tracking before calling anyone the fastest grower.

## 4. Find their outliers

For each competitor, run `../owl-audit/outliers.py` on its posts (TSV with
`account, date, format, likes, comments, views, url, hook`), all accounts in
one file: the script keeps a separate median per account. If any account
hides likes, add `--comments` so every account is ranked on comments
alone. If the script is not there, compute the median and the multiples by
hand and show them.

Keep only posts at 2x their own median or more. For each, name what it is in
one line: the format, the structure of the first line, the topic, who is on
camera. Then look for the same structure appearing in more than one account:
that is a pattern in the niche, not one lucky post.

## 5. Output

```
DATA  live from OwlStat · pulled 2026-12-03 · 30d compare, 90d posts

                 followers   30d growth   eng. rate   posts/30d
  @you              12.4K       +1.9%       2.10%        9
  @peer_one         15.1K       +0.4%       1.30%       14
  @bigger_one       61.0K       +3.2%       0.90%       21

THEIR OUTLIERS (2x their own median or more)
  4.1x  @peer_one     REEL      "We tried the 3 most hyped ... in town"   link
  3.0x  @bigger_one   CAROUSEL  "Prices of 2019 vs today"                 link

PATTERN ACROSS ACCOUNTS
  Ranked lists with a number in the first line: 3 of 5 outliers, 2 accounts.

TAKE
  One idea to test on your account next week, written as an angle, not a copy.
```

Never suggest copying a post. Name the structure and write the user's own
version with `owl-reel` or `owl-carousel`.
