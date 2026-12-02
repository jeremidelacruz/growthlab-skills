# Go-To-Market — Acme Invoicing (neutral worked example)

*Source: founder interview + 14 pasted customer messages + product-marketing.md · Last updated: 2026-02-12 · Status: partly evidence-based*

> This is a filled, fictional example that shows the shape and the level of specificity to aim
> for. It continues the Acme example from `product-marketing-md`. Replace everything. Look at how
> each number carries a source or an `[ASSUMED]` mark, how the primary channel is the one that
> actually produced customers, and how the test has its kill rule written before it runs.

## Assumptions
- Gross margin of 85 % — `[ASSUMED]`: the founder estimated infra + payment fees; it is not
  measured yet. Logged in section 12.

## 1. Starting point
- **Paying customers so far:** 23 (source: billing dashboard, Feb 10).
  **Where each one came from:** 17 from replies to the founder's posts in two freelancer
  communities · 4 referrals from existing users · 2 from a podcast mention.
- **Stage:** first customers. Something is repeating (community replies). It is not scaled yet.
- **Traction by source:** 21 strangers who bought on their own (pull: 17 community + 4 referrals)
  · 2 from the founder's podcast-host friend's mention (network) · 0 forced. Fit signals use the 21.

## 2. The buyer in their own words
- **Problem, verbatim:** "I finish the project on Friday and the invoice goes out two weeks
  later because I dread it." (customer DM)
- **Trigger:** a client pays late, and they spend an evening rebuilding an invoice:
  "Spent my Sunday redoing an invoice in Google Sheets. Never again." (community post)
- **What they do today instead:** a spreadsheet template + manual reminder emails.
- **Objections heard:** "Is $12 worth it if I only send 3 invoices a month?" · "Will my clients
  see your brand on it?"

## 3. ICP by signals
| | Weak ICP | ICP with signals |
|---|---|---|
| Who | Freelancers in the US | Solo freelancers who **just posted about a late payment** or about hating invoicing |
| How you find them this week | — | Searching "late payment" and "invoice" threads in the two communities that produced 17 customers |
- **Anti-ICP:** studios with a bookkeeper (source: 3 churned accounts, all with one).
- **Buyer persona:** one person feels the pain, decides and pays: the freelancer.
- **ICP on paper vs. ICP in reality:** planned for designers; 6 of the 21 pull customers are
  translators (billing data). Asked two of them why: "I bill per word and invoices were a mess."
  Still a clue, not a pattern. Logged in section 12.

## 4. Positioning
- **The customer after:** "I get paid without chasing anyone" (customer review). That is the
  freelancer they become; the app is how they get there.
- **Alternatives:** spreadsheet + manual reminders → **Only we:** finished project → sent invoice
  in three taps, and the follow-up is automatic → **Which means:** "I get paid without chasing
  anyone" (customer review).
- **Positioning sentence:** For solo freelancers who just got paid late again, Acme is the
  invoicing app that gets the invoice out the day the work ends and chases the payment for you.
  Unlike a spreadsheet, it follows up on its own.
- **What you replace:** the spreadsheet that never sends a reminder · **What they get:** invoices out the
  same day.

## 5. Channel
- **Motion:** product-led with a founder-led assist. The freelancer is user and buyer, the
  ticket is low, and the app shows its value with the first invoice. Activation = first invoice
  sent within 24 h of sign-up `[ASSUMED metric — not tracked yet]`.
- **Product vs. message diagnosis:** 14-month retention says people keep using it → not a product
  problem. Growth is limited by reach, so this is a channel question.
- **Primary channel:** founder replies in two freelancer communities (17 of 23 customers).
| Channel | Its job | Metric that judges it | Status |
|---|---|---|---|
| Community replies | Start conversations with people at the trigger moment | Conversations → trials | validated |
| Referrals | Capture trust | Referred trials per month | experiment (4 customers, no program yet) |
| Search ads | Capture existing demand | Cost per trial | experiment — `[ASSUMED]` demand; see demand check |
- **Demand check:** "freelance invoice app" volume not checked yet — `[ASSUMED]`. Logged in
  section 12 before a cent goes to search.

## 6. Pricing
| Tier | For whom | What it includes | Price | Value metric |
|---|---|---|---|---|
| Solo | Up to 5 invoices/month | Invoices + automatic reminders | $6/mo `[ASSUMED — new tier]` | invoices sent |
| Pro | Unlimited | + payment reconciliation | $12/mo (source: pricing page) | — |
- **Monetization (step 2):** no free plan; a 14-day trial, then the freelancer pays. They decide
  to pay when the first automatic reminder gets them paid (customer DMs). Cost of a trial user:
  ~$0.40 `[ASSUMED — hosting estimate]`.
