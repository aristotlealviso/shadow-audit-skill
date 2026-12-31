# shadow-audit

A Claude Code skill that turns one local business into a two-page "what I noticed from the outside" memo, plus a four-touch follow-up kit and a simple tracker.

The memo is a free work sample. It is built only from what anyone can see (the website, reviews, job ads, the contact path) and from a few checks you run yourself as a customer. It names three gaps, puts a rough cost on each, and says what you would do. It asks for nothing.

The skill never sends anything. It prepares the files. You send them.

## Who it's for

Consultants, freelancers and small agencies who sell to owner-led local businesses and would sooner show their work than send a pitch.

## What you get per business

```
prospects/2026-01-12-bayou-lawn-care/
  study.md       evidence log: each observation, its source, the date seen
  test-kit.md    first-hand tests for you to run, with blanks for results
  memo.md        the memo (source of truth)
  memo.html      styled version
  memo.pdf       two pages, ready to attach
  outreach.md    day 1 email, day 4 call script, day 10 email, day 18 note
prospects/tracker.csv   one row per business, with every touch date
```

## Install

```bash
git clone https://github.com/aristotlealviso/shadow-audit-skill.git
```

```bash
cp -R shadow-audit-skill/skills/shadow-audit ~/.claude/skills/
```

```bash
cp ~/.claude/skills/shadow-audit/config.example.md ~/.claude/skills/shadow-audit/config.md
```

Open `config.md` and fill in your name, business, area, offer and contact details. The skill reads it on every run and will not write a memo until it is filled in.

Requirements: Claude Code, Python 3, and Google Chrome or Chromium for the PDF step.

## Use

| You say | The skill does |
|---|---|
| `/shadow-audit <business name or URL>` | Full run: fit check, outside study, test kit, memo, outreach kit, tracker row |
| `/shadow-audit tests <slug>` plus your results | Folds your first-hand test results into the memo |
| `/shadow-audit next` | Lists every follow-up due today or overdue and drafts each one |
| `/shadow-audit list <category> <area>` | Builds or extends a scored prospect list |
| `/shadow-audit log <slug> <what happened>` | Updates the tracker row |

## Worked example

`example/` holds a finished memo for a made-up business, Bayou Lawn Care, written by a made-up consultant. Nothing in it describes a real company. Build it yourself:

```bash
python3 skills/shadow-audit/build_html.py example
```

```bash
bash skills/shadow-audit/render.sh example
```

## The rules the skill holds itself to

1. Every claim was observed or tested, with a source. Anything else is cut.
2. Every finding is specific to this business. If another company's name could be swapped in, it is rewritten.
3. The tone is generous. No shaming, no reviewer names.
4. No jargon, no tool names, no prices.
5. Dollar figures are frames with their inputs stated, never facts.
6. The memo says how it was made: public information and first-hand checks only.
7. One next step, worded as an invitation.
8. Two pages.

## A note on sending

Check the rules that apply to you before you email strangers (CAN-SPAM in the US, and others elsewhere). Include your business address and a way to opt out, and stop when someone asks.

## Credit

Built by Ace Alviso, Jubilee AI Solutions, https://jubilee-solutions.com

The shadow audit method (an outside-in memo given away as a work sample, followed up on a set cadence) comes from Benjamin Simkin's book *How to Become a CAIO* (AI First Foundations, 2026). This skill is my own implementation of that idea. The wording, templates and scripts here are mine, and nothing is copied from the book.

MIT license. See `LICENSE`.
