# Outside study

Goal: 4 to 8 evidenced observations about where time and money leak, plus one rough cost frame for each. Everything comes from something you saw or something the user tested. If a claim has not been checked, cut it.

Use whatever browser or web-reading tools the session has. Read pages. Do not fill in or submit anything on them.

## Desk checks (you do these)

| # | Check | Where | What to look for | Log as |
|---|---|---|---|---|
| 1 | **The business in one paragraph** | their site (home, about, services, contact) | what they sell, to whom, service area, rough size (staff page, vehicles, locations, years operating) | context, not a finding |
| 2 | **Every way a customer reaches them** | contact page, header and footer, map listing, social pages | phone only? form? chat widget? booking link? text line? hours listed? an after-hours promise? | each channel, and whether it is staffed after hours |
| 3 | **The quote or booking path** | the site, walked as a customer would (do not submit) | steps to a quote, "we'll call you back", forms to print, "call for pricing" | the path and its step count |
| 4 | **Reviews** | the map listing and the review sites that fit the trade | read the most recent 30 or so. Count operational complaints: slow reply, no callback, quote delays, scheduling mix-ups, billing errors, "had to call three times". Note what people praise too. | count out of total, 1 or 2 short quotes (no names), date range |
| 5 | **Job ads** | their careers page and the main job boards | office-shaped roles: receptionist, office manager, dispatcher, scheduler, billing, customer service. Several at once, or one reposted, suggests the office is stretched. Save the duty lines word for word. | role, duties quoted, date posted, pay if listed |
| 6 | **Chat widget** | their site | is there one, what does it claim to do, is it only a contact form, does it say who answers. Do not type into it. That is a test-kit item. | present or absent, and what it says |
| 7 | **Freshness** | blog or news, last social post, copyright year, events page, hiring banners | stale content means nobody owns it | last-updated dates |
| 8 | **The decision-maker** | about page, map listing, the company's public profile, the public business register if needed | name and title of the owner or general manager, and the public business email or main line. Business contact details only. No home addresses, family or personal details. | name, title, contact route, source |

### Practical notes

- **Check ownership first.** Look for "now part of", "formerly", or a rebrand banner, and for a review count far above local peers. A business that looks independent can turn out to be a branch of a larger group, which puts it out of scope.
- **Searching.** General web search is thin for small local businesses. Search the business name, then open its map listing.
- **Reading reviews.** Open the listing's reviews, sort by newest, and expand each one so you read the whole text.
- **The website link on the listing.** Open it and check that it loads (`curl -s -o /dev/null -w "%{http_code}" <url>`). A dead or lapsed site is a strong finding, and a kind one to pass on.
- **Owner email.** Often it is not public. A message to the business page or the day 4 call is the route. Say which in `outreach.md`.
- **Thin pain.** If the reviews glow and nothing lines up, say so and score pain as 1. A thin memo is worse than no memo.

Stop when you have enough for three strong findings and one in reserve.

## First-hand tests (the user runs these): test-kit.md template

```markdown
# Test kit: <Business> (prepared <date>)
Run these from your own phone and email, as a real prospective customer would. Note the exact times.

## 1. Enquiry response time
Send through: <their form / email / text line>
Message (copy exactly): "<a real, specific request this business would get, e.g. 'Hi, I need a quote to <service> at a <size> <property> in <town>. Is next week possible? Best number is ___.'>"
Sent at: ____  First reply at: ____  Reply was: human / automated / none   Channel: ____

## 2. After-hours call
Call <main number> at about <7:30 PM on a weekday, or Saturday morning>.
Picked up? __  Voicemail? __  Voicemail says: ________  Called back? when: ____

## 3. Their chat widget (if present)
Ask these three, one at a time:
1. "<a pricing or availability question>"
2. "<a 'do you do X in <town>' question>"
3. "<a 'what happens next / how fast' question>"
Answered correctly: _/3   Handed to a person? __   Anything wrong or made up? ____

## 4. (Optional) Weekend email
Email <address> on Saturday morning with a simple question. Who replied, and when: ____
```

Write questions that match the business. Include only the tests that fit (no chat widget, no test 3). Tests are run honestly, under the user's real name, as a real enquiry. If the user already knows the business, they skip the tests. Nothing is faked.

## Arithmetic (frames, not facts)

Formula: **instances per week × minutes each ÷ 60 × loaded hourly rate × working weeks per year**. State every input.

Take the hourly rates and working weeks from `config.md`. When their own job ad lists pay, use that figure, times 1.3 for taxes and overhead.

Sources for the inputs, strongest first:

1. Their own numbers (job-ad pay, "we answer 200 calls a week", review counts).
2. The user's first-hand test (a reply that took 41 hours).
3. A stated, modest assumption ("if the front desk handles 30 enquiries a week at about 6 minutes each...").

Missed-revenue frames (slow replies, unanswered after-hours calls) persuade most and are the easiest to overstate. Use: "if one job a month goes to whoever answers first, that is roughly $<their typical job> × 12 a year." Take the job size from their own pricing or reviews, or from a cautious figure that you label as an assumption.

Round down. Give one number per finding. Never add the three findings into a headline total. A total needs measurement from inside the business, and the memo has none.