- The new Solo tier answers the most frequent objection ("only 3 invoices a month").

## 7. Unit economics (bottom-up)
- **How they buy:** subscription (monthly).
| Input | Value | Source |
|---|---|---|
| Monthly ticket | $12 | pricing page |
| Gross margin | 85 % | `[ASSUMED]` founder estimate |
| Months retained | 14 | billing data, first 23 customers (small sample) |
| **LTV** = 12 × 0.85 × 14 | **$142.80** | computed |
| CAC | ~$20 | founder time: ~1 h per customer, valued at $20/h `[ASSUMED]` |
| **LTV:CAC** | **~7:1** | hypothesis: two inputs are assumed |
| Payback = 20 ÷ (12 × 0.85) | ~2 months | computed |
- **Maximum CAC this allows at 3:1:** $47.60. That is the ceiling for any paid test.
- **Status:** partly assumed. The ratio does not go into a pitch deck until margin and CAC are
  measured.

**Runway check**
| Input | Value | Source |
|---|---|---|
| Cash in the bank | $40,000 | founder |
| Monthly burn | $4,000 | founder (bootstrapped) |
| **Months of runway** | **10** | computed |
| Month you start raising | not planning to raise | founder |
| **GTM budget** | up to $47.60 per customer (max CAC); $300/mo cap on tests | founder decision |
- No raise planned, so no fundraising alert. The cap keeps tests below the max CAC.

## 8. This week's message test
- **Test:** cold outbound (community DMs to people who posted about a late payment)
- **Variants:** A: "Get paid without chasing anyone." · B: "Invoices out the same day the work ends."
- **Same audience:** section 3's signal (late-payment posts, last 30 days)
- **Metric:** replies, then trials started
- **Volume:** 40 DMs per variant
- **Kill rule (written before it runs):** after 80 DMs, if neither variant gets at least 5 replies,
  stop. The problem is the trigger or the audience, not the wording.
- **Measurement check:** one test trial created end to end with a tracked link before sending.

## 9. Sales motion and lead handling
- **Who answers new leads:** the founder · **target time to first contact:** same day
- **Discovery questions:** 1. When did a client last pay you late? 2. What did you do that
  evening? 3. What do you use today to send the invoice?
- **Top objection → response:** "Is it worth it for 3 invoices a month?" → "That's what Solo is
  for: $6, and it chases the late one for you."

## 10. Scripts and copy
(3 cold DMs, 2 follow-ups and the discovery script go here. Each one is built from the quotes in
section 2.)

## 11. 90-day calendar (at real cadence)
- **Real selling time:** 6 h/week (founder interview)
- **Sample week:** Mon 1 h finding trigger posts · Tue–Thu 1 h/day DMs and replies · Fri 1 h demos
  · Sat 1 h writing the update to customers
- **Days 1–30:** run the message test and launch the Solo tier. *Gate:* one variant beats the other.
- **Days 31–60:** start a referral program. *Gate:* at least 5 referred trials.
- **Days 61–90:** search-ads test capped at the $47.60 max CAC. *Gate:* the demand check passed.

## 12. Assumptions register
| Gap | Current assumption | Question that resolves it | How / when we'll know |
|---|---|---|---|
| Gross margin | 85 % | What do infra + payment fees cost per customer? | Pull the processor report, this week |
| CAC | ~$20 | How many hours does each customer really take? | Time-log the next 10 customers |
| Solo tier price | $6/mo | Will 3-invoice users pay $6? | Offer it to the 5 users who raised the objection |
| Search demand | unknown | Do people search for this? | Keyword volume check before day 61 |
| Translators as ICP | a clue (6 of 21) | Do translators retain like designers? | Compare retention at day 60 |

## 13. Pitch-ready summary
- **Problem:** "The invoice goes out two weeks later because I dread it." (customer DM)
- **ICP and trigger:** solo freelancers right after a late payment.
- **Positioning:** invoices out the same day, with follow-up on autopilot. Unlike a spreadsheet,
  it chases the payment.
- **Channel:** community conversations produced 17 of 23 paying customers.
- **Pricing:** two tiers: $6 Solo (new, being tested) and $12 Pro.
- **Unit economics:** LTV $142.80; LTV:CAC ~7:1 *(hypothesis: margin and CAC are not measured
  yet)*.
- **Traction, split by source:** 23 paying customers: 21 pull (17 community, 4 referrals) and 2
  network; 14-month observed retention (small sample).
