---
name: shadow-audit
description: 'Outbound for consultants and small agencies: turn one local business into a 2-page "what I noticed from the outside" memo plus a day 1/4/10/18 follow-up kit. Use for "shadow audit", "write a memo for [business]", "who do I follow up with today", or "build my prospect list". Never sends anything; the user sends.'
---

# /shadow-audit: a free, specific work sample that opens a door

A shadow audit is an unrequested, generous look at one business. It is built only from what anyone can see from outside, written like a paid consultant's document, and given away. An ad makes a claim. The memo shows the work.

## Your details (read first, every run)

Read `config.md` in this skill's folder. It holds the user's name, business, area, offer, contact details, hourly-rate defaults, paths and the list of things they must never claim.

If `config.md` is missing or still holds the example values, stop. Tell the user to copy `config.example.md` to `config.md` and fill it in. Do not write a memo with placeholder details.

Everything below says "you" for the user and refers to config fields in plain words (your offer, your catchment, your proof line).

## Modes

| The user says | Do |
|---|---|
| `/shadow-audit <business name or URL>` | **Full run**: fit check, outside study, test kit, memo draft, outreach kit, tracker row. |
| `/shadow-audit tests <slug>` plus results | Fold the user's first-hand test results into the study and finish the memo. |
| `/shadow-audit next` (or "who do I follow up with today") | Read the tracker, list every touch due today or overdue, and draft each one. |
| `/shadow-audit list <category> <area>` | Build or extend the prospect list, scored for money, pain and access. See `list.md`. |
| `/shadow-audit log <slug> <what happened>` | Update the tracker row (sent, called, replied, meeting, paid work, dead). |

## Where things go

- One folder per business: `prospects/YYYY-MM-DD-<slug>/`
  - `study.md`: the evidence log. Every observation with where it was seen and the date.
  - `test-kit.md`: first-hand tests for the user to run, with blanks for results.
  - `memo.md`: the memo (source of truth). `memo.html` and `memo.pdf`: the styled version.
  - `outreach.md`: subject line, day 1 email, day 4 call script, day 10 email, day 18 connection note.
- Tracker: `prospects/tracker.csv`. Create it with the header in `list.md` if it is missing. One row per business.
- Prospect files stay local. They hold notes about real businesses and people. Never commit them to a public repo.

## Full run

### 1. Fit check (2 minutes; stop and say so if it fails)

A good target is owner-led, inside your size band and catchment, with a decision-maker you can reach by name, in an industry you can speak to.

- **Smaller than your size band:** still fine for a memo. Note "projects only" in the tracker.
- **Franchise outlet:** target the franchisee group or head office instead, and say so.
- **Government, hospital system, corporate-owned branch:** skip. Buying there runs through procurement.
- **Already a warm contact** (check your warm contacts list and the tracker): stop and ask. A cold memo to someone you know reads wrong. They get a conversation.

### 2. Outside study (desk work, done now)

Follow `outside-study.md`. Log every finding in `study.md` as: observation, source, date seen, how sure. Aim for 4 to 8 observations. The memo uses three and holds one back for the day 10 email.

### 3. First-hand tests (the user runs these; you prepare them)

The strongest evidence is a test the user ran in person: an enquiry timed with a clock, an after-hours call, three real questions put to the site's chat widget.

**You do not submit their forms, chat with their bot, call them, or email them.** Those are messages sent in the user's name. Write `test-kit.md` from the template in `outside-study.md`, with exact wording for each test and blanks for results. If the user wants the memo before testing, write it from desk evidence only and mark which section a test result would strengthen.

### 4. The cost arithmetic

Rules are in `outside-study.md` under Arithmetic. Every dollar figure is a **frame, not a fact**: "If X is true, this is roughly $Y a year," with X stated. Use the hourly rates in `config.md` so your numbers agree everywhere. Round down. Never turn something seen once into a yearly figure.

### 5. Write the memo

Use `memo-template.md` exactly. Two pages at most. Three findings, each in the same shape (what I saw, what it likely costs, what I would do). Then where to start, who you are, and the next step.

- Check every sentence against the **memo rules** below.
- Build and print from this skill's folder: `python3 build_html.py <folder>` then `bash render.sh <folder>`. Read the PDF. It must be two pages.

### 6. Outreach kit and tracker

Write the business's `outreach.md` from this skill's `outreach.md`. The day 10 email uses the held-back observation. Add or update the tracker row with `memo_ready` set to today and the planned touch dates. Day 1 is the day the user sends.

### 7. Copy edit (memo and outreach kit together)

Edit the memo and all four touches in one pass, because one owner will see them together.

1. Read each line aloud in your head. Cut any sentence that could appear in another company's memo.
2. Re-check each cost line. Every figure must still read as a frame with its inputs.
3. Check the reading level against the target in `config.md`. Short words, short sentences.
4. Remove urgency, pressure and any ask beyond the one invitation.
5. Rebuild and re-render if the copy changed, and read the PDF again.

### 8. Hand back

Show: the fit verdict, the three findings in one line each, the held-back observation, the test kit if tests are pending, and the file paths. Ask nothing else unless something blocks the memo.

## Memo rules (hard)

1. **Observed or tested, or it is cut.** Every claim traces to a `study.md` line with a source. Label inference as inference ("this usually means...").
2. **Specific, or it is cut.** If another company's name could be swapped in and the sentence still works, rewrite it with their evidence: their numbers, their customers' words, their own tools.
3. **Generous, never snide.** Write as if they had paid for it. No "you're losing customers." No shaming. Quote reviews sparingly and never name a reviewer.
4. **No jargon, no product or tool names, no prices** (unless `config.md` says prices go in writing). Say what the work would do ("drafts a reply from your own price list within minutes, and a person approves it before it sends"), never how.
5. **Your facts only.** Credibility comes from the "What you stand on" section of `config.md`. Nothing on the never-claim list. No invented clients, results or metrics. One proof line at most.
6. **Disclose the method.** Say plainly that it was built from public information and first-hand checks, with no inside knowledge.
7. **Ask for nothing on the first touch.** One next step, worded as an invitation, taken from your offer in `config.md`. "Use this however you like. It's yours either way."
8. **One voice.** Use the person set in `config.md` all the way through.
9. **Two pages, hard cap.** If it runs long, cut a finding. Keep the white space.
10. **Business information only.** Never log or use an owner's home address, family details or anything personal.

## `/shadow-audit next`

Read `tracker.csv`. For each row whose `status` is not `dead`, `won` or `paused`, work out what is due from `day1_sent`: the day 4 call, the day 10 email, the day 18 connection note, then a fresh approach at about 90 days. List due and overdue touches. Draft each from that business's `outreach.md`, and refresh the day 10 email if the held-back observation has gone stale.

Remind the user: do not judge the campaign on a handful of sends. Let a full batch run its whole cadence, then change one thing at a time.

## What to expect

- The first few memos are slow. The study gets much faster once you know where to look.
- Most memos get no reply. A few start a conversation. That is normal for unrequested mail. Track your own numbers in the tracker and trust those over anyone's benchmark.
- The phone call usually matters more than either email.
- A warm forward beats a cold send. If anyone you know knows the owner, ask them to pass the memo on with one line.
- Objections are information. Log what was said in the tracker, and see the replies table in `outreach.md`.

## Sending rules

The skill prepares. The user sends. Before any email goes out, the user is responsible for the rules that apply where they are, such as a real mailing address and an opt-out line in the message. When someone asks to stop, mark the row `dead` and never contact them again.
