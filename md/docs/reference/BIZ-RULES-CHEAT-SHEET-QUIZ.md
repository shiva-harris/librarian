# Business Rules Cheat Sheet — Email-Ready Question Blocks


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

> We've documented 37 sections of checkout business rules in BUSINESS-RULES.md,
> but a lot of it is based on inference, observation, and Q&A sessions with one
> person. This document contains the questions we still need answered by the
> people who actually own each area.

---

## How to Use This Document

Each section below is a ready-to-send email. Copy the questions, add a brief intro
("Hey [name], I'm working on a checkout decision environment and want to make sure we're
modeling your area accurately — would you mind confirming or correcting these?"),
and send. Most questions are yes/no or short answer — should take 5 minutes to reply.

Questions are numbered so the recipient can reply inline: "1. Yes, 2. No, it's
actually 48 hours, 3. CSR can override" etc.

---

## Supply Chain & Inventory

These questions fill gaps in how we model inventory allocation, fulfillment routing,
and delivery scheduling. We've documented the customer-facing behavior (NLA, backorder,
partial availability) but need to validate the upstream mechanics.

1. **Partial shipment behavior** — When only some quantity is available, we model WSI
   as auto-adjusting to the available quantity and NOT backordering the remainder. The
   customer has to place a new order for the rest. Is that correct, or does partial
   availability ever result in a split shipment (some now, some later)?

2. **Backorder vs extreme backorder threshold** — We use 60 days past the original
   delivery estimate as the cutoff for "extreme backorder" (XBO). Is 60 days right?
   Is that threshold the same across all brands, or does furniture have a different
   threshold than small goods?

3. **Split shipment order numbers** — When an order ships in multiple packages (e.g.,
   3 items from 2 different DCs), does the customer see one order number with multiple
   tracking numbers, or do they get separate order numbers per shipment?

4. **DC allocation timing** — Is inventory allocated (reserved) when the customer adds
   to cart, when they start checkout, or when they click Place Order? We currently model
   a 20-minute cart reservation — is that the actual hold duration?

5. **Drop-ship items** — Do any WSI brands drop-ship directly from vendor warehouses
   to customers? If so, how does that affect delivery window estimates — does the
   vendor provide their own estimate, or does WSI standardize it?

6. **Inventory sync frequency** — How often does the e-commerce inventory count sync
   with the WMS? Real-time event-driven, or batched (hourly? every 15 minutes?)? We
   documented that cache can force-update during high-velocity selling — what triggers
   that?

7. **Store inventory for BOPIS** — Is store inventory a separate pool from DC inventory?
   Can a BOPIS reservation at a store reduce inventory that would otherwise be available
   for ship-to-home orders, or are they independent?

8. **White Glove scheduling** — After a White Glove item reaches the local delivery hub,
   who initiates the delivery window scheduling? Does the carrier call the customer, does
   the customer get a link to self-schedule, or does the DC assign a window?

9. **Perishable fulfillment** — Do WS perishable food items ship from the same DCs as
   hard goods and furniture, or from separate temperature-controlled facilities? We
   reference vendors like Corky's and Neesvigs for CYODD routing — are those the primary
   perishable fulfillment partners?

10. **Cross-brand fulfillment** — If a PB item is in stock at a WE DC that's closer to
    the customer than the nearest PB DC, can it ship from the WE facility? Or is
    fulfillment strictly brand-siloed?

---

## Loss Prevention & Fraud

We have minimal documentation on fraud and security rules (just login screening, order
screening, signal correlation, and card tokenization). These questions would help us
model realistic guardrails in Patina.

1. **AVS failure behavior** — When Address Verification fails (billing ZIP doesn't match
   card on file), is the order auto-declined, or is it flagged for manual review and
   potentially approved? We model two outcomes in Patina (close match + not found)
   — does that align with how AVS results are actually bucketed?

2. **Gift card velocity limits** — Is there a per-transaction cap on how many gift cards
   can be redeemed? We model a max of 10 combined gift cards + reward certificates per
   order. Is there also a rolling 24-hour limit on gift card redemptions per account?

3. **Split payment fraud signals** — Does splitting payment across 2 credit cards trigger
   additional fraud review, or is it treated the same as a single-card order?

4. **New address + high value** — Does shipping to a new (non-default) address on a
   high-value order trigger a fraud flag? If so, what's the dollar threshold?

