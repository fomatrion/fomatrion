# App Forge business model and pricing

Authority: the owner's explicit acceptance on 2026-11-16 of the commercial recommendations in the pricing discussion. [Approved commercial excerpts and recommendation record](../resources/prompts/2026-11-16-commercial-model-approved-excerpts.md) preserves the bounded source and research links. This page is accepted planning direction, not evidence of shipped billing, traction, willingness to pay or an approved operating budget. It supersedes the original lower lifetime prices and separate agent subscription proposal.

## Commercial strategy

- Keep Layouts, Graphics, Whiteboards, Slides and Designs free. Monetize their specialized personas; buying an app is not a prerequisite for hiring a persona that works in a free app.
- Let people become comfortable with the free tools before offering paid specialist apps. This is a conversion hypothesis to measure, not an observed conversion rate.
- Remain desktop first with minimal hosted services: agent routing, app/agent catalogue and store, and payment processing. Stripe is the intended processor; merchant eligibility, country, fees and integration remain to be established.
- Fund development through app receipts and recurring persona spending; defer preseed fundraising until traction. App annual subscriptions stay inexpensive, while premium lifetime purchases provide more upfront cash.
- Do not introduce monthly app subscriptions at launch. Annual billing and lifetime purchases reduce collection frequency and support the initial funding strategy.
- Do not open with per-seat team plans or cloud collaboration. The scale plan considers organization subscriptions only after the $10M annual business milestone, with funding or a substantial contract sufficient to support the added operations. Series A funding alone is not a commitment to ship a team product.
- Treat recurring agent use as the long-term growth engine. A large catalogue alone does not establish demand or recurring revenue.

## Accepted app price targets

Prices below are USD. Annual prices remain unchanged; most lifetime prices rise by 50%. These are commercial targets, not a claim that checkout or entitlements are implemented.

| App / offer | Annual | Lifetime | Change from original proposal |
|---|---:|---:|---|
| Layouts | Free | Free | Unchanged |
| Graphics | Free | Free | Unchanged |
| Whiteboards | Free | Free | Unchanged |
| Slides | Free | Free | Unchanged |
| Designs | Free | Free | Unchanged |
| Diagrams | No annual offer proposed | $10 | Unchanged |
| Photos | $10 | $60 | Lifetime was $40 |
| Wireframes | $10 | $60 | Lifetime was $40 |
| Waves | $20 | $120 | Lifetime was $80 |
| Models | $40 | $240 | Lifetime was $160 |
| Films | $40 | $240 | Lifetime was $160 |
| All Apps | $100 | $600 | Lifetime was $400 |

For the annually priced paid apps and All Apps, lifetime is six annual payments. The higher upfront price preserves affordable annual entry while increasing cash from customers who value ownership. At $600 instead of $400, two-thirds as many lifetime bundle sales collect the same gross amount; this is an arithmetic threshold, not a prediction of demand.

A clearly bounded $400 All Apps founding offer is an option, followed by the ongoing $600 lifetime target. No quantity, deadline or active promotion is approved. Do not advertise a permanent $400 price or invent scarcity.

“Lifetime” needs a published licence scope before sale: version coverage, future upgrades, new apps, support and product discontinuation. It does not imply lifetime persona access or funded AI inference. All Apps annual coverage and the entitlement to Diagrams after expiry also require a specification.

