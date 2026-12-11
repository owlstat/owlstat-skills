# /owl-audit on @owlstat

A real run on OwlStat's own account, 3 December 2026. Three OwlStat calls
(`get_top_posts` 90d, `get_reels_analytics`, `get_content_breakdown`), the
numbers through `outliers.py`, nothing edited. It is a small account, which
makes it a good test of the one rule that matters most: say when the data is
too thin to conclude anything.

```
DATA  live from OwlStat · @owlstat · pulled 2026-12-03 · 90d asked, 15 posts returned
      no reels collected · reach, saves, shares: not available (account not connected through Meta)

MEDIAN  3 interactions per post · views median 7 (15 posts)

TOP 3 BY MULTIPLE
  1.3x  carousel  Nov 3   "Instagram Insights is free, but it only remembers about 90 days."
  1.3x  carousel  Oct 22  "Twenty metrics don't impress a client."
  1.3x  carousel  Oct 7   "Fake followers hide in the ratios, not in the follower list."

BOTTOM 3
  0.3x  carousel  Nov 5   "Instagram keeps insights for about 90 days."
  0.3x  carousel  Nov 10  "For most accounts, followers are the easier half of getting paid by TikTok"
  0.7x  carousel  Nov 17  "TikTok now shows up to 365 days of analytics"

WHAT THE DATA SAYS
1. There are no outliers. Every post sits between 1 and 4 likes, so the
   spread is one or two people tapping, not a difference in content. Ranking
   these posts against each other would be inventing a pattern. n=15.
2. The problem is distribution, not the posts. Each post gets about 7 views
   from an account with 108 followers: under a tenth of the followers see
   it, and nobody else. Better captions will not fix a post nobody is shown.
3. Rhythm is low: 15 posts in 90 days, 1.2 a week, all carousels. With
   one format and one cadence there is nothing to compare against.

Weak signal, stated as such: the three TikTok posts got 3, 2 and 1 likes
(median 2 against 3), and images averaged 3.70% engagement against 2.60%
for carousels over the last 22 posts, but there are only 6 images and none
in the last 90 days. Neither is evidence yet.

KEEP   the weekly carousel slot: it is the only thing posted steadily.
       Nothing in the content stands out enough to copy yet.
STOP   ranking these posts against each other until one breaks 10 likes.
TRY    two reels next week on the same topics as the top three carousels.
       Measure: views against the carousel median of 7.
```