5. **Promo code abuse controls** — Is there a limit on how many times a single promo
   code can be used per account? Per email address? Per credit card number? We know
   multi-use public codes are the norm — are there velocity checks on those?

6. **BOPIS pickup verification** — What identity verification happens at store pickup?
   Photo ID required? Order confirmation email sufficient? Does the threshold change
   for high-value orders?

7. **Guest checkout dollar limit** — Is there an order value above which guest checkout
   is blocked and account sign-in is required? Or is guest checkout available at any
   dollar amount?

8. **International shipping restrictions** — Are there specific countries that are
   auto-blocked for fraud reasons (beyond sanctions/embargo compliance)?

9. **Multi-account abuse** — Can someone create multiple Key Rewards accounts to stack
   new-member signup bonuses (the 10% first-purchase offer)? Is there any matching on
   name, address, or payment method to detect this?

10. **Billing/shipping state mismatch** — Does Loss Prevention flag orders where the
    billing address and shipping address are in different states, or is that considered
    normal (e.g., someone shipping a gift)?

---

## Customer Care / Contact Center

Understanding what customers actually call about helps us prioritize which flows need
the most polish and which error states need the clearest messaging.

1. **Top 3 checkout call drivers** — What are the top 3 reasons customers contact
   support during or immediately after checkout? Our guess: payment declines, delivery
   date questions, and promo code issues — is that close?

2. **Post-order delivery changes** — After an order is placed, can a CSR modify the
   delivery window or shipping speed? Or is it locked once the order enters fulfillment?

3. **Post-order item changes** — Can a CSR add or remove items from a placed order,
   or does the customer need to cancel the entire order and re-place it?

4. **Price adjustment window** — We documented that price adjustments exist and are
   handled through CS only. What's the actual window — if an item goes on sale within
   X days of purchase, does CS honor the lower price? Is it 7 days? 14 days? 30 days?

5. **Gift card partial payment** — When a gift card has insufficient balance to cover
   the order total, we model applying the full gift card balance and charging the
   remainder to a credit card. Is that correct? Does the customer ever see a "gift
   card balance too low" error, or does the split always happen automatically?

6. **BOPIS hold duration** — How long does the store hold a BOPIS order before
   canceling it? We haven't modeled this yet — is it 3 days? 7 days? Does the
   customer get a reminder notification before cancellation?

7. **White Glove rescheduling** — Once a White Glove delivery is scheduled, can the
   customer reschedule? How many times? Is there a fee for rescheduling, or is it
   free within a reasonable window?

8. **Split shipment customer confusion** — When an order ships in multiple packages
   on different days, how often do customers call asking where the rest of their order
   is? Is there proactive messaging ("Your order will arrive in 2 shipments") that
   reduces these calls?

9. **Protection plan claims** — When a customer needs to file an Allstate protection
   plan claim, do they call WSI or Allstate directly? What's the handoff — does the
   CSR transfer the call, give them a number, or initiate the claim on their behalf?

10. **Associate/employee orders** — Do associate purchases go through the same
    checkout flow as consumer orders (with discount applied at checkout), or is there
    a separate internal ordering portal?

---

## Shipping & Logistics

We've modeled 9 shipping rate tiers for standard parcel plus flat rates for White
Glove and Doorstep by zone. These questions validate the specifics and fill in gaps
around edge cases.

1. **Standard parcel rate tiers** — We model 9 tiers from $6 (orders under $15) up
   to 10% of merchandise total (orders over $300). Are those the actual breakpoints
   and rates, or have they changed recently?

2. **Free shipping scope** — We documented that there's no automatic free shipping
   threshold — it's always promo-driven (code, system-applied, or CBCC benefit). When
   a free shipping promo applies, does it cover all shipments in the order, or only
   standard parcel (not White Glove or Doorstep)?

3. **Next-day exclusions** — We block next-day shipping for White Glove, Doorstep,
   perishable, and personalized items. Are there other exclusions — oversized items,
   specific brands, specific DCs that don't support next-day?

4. **Next-day cutoff time** — We model 4:00 PM Pacific as the cutoff. Is that the
   actual cutoff? Does it vary by DC location (e.g., an East Coast DC might have an
   earlier Pacific-time cutoff)?

