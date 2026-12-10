"""Rebuild the README tracker and assets/progress.svg from the solution headers.

    python scripts/sync.py           # update README.md + progress card
    python scripts/sync.py --next    # what to solve next
    python scripts/sync.py --check   # CI: fail if README/card are stale
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lc75.catalog import CATEGORIES, PROBLEMS  # noqa: E402
from lc75.meta import read_meta, write_field  # noqa: E402

README = ROOT / "README.md"
CARD = ROOT / "assets" / "progress.svg"
START, END = "<!-- tracker:start -->", "<!-- tracker:end -->"
DONE = ("solved", "revisit")
STATUS_ICON = {"todo": "⬜", "solved": "✅", "revisit": "🔁"}
DIFF_ICON = {"Easy": "🟢", "Medium": "🟡", "Hard": "🔴"}


def collect(write_dates: bool):
    rows = []
    for n, lc, title, slug, diff, cat, folder in PROBLEMS:
        source = ROOT / folder / "solution.py"
        meta = read_meta(source)
        if write_dates and meta["status"] in DONE and not meta["solved"]:
            meta["solved"] = dt.date.today().isoformat()
            write_field(source, "Solved", meta["solved"])
        rows.append(dict(n=n, lc=lc, title=title, slug=slug, diff=diff, cat=cat,
                         folder=folder, **meta))
    return rows


def bar(done: int, total: int, width: int) -> str:
    filled = round(width * done / total) if total else 0
    return "▰" * filled + "▱" * (width - filled)


def tracker(rows) -> str:
    done = [r for r in rows if r["status"] in DONE]
    pct = round(100 * len(done) / len(rows))
    out = [
        START,
        f"<div align=\"center\">\n\n**{len(done)} / {len(rows)} solved · {pct}%**\n\n"
        f"`{bar(len(done), len(rows), 30)}`\n\n</div>",
        "",
        "### Pattern map",
        "",
        "| | Pattern | Progress | Solved |",
        "|--:|:--|:--|--:|",
    ]
    for i, cat in enumerate(CATEGORIES, 1):
        group = [r for r in rows if r["cat"] == cat]
        k = sum(r["status"] in DONE for r in group)
        anchor = cat.lower().replace(" / ", "--").replace(" - ", "---").replace(" ", "-")
        mark = " ✨" if k == len(group) else ""
        out.append(f"| {i:02d} | [{cat}](#{anchor}) | `{bar(k, len(group), 9)}` | {k}/{len(group)}{mark} |")
    out += ["", "### Problems", ""]
    for cat in CATEGORIES:
        group = [r for r in rows if r["cat"] == cat]
        k = sum(r["status"] in DONE for r in group)
        out += [f"#### {cat}", "",
                f"<sub>{k}/{len(group)} solved</sub>", "",
                "| # | Problem | Level | Status | Pattern | Time | Space | Solved |",
                "|--:|:--|:-:|:-:|:--|:--|:--|:--|"]
        for r in group:
            title = f"[{r['lc']}. {r['title']}](https://leetcode.com/problems/{r['slug']}/)"
            code = f"[code]({r['folder']}/solution.py) · [notes]({r['folder']}/README.md)"
            cell = lambda v: f"`{v}`" if v else "·"  # noqa: E731
            out.append(
                f"| {r['n']:02d} | {title}<br><sub>{code}</sub> | {DIFF_ICON[r['diff']]} "
                f"| {STATUS_ICON[r['status']]} | {r['pattern'] or '·'} | {cell(r['time'])} "
                f"| {cell(r['space'])} | {r['solved'] or '·'} |")
        out.append("")
    out.append(END)
    return "\n".join(out)


def card(rows) -> str:
    done = sum(r["status"] in DONE for r in rows)
    by = {d: (sum(r["status"] in DONE for r in rows if r["diff"] == d),
              sum(r["diff"] == d for r in rows)) for d in ("Easy", "Medium")}
    cols, size, gap, x0, y0 = 15, 22, 6, 294, 33
    cells = []
    for i, r in enumerate(rows):
        x, y = x0 + (i % cols) * (size + gap), y0 + (i // cols) * (size + gap)
        cls = "todo" if r["status"] == "todo" else ("rev" if r["status"] == "revisit"
                                                     else r["diff"][0].lower())
        cells.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{size}" height="{size}" rx="5">'
                     f'<title>{r["lc"]}. {r["title"]}</title></rect>')
    pct = done / len(rows)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="740" height="200" viewBox="0 0 740 200" role="img" aria-label="LeetCode 75: {done} of {len(rows)} solved">
<style>
  .bg {{ fill: #fbfaf7; stroke: #e6e2d8; }}
  .ink {{ fill: #1d1b16; }} .mute {{ fill: #8a8478; }}
  .todo {{ fill: #ece8de; }} .e {{ fill: #2f9e6e; }} .m {{ fill: #e0a526; }} .rev {{ fill: #c4572e; }}
  .track {{ fill: #ece8de; }} .fill {{ fill: #1d1b16; }}
  text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
  @media (prefers-color-scheme: dark) {{
    .bg {{ fill: #15171c; stroke: #2a2e37; }}
    .ink {{ fill: #f1efe9; }} .mute {{ fill: #8b919c; }}
    .todo, .track {{ fill: #252932; }} .fill {{ fill: #f1efe9; }}
  }}
</style>
<rect class="bg" x="0.5" y="0.5" width="739" height="199" rx="14"/>
<text class="mute" x="32" y="48" font-size="13" letter-spacing="2">LEETCODE 75 · PYTHON</text>
<text class="ink" x="30" y="112" font-size="54" font-weight="700">{done}<tspan class="mute" font-size="28" font-weight="400"> / {len(rows)}</tspan></text>
<rect class="e" x="32" y="136" width="10" height="10" rx="2"/>
<text class="ink" x="48" y="145" font-size="13">easy {by['Easy'][0]}/{by['Easy'][1]}</text>
<rect class="m" x="148" y="136" width="10" height="10" rx="2"/>
<text class="ink" x="164" y="145" font-size="13">medium {by['Medium'][0]}/{by['Medium'][1]}</text>
<rect class="track" x="32" y="164" width="236" height="6" rx="3"/>
<rect class="fill" x="32" y="164" width="{236 * pct:.1f}" height="6" rx="3"/>
{chr(10).join(cells)}
</svg>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if generated files are stale")
    ap.add_argument("--next", action="store_true", help="print the next unsolved problem")
    args = ap.parse_args()

    rows = collect(write_dates=not (args.check or args.next))

    if args.next:
        todo = [r for r in rows if r["status"] == "todo"]
        if not todo:
            print("All 75 solved. Go take a walk.")
        else:
            r = todo[0]
            print(f"next -> {r['n']:02d}. {r['lc']}. {r['title']} ({r['diff']}, {r['cat']})")
            print(f"        {r['folder']}/solution.py")
            print(f"        https://leetcode.com/problems/{r['slug']}/")
        return 0

    readme = README.read_text(encoding="utf-8")
    head, rest = readme.split(START, 1)
    new_readme = head + tracker(rows) + rest.split(END, 1)[1]
    new_card = card(rows)

    if args.check:
        stale = [p.name for p, new in ((README, new_readme), (CARD, new_card))
                 if not p.exists() or p.read_text(encoding="utf-8") != new]
        if stale:
            print(f"Out of date: {', '.join(stale)}. Run: python scripts/sync.py")
            return 1
        print("README and progress card are up to date.")
        return 0

    README.write_text(new_readme, encoding="utf-8", newline="\n")
    CARD.parent.mkdir(exist_ok=True)
    CARD.write_text(new_card, encoding="utf-8", newline="\n")
    done = sum(r["status"] in DONE for r in rows)
    print(f"synced: {done}/{len(rows)} solved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
