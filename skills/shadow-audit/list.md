# The prospect list

Build it in batches. Score every candidate, work the top ten first, then add about ten a week.

## Tracker header

Create `prospects/tracker.csv` with exactly this line if it is missing:

```
slug,business,industry,town,size_proxy,owner,role,contact_route,signals,money,pain,access,score,status,memo_ready,day1_sent,day4_call,day10_email,day18_note,reply,meeting,paid_work,next_touch,folder,notes
```

`status` moves through: `candidate`, `memo_ready`, `sent`, `talking`, `paid_work`, `won`. Or it ends at `quiet`, `dead` or `paused`.

Dates are YYYY-MM-DD. `signals` is short quoted evidence separated by ` | `.

## Where candidates come from

1. Job boards: office-shaped roles inside your catchment.
2. Map search: a handful of everyday categories across your catchment, two minutes each (heating and cooling, plumbing, roofing, electrical, pest control, property management, insurance agencies, dental and medical clinics, bookkeeping, law firms, auto repair, staffing, small manufacturing).
3. Trade directories, association member lists and chamber directories (public listings only).
4. Your own history: former employers, suppliers, customers, people you have met. These are warm. They get a conversation, not a cold memo.
5. Local awards and growth lists.
6. People you have already told about your business.

Use the catchment and size band in `config.md`. Judge size from what is public: team page, vehicles, locations, review volume, listed headcount. Leave off franchise outlets (list the franchisee group instead), government bodies and corporate-owned branches. Anything under your size band goes on only with the note "projects only".

## Signals that the office is stretched

Look for two or three that line up. One alone proves nothing.

- Several office job ads at once, or the same ad reposted.
- A chat widget that is broken or is only a contact form.
- Reviews about response time, callbacks or quote delays. A four-star business whose one-star reviews are all about slowness is a better fit than a three-star business with scattered complaints.
- Repeated hiring for the same routine role.
- A stale site or news page.
- The owner or manager answering the main line in the middle of a weekday (from the user's own call).

## Scoring (1 to 3 each; the sum is the score)

- **Money:** could they afford your offer without strain? (1 doubtful, 3 clearly)
- **Pain:** how many public signals line up? (1 one, 3 three or more)
- **Access:** do you know anyone there, or anyone who knows the owner? (1 cold, 2 second-hand, 3 direct)

Sort by score. The top ten get the full `/shadow-audit` run first.

## One sentence about who you serve

Write it once and revise it after a few months of results:

"I help [size band] [industry] businesses in [catchment] with [the problem you fix]."

If you have not picked an industry yet, build the list across two and let the signal counts help you choose.
