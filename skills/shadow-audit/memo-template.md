# Memo template

Two pages at most. Plain business English. Fill the brackets from the study and from `config.md`. Delete the guidance lines.

```markdown
# <Business name>: three things I noticed, and what they're probably costing

Prepared by <Your name>, <Your business> · <Month D, YYYY>
No charge, no obligation. Built from public information and my own checks as a customer would see you; I have no inside knowledge of your systems.

## Why I wrote this
I help <who you serve, from config> around <your catchment> <what you fix, in plain words>. I spent a couple of evenings looking at <Business> the way I would for a paying client. Three things stood out. Here they are, with what each likely costs and what I'd do about it. Use this however you like; it's yours either way.

## 1. <The gap, stated plainly in their terms, e.g. "Quote requests wait almost two days for a first reply">
**What I saw.** <The evidence: the test that was run, the review count, the job-ad lines. Dates and numbers.>
**What it likely costs.** <One frame: "If ..., that's roughly $X a year." Inputs stated.>
**What I'd do.** <One concrete sentence about what the work would do, with the human checkpoint. No tool names.>

## 2. <Second gap>
**What I saw.** ...
**What it likely costs.** ...
**What I'd do.** ...

## 3. <Third gap>
**What I saw.** ...
**What it likely costs.** ...
**What I'd do.** ...

## Where I'd start
Of the three, <number> has the best return for the effort: <one line of arithmetic or reasoning>. A sensible first step is a short pilot: measure how it runs today, change one thing, and keep a person approving everything until the numbers say otherwise.

## Who I am
<The two true sentences from config.>
<The one proof line from config, if there is one. Otherwise leave this line out.>

## If this is useful
<Your one next step from config, worded as an invitation, with the booking link or phone.>

<Your name> · <email> · <phone> · <website>
```

## Shape the build script relies on

- Line 1 is `# Title`.
- The next line starts with `Prepared by`, then your name, a comma, your business, ` · `, and the date.
- The line after that is the disclosure sentence.
- Sections start with `## `. Finding headings start with `1. `, `2. `, `3. `.
- Labels inside findings are bold and end with a full stop inside the bold (`**What I saw.**`).
- The last line of the file is the contact line, with parts separated by ` · `. The last part is your website.

## Checks before it is done

- [ ] Every "What I saw" traces to a line in `study.md`.
- [ ] The swap-the-name test passes on every finding.
- [ ] Each cost frame states its inputs and rounds down. No grand total.
- [ ] No tool names, no jargon, no prices.
- [ ] "Who I am" uses only facts from `config.md`. One proof line at most.
- [ ] The next step and contact details match `config.md`.
- [ ] The copy edit pass is done.
- [ ] It fits on two printed pages (check the PDF).

## Rendering

Run these from the skill's folder, or give the full path to each script.

1. `python3 build_html.py <folder>` builds `memo.html` from `memo.md` using the styling in `memo-template.html`.
2. `bash render.sh <folder>` writes `memo.pdf` with headless Chrome or Chromium and prints the page count.
3. Read the PDF. If it runs onto a third page, cut words in `memo.md` and rebuild.

To restyle the memo, change the colour and font variables at the top of `memo-template.html`.
