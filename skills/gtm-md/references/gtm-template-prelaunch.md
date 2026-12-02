# Go-To-Market — Turnito (neutral worked example · PRE-LAUNCH)

*Source: founder interview + notes from 9 discovery calls + build spec · Last updated: 2026-03-04 · Status: hypothesis, test-led*

> A filled, fictional example of the **pre-launch path**: an MVP is being built and nobody has
> paid yet. Replace everything. Notice what changes compared with the Acme example. The facts are
> few and the tests do most of the work. The channel is a `candidate`, not a validated one. The
> unit economics answer "how much may a test cost?", not "how good is the business?".

> ⚠️ **Runway alert:** about 3.2 months of cash will be left when the raise starts, against a raise
> that may take 3–4 months `[ASSUMED]`. See section 7.

## Assumptions
- Clinics will pay monthly instead of per appointment — `[ASSUMED]`, tested in section 8.
- Runway inputs given by the founder; burn excludes founder salaries (they take none).

## 1. Starting point
- **Stage:** pre-launch. The job of this plan is to prove someone pays before building more.
- **Paying customers so far:** 0.
- **Pre-launch evidence:** 9 discovery calls with dental-clinic owners (notes) · 31 waitlist
  sign-ups from a one-page site · 0 pre-sales.
- **Traction by source:** of the 9 calls, 6 came from the founder's network and 3 from strangers
  (cold DMs). Treat the 6 network calls with care: they said what a friend would say. The 3
  stranger calls carry more weight.

## 2. The buyer in their own words
- **Problem, verbatim:** "Monday mornings my receptionist spends two hours calling people who
  won't show up." (stranger call #2)
- **Trigger:** a week with several no-shows in a row: "When three people don't come in one day,
  that's when I start looking for something." (stranger call #1)
- **What they do today instead:** the receptionist calls or sends WhatsApp reminders by hand, one
  by one.
- **Objections heard:** "My patients are older, they won't use an app." · "I already pay for
  software, I don't want another one."

## 3. ICP by signals
| | Weak ICP | ICP with signals |
|---|---|---|
| Who | Dental clinics in Monterrey | Clinic owners with 1–3 chairs who **just had a week of no-shows** |
| How you find them this week | — | Owners posting about cancellations in two local dentist groups; clinics with recent "they never confirmed my appointment" reviews |
- **Buyer persona:** the owner decides and pays; the receptionist feels the pain and uses the
  product every day. Both have to say yes.
- **ICP on paper vs. ICP in reality:** we planned for dental clinics. One stranger who signed up
  for the waitlist runs a **physiotherapy** practice. A single case is a clue, not a pattern. We
  will ask why she signed up (section 8) before chasing it.
- **Anti-ICP:** clinics with 10+ chairs that already have a call center `[ASSUMED]`.

## 4. Positioning
- **The customer after:** "a Monday with no calling list". The receptionist starts the day
  seeing patients, not chasing them.
- **Alternatives:** manual reminder calls/WhatsApp → **Only we:** confirmations by WhatsApp that
  reschedule themselves → **Which means:** "the empty chair gets filled, not just reported"
  `[ASSUMED — not yet heard verbatim]`.
- **Positioning sentence:** For small dental clinics tired of chairs left empty, Turnito is the
  WhatsApp confirmation service that fills canceled slots on its own. Unlike calling patients one
  by one, it works at 7 a.m. before the receptionist arrives.
- **What you replace:** the Monday calling list · **What they get:** fewer empty chairs per week
  (measured in the pilot, not promised as a number yet).

