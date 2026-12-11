#!/usr/bin/env python3
"""Rank posts by how far each one beat its own account's median.

Input: a TSV with a header row. Columns (any order, extra columns ignored):
  account, date, format, likes, comments, views, url, hook
Only account, likes and comments are required.

Missing data is not zero. Instagram hides like counts (OwlStat reports -1),
and view counts are often not collected for older or public reels (reported
as 0 or N/A). Those cells are skipped, never averaged in as zeros.

  python3 outliers.py posts.tsv            # top and bottom 5
  python3 outliers.py posts.tsv --top 10
  python3 outliers.py posts.tsv --comments   # rank on comments only, for
                                             # accounts that hide likes
  python3 outliers.py --selftest
"""
import csv
import statistics
import sys

MISSING = {"", "n/a", "na", "none", "null", "-", "?"}


def num(cell, zero_is_missing=False):
    s = (cell or "").strip().lower().replace(",", "")
    if s in MISSING:
        return None
    mult = 1
    if s.endswith("k"):
        s, mult = s[:-1], 1_000
    elif s.endswith("m"):
        s, mult = s[:-1], 1_000_000
    try:
        v = float(s) * mult
    except ValueError:
        return None
    if v < 0 or (zero_is_missing and v == 0):
        return None
    return v


def load(rows, comments_only=False):
    posts = []
    for r in rows:
        r = {k.strip().lower(): v for k, v in r.items() if k}
        likes, comments = num(r.get("likes")), num(r.get("comments"))
        if comments_only:
            inter = comments
        else:
            inter = None if likes is None or comments is None else likes + comments
        posts.append({
            "account": (r.get("account") or "").strip().lstrip("@") or "?",
            "date": (r.get("date") or "").strip(),
            "format": (r.get("format") or "?").strip().upper(),
            "inter": inter,
            "views": num(r.get("views"), zero_is_missing=True),
            "url": (r.get("url") or "").strip(),
            "hook": (r.get("hook") or "").strip(),
        })
    return posts


def score(posts):
    by_acc = {}
    for p in posts:
        by_acc.setdefault(p["account"], []).append(p)
    baselines = {}
    for acc, ps in by_acc.items():
        inter = [p["inter"] for p in ps if p["inter"] is not None]
        views = [p["views"] for p in ps if p["views"] is not None]
        b = {
            "n": len(ps),
            "inter": statistics.median(inter) if inter else None,
            "views": statistics.median(views) if views else None,
            "n_views": len(views),
        }
        baselines[acc] = b
        for p in ps:
            p["x"] = p["inter"] / b["inter"] if p["inter"] is not None and b["inter"] else None
            p["xv"] = p["views"] / b["views"] if p["views"] is not None and b["views"] else None
    return baselines


def fmt(n):
    if n is None:
        return "-"
    return f"{n / 1e6:.1f}M" if n >= 1e6 else f"{n / 1e3:.1f}K" if n >= 1e4 else f"{n:.0f}"


def line(p):
    xv = f"{p['xv']:.1f}x views" if p["xv"] is not None else "views n/a"
    hook = p["hook"].replace("\n", " ")[:60]
    return (f"  {p['x']:5.1f}x  {xv:>11}  @{p['account']:<18} {p['format']:<9} {p['date']:<12}"
            f" {fmt(p['inter']):>6} int  {hook}\n           {p['url']}")


def report(posts, top=5, metric="likes + comments"):
    baselines = score(posts)
    out = []
    for acc, b in baselines.items():
        out.append(f"@{acc}: {b['n']} posts, median interactions {fmt(b['inter'])}, "
                   f"median views {fmt(b['views'])} (from {b['n_views']} posts with views)")
    ranked = sorted((p for p in posts if p["x"] is not None), key=lambda p: p["x"], reverse=True)
    skipped = len(posts) - len(ranked)
    if skipped:
        out.append(f"{skipped} posts skipped: hidden likes or missing comments")
    out.append(f"\nTOP {min(top, len(ranked))} BY MULTIPLE OVER OWN MEDIAN ({metric})")
    out += [line(p) for p in ranked[:top]]
    out.append(f"\nBOTTOM {min(top, len(ranked))}")
    out += [line(p) for p in ranked[-top:][::-1]]
    fmts = {}
    for p in ranked:
        fmts.setdefault(p["format"], []).append(p["x"])
    out.append("\nBY FORMAT (median multiple, n)")
    for f, xs in sorted(fmts.items(), key=lambda kv: -statistics.median(kv[1])):
        thin = "  (n<5, not evidence)" if len(xs) < 5 else ""
        out.append(f"  {f:<10} {statistics.median(xs):.2f}x  n={len(xs)}{thin}")
    return "\n".join(out)


def selftest():
    rows = [
        {"account": "a", "likes": "100", "comments": "0", "views": "0", "format": "REEL"},
        {"account": "a", "likes": "200", "comments": "0", "views": "2K", "format": "REEL"},
        {"account": "a", "likes": "300", "comments": "0", "views": "4000", "format": "CAROUSEL"},
        {"account": "a", "likes": "-1", "comments": "5", "views": "N/A", "format": "IMAGE"},
        {"account": "b", "likes": "10", "comments": "0", "views": "", "format": "REEL"},
        {"account": "b", "likes": "30", "comments": "0", "views": "", "format": "REEL"},
    ]
    posts = load(rows)
    b = score(posts)
    assert b["a"]["inter"] == 200, b  # hidden-likes post is not a zero
    assert b["a"]["views"] == 3000, b  # 0 views is missing, not zero
    assert b["b"]["inter"] == 20
    assert posts[2]["x"] == 1.5 and posts[5]["x"] == 1.5  # each account on its own median
    assert posts[3]["x"] is None and posts[0]["xv"] is None
    assert num("1.2M") == 1_200_000 and num("4,100") == 4100
    report(posts)
    hidden = load([{"account": "c", "likes": "-1", "comments": "10"},
                   {"account": "c", "likes": "-1", "comments": "30"}], comments_only=True)
    score(hidden)
    assert hidden[1]["x"] == 1.5  # hidden-likes accounts still rank on comments
    print("selftest ok")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
    elif args[0] == "--selftest":
        selftest()
    else:
        top = int(args[args.index("--top") + 1]) if "--top" in args else 5
        c = "--comments" in args
        with open(args[0], newline="") as f:
            posts = load(csv.DictReader(f, delimiter="\t"), comments_only=c)
        print(report(posts, top, "comments" if c else "likes + comments"))