Commercial labels are retained from the pricing discussion. Product direction currently names UIUX and Layers; the relationship of Wireframes to UIUX and Layouts to Layers needs confirmation before creating SKUs. This page does not rename apps or expand implemented product scope; see [project direction](https://github.com/designizen/desktop/blob/e6148f0ddabe746b004ff4d2a8e40b5878119406/.agents/context/app-forge.md) and [creative direction](https://github.com/designizen/desktop/blob/e6148f0ddabe746b004ff4d2a8e40b5878119406/.agents/context/creative-direction.md).

## Persona wallet and hiring

Users fund a shared credit balance, choose a spending budget, and hire, unhire or switch individual personas. Switching should not require cancelling and creating a separate subscription for every persona. A persona is a reusable specialist product that can be hired by many customers; it is not a dedicated human worker.

The accepted rates are pilot targets to test, not measured willingness to pay:

| Persona category | Rate per active month | Required value proposition |
|---|---:|---|
| Entry | ₱49 | A narrow, useful style or task |
| Specialist | ₱149 | A recurring task with reliable results |
| Professional | ₱299 | A demanding workflow with demonstrated quality |
| Expert | ₱599 | Specialized work with substantial demonstrated value |

These are individual persona access rates, prorated while hired, rather than four mandatory wallet memberships. Hiring several personas consumes the shared budget at their combined rates. Proration time unit, simultaneous hiring, budget exhaustion and offline access are open implementation decisions; do not imply unlimited access for one tier price.

- Separate spending frequency from payment frequency. For example, fund ₱299 once and cap spending at ₱49 per month; the balance funds roughly six full months at that rate before any applicable fees or other spending.
- Carry forward unused paid credits initially. Define the exact refund, expiry and consumer terms before launch; the model does not rely on credits expiring unused.
- Show trial previews and clear rates so customers can discover preferred personas with less risk. Trial size and limits still need specification.
- Avoid a large annual wallet bonus initially. Prepayment already improves cash timing; an extra discount can unnecessarily reduce contribution.
- Record wallet deposits, delivered persona access and remaining obligations separately. A top-up is cash received, not automatically earned revenue or ARR.
- Replace the original $10–50/year or $2–10/month per-agent subscription proposal with this wallet direction for wallet customers. No parallel annual agent discount schedule has been approved.

## Philippines affordability and total customer cost

Keep individual annual app prices low. Using an illustrative ₱64/$ exchange rate, a $10 annual app is about ₱640 upfront, or ₱53 per month equivalent. This is annual billing, not a monthly payment offer. The $100 annual bundle is about ₱6,400 upfront and is intended for users who need several specialist apps; it is not the default entry purchase.

A free app plus a ₱149–299 monthly persona budget is a proposed affordable starting path. Customers may choose a lower budget and fewer hired periods. Do not require the All Apps bundle to obtain value from free apps or personas. No fixed PHP app pricebook or regional app discount has been approved.

The pricing discussion compared Canva's PH App Store listings at approximately ₱299–300 monthly and ₱2,490–2,500 annually. That is a channel-specific research snapshot, not an enduring price guarantee or proof that a whole market will pay. Canva also includes content and AI features; compare the complete customer cost and workflow value. See the [Canva pricing page](https://www.canva.com/en/pricing/) and [PH App Store listing](https://apps.apple.com/ph/app/canva-ai-video-photo-editor/id897446215); recheck before publishing comparisons. The [BPI FX page](https://www.bpi.com.ph/personal/bank/forex/rates) is the discussion's exchange-rate reference, not a fixed conversion policy.

Users pay separately for a compatible AI provider. App licences and persona credits do not include downstream model inference. Existing compatible-provider users are an early audience because they may have little incremental provider cost; new users must include any provider subscription or API spend in their affordability calculation. Provider compatibility and permitted integration must be verified for the actual product.

## Production, delivery costs and support

The owner reports a benchmark of one new persona every two days. This is a production benchmark, not a guaranteed release schedule or sales forecast. Reuse spreads creation cost over many hires, but evaluation, maintenance, documentation, version compatibility and support continue after release. Price higher tiers for demonstrated customer value rather than creation time alone.

The user-supplied Jev planning rate is $0.042 per million input tokens and $0 for output tokens. At an illustrative 1,000 billed input tokens per routing decision, that is $0.000042 per decision, or $42 per million decisions. This covers the router only; downstream inference, other APIs, hosting and payment costs are separate. Recheck vendor terms before budgeting: [Jev model information](https://docs.typesafe.ai/models), [Jev cost explanation](https://help.typesafe.ai/articles/5187202169-how-much-does-jev-cost).

Keep free-user support visible in operations even when desktop execution has little marginal hosting cost. Documentation, issue reporting, FAQs and community/self-service support channels are planned shortly after launch. Measure contact frequency and handling time before assuming those channels eliminate support work.

Planning formulas, rather than approved budgets:

- Support hours per month = active users × monthly contact rate × average handling minutes ÷ 60. For example, 10,000 users × 2% × 15 minutes = 50 hours; at an assumed $6/hour, that is $300 per month. These inputs are illustrative, not observed PH wages or actual contact rates.
- Contribution = earned sales/access revenue minus directly attributable payment fees, refunds, routing, delivery and support costs. Keep shared engineering, administration and growth spending visible when calculating operating profit.
- Payment cost depends on merchant location, currency, funding amount, billing products and payment method. Do not apply a US card tariff universally; confirm [processor pricing](https://stripe.com/pricing) for the chosen setup. Small wallet charges can be disproportionately expensive when fees contain a fixed component.
- Reserve cash for unused paid credits, refunds and continuing lifetime commitments. Upfront collections are financing capacity only after preserving the resources required to fulfil those obligations.

## Revenue illustrations and scale gates

The following comparison isolates the pricing changes. It assumes identical sales volumes and a full year of average active wallet spending. Values combine persona access delivered and app sales value before fees, refunds, tax and operating costs; accounting revenue recognition for annual and lifetime obligations must be specified separately.

| Illustrative configuration | Wallet access delivered | Annual app sales | Lifetime app sales | Total commercial value |
|---|---:|---:|---:|---:|
| Original price baseline | 1,000 × $60 = $60,000 | 200 × $100 = $20,000 | 50 × $400 = $20,000 | $100,000 |
| Accepted lifetime target | 1,000 × $60 = $60,000 | 200 × $100 = $20,000 | 50 × $600 = $30,000 | $110,000 |
| Higher repeat persona spending | 1,000 × $84 = $84,000 | 200 × $100 = $20,000 | 50 × $600 = $30,000 | $134,000 |

The second case increases gross commercial value by 10%; the third by 34%. Neither assumes those customers have been acquired or retained. The $84 wallet figure means $7 average monthly earned access spending across the year; it is not a newly approved USD wallet subscription. Raising prices or spending targets can reduce conversion and retention. Lifetime sales are not recurring revenue; wallet deposits are not a substitute for delivered access.

The planning sequence uses annual business scale, not valuation or cumulative deposits. Milestone amounts are scenario goals, not achieved traction or promised dates:

| Road to | Business focus | Evidence needed before expansion |
|---|---|---|
| $100k | Prove free-to-paid discovery, initial app cash generation and repeat persona use | Conversion, refunds, paid retention, contribution and support load |
| $1M | Make distribution and maintenance repeatable; fund essential operations from customer receipts | Acquisition cost, renewals, cohort contribution and a sustainable release/support workload |
| $10M | Scale individual desktop apps and recurring personas while retaining minimal hosted services | Strong repeat use, reliable catalogue quality and margins after staffing and support |
| $100M | Expand individual use and consider funded organization subscriptions after the $10M gate | Contracted demand, explicit organization scope, delivery capacity and economics that cover added infrastructure |

Organization subscriptions are a later option, not a launch dependency or an approved per-seat offer. Their price, packaging, collaboration features, infrastructure and service obligations remain open. A large contract or Series A can support the cost only after an explicit scope decision; do not build team infrastructure merely to populate a pricing page.

Do not reuse older economics-report prices or illustrative organization tariffs as the current pricebook. Recalculate scenarios with this page's app targets and tested wallet behavior. Financial models must distinguish cash collections, recognized revenue, recurring run rate and profit; reaching a revenue milestone alone does not establish a billion-dollar valuation.

## Measurement and unresolved launch decisions

Test lifetime pricing first, then persona tiers. Evaluate contribution per 1,000 active users alongside paid conversion, renewal, repeat hiring, wallet consumption, churn and refunds. Track production/maintenance hours per persona and free-user support load. Higher gross sales without retention or contribution improvement do not validate the change.

Open decisions before commercial implementation:

1. Final product/SKU names, app bundle membership, annual expiry and lifetime licence obligations.
2. Fixed PHP app prices, any regional eligibility, tax-inclusive display and FX policy; the USD app table and PHP persona pilots are not a complete international pricebook.
3. Processor availability, merchant country, fees, refunds, receipts, accounting revenue treatment and required consumer terms.
4. Wallet funding minimums, exact proration, hiring state, credits ledger, rollover/refunds, trial limits and enforcement when budgets are exhausted.
5. Founding-offer limits, if used; no campaign is active by virtue of this plan.
6. Persona quality gates and provider compatibility, plus the later organization offer and its funding requirements.

Marketplace payment implementation remains open in [project direction, Gap G-02](https://github.com/designizen/desktop/blob/e6148f0ddabe746b004ff4d2a8e40b5878119406/.agents/context/app-forge.md#gaps). Historical specs that defer payment, licensing or receipts remain accurate implementation records; this accepted commercial plan does not close those engineering gaps.
