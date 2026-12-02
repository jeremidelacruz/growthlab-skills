---
name: gtm-md
description: |
  Use when a founder or small team needs a go-to-market plan they can actually run, or when an LLM is about to write a GTM plan, a sales playbook, outreach or a launch calendar and knows nothing about who already bought, why, and through which channel. Also when someone says the plan "could be for any startup", "lists every channel", or "has numbers nobody gave it". Produces `gtm.md`: buying trigger, ICP by signals, positioning, one primary channel, price options to test, unit economics and runway built bottom-up, this week's message test, scripts, a 90-day calendar and an assumptions register. Triggers on: "gtm.md", "go-to-market", "GTM plan", "GTM playbook", "who do I sell to first", "which channel", "pricing tiers", "LTV CAC", "estrategia go-to-market", "plan de salida al mercado", "cómo consigo mis primeros clientes", "qué canal uso". Self-contained: no other skills required.
version: 0.1.0
author: GrowthLab (growthlab.mx)
license: MIT
---

# gtm-md

> GrowthLab-original content. MIT licensed (see repo `LICENSE`).

> **Purpose:** Produce `gtm.md`, a go-to-market file built from evidence. It works before launch,
> with the first customers, or for a new segment or product. It covers **who buys first, what makes them start looking, what you say, where you find them, what you charge, and
> what you test this week**. It is the third context file in the set. `product-marketing.md` says
> what you sell and to whom, `design.md` says how you look and sound, and `gtm.md` says how you
> reach the market and how you will know it is working.

**No skill dependencies.** This skill never calls another skill; everything it needs is inline.

---

## The set

This skill is one of six in the same repo. Three of them write a context file; three read them.

`product-marketing-md` writes `product-marketing.md` (what you sell, to whom, why they buy).
`design-md` writes `design.md` (how you look and how you sound). `gtm-md` writes `gtm.md` (how you
reach the market and what you test first). `landing-md`, `social-calendar` and `content-humanize`
read them.

