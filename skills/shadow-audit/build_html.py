#!/usr/bin/env python3
"""memo.md -> memo.html using the head and CSS of memo-template.html. No dependencies.

usage: python3 build_html.py <prospect-folder>

memo.md shape (see memo-template.md):
  '# Title'
  'Prepared by <name>, <business> · <date>'
  one disclosure line
  '## Section' blocks; finding sections ('## 1. ...') hold '**What I saw.**' style paragraphs
  last line: '<name> · <email> · <phone> · <website>'
"""
import html
import os
import re
import sys

if len(sys.argv) != 2:
    sys.exit("usage: python3 build_html.py <prospect-folder>")

folder = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(folder, "memo.md"), encoding="utf-8") as f:
    src = [line.strip() for line in f.read().strip().splitlines() if line.strip()]
with open(os.path.join(here, "memo-template.html"), encoding="utf-8") as f:
    head = f.read().split("<body>")[0]


def inline(s):
    s = html.escape(s, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


# The contact line is the last line of the file, if it uses the ' · ' separator.
foot = ""
if src and "·" in src[-1] and not src[-1].startswith("#"):
    foot = src.pop()

title, author, business, date, sub = "", "", "", "", ""
sections, cur = [], None
for t in src:
    if t.startswith("# "):
        title = t[2:]
    elif t.startswith("## "):
        cur = {"h": t[3:], "ps": []}
        sections.append(cur)
    elif cur is None and t.startswith("Prepared by"):
        who, _, date = t[len("Prepared by"):].rpartition("·")
        if not who:
            who, date = date, ""
        author, _, business = who.strip().partition(",")
        author, business, date = author.strip(), business.strip(), date.strip()
    elif cur is None:
        sub = t
    else:
        cur["ps"].append(t)

parts = [p.strip() for p in foot.split("·")] if foot else []
site = parts.pop() if len(parts) > 1 else ""
left = " · ".join(parts)

out = [re.sub(r"<title>.*?</title>", lambda m: f"<title>{html.escape(title)}</title>", head, count=1), "<body>"]
out.append(
    f'<div class="mast"><div class="mark">{html.escape(business or author)}</div>'
    f'<div class="date">{html.escape(date)}</div></div>'
)
out.append(f"<h1>{inline(title)}</h1>")
prepared = f"Prepared by {html.escape(author)}. " if author else ""
out.append(f'<p class="sub">{prepared}{inline(sub)}</p>')
for s in sections:
    m = re.match(r"(\d+)\.\s+(.*)", s["h"])
    if m:
        out.append(f'<h2><span class="n">{m.group(1)}.</span> {inline(m.group(2))}</h2><div class="finding">')
        out += [f"<p>{inline(p)}</p>" for p in s["ps"]]
        out.append("</div>")
    else:
        out.append(f"<h2>{inline(s['h'])}</h2>")
        out += [f"<p>{inline(p)}</p>" for p in s["ps"]]
out.append(f'<div class="foot"><span>{html.escape(left)}</span><span>{html.escape(site)}</span></div>')
out.append("</body></html>")

dest = os.path.join(folder, "memo.html")
with open(dest, "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("wrote", dest)