5. **Delivery estimate accuracy** — For "Arrives Mar 25 - Apr 2" style windows, what's
   the actual on-time delivery rate? Are there internal SLAs on delivery window
   accuracy?

6. **White Glove surcharge variability** — We model flat rates by zone ($179-$429
   depending on distance and order value). Is the White Glove surcharge actually flat,
   or does it vary by item weight, dimensions, or number of pieces?

7. **Automatic shipment consolidation** — If a customer orders 3 small items that
   could ship together from the same DC, do they automatically consolidate into one
   package? Or does each item ship separately by default? We built a customer-facing
   "ship together" opt-in feature — does anything like that exist in production?

8. **Holiday shipping cutoffs** — How far in advance are holiday order-by dates
   determined? Who sets them — the logistics team, merchandising, or marketing?

9. **Alaska/Hawaii specifics** — We model a flat $25 AK/HI surcharge. Is the actual
   surcharge flat or variable? Are any product categories excluded from AK/HI delivery
   entirely (e.g., White Glove, perishables)?

10. **International shipping** — Do any WSI brands ship internationally from US DCs,
    or is international fulfillment handled by a completely separate operation
    (different inventory, different checkout)?

---

## Payments & Financial

Payment logic is where checkout gets genuinely complex. We've documented CBCC/PLCC
cards, split payment, financing, and gift card rules, but some of the edge cases
need confirmation.

1. **Key Rewards tiers** — We model Gold (5% with Key Rewards Visa) and Silver (2%
   with phone enrollment). Is there a base tier for non-members who don't enroll, or
   is non-member truly 0% with no earning? Are there any other tiers (Platinum,
   etc.)?

2. **CBCC authorization order in split payment** — We auth the CBCC/PLCC card last
   when splitting across 2 cards. Is that correct? Is the reason fraud-related,
   loyalty-related, or something else?

3. **Affirm/financing threshold** — We model the "0% APR for 12 months" financing
   offer as available on orders $750+. Is that the actual threshold? Is it available
   on all brands, or are some excluded?

4. **Gift card + credit card split** — We model applying the full gift card balance
   first, then charging the remainder to a credit card. Is there a limit on how many
   gift cards can be applied per order beyond the 10-card combined cap we documented?

5. **Tax calculation base** — Is tax calculated on the post-discount subtotal (after
   promo codes) or pre-discount? We model post-discount. Does tax include shipping
   cost, or is shipping tax-exempt? We know Vertex handles the actual calculation —
   what inputs does Vertex receive?

6. **Pre-authorization hold duration** — How long does the auth hold on a credit card
   last before it expires? Is it 3 days, 7 days, or does it depend on the card
   issuer? For long-lead items (furniture on 8-week backorder), is the auth
   periodically renewed?

7. **Decline retry policy** — If a credit card is declined at Place Order, how many
   retry attempts does the customer get before the order is abandoned? Can they switch
   to a different card, or do they need to start checkout over?

8. **Refund tender** — Does a refund always go back to the original payment method?
   Can a CSR issue a refund to a gift card instead, even if the original payment was
   a credit card?

9. **Associate discount stacking** — Can an associate/employee discount stack with a
   customer-entered promo code? With a Key Rewards earn rate? We documented that
   different award types can stack (max 2) — does the associate discount count as its
   own award type?

10. **B2B payment terms** — Do B2B/trade accounts get net-30 or other payment terms,
    or do they pay at checkout the same as consumers? We model B2B as checkout-at-
    purchase with a trade discount — is that accurate?

---

## Registry & Loyalty

We've documented registry completion discount rules for PBK and WS with real exclusion
lists from the offer terms. PB and WE exclusion lists are still missing. These questions
validate what we have and fill the gaps.

1. **PB completion discount exclusions** — We have detailed exclusion lists for PBK
   (Baby Gear, mattresses, 19+ 3rd-party vendors) and WS (40+ premium vendor brands,
   grills/stoves, MSRP products). What are the PB-specific exclusions? Does PB exclude
   certain furniture vendors, lighting brands, or MSRP products?

2. **WE completion discount exclusions** — Same question for West Elm. We know WE has a
   registry and a completion discount, but the specific vendor and category exclusions
   haven't been documented. Does WE follow the same pattern as WS (long vendor
   exclusion list) or PBK (category-based exclusions)?