## 5. Channel
- **Motion:** sales-led for now. The owner pays, the receptionist uses it, and setup needs a person
  (connecting the clinic's WhatsApp). Self-serve can come later, once the setup is repeatable.
- **Product vs. message diagnosis:** not enough data yet. The pilots (section 11) are what will tell.
- **Primary channel:** `candidate`: founder DMs to owners who just posted about no-shows, plus
  walking into clinics in two neighborhoods, by hand. It is promoted to "validated" after the
  first pre-sale.
| Channel | Its job | Metric that judges it | Status |
|---|---|---|---|
| DMs to trigger posts | Reach the trigger moment | Replies → calls | candidate |
| Clinic visits (door to door) | Learn and pre-sell in person | Visits → pre-sales | candidate |
| Paid ads | Not yet | — | **blocked until something repeats** |
- **Demand check:** not checked; irrelevant until a channel is validated.

## 6. Pricing (to test)
| Tier | For whom | What it includes | Price | Value metric |
|---|---|---|---|---|
| Consultorio | 1 chair | Confirmations + auto-reschedule | `[ASSUMED]` test at $790 MXN/mo | per chair |
| Clínica | 2–3 chairs | + weekly no-show report | `[ASSUMED]` test at $1,490 MXN/mo | per chair |
- **Monetization (step 2):** the clinic owner pays; no free plan. They decide to pay when the
  pilot shows a filled slot that would have stayed empty `[ASSUMED]`. Free pilots cost WhatsApp
  API messages and founder time; that cost is counted in CAC.
- **The pre-sale is the price test:** a 50 % deposit for the first month of the pilot.

## 7. Unit economics (hypothesis)
- **How they buy:** subscription (monthly).
| Input | Value | Source |
|---|---|---|
| Monthly ticket | $790 | `[ASSUMED]` entry tier |
| Gross margin | 80 % | `[ASSUMED]` WhatsApp API + hosting estimate |
| Months retained | 10 | `[ASSUMED]` no data |
| **LTV** = 790 × 0.8 × 10 | **$6,320** | computed from assumptions |
| **Maximum CAC at 3:1** | **$2,107** | LTV ÷ 3 |
- **Status:** hypothesis. The only use of this table today is to set a ceiling: no channel test may
  spend more than ~$2,100 MXN to win one clinic.

**Runway check**
| Input | Value | Source |
|---|---|---|
| Cash in the bank | $200,000 MXN | founder |
| Monthly burn | $30,000 MXN | founder (no salaries) |
| **Months of runway** = 200,000 ÷ 30,000 | **~6.7** | computed |
| Month you start raising | month 3, after 5 paying pilots | founder |
| Time a raise takes | 3–4 months | `[ASSUMED]` founder had no estimate |
| **Runway left when you start raising** | 6.7 − 3 = **~3.7 months** | computed |
| **GTM budget that still leaves that buffer** | ~$15,000 MXN over 3 months | 200k − (3 × 30k) − 15k = 95k left ≈ 3.2 months |
- **Alert (borderline):** 3.2 months left against a 3–4 month raise. Spending the GTM budget
  turns a tight runway into a short one. The plan keeps paid channels at $0 and spends the budget
  only on pilot setup. The alert is repeated at the top of the file.

## 8. This week's message test
- **Test:** live pitch, door to door: 15 clinic visits + 20 DMs to trigger posts.
- **Variants:** A: "No more Monday calling list." · B: "Fill the chair that canceled."
- **Metric:** which pain owners repeat back; pre-sales (deposits).
- **Budget:** $0 + 8 founder hours.
- **Kill rule (written before it runs):** if 15 visits produce zero deposits, the problem is not
  the wording. Go back to discovery and ask why they didn't pay before changing the product.
- **Plus one question for every call:** "Why would you choose this over what you do today?"
  And to the physiotherapist: "Why did you sign up?"

## 9. Sales motion and lead handling
- **Who answers new leads:** founder · **target time to first contact:** same day.
- **Discovery questions:** 1. How many no-shows did you have last week? 2. What did your
  receptionist do about it? 3. What have you already tried?

## 10. Scripts and copy
(DMs and a door-to-door script built from section 2's quotes go here.)

## 11. 90-day calendar (at real cadence)
- **Real selling time:** 8 h/week
- **Days 1–30:** visits + DMs until there are 3 deposits. *Gate:* 3 pre-sales from strangers.
- **Days 31–60:** run the pilots by hand and measure empty chairs. *Gate:* 2 of 3 pilots renew.
- **Days 61–90:** only now consider a second channel. Ads stay blocked until a pattern repeats.

## 12. Assumptions register
| Gap | Current assumption | Question that resolves it | How / when we'll know |
|---|---|---|---|
| Willingness to pay | $790/mo | Will an owner leave a deposit? | 15 visits this week |
| Real ICP | dental clinics | Why did the physiotherapist sign up? | One call this week |
| Retention | 10 months | Do pilots renew? | Day 60 |
| "Fills the chair" value | assumed | Does auto-reschedule actually fill slots? | Pilot data |

## 13. Pitch-ready summary
- **Problem:** "Monday mornings my receptionist spends two hours calling people who won't show up."
- **ICP and trigger:** small dental clinics right after a week of no-shows.
- **Positioning:** fills canceled slots on its own, unlike calling patients one by one.
- **Channel:** candidate: door to door + trigger DMs. Not validated yet.
- **Pricing:** two tiers being tested through pre-sales.
- **Unit economics:** hypothesis. Max affordable CAC ~$2,100 MXN.
- **Traction, split by source:** 0 paying · 31 waitlist · 9 calls (3 from strangers).
