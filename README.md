# OwlStat skills for Instagram

Six Claude skills that run an Instagram account on its **real numbers**.
Free, MIT.

Most Instagram prompts work on whatever you paste in. These read the account
itself through the [OwlStat MCP](https://owlstat.io/instagram-mcp): its last
90 days of posts, its own median, its own posting hours, its competitors.
Every output starts with a `DATA` line that says where the numbers came from,
so you always know whether you are looking at measurement or at a guess.

No OwlStat? Every skill still works. It asks you for the numbers instead and
says so.

**Nothing gets posted.** The skills read and write drafts. The one exception
is optional and needs your yes twice: `owl-carousel` can put a carousel on
the OwlStat schedule, where it waits for your approval.

## Install

Paste this into Claude Code:

```
https://github.com/owlstat/owlstat-skills

Install these skills, then run /owl-audit on my account.
```

Or by hand:

```bash
git clone https://github.com/owlstat/owlstat-skills.git
cp -r owlstat-skills/skills/owl-* ~/.claude/skills/
```

Or as a plugin:

```
/plugin marketplace add owlstat/owlstat-skills
/plugin install owlstat-skills
```

## Connect your data (optional, recommended)

1. Create an account at [owlstat.io](https://owlstat.io) and add the
   Instagram account you want to work on. The free plan covers 2 accounts,
   the last 30 days of data and 50 MCP calls a month, no card.
2. Copy your API key from the API section of your OwlStat settings.
3. Add the server:

```bash
claude mcp add owlstat \
  --transport http \
  --header "Authorization: Bearer YOUR_API_KEY" \
  --scope user \
  https://mcp.owlstat.io/mcp
```

On claude.ai or Claude Desktop: Settings, Connectors, add a custom connector
with the URL `https://mcp.owlstat.io/mcp`, press Connect and paste the key on
OwlStat's authorization page. Cursor, ChatGPT and Codex are covered in the
[setup guide](https://owlstat.io/instagram-mcp).

Accounts you connect to OwlStat through Meta also give reach, saves and
shares. Any other public account (a competitor, a peer) gives followers,
likes, comments and, for many reels, views.

## The six

| skill | what it does | OwlStat calls |
| --- | --- | --- |
| `/owl-audit` | Ranks every recent post by its multiple over the account's own median, then says what separates the top five from the bottom five. Three findings at most. | 3 |
| `/owl-plan` | Next week: how many posts, which formats, which hours, one angle per slot. Uses a posting hour only when at least 3 posts back it. | 3 |
| `/owl-rivals` | Puts 2 to 4 competitors side by side on rates, then finds the posts that beat **their own** median. Those are the ideas worth studying. | 1 + one per rival |
| `/owl-reel` | Three opening lines (one shaped like the account's own best), graded, then a timed script with a visual change every 3 seconds. | 1 |
| `/owl-carousel` | Cover, slides and caption, after checking whether carousels even work for this account. Optional: OwlStat designs it and puts it on the schedule for your approval. | 2 |
| `/owl-profile` | Score out of 100: 50 for the page (name field, bio, link, pinned), 50 measured (growth, engagement trend, rhythm, format fit, peers). Unmeasured items are not scored, and the total says so. | 2 or 3 |

Call counts matter on the free plan: 50 a month is about a dozen full runs.
The skills reuse what an earlier skill already pulled in the same
conversation.

## How the numbers are read

These rules are written into every skill, because breaking them is how
analytics tools lie:

- **A post is judged against the same account's median**, never against raw
  counts. 400 likes is a flop for one account and a record for another.
- **Missing is not zero.** Hidden likes, and views that were not collected,
  are left out instead of averaged in as zeros.
- **Thin data is called thin.** A posting hour with one post behind it, or a
  format with two, is an anecdote, and the output says so.
- **Nothing is invented.** If a script or a slide needs a number you have
  not given, it comes back as `{{number}}` with a question.

`skills/owl-audit/outliers.py` does the median and multiple arithmetic so the
model does not do it in its head. No dependencies:

```bash
python3 skills/owl-audit/outliers.py posts.tsv --top 5
python3 skills/owl-audit/outliers.py --selftest
```

## Example

A real run of `/owl-audit` on a public account, unedited:
[examples/owl-audit.md](examples/owl-audit.md).

## License

MIT. Made by [OwlStat](https://owlstat.io).