3. **PBK "limited-time-offer" pricing eligibility** — The PBK completion discount terms
   say it applies to "regular and limited-time-offer pricing items." WS only says
   "regular-price." Does this mean PBK registrants can get 15% off items with LTO
   pricing that WS registrants cannot? Is LTO pricing the same as sale pricing, or is
   it a distinct pricing tier?

4. **WS channel restriction** — WS terms say "unlimited online or telephone purchases
   only." Does this mean the WS completion discount is NOT redeemable in stores? PBK
   terms include in-store redemption via barcode. Is PB in-store eligible too?

5. **Clearance ending thresholds** — PBK excludes clearance ending in $0.99 or $0.97.
   WS excludes $0.97, $0.98, AND $0.99. Do PB and WE follow the PBK pattern (2
   endings) or the WS pattern (3 endings)?

6. **Cross-brand registry item restriction** — PBK terms explicitly say the discount
   "cannot be used on registered items from Pottery Barn, Pottery Barn Teen,
   Williams-Sonoma, West Elm, Rejuvenation, Mark & Graham or GreenRow." Does this
   restriction exist on all registry brands? If a PB registrant has WS items on their
   registry, can they use the PB completion discount on those WS items?

7. **PBT Wishlist vs Registry** — PBT has a Wishlist built on the same system as
   Registry, but no completion discount. Is there any post-event discount or incentive
   tied to Wishlists, or is the Wishlist purely a sharing/tracking tool with no
   financial benefit?

8. **Activation mechanics** — PBK requires clicking "Redeem" before each purchase. WS
   says "applied automatically to logged-in registrants after clicking 'Redeem.'" Is
   the WS redemption a one-time activation (click once, discount applies to all future
   orders in the window), or does WS also require per-purchase activation like PBK?

9. **Minimum gift-giver spend** — We documented a $100 minimum gift-giver spend as an
   anti-fraud guardrail. Is that threshold real and the same across all registry brands?
   How is "gift-giver spend" measured — total dollars purchased from the registry by
   all gift givers combined?

10. **Associate discount stacking with completion discount** — WS terms explicitly say
    the completion discount cannot combine with associate discounts. Does this exclusion
    apply to all registry brands, or just WS? Can a PBK associate use their completion
    discount on baby items that aren't in the Baby Gear exclusion list?

---

## Marketing & Promotions

We've documented promo codes, stacking rules, and exclusions, but the operational
details would help us model more realistic promo behavior in Patina.

1. **Standard promo exclusions** — We list made-to-order furniture, White Glove items,
   clearance, personalized items, gift cards, and select electrics as standard
   exclusions. Is that the complete list, or are there other categories we're missing?

2. **Promo + Key Rewards stacking** — Can a customer apply a promo code AND earn Key
   Rewards on the same order? Or does using a promo code reduce or eliminate the
   rewards earning?

3. **Sale price + promo interaction** — When an item is already marked down (sale price),
   does a percentage-off promo code apply to the sale price or the original regular
   price? We model it applying to the sale price.

4. **Free shipping promo scope** — Does a free shipping promo code (like SHIP4FREE)
   only waive standard parcel shipping, or does it also cover Doorstep and White Glove
   surcharges? We model it as standard parcel only.

5. **Promo code format** — Are promo codes always alphanumeric? Is there a standard
   length (6 characters? 8? variable)? Case-sensitive or case-insensitive?

6. **Birthday/anniversary promos** — Do Key Rewards members receive birthday or
   anniversary promos? Are those auto-applied at checkout or delivered as a code via
   email?

7. **Cart abandonment incentives** — Is there a timed discount that triggers after
   cart abandonment (e.g., "Come back for 10% off")? If so, how long after
   abandonment, and is it a system-applied promo or an emailed code?

8. **Cross-brand promo codes** — We documented that promo codes are NOT cross-brand
   (a WS code doesn't work at PB). But can two brands independently create the same
   code string? If so, does the system distinguish them, or would entering "SAVE20"
   on PB accidentally trigger a WS promo?

9. **Minimum purchase for percentage promos** — Do percentage-off promo codes have a
   minimum order value (e.g., "20% off orders over $100")? Or do they apply to any
   order size?

10. **Promo expiration timezone** — When a promo code expires at midnight, is that
    midnight Eastern, Pacific, or the customer's local timezone? This matters for
    the "last day" messaging we show in Sale Mode.

---