**You need none of them to run this one.** If `product-marketing.md` exists, this skill reads it
and skips the questions it already answers. If it does not, the interview below covers the
minimum. Separate downloads from
[github.com/jeremidelacruz/growthlab-skills](https://github.com/jeremidelacruz/growthlab-skills).

---

## Why this works

Ask an LLM for "a go-to-market strategy for my startup" and you get a document that looks
complete. It covers every channel, uses three personas named after job titles, and puts a 5:1
LTV:CAC in a table nobody gave it a single input for. It is fluent and organized, and it could be
pasted into any other startup's folder without changing a word. That is the failure. **A GTM plan
that fits every company tells no company what to do on Monday.**

A model writes that plan because nobody told it the three things that decide a real GTM:

| Instead of | `gtm.md` makes it start from |
|---|---|
| "target SMBs in Mexico" | the **event** that makes one specific buyer start looking *this week* |
| "use LinkedIn, SEO, ads and events" | **one primary channel picked on evidence**: the one that already produced a paying customer, or before launch a labeled `candidate`; every other channel is an experiment |
| "LTV:CAC of 5:1" | lifetime value built from **your** inputs (ticket, margin, how long or how often they buy), with every guess marked |
| "test and iterate" | **one** message test for this week, with the metric and the kill rule written *before* it runs |

### The rules this skill runs on

1. **Your customer already wrote your message; your job is to find it.** It is in their own
   words: calls, chats, reviews, search queries. Nobody invents it in a brainstorm.
   Positioning that starts from the product sounds like every competitor. Positioning that starts
   from what the customer does today, and where that fails them, does not. **Whoever writes the
   message has to know the customers firsthand**: talk to them yourself, do not read a summary.
   Early on there are only a few, so talk to all of them.
2. **You don't sell the product. You sell who the customer becomes with it.** Samuel Hulick
   (UserOnboard) drew it with the fire flower: the flower is not what the player wants; the player
   wants to be the version of Mario who throws fireballs. A promise that describes the flower is a
   feature list. A promise that describes the customer *after* is positioning.
3. **The ICP on paper is a hypothesis. The ICP in reality is whoever actually buys.** Mane 'n
   Tail was formulated as a shampoo for show horses. Riders started using it on themselves, salons
   began re-bottling it into small sizes, and that market took the brand into mainstream retail.
   The first sales are there to show you which buyer is real. In our experience, some companies
   grow fastest right after they refocus on the buyer they did not plan for.
4. **Order matters: pain → message → channel → scale.** Scaling a channel before the message is
   validated only makes the failure more expensive.
5. **An ICP names someone you can write to today.** "Dental clinics in Monterrey" is a market,
   not a buyer. "Clinics that just lost a week of appointments to no-shows" is: the event tells
   you who is looking now and why.
6. **Do things that don't scale first; go mass only when something repeats.** Before an MVP, and
   right after it, the channel is you, one buyer at a time. Paul Graham's "Do Things that Don't
   Scale" calls it the "Collison installation": when someone agreed to try Stripe, the founders
   set it up on their laptop right there. Mass channels (paid, content at volume, partnerships)
   amplify what already works. They do not discover it.
7. **One primary channel, picked on evidence.** After launch, that is the channel that already
   produced a paying customer. The one you use most does not count. Before launch, it is the
   channel where you can reach buyers at their trigger moment, by hand, this week. You promote it
   to "validated" only after it produces a pre-sale or a paying customer. A channel is judged by
   the job it can do. Some channels start conversations and others capture existing demand, and a
   channel that is graded on the wrong job looks like a failure.
8. **Test more than one price.** Two price points (or two tiers) teach you more than one, and
   tying the charge to usage or outcome often fits better than a flat fee. A single price is fine
   when it is a deliberate, stated decision. Being the cheapest is not a strategy. Never invent a
   second tier just to have two: an untested tier is marked `[ASSUMED]` like any other number.
9. **Know your numbers, built from the bottom up.** Lifetime value depends on how you sell:
   subscription = ticket × margin × months retained; repeat purchase = ticket × margin × purchases
   per year × years; one-off sale = ticket × margin (plus referrals, if you can count them). A
   common benchmark from SaaS (David Skok) is LTV:CAC of at least 3:1. Treat it as a reference,
   not a law. Before launch, the most useful number is the **maximum CAC** that LTV allows: it
   tells you what a channel test may cost. A ratio computed from inputs nobody gave you is not
   evidence at all.
10. **A cheap test tells you *where* the funnel breaks.** It only tells you that if you can see
   the result. Before spending on a test, push one real conversion through end to end.
11. **Nobody tells a mother her baby is ugly, so pull is signal and push is noise.** Family,
   friends and your network buy to support you and rarely tell you the product is bad. Rob
   Fitzpatrick's *The Mom Test*: ask about their past behavior, never about your idea. Founders
   also push sales because investors ask for traction, but a sale you forced (a favor, a deep
   discount, someone you pressed into it) produces churn and hides whether a real market exists.
   The line is not "inside vs. outside the ICP": the horse-shampoo buyers were outside it. The line
   is **pull vs. push**. A stranger who buys on their own is signal, even if they are not who you
   planned for, so find out why. A network or forced sale is revenue but not evidence. So the
   answer to "keep searching for fit, or force sales to raise?" is neither: **sell to whoever buys
   on their own, force no one, tag every sale by source, compute fit signals only on the pull
   group, and report traction split by source with retention.** Investors sometimes back founders
   before there are sales; then they bet on the people, and honest numbers are part of what makes
   the people bettable.
12. **GTM is paid from the runway, and raising takes time too.** Months of runway = cash ÷ monthly
   burn. Count backwards: the round has to **close** before the cash runs out, and closing takes
   months. If the runway left when you start raising is shorter than the time a raise takes, that
   is the first alert of the plan, before any GTM spend. The GTM budget is whatever still leaves
   that buffer. If the plan does not fit, the plan changes, not the math.
13. **Product and marketing are one system.** No budget sells a product people do not keep
   using, and a good product that nobody can explain does not sell either. Read the numbers as a
   diagnosis. If people buy and then leave, it is a **product** problem: more GTM spend only
   speeds up the churn. If people who use it love it but few buy, it is a **message or channel**
   problem. That is why section 1 tracks retention next to sales, and why section 8 tests the
   message, not only the channel.
14. **Pick a motion: product-led, sales-led or hybrid.** In product-led growth (a term coined by
   Blake Bartlett at OpenView in 2016) the product itself acquires, converts and expands: free
   trial, freemium or self-serve onboarding, judged by time to first value and activation. It
   fits when the user is also the buyer, the ticket is low and the product can show its value on
   its own. Sales-led fits a high ticket, several people who decide, or a product that needs
   setup. Many companies end up hybrid: self-serve to get in, a person for bigger accounts. The
   motion decides which channels and metrics make sense, so it is chosen before the channel.
15. **Write down step 2: how users become money.** In the *South Park* episode "Gnomes" (1998),
   the underpants gnomes have a business plan: step 1, collect underpants; step 2, a question
   mark; step 3, profit. Many startups have the same plan: lots of users, no answer for step 2.
   Free users are not free: each one costs infrastructure, support and time. So the plan has to
   say **who pays, at what moment they decide to pay, what stays free and what it costs to serve
   a free user**. Count that cost as part of acquiring the paying ones: what you spend on free
   users ÷ the ones who convert to paid is part of your CAC. If step 2 cannot be written, there is
   no business model yet. There is a cost.

> **Field notes from our own agency** (these are why rules 7 and 10 exist):
> - We published **117 social pieces in two months and they sent 0 visits** to our site. The
>   accounts had no audience, so that was activity, not a channel. Search was the only channel
>   that worked, and our best page was leaking clicks because its title used our words instead of
>   the query people typed.
> - A landing-page test cost about **US$55 over 14 days and produced zero conversions**. The ads
>   were healthy (CTR of 3–8 %), so the test located the break precisely: the offer and the page.
>   It was cheap because we stopped it at the kill rule we had written in advance.
> - Separately, a conversion tag failed silently for weeks because of a URL filter. The ad
>   platform was optimizing on zero signal. Measure first, then spend.

---

## The stage decides the plan

Go-to-market is not only a launch plan. It is how any product reaches its buyers: before launch,
right after it, or when an existing business enters a new segment or launches a new product.
The schema is the same at every stage. **What counts as evidence changes**, so identify the stage
first and say it in section 1:

| | **Pre-launch** (no paying customers yet) | **First customers** | **New segment / new product** (business already sells) |
|---|---|---|---|
| The job of this plan | Prove that someone will pay **before** building more | Find what repeats | Check what carries over from the current business, and what does not |
| Evidence that counts | Discovery conversations, problem quotes, waitlist sign-ups, **pre-sales, deposits or letters of intent** | Where each paying customer came from | Current customers who match the new segment; the current channels' reach into it |
| Primary channel (section 5) | Where you can reach the trigger moment by hand this week, labeled `candidate` until it produces a pre-sale | The one that already produced paying customers | The current channel, if the new buyer is reachable through it; otherwise treat it like pre-launch |
| Pricing (section 6) | Two tiers to **test**: the pre-sale itself is the price test | Two tiers, sourced | Two tiers, priced against the new segment's own alternative |
| Unit economics (section 7) | Always a hypothesis. The useful output is the **maximum CAC you can afford**, so you know what a channel test may cost | Partly measured | Measured for the core business, assumed for the new segment |
| Message test (section 8) | **The core of the plan:** it validates pain, message and willingness to pay at once | Picks the winning message | Checks whether the current message works on the new buyer |

**Pre-launch is a full path, not a degraded one.** An honest pre-launch `gtm.md` is short on
facts and long on tests, and that is correct. The failure is the opposite: a pre-launch plan that
reads as if the channel, the price and the ratio were already proven.

---

## Inputs

Accept whatever the user has. In descending order of value:

1. **Evidence from real buyers.** Messages, emails, call notes, reviews, objections, why the last
   customers said yes and why the lost ones said no. This is the highest-value input. One pasted
   WhatsApp thread beats an hour of opinions.
2. **Existing context files.** `product-marketing.md`, a product spec, a pitch deck, a pricing
   page.
3. **The founder's account** of how each paying customer actually arrived.
4. **Nothing but an idea or a spec.** This is the pre-launch path (see the stage table). Ask
   for discovery conversations first: even five talks with possible buyers give you section 2.
   If there are none, the first test in section 8 is to have them.

If sources disagree (the deck says "enterprise", but every paying customer is a 5-person team),
record the conflict and ask which one is true. Never average them: a blurred ICP produces blurred
outreach.

**Privacy.** Customer messages carry other people's data. Before anyone pastes evidence into an
AI they do not control, tell them to remove names, phone numbers and emails. "Customer A, owner of
a 3-chair clinic" is enough. Financial inputs (cash, burn) can be given as ranges.

---

## The source rule

Everything you write about the business, its buyers, its channels, its competitors or its numbers
has to trace back to something you were given. **Not just numbers. Claims too.** That includes
how a buyer decides, what a competitor charges, which channel "works", how long a sale takes and
what a customer feels.

Three moves, in this order:

1. **Cite it.** It came from a context file, from evidence or from the person. Use it.
2. **Cut it.** If there is no source, delete the sentence. Rewriting it as something vaguer does
   not fix it.
3. **Mark it.** If the section structurally needs something you were not given, write it and mark
   the line `[ASSUMED — confirm before using]`. Then add it to the Assumptions register
   (section 12) together with the question that would resolve it.

**Nothing unsourced and unmarked ships.** This matters most in a GTM file, because GTM numbers
travel: they go into the pitch deck, into the fundraising model, into the board update. An
invented CAC in `gtm.md` becomes an investor's expectation three weeks later.

### When you cannot ask

If you are running unattended, or the questions cannot be answered, **do not stop and do not
assume silently.** Answer each open question with the most defensible assumption, mark it, and
put an `## Assumptions` block at the top of the file. The reader has to see the guesses before
the plan.

---

## Process

### Step 1 — Check for existing files

Look for `gtm.md`, `product-marketing.md` and any spec or deck in the project root and in
`.agents/`.

**Check whose a file is before you touch it.** Read only the first section of an existing
`gtm.md` and compare the company named there with the one you were asked about. If they do not
match, do not read on, do not merge and do not overwrite. Write `gtm-<business>.md` instead and
tell the person that both files now exist.

If `gtm.md` exists for the same business: summarize what it has, ask which sections changed, and
update only those. If `product-marketing.md` exists: read it fully, and skip every interview
question it already answers.

### Step 2 — Collect evidence before opinions

Ask for evidence first, because every later section depends on it:

> "Paste anything real from your buyers: messages, emails, reviews, call notes, the reason your
> last customer said yes, and the reason a lost one said no. Raw is better than summarized."

From it, extract **verbatim**: the problem in their words, the moment they started looking (the
trigger), what they used before, the objections, and the exact phrases they used to describe the
value. Keep quotes as quotes. *"I was chasing invoices on WhatsApp at midnight"* is an asset;
*"manual collections workflow"* is that asset with the value polished out.

If there is no evidence, say so plainly. Section 8 (the message test) then becomes the way to get
some, and the rest of the file is marked as hypothesis.

### Step 3 — Interview for the rest, one question at a time

Ask one question at a time, and only for what is still missing. The list below is a **pool, not
a script**: evidence and context files usually answer half of it, and a typical interview needs 6
to 10 questions. Ask the stage question first, because it decides which of the rest apply. Push
past polished answers to concrete ones:

- **First: "Do you have paying customers yet? If yes, how many? Is this for a new segment or
  product of a business that already sells?"** The answer sets the stage, and the stage decides
  the rest of the questions.
- Not *"who is your target?"* → **"Who was your last paying customer, and what had just happened
  to them when they found you?"** Pre-launch: **"Who was the last person who told you they have
  this problem, and what had just happened to them?"**
- Not *"what channels do you use?"* → **"Where did each paying customer actually come from? Name
  them one by one."** Pre-launch: **"Where did you find the people you talked to, and where
  could you find ten more like them this week?"**
- Not *"what makes you different?"* → **"What does your customer do today instead of using you,
  and where exactly does that fail them?"**
- **To customers, in depth: "Why did you buy from me and not from the competition?"** This is
  the single best question for finding the real ICP, as opposed to the paper one. The answer
  rarely matches the founder's differentiator, and when it doesn't, the customer is right. Follow
  with: "What almost stopped you?" and "Who else did you look at?" If the founder has not asked
  it yet, put it in section 8 as this week's test: five calls, one question.
- Not *"what's your pricing?"* → **"What do you charge, what does it cost you to deliver, and how
  do customers buy: monthly, repeat purchases, or once?"** Then ask how long they stay or how often
  they come back.
- **"How many hours a week can you really spend selling?"** The 90-day calendar is built on this
  answer, not on an ideal week.
- **"Of your paying customers, how many knew you before they bought (family, friends, network)?"**
  Ask it without judgment: those sales are fine; they just get counted separately.
- **"How much cash is in the bank, what is the monthly burn, when do you plan to start raising,
  and how long do you expect the raise to take?"** Section 7's runway check depends on it. Ranges
  are fine. If they prefer not to say, mark it `[TBD]` and say the plan's budget is unchecked. If
  they do not know how long a raise takes, mark it `[ASSUMED]` and say so.
- **"Who answers a new lead, and how fast?"** A good message is wasted if nobody follows up the
  lead it generates.
- **"What language do your buyers speak, and what language should the document be in?"**

If an answer is vague, ask for one concrete example instead of filling the gap yourself. "I don't
know" is a valid answer: it becomes a line in the Assumptions register, not an invented value.

### Step 4 — Write the file

Use the schema in "Output" below. Two neutral, filled examples: `references/gtm-template.md` (first customers) and
`references/gtm-template-prelaunch.md` (pre-launch: no paying customers yet).
Write in the language the user chose (default: the user's language). Keep the customer's quotes
in their original language.

### Step 5 — Verify, then hand over

Run the checks in "Verify before you hand it over" and report each result. Then tell the user:
*"Run this skill again after the message test closes. Section 8's result is the input for the
next version of this file."*

---

## Output — the `gtm.md` schema

Emit these sections in this order. Open with a one-line provenance note. This is a working file,
not a strategy deck: if a section has nothing real in it, say so in one line rather than padding
it.

```markdown
# Go-To-Market — [Company / Product]

*Source: [evidence / interview / product-marketing.md / spec] · Last updated: [date] · Status: [evidence-based | hypothesis]*

## Assumptions (only if running without answers)
- [assumption] — [why it is the most defensible guess]

## 1. Starting point
- **Stage:** [pre-launch | first customers | new segment / new product] — one line on what that means for this plan
- **Paying customers so far:** [number, with source] — **where each one came from:** [channel per customer]
- **Pre-launch evidence:** [discovery conversations · waitlist · pre-sales / deposits / LOIs, each with its count and source]
- **Traction by source:** [n] strangers who bought on their own (pull) · [n] of them outside the planned ICP → *why did they buy?* · [n] family, friends or network · [n] forced (favor, deep discount, pressed). Product-market-fit signals use only the pull group.

## 2. The buyer in their own words
- **Problem, verbatim:** "[quote]" — [who/where]
- **Trigger, the moment they start looking:** [event] — "[quote if any]"
- **What they do today instead:** [the real alternative, including "nothing" or "a spreadsheet"]
- **Objections heard:** "[quote]" · "[quote]"

## 3. ICP by signals
| | Weak ICP | ICP with signals |
|---|---|---|
| Who | [firmographics only] | [who + the trigger event] |
| How you find them this week | — | [the observable signal + where it shows up] |
- **Anti-ICP:** who to turn away, and why [sourced or `[TBD]`]
- **Buyer persona (the person inside the ICP):** who feels the pain · who decides · who pays [in B2C it is often one person; in B2B it rarely is]
- **ICP on paper vs. ICP in reality:** who we planned for → who actually bought, or replied, or pre-paid [evidence]. If they differ, say which one this plan follows, and why.

## 4. Positioning
- **The customer after:** who they become with the product, in their words. This is what you sell; the product is how they get there.
- **Alternatives:** [what they do today] → **Only we:** [capability] → **Which means:** [value, in their words]
- **Positioning sentence** (Geoffrey Moore's template): For [ICP] who [trigger or pain], [product] is the [category] that [concrete promise]. Unlike [enemy: the alternative that fails them], [differentiator].
- **What you replace:** [the current alternative and where it fails] · **What they get:** [a measurable result, not a feature list]

## 5. Channel
- **Motion:** [product-led | sales-led | hybrid] — why, in one line (who uses vs. who buys, ticket, does the product show its value alone?). If product-led: time to first value and activation metric.
- **Product vs. message diagnosis:** [buy and leave → product problem · use and love but few buy → message/channel problem · not enough data yet]
- **Primary channel:** [the channel that already produced a paying customer — or, pre-launch, the `candidate` where you can reach the trigger moment by hand this week, plus what promotes it: "validated after the first pre-sale"]
| Channel | Its job | Metric that judges it | Status |
|---|---|---|---|
| [primary] | [capture demand / start conversations / ...] | [metric] | validated |
| [other] | [...] | [...] | experiment |
- **Demand check:** do people already search for this category? [evidence or `[ASSUMED]`]. If nobody searches for it, search ads will not carry the plan.

## 6. Pricing
| Option | For whom | What it includes | Price | Value metric |
|---|---|---|---|---|
| [A] | | | [sourced or `[ASSUMED — to test]`] | [per seat / per use / per outcome / per unit] |
| [B] | | | [sourced or `[ASSUMED — to test]`] | |
- **Rule:** test more than one price point, or state why a single price is deliberate; "cheapest" is never the positioning.
- **Monetization (step 2):** who pays [user / company / third party] · the moment they decide to pay [the value or limit that triggers it] · what stays free · cost to serve one free user per month [sourced or `[ASSUMED]`] · free-to-paid conversion [sourced or `[ASSUMED]`]. Cost of free users ÷ paid conversions is added to CAC in section 7.

## 7. Unit economics (bottom-up)
- **How they buy:** [subscription | repeat purchase | one-off]
| Input | Value | Source |
|---|---|---|
| Ticket (per month, or per purchase) | | |
| Gross margin | | |
| Months retained, or purchases per year × years | | |
| **LTV** = ticket × margin × (months, or purchases per year × years) | | computed |
| CAC = (ad spend + the cost of selling time) ÷ customers won | | |
| **LTV:CAC** | | reference: ≥ 3:1 (SaaS benchmark) |
| Payback (months) = CAC ÷ (monthly ticket × margin) — subscriptions only | | computed |
- **Maximum CAC at 3:1:** [LTV ÷ 3]. Before launch, this is the main output: the ceiling for any channel test.
- **Status:** [verified | partly assumed | hypothesis]. Any `[ASSUMED]` input makes the ratio a hypothesis, and it has to be labeled as one.

**Runway check**
| Input | Value | Source |
|---|---|---|
| Cash in the bank | | |
| Monthly burn | | |
| **Months of runway** = cash ÷ burn | | computed |
| Month you start raising | | |
| Time a raise takes | | [founder estimate or `[ASSUMED]`] |
| **Runway left when you start raising** = runway − months until you start | | computed |
| **GTM budget that still leaves that buffer** | | computed |
- **First alert:** if the runway left when you start raising is shorter than the time a raise takes, put it at the top of the file, before anything else. That founder has a fundraising-timing problem before a GTM problem.
- If the GTM plan costs more than the budget, cut the plan. Do not stretch the assumptions to make it fit.

## 8. This week's message test
- **Test:** [cold outbound | ad A/B | fake-door landing | live pitch]
- **Variants:** A: "[value proposition]" · B: "[value proposition]"
- **Same audience:** [ICP from section 3]
- **Metric:** [replies + meetings | clicks + conversions | emails captured | repeated pain/objection]
- **Budget / volume:** [amount or number of sends]
- **Kill rule (written before it runs):** [e.g. "stop at 14 days or US$X with zero conversions"]
- **Measurement check:** [one real conversion pushed end to end before spending]
- **No kill rule, no test:** a test without a stop condition written in advance is just spend.

## 9. Sales motion and lead handling
- **Who answers new leads:** [person] · **target time to first contact:** [time]
- **Discovery questions:** 1. … 2. … 3. … (built from section 2's trigger and alternative)
- **Top objections → response in the customer's words:** [objection] → [response]

## 10. Scripts and copy
- **Cold email ×3** (one per variant + follow-up) · **DM ×2** · **Discovery call script**
- Every line uses section 2's verbatim language; no claim without a source.

## 11. 90-day calendar (at real cadence)
- **Real selling time:** [hours/week, from the interview]
- **Sample week:** day-by-day, sized to those hours
- **Days 1–30 / 31–60 / 61–90:** one goal each, with a gate: *don't move to the next block until [signal] repeats*
- **Scale only when it repeats:** the same channel brings the same kind of customer at least [n] times.

## 12. Assumptions register
| Gap | Current assumption | Question that resolves it | How / when we'll know |
|---|---|---|---|

## 13. Pitch-ready summary
One short paragraph each for the problem (in the customer's words), the ICP and trigger, the positioning, the channel and its evidence, the pricing, the unit economics with their status, and the traction so far **split by source** (pull from strangers · network · forced), with retention if there is any. Each paragraph carries its source, so it can go straight into a pitch deck without inventing anything.
```

---

## Verify before you hand it over

State the result of each check; don't just say "done".

| Check | Fails when |
|---|---|
| **No invented numbers** | A price, CAC, conversion rate, retention or market size appears without a source and without a `[ASSUMED]` mark |
| **Trigger is an event** | Section 3 defines the ICP only by size, sector or country, with no observable trigger |
| **Reality beats the paper** | Evidence shows a different buyer than the planned ICP, and the file ignores it |
| **The promise is the customer, not the product** | Section 4's promise describes features instead of who the customer becomes |
| **Mass only after repeat** | The plan puts money into paid or volume channels before anything has repeated (pre-launch: before a single pre-sale) |
| **Customer words are present** | Section 2 has no real quotes, only paraphrases (if there is no evidence, it must say so) |
| **Stage is stated** | Section 1 does not say pre-launch, first customers or new segment, or the file treats a pre-launch guess as a result |
| **Primary channel is earned** | The primary channel is called "validated" without a paying customer or pre-sale behind it (pre-launch: it must be labeled `candidate`) |
| **Motion and diagnosis are stated** | Section 5 has no motion (product-led, sales-led, hybrid), or the plan adds GTM spend while the evidence says customers buy and leave (a product problem) |
| **Channels are judged by their job** | A conversation channel is graded on clicks, or a demand-capture channel on likes |
| **Step 2 is written** | Section 6 does not say who pays and at what moment, or a plan with free users ignores what they cost |
| **Price is tested, not invented** | Section 6 has a single price with no stated reason, "cheapest" as the differentiator, or a second option invented without an `[ASSUMED]` mark |
| **Ratio is honest** | LTV:CAC is shown as fact while any of its inputs is assumed, or a subscription formula is used for a business that does not sell by subscription |
| **Customer data is anonymized** | Names, phone numbers or emails of customers appear in the file |
| **Network sales are separated** | Family, friends, network or forced sales are counted as product-market-fit evidence, or traction is reported without its source |
| **Unexpected buyers are investigated** | Pull buyers outside the planned ICP are dismissed as noise instead of asked why they bought |
| **The plan fits the runway** | The GTM spend leaves less runway than the raise needs, the "runway left when raising < time a raise takes" alert is missing from the top of the file, or the runway inputs are missing and that is not said |
| **Test has a kill rule** | Section 8 has no metric, no budget, or no stop condition written in advance |
| **Measurement before spend** | Section 8 spends money without checking one real conversion end to end |
| **Calendar fits the hours** | Section 11 schedules more work than the stated weekly selling time |
| **Leads have an owner** | Section 9 does not say who answers new leads, or how fast |
| **Every gap has a question** | An `[ASSUMED]` value is missing from the Assumptions register |

**A failed check is a stop, not a note.** Fix it, or mark the value and say so when you hand the
file over: *"this file has N open checks; don't take its numbers into a pitch deck until they
close."* Never pass a check by inventing the missing piece: the passing answer to a gap is
`[TBD — not asked]` plus a line in section 12.

---

## How to use `gtm.md`

Put it where the agent reads it first: the project root, or `.agents/gtm.md`, next to
`product-marketing.md` and `design.md`. One line in `CLAUDE.md` is enough:
`Before any sales, outreach, launch or pitch task, read product-marketing.md, design.md and gtm.md.`

Three habits keep it alive:

1. **Close the loop every test.** When section 8's test ends, record the result in the file and
   run this skill again. The winning variant becomes the message and the losing one becomes a
   note. The file improves one test at a time.
2. **Promote a channel only on evidence.** An experiment becomes primary when it brings a paying
   customer. It does not get promoted because it felt busy.
3. **Numbers flow one way.** The pitch deck, the model and the investor update take their numbers
   *from* `gtm.md`, with the same status labels, so a guess never turns into a fact on the way.

---

## References & credits

**No third-party skill, framework text or copyrighted material is reproduced here.** The schema,
process, checks and field notes are GrowthLab-original and MIT licensed.

The ideas build on well-known public frameworks, which are credited here by name:
- **Geoffrey Moore, *Crossing the Chasm*.** The positioning-statement template (section 4).
- **April Dunford, *Obviously Awesome*.** Positioning that starts from the customer's competitive
  alternatives (section 4).
- **Rob Fitzpatrick, *The Mom Test*.** Ask about past behavior, not about your idea, because
  people who love you will lie to be kind (rule 11).
- **David Skok (For Entrepreneurs).** LTV:CAC and CAC payback as the core unit-economics test
  (section 7).
- **Samuel Hulick, UserOnboard (2013).** The fire-flower illustration: you sell the improved
  customer, not the product (rule 2). The idea is credited here; the image is not reproduced.
- **Paul Graham, "Do Things that Don't Scale" (2013).** Manual, one-by-one acquisition before
  mass channels; the Stripe "Collison installation" (rule 6).
- **Mane 'n Tail.** A public example of the real market differing from the planned one (rule 3).
  Sources: Marketing Week ("The Mane Attraction") and the brand's own history page.
- **South Park, "Gnomes" (1998).** The underpants gnomes' three-step plan, used only as a
  reference to the missing step 2 (rule 15).
- **Blake Bartlett, OpenView (2016).** Coined "product-led growth" (rule 14).
- **Winning by Design.** The idea of judging a GTM system by its math and its repeatability
  before scaling it (sections 7 and 11).

**On lineage.** While designing this skill we studied several open-source GTM skills by LeadMagic
(`positioning-messaging`, `pricing-strategy`, `gtm-metrics`, `solo-founder-gtm`,
`founder-sales`; MIT). They shaped our thinking on intake order, tiered pricing and founder-led
selling. Nothing from them is copied; this is our own, much leaner take, built around the
evidence-first rule and the "kill rule before the test" discipline that our own campaigns run on.

Pairs with [`product-marketing-md`](../product-marketing-md/SKILL.md) and
[`design-md`](../design-md/SKILL.md) in this repo.

### About GrowthLab

These skills are the free half of a working method. [GrowthLab](https://growthlab.mx) is a
paid-media agency in México that runs its delivery on Claude Code. If you would rather have the
campaigns, the tests and the measurement *run for you* on top of this method, that is the paid
half: [growthlab.mx](https://growthlab.mx) · hola@growthlab.mx.
