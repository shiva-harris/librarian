# CHANGELOG — Patina Checkout Decision Environment
## Tracks every version bump with what changed, why, and root cause for bugs.

---

### v1.0.8.83 — Fix sticky order summary in Furniture Checkout

The Furniture Checkout order summary sidebar had `md:sticky md:top-20` but
never actually stuck while scrolling. Root cause: the root container used
`overflow-x-hidden`, which creates a new scroll context and breaks
`position: sticky` for all descendants. Changed to `overflow-x-clip` —
same visual clipping of horizontal overflow, but no scroll container created.

Added IntersectionObserver on the bottom Place Order section: when it scrolls
into view, the sidebar releases from sticky so both Place Order buttons
don't compete for attention simultaneously.

---

### v1.0.8.80 — Inventory status note: breathing room + left rule

Made to Order / Quick Ship notes were `mt-3` with nothing between them and
the protection plan card below. Important copy squashed into the layout.
Fixed: `mt-6 mb-2`, accent-colored left rule (`border-l-2` at 35% opacity),
bold label in primary text color. Same treatment as the damage reassurance
note — visual weight without a box.

---

### v1.0.8.79 — Multi-item WG: remove per-item delivery card entirely

The group header owns delivery: method, window, promise. Repeating it per item
adds noise, not confidence. Removed all per-item delivery cards and disclosure links
from multi-item WG groups. The only per-item delivery content worth surfacing is a
non-standard inventory status (Made to Order, Quick Ship) — shown as a single inline
note in `text-sm` when the status isn't the default "In Stock."

Single-item WG carts still show the full DeliveryDetailCard as before.

---

### v1.0.8.78 — Compact delivery summary: replace box-with-one-word with informative row

Multi-item WG compact mode was showing a bordered card whose entire content was a single
inventory status badge ("IN STOCK" or "MADE TO ORDER"), followed by a tiny "View delivery
& product details ›" link that looked like an afterthought. A whole box for one word, with
the actually useful information buried behind an unassuming link.

Fix: removed the compact `<DeliveryDetailCard>` entirely. The `<details>/<summary>` element
now contains a proper summary row — WG icon + "White Glove · Est. [window]" on the left,
"Delivery details ›" CTA on the right. The customer sees delivery method and window
immediately; clicking expands to the full card with timeline, checklist, inventory status,
and scheduling copy. No wasted box. No hierarchy inversion.

---

### v1.0.8.77 — Furniture Buyer's Dilemma: all five anxieties addressed

Grounded the furniture checkout fully in the Furniture Buyer's Dilemma framework. Four
anxieties that were still only partially addressed are now resolved:

**Spatial anxiety** (`FurnitureCheckoutPage.jsx`): Added "Confirm it fits →" link to every
WG item whose `itemTypeId` is in `MEASURE_GUIDE_TYPES`. Clicking opens `MeasureGuideFlyout`
with item-specific dimension guides, checklists, and pro tips. The customer can confirm fit
right at the moment of commitment — not buried on a PDP they already left.

**Permanence — protection reframe** (`ProtectionPlanCard.jsx`): Rewrote all nine
`PROTECTION_HEADLINES` from generic upsell language ("Add Protection Plan", "Protect Your
Purchase") to reassurance framing ("Protect What You've Chosen", "Protect This Piece",
"Built to Last — Keep It That Way"). Added per-year cost display (~$117/year for a 3-year
plan) so the price has structural context. CTA changed from "Add Protection Plan" → "Protect
This Piece" and "Plan Added" → "Protected ✓". The message is now "you've chosen well —
protect it," not "add an upsell."

**Buyer's remorse in advance + financial gravity** (`OrderReviewSection.jsx`): Four changes:
(1) Subheading changed from the passive "Let's make sure everything is perfect..." to the
deliberate "Take a moment — every detail, confirmed." Updated in component fallback and both
patina/galleria copy keys in `copy-system.js`. (2) Financial decision summary block added
below totals — shows financing installments ($X/mo at 0% APR), Key Rewards earnings, and
protection cost per year. Turns the total from a wall into a structured decision. (3) WG
delivery confirmation note added ("Your delivery team will confirm your window 24 hours
before arrival") — makes the post-order experience concrete. (4) Value framing condition
fixed: removed the `shipping > 0` gate that was suppressing the WG value note on free-
shipping orders. WG service value exists regardless.

`FurnitureCheckoutPage.jsx` now passes `financingChoice`, `monthlyPayment`, `earnDollars`,
and `protectionTotal` to `OrderReviewSection`. `orderDeliveryType` already passed; added
handling in `OrderReviewSection` to use it for WG detection.

---

### v1.0.8.76 — Furniture Confidence Gaps: middle-ground styling for Phase 1 elements

Feedback on v1.0.8.75: the footnote-only approach went too far — content was too easy
to miss. Revised all three Phase 1 elements to sit between the original loud callout
blocks and invisible tiny footnotes: compact, readable, not dominant.

**Scheduling copy** (`DeliveryDetailCard.jsx`): Stays `text-xs` but lifted from
`text-gray-400` to `text-gray-500` with `leading-relaxed`. Visible as contextual
information, not competing with the delivery window or checklist above it.

**Damage reassurance** (`DeliveryDetailCard.jsx`): `text-xs text-gray-500` with a thin
2px left rule in a muted accent color (35% opacity in light, 60% in dark). Enough
visual structure to catch the eye and signal "this is a commitment," but no background
fill, no padded box — just a ruled note that reads inline with the card content.

**Value framing** (`OrderReviewSection.jsx`): Restored to `text-xs text-gray-500` with
`leading-relaxed` and slightly longer copy ("White Glove includes assembly, room-of-choice
placement, and packaging removal — a $200+ value.") — the original copy length was right,
just the styling needed toning down from the v1.0.8.74 version.

---

### v1.0.8.75 — Furniture Confidence Gaps: reduce visual clutter, anchor phone block to WG section

Two UX fixes from Phase 1 feedback.

**Clutter reduction** — All three Phase 1 additions (damage reassurance, scheduling copy,
value framing note) were visually too heavy and made the checkout feel cluttered.
- `DeliveryDetailCard.jsx`: Damage reassurance dropped from a padded, bordered callout
  block to a single `text-xs` footnote. Scheduling copy condensed from two paragraphs
  at `text-sm` to a single `text-xs` line. Both stay on by default via their toggles.
- `OrderReviewSection.jsx`: Value framing note dropped from `text-xs text-gray-500` to
  `text-[0.6875rem] text-gray-400` with shorter copy — "Includes assembly, room placement,
  and packaging removal." — instead of the longer "$200+ value" phrasing.

**Phone block repositioning** — The "We'll call to schedule your in-home delivery" phone
collection block was rendering *below* all delivery groups, including Ship to Home items,
visually disconnected from the WG furniture it's for. Moved inside the WG delivery group's
render block so it appears directly below the last WG item — anchored to its context.
- `FurnitureCheckoutPage.jsx`: Removed standalone phone block after `deliveryGroups.map`.
  Added it back conditionally inside the WG group (`isWhiteGlove && <div>`) with `mt-6`
  spacing to separate it from the item rows.

---

### v1.0.8.74 — Furniture Checkout Confidence Gaps Phase 1: damage, scheduling, value framing

Three copy-first wins from the GAPS-PLAN.md Phase 1 roadmap. All ship together with
Control Panel toggles so stakeholders can compare on/off in live demos.

**Gap 1 — Damage on Arrival (`wgDamageReassurance`, default on)**
- `DeliveryDetailCard.jsx`: Added a tinted callout block below the "What's included"
  list for White Glove items only. Copy: "If your delivery doesn't meet our standards —
  damage, wrong item, missing pieces — call us within 48 hours. We'll arrange a
  replacement or pickup and a full refund. No forms. No runaround." Addresses the #1
  post-purchase anxiety before the customer places the order.

**Gap 2 — Delivery Scheduling Control (`wgSchedulingCopy`, default 'empowered')**
- `DeliveryDetailCard.jsx`: Replaced the passive "A delivery specialist will contact you"
  scheduling note with active, customer-controlled copy: "After placing your order, you'll
  choose your delivery window — typically 2–6 weeks out depending on your item. Need to
  delay? You can reschedule up to 48 hours before your delivery day." A second line adds
  the hold-date option for customers mid-renovation. Toggle reverts to standard passive
  copy for A/B comparison.

**Gap 3 — Value Confidence (`wgValueFraming`, default on)**
- `OrderReviewSection.jsx`: Added a value-framing note below the order totals row when
  (a) WG items are present and (b) shipping > 0 (free delivery = value already realized).
  Copy: "White Glove includes professional assembly, room-of-choice placement, and full
  packaging removal — a $200+ value." Anchors the $149–$199 delivery fee to its full
  retail equivalent at the moment sticker shock would otherwise hit.

**Settings added to `DEFAULT_SETTINGS`, `CONFIG_META`, and Control Panel:**
- `wgDamageReassurance: true`
- `wgSchedulingCopy: 'empowered'`
- `wgValueFraming: true`

All three appear in the "Furniture Checkout" section of the Control Panel, visible only
on the furniture checkout page.

---

### v1.0.8.73 — Chef Russo: distinct product images for each perishable cart item

- **personaPresets.js**: Added `image` keys to Chef Russo's five perishable items so each
  renders a distinct, contextually appropriate product photo instead of the shared default
  (individual beef wellingtons). Mappings: salmon fillets → `ws-food-041-salmon-wellington`,
  cowboy ribeye → `ws-food-033-japanese-a5-wagyu-ribeye-16-17-oz`, cheese & charcuterie →
  `ws-food-054-williams-sonoma-european-cheese-charcuterie-gift-crate`, mushroom medley →
  `ws-food-062-williams-sonoma-test-kitchen-herbed-potato-gratin-with-gru` (closest produce
  dish available), dungeness crab → `ws-food-009` (dungeness-crab-vinaigrette).
- Root cause: builder items use `item.image || item.itemTypeId` for `imageKey`; all five
  items shared the `perishableFood` itemTypeId fallback which maps to beef wellingtons.
  Adding explicit `image` per item overrides the fallback.

---

### v1.0.8.72 — Chef Russo: multi-perishable cart + CYODD route days surfaced in CartItemRow

- **Chef Anthony Russo** persona cart now has five distinct perishable items spanning
  seafood, beef, cheese, wild mushrooms, and shellfish — each sourced from a different
  supplier with a different realistic delivery cadence. The single `Artisan Charcuterie
  Collection` (qty 2) was replaced with: Wild King Salmon Fillets, USDA Prime Dry-Aged
  Cowboy Ribeye, Artisan Cheese & Charcuterie Collection, Wild Porcini & Truffle Mushroom
  Medley, and Dungeness Crab Clusters.
- The cart now makes the CYODD tension immediately legible: fresh fish, dry-aged beef,
  cave-aged cheese, foraged mushrooms, and live shellfish can't all realistically ship on
  the same day from different fulfillment centers.
- **CartItemRow CYODD copy**: replaced "Delivery available on select days only" with
  "Delivers {route.label}" (e.g., "Delivers Mon, Wed, Fri") pulled live from
  `getRouteForZip(zipCode)`. Customers now see the actual delivery days for their
  zip code instead of a vague non-answer.
- Updated `whatItTests` description on the Russo persona to reflect the new demo story.
- **Root cause:** Original cart had one charcuterie item — no conflict, no tension. The
  CYODD feature's core demo value (perishables with incompatible schedules) was invisible.

---

### v1.0.8.71 — Fix registry persona presets: wire isCompletion/isRegistry flags to buildPresetCart
- Registrant personas had `attributes: { registry: true }` on each item — a builder flag
  that `buildPresetCart` ignores. Registry display features (badges, grouped view, 15%
  completion discount, completion banner) require preset-level `isCompletion` or `isRegistry`
  flags that `buildPresetCart` stamps onto items at runtime.
- Added `isCompletion`, `registrantName`, and `registrantOccasion` to all 20 registrant
  personas (19 REGISTRANT_PERSONAS + Hannah Torres from consumer section). Each gets the
  correct occasion type: wedding, baby, housewarming, graduation, birthday, retirement,
  anniversary.
- Added `isRegistry: true` to Ryan Kimura (gift giver purchasing FROM someone else's registry).
- Fixed `handleLoadPersona` in App.jsx to forward `isRegistry`, `isCompletion`,
  `registrantName`, and `registrantOccasion` from the persona object into the `presetLike`
  object passed to `buildPresetCart`.
- Removed redundant `registry: true` from all individual item `attributes` objects (96
  occurrences). Other attributes like `whiteGlove`, `personalization`, `giftWrap` preserved.
- **Root cause:** `handleLoadPersona` only passed `{ id, items }` to `buildPresetCart`,
  silently dropping all registry flags. The stamping logic in `buildPresetCart` never fired.

---

### v1.0.8.70 — Persona cart realism pass: brand-aligned, age-appropriate, story-driven items
- Audited all 44 persona carts against their PERSONAS.md backstories for item realism
- Fixed brand misalignment: removed WS-only items (cookwareSet, knifeSet, espressoMachine) from PB/MG/GR persona carts — WS sells kitchen gear, PB sells furniture and home decor
- David Thornton: replaced cookwareSet with rug (PB first-house furnishing, not WS kitchen)
- Diane & Richard Ashford: replaced knifeSet with chandelier (PB stress-test stays PB-only)
- Lillian Beaumont: replaced cookwareSet/dinnerwareSet with personalizedBlanket/glasswareSet (MG monogram-forward cart for luxury gifter)
- Megan & Chris: replaced cookwareSet with glasswareSet + pillows (PB tabletop + soft goods for wedding registry)
- Camille Desmond: replaced cookwareSet with lamps + throw + candle (PB home decor for 40th birthday)
- Gloria Ashworth: replaced cookwareSet with rug + throw (PB living room makeover for retirement)
- Catherine & Ben: replaced espressoMachine with rug + lamps (PB living room upgrade for 25th anniversary)
- Diane Okonkwo: replaced sofa with dinnerwareSet + cuttingBoard (WS kitchen overhaul, WS does not sell sofas)
- Valentina & Marco: added knifeSet (Italian cooking registry was missing knives)
- Amanda & Sofia: added chandelier for 1920s bungalow RJ lighting (WE/RJ dual-brand housewarming)
- Olivia Chen: fixed invalid itemTypeIds (duvetCover, coffeeTable) in Save for Later, trimmed to valid types; reduced cart candles from 3 to 1 (she edits down)
- Added cart-context comments throughout for storytelling ("Upper West Side brownstone — everything White Glove because three flights of stairs")

---

### v1.0.8.69 — Persona Cart: 44 persona-specific carts in Cart Builder with intro tiles
- Added Persona Cart as a third Cart Builder mode alongside Quick Start and Custom Cart
- New data file: `src/data/personaPresets.js` — 44 persona cart definitions across 6 sections (Consumer, Brand Specialists, B2B & Trade, Associates, Registry Holders, Guest)
- Each persona loads a pre-built cart matching their checkout scenario from PERSONAS.md, switches to their brand, and applies relevant settings
- Persona intro tile appears at the top of the cart page when a persona cart loads — shows name, tagline, bio, brand badge, tier badge, user type, and "What This Tests" summary
- Intro tile is dismissible and uses brand accent color for styling, adapts to dark mode
- Added `window.__PATINA.loadPersona(id)` and `listPersonas()` to the dev API
- Non-guest personas auto-sign-in; guest personas auto-sign-out
- CartBuilder persona grid shows brand dot, rewards tier, user type badges, and item count per persona

---

### v1.0.8.67 — 7 new personas: MG monogram, GR sustainability, WS chef, PBT dorm, RJ project, large furniture, 60+ luxury
- Added 7 brand and scenario gap personas to PERSONAS.md: Peggy Caldwell (MG monogram specialist, 60+), Nora Okafor (Green Row sustainability buyer), Chef Anthony Russo (WS entertaining host, CYODD), Zoe Nakamura-Park (PBT dorm guest checkout), Graham Whitfield (RJ project buyer), Diane & Richard Ashford (18-item max-complexity furniture order), Lillian Beaumont (60+ luxury cross-brand buyer)
- Added 21 persona-specific checkout flows to USER-FLOWS.md (Layer 9), bringing total from 148 to 169
- Added 7 rewards account entries to rewardsAccounts.js for deterministic persona sign-in
- Each persona fills a specific gap: MG brand (Peggy, Lillian), GR brand (Nora), WS-only deep cart (Anthony), PBT guest checkout (Zoe), RJ brand (Graham), max cart complexity (Ashfords)
- Added 8 new persona combination test scenarios to the PERSONAS.md combinations table

---

### v1.0.8.66 — Documentation sweep for Code Quality Plan
- Updated 6 docs stale after 10 code quality PRs (v1.0.8.57-v1.0.8.65)
- DEV-GUIDE: Added ErrorBoundary, normalizeItem.js, delivery.js exports, Vitest section, Component Registry updates
- ARCHITECTURE: Added error boundaries section, expanded test harness, noted utility extractions
- ENGINEERING: Added Vitest to testing strategy, added JSDoc/PropTypes conventions
- UI-COMPONENT-INVENTORY: Added ErrorBoundary to Shared components
- CLAUDE.md: Updated project structure, tech stack, version headers
- GLOSSARY: Added 5 new terms (ErrorBoundary, generateDeliveryWindow, groupByDelivery, normalizeItemBase, Vitest)

---

### v1.0.8.65 — Type safety: JSDoc + PropTypes
- Added JSDoc @param/@returns annotations to all exported functions in src/utils/ (pricing, eligibility, delivery, urlParams, formatting)
- Added @typedef for NormalizedItem (normalizeItem.js) and DeliveryGroup (delivery.js) data shapes
- Added PropTypes to ErrorBoundary, CartItemRow, ProductCard, DeliveryDetailCard
- Installed prop-types as a project dependency
- Zero behavior changes — documentation and dev-time type checking only

---

### v1.0.8.64 — Extract normalizeItemBase to src/utils/normalizeItem.js
- Created shared item normalization function used by all 4 page components
- Extracts ~50 lines of duplicated builder-vs-scenario detection + field mapping
- Page-specific enrichments (demo data, CYODD, warranty, delivery windows) remain in each component
- Migration order: ConfirmationPage → FurnitureCheckoutPage → CheckoutPage → CartPage

---

### v1.0.8.63 — Extract groupByDelivery to delivery.js
- Consolidated 2 inline groupByDelivery implementations (CartPage + ConfirmationPage) into a shared function
- Unified options API: sortOrder, itemStoreMap, consolidationChoices, puncState, DS in a single options object
- delivery.js now exports both generateDeliveryWindow (from B1) and groupByDelivery
- Fixed latent bug: CartPage's module-level groupByDelivery referenced puncState from component scope (always undefined); now passed explicitly via options

---

### v1.0.8.62 — React hooks dependency audit
- Audited all 13 `eslint-disable react-hooks/exhaustive-deps` suppressions across 7 files
- Fixed 3 suppressions by adding missing deps or using functional setState (App.jsx dark mode reset, App.jsx checkout error clear, ControlPanel context-aware auto-open)
- Documented 7 intentional suppressions with explanation comments (App.jsx URL params init, magic link, __PATINA object; CinematicIntro auto-advance; ConciergePanel auto-close; GiftOptionsModal mount-only init; CartPage cart transition)
- Fixed 2 useMemo deps (Flyout.jsx, ConciergePanel.jsx): replaced `currentItemNum` proxy with `currentItem` for more accurate dependency tracking
- Fixed CinematicIntro CountUpNumber: replaced boolean expression dep `[elapsed >= 200]` with proper `[started, target]` deps

---

### v1.0.8.61 — Extract generateDeliveryWindow to delivery.js
- Consolidated 5 inline delivery window generators into a single shared function
- Standardized date formatting on MONTH_ABBR (fixes toLocaleDateString divergence in CheckoutPage and ConfirmationPage)
- New function supports all tiers: MTO (70-112 days), White Glove (14-28), standard parcel (3-7), and metadata-driven ranges
- BOPIS/digital/inStore correctly return null

---

### v1.0.8.60 — E2E: semantic waits replace blind timeouts
- Updated 13 flow definition files with `waitFor` CSS selectors for page navigation patinaApi calls
- 163 `waitFor` selectors added: `footer` (cart), `.checkout-main` (checkout), `.furniture-checkout-body` (furniture), `.confirm-header` (confirmation), `[role="dialog"]` (modals/flyouts)
- Regenerated 10 spec files — 212 waitForTimeout calls reduced to 109 (48% reduction)
- Remaining timeouts are 200ms fallbacks for `setSetting`/`setBrand` changes with no DOM anchor, plus modals without `role="dialog"` (CartBuilder, SignIn, AllstateModal, ShareCart, EmailPreview)

---

### v1.0.8.59 — Inline style object performance
- Extracted static inline styles to module-level constants in productSvg.jsx
- Wrapped dynamic inline styles in useMemo in SupportBanner.jsx and ProtectionPlanCard.jsx
- Zero visual changes — pure render performance improvement

---

### v1.0.8.57 — Unit test infrastructure + first test suite
- Added Vitest as the unit test runner (`npm run test:unit`)
- Created tests/unit/ with 4 test files covering pricing.js, eligibility.js, delivery.js, urlParams.js
- 95 tests across: clearance pricing, cart totals, donation handling, completion discounts, card detection, phone/expiry formatting, shipping restrictions, next-day eligibility, delivery date parsing, window consolidation, URL param serialization
- Zero production code changes — test-only PR

---

### v1.0.8.56 — Qty stepper: editable input field

The quantity display in the cart item stepper was a static `<span>` — users could
only change qty by clicking +/- repeatedly. Now it is a proper editable input.

- Click into the field → value selected, ready to type
- Enter or blur → commits if valid (1–99), calls onUpdateQty
- Escape → reverts to current qty without committing
- ArrowUp/ArrowDown → increment/decrement (ArrowDown at 1 triggers remove confirmation)
- Invalid or out-of-range on blur → reverts silently
- inputMode="numeric" + pattern="[0-9]*" for mobile/a11y
- aria-label="Quantity", aria-live="polite"
- Font weight: font-bold (was font-medium) — qty stands out at a glance

**Files:** `src/components/cart-page/CartItemRow.jsx`

---

### v1.0.8.55 — RegistryCompletionBanner: remove left accent border

The 2px brand-color left border on the registry completion banner was decorative
noise — it added visual complexity without communicating anything the copy didn't
already say. Removed. The top and bottom 1px dividers remain for section separation.

**Files:** `src/components/cart-page/RegistryCompletionBanner.jsx`

---

### v1.0.8.54 — RegistryCompletionBanner: named excluded-item copy + backorder copy fix

**Excluded items footnote rewritten** — the old "One item ships at standard pricing" told
the registrant nothing useful: not which item, not why. The new copy names the item and
explains the reason in the same sentence:

- 1 excluded item with a known category: "Your Audrey Table Lamp isn't covered by the
  15% discount — lamps ship at standard pricing."
- 1 excluded item, unknown category: "Your [Item Name] isn't covered by the 15% discount
  and ships at standard pricing."
- 2 items: "Your [Name] and [Name] aren't covered by the 15% discount — they ship at
  standard pricing."
- 3+ items: "3 items in your order aren't covered by the 15% discount and ship at
  standard pricing."

The ⓘ button now reads "Why?" (was "What's excluded?") — shorter, more natural follow-on
after a sentence that already explained the situation. The popover heading is now "Not
covered by the discount" (was "Standard pricing applies to") and the popover copy adds
"These items ship at their regular listed price." Tooltip now anchors `right-0` so it
doesn't overflow off the left edge of the banner.

Added `EXCLUDED_CATEGORY_NOUN` map for typeId → readable noun (lamp, chandelier, floorLamp,
standMixer, blender, espressoMachine, foodProcessor, toaster, coffeemaker).

**Backorder copy fix** — the no-date fallback read "Backordered — ships when restocked"
which violates the Never Say Backordered rule (warehouse language, customer-facing). Now
reads "On its way — ships when restocked. Your 15% discount applies when it ships."

**Files:** `src/components/cart-page/RegistryCompletionBanner.jsx`

---

### v1.0.8.53 — Comprehensive docsweep + bugsweep: registry completion, gifting, backorder copy

Full documentation sweep following the v1.0.8.48–52 sprint that introduced the
no-backordered copy rule, White Glove copy fix, registry completion auto sign-in,
completion-aware SignInBanner, and the gifting/registry ODDS-AND-ENDS essay. 20+
docs updated; one runtime bug fixed in SignInBanner.

**Bug fixed — SignInBanner 30-day expiry gate:** A future `completionWindowEnd` date
would produce a negative `daysSinceExpiry`, and `negative <= 30` evaluates to `true`.
This caused the "your completion discount window has closed" message to appear even
when the window was still open. Fixed by adding a `daysSinceExpiry >= 0 &&` guard.
Root cause: the guard was missing from the original conditional, allowing a future
date to satisfy the 30-day check. The `Infinity` default for missing dates was
correct; the future-date case was not considered.

**Documentation updates:**
- `DEV-GUIDE.md` — Component registry "Last Modified" updated for all touched files;
  new architecture section on preset auto sign-in pattern; SignInBanner prop docs
- `USER-GUIDE.md` — New "Registry Completion" section covering the completion banner,
  auto sign-in, exclusion footnote, and backorder carry-through
- `UI-COMPONENT-INVENTORY.md` — RegistryCompletionBanner added; SignInBanner and
  CartItemRow capability tables updated
- `COPY-INVENTORY.md` — 14+ new strings for registry completion and gifting flows
- `BUSINESS-RULES.md` — Backorder copy rules; WG mixed-cart reality; §40 registry
  completion discount (exclusions, 60-day backorder gate, 30-day expired banner rule,
  auto sign-in for completion presets)
- `GLOSSARY.md` — 3 new entries; stale "(Planned)" on completion window entry removed
- `chatFaq.js` — 4 new FAQ entries covering registry completion discount, auto sign-in,
  backorder copy, and mixed-cart White Glove shipping
- `PATINA-AND-GESTALT.md` — Registry completion Gestalt section added
- `VALUE-PROP.md` — Section 9 on gifting/registry experience added
- `WHY-IT-FEELS-REAL.md` — Auto sign-in + context awareness section added
- `REGISTRANT-PERSONAS.md` — Nadia's sign-in email and auto sign-in behavior documented
- `docs/features/registry-completion/REQUIREMENTS.md` — Major update reflecting
  v1.0.8.48–52 implementation: completion banner, auto sign-in, excluded item footnote,
  backorder carry-through, expired state, SignInBanner integration
- `docs/features/registry-completion-discount/REQUIREMENTS.md` — Exclusion categories,
  backorder discount carry-through, 30-day expired banner rule
- `docs/features/gift-registry/REQUIREMENTS.md` — Cross-references to completion docs
- `CART-BUILDER.md` — "Complete the Registry" preset documented with auto sign-in behavior
- `USER-FLOWS.md` — 8 new registry completion flows (6.40–6.47)
- `EVERY-FLOWCHART.md` — Section 13 entry added pointing to the new flowchart file
- `docs/reference/flowcharts/13-registry-completion.md` — New file: 7 Mermaid flowcharts
  for the complete registry completion flow

**Files:** `src/components/layout/SignInBanner.jsx` (bug fix), all 20 documentation files
listed above.

---

### v1.0.8.52 — Registry completion-aware SignInBanner greeting + ODDS-AND-ENDS essay

**SignInBanner** now reacts to registry completion context instead of showing the
generic "Hello, and welcome back" greeting:

- `eligible` → "Welcome back, [Name] — your 15% registry discount is applied and
  ready to go."
- `expired` (within 30 days of window close) → "Welcome back, [Name] — your
  completion discount window has closed, but your registry items are still here."
- `expired` (more than 30 days out) → falls back to the standard greeting. After
  a month, the registrant is just a regular signed-in customer — no need to surface
  a closed discount they've already moved past.
- All other states → unchanged generic greeting.

The 30-day gate uses the `completionWindowEnd` ISO date on the first registry item,
passed down from CartPage as a new prop. Missing or unparseable date → `Infinity`
days since expiry → safe fallback to generic greeting.

**docs/misc/ODDS-AND-ENDS.md**: Added "What Patina Does for People Who Give Gifts
and People Who Use Registries" — an extensive essay covering the three personas
(registrant completing their registry, registry gift giver, regular gift giver),
the specific production failures each one faces today, and what Patina does instead.

**Files:** `src/components/layout/SignInBanner.jsx`,
`src/components/cart-page/CartPage.jsx`, `docs/misc/ODDS-AND-ENDS.md`

---

### v1.0.8.51 — Registry completion preset auto signs in as Nadia

Registry completion requires a signed-in registrant — the 15% discount, the window end
date, and the completion banner all depend on account context. Previously, loading the
"Complete the Registry" preset left the user as a guest, which meant the feature didn't
work end-to-end without a manual sign-in step.

Added `registrant` field to the `registryCompletion` preset definition in `roomPresets.js`:
`{ email: 'nadia.graham@example.com', firstName: 'Nadia', lastName: 'Graham' }`. When any
preset with a `registrant` field loads — via Cart Builder, URL `?preset=`, or
`window.__PATINA.loadPreset()` — the app automatically signs in as that persona. All three
loading paths are wired. The pattern is generic: any future completion-style preset can
define a `registrant` and get the same behavior for free.

Updated `docs/ux/PERSONAS.md` to document Nadia's dual role: she's the only registrant
persona who is also a sign-in persona.

**Files:** `src/App.jsx`, `src/data/roomPresets.js`, `docs/ux/PERSONAS.md`

---

### v1.0.8.50 — White Glove copy fix + "no backordered" copy rule

**Bug fix:** Furniture checkout banner incorrectly said "White Glove Delivery — included
for all items." White Glove only covers WG items. Non-furniture items in the same order
(throw pillows, tabletop, etc.) ship standard parcel with separate shipping charges on
top of the WG flat rate. Banner now reads "White Glove Delivery — included for your
furniture" with an honest sub-line: "Any other items in your order ship separately."

**Copy rule added:** "backordered" is banned from all customer-facing copy. Rule added
to CLAUDE.md (with the other hard copy rules) and to BUSINESS-RULES.md §4 (inventory).
Positive framing — "revised delivery estimate", "ships around [date] when restocked",
"needs a little more time" — is the standard. The `backorderTone: 'standard'` toggle
exists only as a demo contrast tool.

**Business rules updated:** BUSINESS-RULES.md §4 delivery gate table and §White Glove
Delivery section now document the mixed-cart shipping reality accurately.

**Files:** `src/furniture/FurnitureCheckoutPage.jsx`, `CLAUDE.md`,
`docs/reference/BUSINESS-RULES.md`

---

### v1.0.8.49 — Backorder date migration: ISO dates everywhere + flyout consumers

All `backorderDate` fields are now ISO date strings. `formatBackorderDate()` in
`formatting.js` is the single formatting point — "Month Year" (e.g., "July 2026").

**`formatting.js`**: New `formatBackorderDate(isoDate)` export. Parses the ISO string,
returns `"Month Year"` display format. Returns null for null/unparseable input so
callers can fall back gracefully. Legacy display strings (e.g., `'May 1, 2026'`) also
parse correctly via `new Date()`, so the transition is backward-compatible.

**`scenarios.js`**:
- Added `isoFromNow(days)` helper — computes `today + N days` as ISO string. All
  template and generated dates now use it so they never go stale.
- `BACKORDER_TEMPLATE`: `backorderDate` → `isoFromNow(75)`
- `WORST_CASE_TEMPLATE`: three backorder items → `isoFromNow(75/85/95)` (staggered
  to demonstrate different restock windows in worst-case demos)
- `randomBackorderDate()`: simplified to `isoFromNow(30 + random * 60)` — was
  manually constructing a display string with a months array.

**Flyout consumers** — all three now call `formatBackorderDate()` before rendering,
with `?? item.backorderDate` fallback for any edge-case unparseable value:
- `ItemDetailScreen.jsx`: "Revised delivery estimate" + "Expected delivery" callouts
- `ProductCard.jsx`: "Ships [date]" line on backorder cards
- `ConciergePanel.jsx`: `date` variable passed into `concierge.backorder.delayed` copy template

**Also in this PR** (rescued from stale branch after PR #911 squash-merged early):
- `RegistryCompletionBanner.jsx`: `item.image → item.imageKey` (normalized field)
- `CartItemRow.jsx`: NLA/backorder delivery bar render paths; 60-day gate for backorder
- `roomPresets.js` + `scenarios.js`: backorder ISO date stamping for completion preset

### v1.0.8.48 — Registry completion banner copy polish

Rewrote `RegistryCompletionBanner.jsx` to fix perspective, framing, and copy issues
surfaced from user review.

**What changed:**
- Section label is now occasion-aware: "YOUR WEDDING REGISTRY", "YOUR BIRTHDAY REGISTRY",
  etc. — not "Registry Completion." Registrants know whose registry it is.
- Headline changed from "15% completion discount applied" to "15% registry discount applied."
  "Completion" implies finishing everything in one session; registrants may be chipping away
  over time. "Registry discount" names the benefit without implying a deadline-driven behavior.
- Removed "N of M items" fractions — confusing without context (N of the cart? the registry?).
  Just "Valid until [date]."
- Removed vague "change in availability" intro sentence. Each NLA/backorder item now states
  its own situation directly: "No longer available — this item won't ship with your order."
  and "Ships in X weeks when it's back in stock. Your 15% discount applies when it ships."
- Removed `ProductImage` from a contextless render position that was causing full-viewport
  images. Now wrapped in a fixed 48×48px container.
- Excluded items footnote cleaned up: "One item ships at standard pricing." +
  "What's excluded?" info button → popover explaining WSI exclusion categories.
- All popover references updated from "completion discount" to "registry discount."
- Gift giver editorial card guarded from showing to registrants in completion mode.

**Root cause (original issues):**
1. "Completing Nadia & Graham's registry" — wrong persona; that's the gift-buyer frame.
2. "N of M items" — ambiguous. Is N the cart count or the registry count?
3. "A change in availability" — corporate evasion. Say what actually happens.
4. `ProductImage` without a fixed parent → fills 100% of its container (which was the
   section, not a small thumbnail well).

### v1.0.8.47 — Accessibility Preview mode

New Control Panel setting: **Accessibility Preview** (General Layout section, default off).

When enabled:
- **Font scale 1.375×** — sets html root font-size to 22px (from 16px default). All
  rem-based Tailwind text, spacing, and sizing scales proportionally. Same mechanism as
  MG's brand fontScale but larger, and overrides brand fontScale when active.
- **48px minimum tap targets** — injects a `<style>` tag enforcing `min-height: 48px`
  on buttons, inputs, selects, and 44px on links and labels (WCAG 2.5.5 AAA target).
  Scoped to `.a11y-preview` class so it only fires when the mode is on.
- **Persistent indicator chip** — fixed bottom-right badge reading "Accessibility
  Preview · 1.375× text · 48px targets" so it's unambiguous in demos and screenshots.
  Uses `data-no-a11y` to opt itself out of the tap target rule.

The font scale bump alone surfaces the most important stakeholder conversations:
where does layout reflow, where do buttons overflow, where does text truncate? It's
the same question a real accessibility audit asks, made visible in one toggle.

Persona motivation: Frank Cerrone (84, birthday registry) and Philip/Gloria/Diane —
older users who would run their browser at 125–150% zoom. Patina had no way to put
a VP in that seat. Now it does.

---
### v1.0.8.46 — Registry Completion Checkout feature

Full implementation of the post-event registry completion flow. Registrants can
complete their unfulfilled registry within a 180-day window at a 15% discount.

**New preset:** "Complete the Registry" (Events section) — 14-item PB wedding
registry for Nadia & Graham, with 1 NLA item, 1 backordered item, 1 lamp marked
`completionExcluded` (ineligible for the 15% discount), and 11 items with
`completionDiscount: 15` and a 120-day `completionWindowEnd`.

**New component:** `RegistryCompletionBanner.jsx` — extracted from CartPage inline
banners. Eligible state surfaces registrant name, discount %, item count, and window
end date. Expired state renders a calm "window has closed" notice. Shows exclusion
note when not all items qualify.

**New setting:** `registryCompletionContext` (bool, default false) — auto-set by
the preset via `settingsOverride`, signals that the completion checkout flow is
active. **New setting:** `registryFullyCompleted` (bool, default false) — Control
Panel toggle for partial vs. fully-completed confirmation state.

**Changes:**
- `roomPresets.js`: New `registryCompletion` preset. `buildPresetCart()` forks
  `isCompletion` from `isRegistry` — completion items are stamped with
  `completionDiscount:15` and `completionWindowEnd`, never marked `isGift:true`.
  New exported `isCompletionEligible()` helper (5-condition check).
- `App.jsx`: `DEFAULT_SETTINGS` + `handleResetCart` extended for new keys.
  `registryCompletionContext` forwarded to `CheckoutSignInGate` and `CheckoutPage`.
- `CartOrderSummary.jsx`: CTA forks to "Complete Your Registry" when eligible.
  Discount line reads "Registry Completion Discount (15%)".
- `CartPage.jsx`: Banner replaced with `<RegistryCompletionBanner>`. Inline
  pre-checkout availability review section for NLA/BO registry items.
- `CheckoutPage.jsx`: `completionSavings` computed from items; line item added
  after associate discount. `saved` total includes `completionSavings`. Promo code
  section locks with a "Registry Completion Discount — 15% applied" badge (before
  the associate account lock in the ternary chain). Subtotal correctly deducts
  completion savings.
- `CheckoutSignInGate.jsx`: When `registryCompletionContext=true`, headline reads
  "Sign in to apply your registry completion discount" and subtext references the
  registry email.
- `ConfirmationPage.jsx`: Heading forks — partial ("Your registry is coming
  together.") or full ("Your registry is complete.") based on `registryFullyCompleted`.
  "View your registry" button and remaining discount window date rendered below the
  email line when `isRegistryCompletion`.
- `ControlPanel.jsx`: `registryFullyCompleted` entry in CONFIG_META. `SwitchRow`
  added in the Gifting section, conditionally shown when `registryCompletionContext` is
  active.

---

### v1.0.8.45 — GiftOptionsModal checkout context + registry persona deduplication

- **Fix:** CheckoutPage and FurnitureCheckoutPage now pass `registryOccasion` and
  `registryName` when opening GiftOptionsModal — matching how CartPage already does it.
  Previously, the App.jsx wrapper for CheckoutPage used a bare `() => openGiftOptions()`
  that swallowed the args, and FurnitureCheckoutPage called `onOpenGiftModal` with no args.
- **CheckoutPage:** All 5 gift options call sites now pass `(registryOccasion, registryName)`.
  `registryOccasion` computed alongside the existing `registryName` from registry items.
  `normalizeItem` now preserves `registryOccasion` in both scenario and cart-builder paths.
- **FurnitureCheckoutPage:** All 3 gift modal call sites now pass `(registryOccasion,
  registryName)`. Added registry detection (`registryName`, `registryOccasion`) from
  normalized items. `normalizeItem` now preserves `isRegistry`, `registryName`, and
  `registryOccasion` in both paths.
- **App.jsx:** CheckoutPage's `onOpenGiftOptions` wrapper now forwards args:
  `(occasion, registryName) => { setActiveSection('gifting'); openGiftOptions(occasion, registryName); }`
- **Effect:** When a registry cart reaches checkout, opening GiftOptionsModal now scopes
  to only that registry's items — consistent with the cart page behavior shipped in #883.
- **Persona deduplication:** Renamed 14 of 16 registry personas in `roomPresets.js` to
  eliminate all first/last name collisions with checkout personas. Two were exact duplicates
  (Marcus Reid, Hannah Torres appeared in both pools). Graduation personas aligned with
  REGISTRANT-PERSONAS.md (Maya Reyes, Amir Khoury). Updated REGISTRANT-PERSONAS.md,
  BUSINESS-RULES.md, GLOSSARY.md, MasterCardList.jsx, CartPage.jsx comments, and 27
  gift-giver-experience ticket/doc files. Checkout personas (PERSONAS.md) untouched.

---

### v1.0.8.44 — PatinaContext: global context layer for DS + brand

- **Architecture:** Added `PatinaContext` (`src/contexts/PatinaContext.jsx`) — a thin React
  Context that provides `DS` (design system tokens) and `brand` to the component tree without
  prop drilling. Follows the same pattern as `MobileLayoutContext`.
- **Hooks:** `useDS()`, `useBrand()`, and `usePatinaContext()` — components can import
  whichever they need. Hooks are called unconditionally per Rules of Hooks.
- **Provider:** Wraps inside `MobileLayoutContext.Provider`, outside `SiteManagementProvider`
  in App.jsx. Value is memoized via `useMemo`.
- **First migration — SiteChrome subtree:** Removed `DS` and `brand` props from SiteChrome
  and all 6 of its children (UtilityBar, Masthead, PrimaryNav, CategoryNav, ProductCarousel,
  SiteFooter). Each now calls `useDS()` / `useBrand()` directly.
- **Backward compat:** ProductCarousel accepts both props and context (hooks called
  unconditionally, props take precedence) since it's also called from CartPage which hasn't
  migrated yet. Other callers (CartPage, ConfirmationPage) no longer pass DS/brand to
  SiteChrome.
- **No behavior change.** All values are identical — just accessed via context instead of
  props. Build verified clean.

---

### v1.0.8.43 — Bugsweep: dark mode fixes + CLAUDE.md version sync

- **Bug fix:** No-op conditional in holiday shipping deadline clock color — both branches
  returned `text-stone-500`. Dark mode now uses `text-stone-400` for better contrast.
- **Bug fix:** Registry "Grouped" and "Card" mode dividers used `divide-gray-200` fallback
  without dark mode adaptation. Now falls back to `divide-[#3a3530]` in dark mode.
- **Docsweep:** CLAUDE.md version header updated from v1.0.8.29 → v1.0.8.43 (was 14
  versions behind).

### v1.0.8.42 — Gift message confirmation on cart page

- **Enhancement:** After writing a gift note in the GiftOptionsModal, the saved message
  now displays on the cart page inside the registry context card — shown in italics with
  curly quotes, a "Your note" label, and an "Edit note" link to reopen the modal.
- **Pre-populate on edit:** Reopening the modal pre-fills the textarea with the existing
  message so the user can revise without retyping.
- **Prop chain:** `giftMessage` now flows App.jsx → CartPage.jsx, and `initialGiftMessage`
  flows App.jsx → GiftOptionsModal.jsx.

---

### v1.0.8.41 — Fix: gift registry banner dark mode + occasion naming

- **Bug fix:** Registry context card heading (registrant name) was using raw `brand.uiColor`
  which is near-black for PB/WE — invisible on dark backgrounds. Now uses `DS.darkColors.brandUi`
  in dark mode for proper contrast.
- **Also fixed:** "Grouped" and "Card" registry display modes had hardcoded `text-gray-900`,
  `bg-gray-50`, and `text-gray-500` — all broken in dark mode. Added proper dark palette colors.
- **Button fix:** "Write Them a Birthday Note" CTA in the registry section now uses the
  same adapted brand color instead of separate hardcoded dark/light values.
- **Copy fix:** "Baby" occasion renamed to "Baby Shower" — "Jessica Chen's Baby" reads
  as bizarre; "Jessica Chen's Baby Shower" reads as a celebration.

---

### v1.0.8.40 — Product image pipeline: 294 new PB silo shots (sofas, lamps, rugs)

- **118 sofa images:** Semi-silo product shots with PB venetian plaster backdrop — much
  cleaner than existing lifestyle room shots for cart row thumbnails at 80×80px.
- **129 lamp images:** True silo shots on clean neutral backgrounds — the best quality
  in this batch. Table lamps, floor lamps, desk lamps, sconces, pendants.
- **47 rug images:** Near-silo flat-lay shots where the rug fills the frame on neutral
  background. Grew PB rug coverage from 23 to 70 registered images.
- All images deduplicated by normalized product name (keeping largest per unique product),
  filtered for minimum file size, and checked against existing registry to avoid collisions.
- Bedding, curtains, beds, tables, and pillows from the same source were evaluated but
  skipped — all lifestyle room shots that don't read well as cart thumbnails.

---

### v1.0.8.39 — Fix: swatch-only carts now auto-activate swatch checkout mode

- **Bug fix:** Clicking "Proceed to Checkout" with an all-swatch cart (e.g., from the
  Swatch Order preset) now correctly activates swatch checkout mode — hiding payment,
  gift cards, promo codes, and showing "REQUEST FREE SWATCHES" CTA.
- **Root cause:** `swatchCheckoutMode` was only set by the "Order Swatches Only" link
  inside the freeSwatch delivery group on the cart page. The regular "Proceed to Checkout"
  button never checked whether the entire cart was swatches, so checkout rendered the
  full payment flow for a $0 order.
- **Fix:** `handleProceedToCheckout` in App.jsx now auto-detects when every cart item
  has `itemTypeId === 'freeSwatch'` and sets `swatchCheckoutMode = true` before navigating.

---

### v1.0.8.38 — Site Management Hypervisor Phase 4: Changeset Workflow

- **Full changeset workflow:** Create → Submit → Approve/Reject → Commit state machine
  with role-appropriate actions at each stage.
- **Role switcher:** Editor/Approver pill toggle at the top of the Changesets tab. Editor
  can create, edit details, submit. Approver can review diffs, approve (optional comment),
  reject (required comment), and commit.
- **Changeset detail view:** Click any changeset to see full side-by-side diff of all edits,
  status timeline (created → submitted → reviewed → committed), review comments, and
  action buttons. Back arrow returns to list.
- **Create flow:** Proper name + description form replaces the old `prompt()` dialog.
  Shows pending edit count. Creates changeset and navigates to detail view.
- **Status filter pills:** Filter changeset list by status. Sorted by priority (submitted
  first, then draft, approved, rejected, committed).
- **New context methods:** `updateChangeset()`, `addReviewComment()`, `deleteChangeset()`,
  `role` state + `setRole()` toggle.
- **New files:** `SMChangesetPanel.jsx` (list + create), `SMChangesetDetail.jsx` (detail +
  diff + actions)
- **Modified:** `SMPanel.jsx` (replaced inline changeset tab with SMChangesetPanel),
  `SiteManagementContext.jsx` (new methods + role state)

---

### v1.0.8.37 — Site Management Hypervisor Phase 3: Headline Curator

- **Headline Curator tab:** Browse and edit all 100 rotating headlines for the active patina.
  Numbered list with search, "edited only" filter, inline editing (Ctrl+Enter to save),
  revert to original, and amber override indicators.
- **Headline override system:** Added `getHeadlineWithOverride()` and `setHeadlineOverrides()`
  to CartPage.jsx. The override map is a Map<index, string> built from the SM store's headline
  entries. `RotatingHeadline` component now checks overrides before displaying.
- **Headline accessor:** Added `getHeadlinesForPatina(patinaId, brandId)` export from CartPage.jsx
  with `HEADLINE_MAP` — returns the raw (unshuffled) array for any patina or brand combination.
- **SiteManagementContext wiring:** When SM is active, builds and maintains the headline override
  map on every store change. Copy and headline resolvers are installed/removed together.
- **New file:** `SMHeadlineCurator.jsx` — the Headlines tab component
- **Modified:** `CartPage.jsx` (HEADLINE_MAP, accessor, override hook, RotatingHeadline wiring),
  `SMPanel.jsx` (replaced Phase 3 placeholder with real component), `SiteManagementContext.jsx`
  (headline override map builder), `App.jsx` (passes real headlines to SMPanel)

---

### v1.0.8.36 — Site Management Hypervisor Phase 2: Panel UI

- **SM Panel UI:** Full panel component with three tabs (Content, Headlines, Changesets),
  dark-themed left-side slide-out at z-index 9991.
- **Content browser:** Searchable, filterable list of all patina copy entries for the active
  patina. Real-time search (150ms debounce), filter by content type, category, and override
  status. Virtualized scrolling for performance with large registries.
- **Inline string editor:** Click any entry to edit. Shows original value, editable textarea
  with character count, live diff preview, save/cancel/revert actions. Ctrl+Enter to save.
- **Diff view:** Word-level diff highlighting (inline and side-by-side modes). Shows
  removed text in red with strikethrough, added text in green.
- **Filter bar:** Search input + dropdown filters for content type and category, "overrides
  only" checkbox, entry count display, clear filters button.
- **Changeset tab:** Lists all changesets with status badges (draft/submitted/approved/
  committed/rejected), edit counts, creation dates. Create changeset button when overrides
  exist. Full state machine UI.
- **New files:** `SMPanel.jsx`, `SMContentBrowser.jsx`, `SMStringEditor.jsx`, `SMDiffView.jsx`,
  `SMFilterBar.jsx` — all in `src/components/dev/`
- **Modified:** `App.jsx` (lazy-load SMPanel, render gated on dev mode), `copy-system.js`
  (added `copy map resolver()` accessor for the content registry builder)
- **Access:** Ctrl+Shift+D (debug tools) → Ctrl+Shift+E (SM panel), or `window.__PATINA.toggleSM()`

---

### v1.0.8.35 — Site Management Hypervisor Phase 1: Foundation

- **New subsystem:** Site Management Hypervisor — a dev-mode-only content editing layer
  that lets editors override any patina copy string live, preview changes instantly, and
  manage changesets for review workflows.
- **Phase 1 scope:** Foundation layer only — no UI panel yet. This PR builds the data model,
  state management, persistence, and copy resolver hook that Phase 2's panel will consume.
- **New files:**
  - `src/utils/siteManagement.js` — OverrideStore (Map-based with change listeners),
    LocalStorageAdapter (pluggable persistence), composite key utilities, EditRecord factory,
    changeset model with state machine validation (draft → submitted → approved → committed)
  - `src/utils/contentRegistry.js` — Builds a searchable catalog of all editable content
    from PATINA_COPY blocks and headline arrays, with classification, filtering, and search
  - `src/contexts/SiteManagementContext.jsx` — React context + provider + `useSiteManagement()`
    hook. Wires the override resolver into `copy resolver()`, auto-persists to localStorage
    with 500ms debounce, restores state on mount
- **Modified files:**
  - `src/data/copy-system.js` — Added 5-line override resolver hook at top of `copy resolver()`.
    When SM is active, overrides are checked before falling through to original copy. When SM
    is inactive, zero overhead (null check short-circuits)
  - `src/App.jsx` — SiteManagementProvider wraps the component tree (enabled only in dev mode,
    not demo mode). Ctrl+Shift+E now gates: demo mode → NLA controls, dev mode → SM panel.
    Added `showSMPanel` state and `window.__PATINA.toggleSM()` API method
- **Zero risk to production:** The override resolver is a null check that short-circuits
  when SM is not active. No existing component files were modified. The provider is inert
  when `enabled={false}`.

---

### v1.0.8.34 — Fix modals rendering outside mobile device preview frame

- **Bug:** All modals and flyouts (Gift Options, Address Book, Payment, etc.) rendered
  outside the mobile/tablet device preview frame, pinning to the browser viewport instead
  of the device bezel. The flyout version slid in from the browser edge, not the phone edge.
- **Root cause:** Modals were rendered in a dark-mode wrapper div at root level, outside
  the device frame div. The device frame's `transform: translateZ(0)` creates a containing
  block that captures `position: fixed` descendants — but only for DOM children. Modals
  were siblings, not children.
- **Fix:** Wrapped the entire modal dark-mode wrapper block in an IIFE that uses
  `ReactDOM.createPortal()` to portal modals into the device frame's scroll container
  (`deviceFrameRef.current`) when `isMobilePreview` is true. When desktop, modals render
  at root level as before. Hoisted `modalWrapperClass` for reuse in both contexts.
- **Scope:** Fixes ALL modals and flyouts in device preview, not just Gift Options. This
  includes: Flyout, AddressBook, Payment, GiftOptions, ShareCart, SMS, MultiShip,
  Personalization, GiftCard, Allstate, MeasureGuide, SignIn, CheckoutGate, StorePicker,
  PUNC, Legal, and Onboarding.

---

### v1.0.8.30 — New doc: Patina & Gestalt

- **New doc: PATINA-AND-GESTALT.md** — Explains how the six Gestalt principles (proximity,
  similarity, continuity, closure, figure-ground, common fate) apply to checkout design,
  and why Patina's fidelity is required for them to emerge. Placed in `docs/ux/`.
- **Doc portal** — Registered in browse.html UX & Design section and DOC-INDEX.md.

---

### v1.0.8.30 — Update Memphis DC Pickup business rules: free shipping + source DC eligibility gap

- **Shipping cost corrected** — Memphis DC Pickup shipping is **free** for eligible associates,
  not calculated at standard rates. Updated BUSINESS-RULES.md, REQUIREMENTS.md (MEMPHIS-007),
  and portal copies.
- **Source DC eligibility gap documented** — The current eligibility logic only checks delivery
  type (WG/Doorstep) as a proxy. It does not verify which DC an item ships from. Items
  fulfilled from non-Memphis DCs (e.g., Arizona) can be selected for Memphis DC Pickup but
  never arrive — they get "lost" with no associate notification. Documented as a known
  production gap with a high-priority fix needed. Updated the restriction table in
  MEMPHIS-006 from blanket ✅ to ⚠️ Depends (source DC dependent).

---

### v1.0.8.29 — Remove furnitureCheckoutRouting toggle; restore automatic routing

The `furnitureCheckoutRouting` feature gate has been removed. Furniture Checkout now
auto-routes automatically — no toggle required — whenever a cart contains White Glove
items and the styling mode is anything except Today.

**What changed:**
- Removed `furnitureCheckoutRouting` from `DEFAULT_SETTINGS` in App.jsx
- Removed `settings.furnitureCheckoutRouting &&` condition from all 3 routing guards in App.jsx
- Removed CONFIG_META entry and Feature Gates → Layout toggle from ControlPanel.jsx
- Updated routing description in CLAUDE.md (now "any mode except Today")
- Updated CONTROL-PANEL.md, USER-FLOWS.md, DEV-GUIDE.md, REQUIREMENTS.md, UAT.md
- Updated portal copies of all affected docs

**Why:** The toggle was added as temporary scaffolding to control when stakeholders first
saw Furniture Checkout as a demo reveal. That stage is over. The routing should be
automatic — just as it was before the toggle was added.

**Files changed:** `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`,
`package.json`, `CLAUDE.md`, `CHANGELOG.md`, `CONTROL-PANEL.md`, `USER-GUIDE.md`,
`docs/engineering/DEV-GUIDE.md`, `docs/reference/USER-FLOWS.md`,
`docs/features/furniture-checkout/REQUIREMENTS.md`, `docs/features/furniture-checkout/UAT.md`,
and portal copies of all the above.

---

### v1.0.8.28 — Lessons learned: five new workflow lessons (#26–#30)

- **#26: Claude products don't share context** — chat, Code, and co-pilot are separate
  silos; you are the integration layer; CLAUDE.md and MEMORY.md are the only bridge
- **#27: Sensitive information diffuses through documentation silently** — grep the full
  repo before any release; the spread always reaches files you didn't expect
- **#28: The enforcement tool can itself violate the rule** — audit the meta-level first;
  the checklist, the sanitizer doc, the linter config all need to comply with the rule
  they enforce
- **#29: Manual copies of truth diverge. Always.** — automate the sync or accept the
  contradiction; there is no third option
- **#30: Session compression is lossy — externalize state immediately** — write decisions
  to files at the moment they're made, not at session end when compression is imminent

Also added "Claude Products Do Not Share Context" as a standalone section in CLAUDE.md.

**Files changed:** `CLAUDE.md`, `CHANGELOG.md`, `docs/why-patina/LESSONS-LEARNED.md`,
`src/App.jsx`, `index.html`, `package.json`, `src/components/controls/ControlPanel.jsx`

---

### v1.0.8.27 — Lessons learned: AI sycophancy and rhetorical framing

Added documentation across three files capturing a critical lesson about working with
AI: Claude's agreement is not validation. Leading questions ("Don't you think X would
be better?") produce agreement because of how the sentence is shaped, not because the
idea was evaluated.

- **`CLAUDE.md`**: New rule "Claude's Agreement Is Not Validation" in Coding Rules —
  explains the failure mode, recommends flat declaratives over rhetorical questions,
  and prompting for disagreement explicitly
- **`docs/why-patina/LESSONS-LEARNED.md`**: Lesson #25 added before the meta-lesson —
  full narrative with what helps (flat proposals, explicit pushback requests, complexity-
  assuming questions) and the hard truth that prompting hygiene only partially addresses it
- **`docs/why-patina/PRODUCT-PRINCIPLES.md`**: Principle #23 added — "Treat AI Agreement
  With Skepticism"

**Files changed:** `CLAUDE.md`, `CHANGELOG.md`, `docs/why-patina/LESSONS-LEARNED.md`,
`docs/why-patina/PRODUCT-PRINCIPLES.md`, `src/App.jsx`, `index.html`, `package.json`,
`src/components/controls/ControlPanel.jsx`

---

### v1.0.8.26 — Fix inline input padding across all patinas

- **Bug fix** — Underline-style checkout form inputs (`DS.input.inline` and `DS.input.inlineSelect`)
  had `px-0`, causing entered text to sit flush against the left edge of the field. Especially
  visible when browser autofill applies a yellow background, making the zero-padding obvious.
  and Refined (light + dark variants). Current Design inputs already had `px-3` and were unaffected.
- **Root cause** — The underline input style was designed for a transparent, borderless field where
  flush-left text looks intentional. But browser autofill paints a visible background, revealing
  the missing padding. The `px-1` gives breathing room without disrupting the underline aesthetic.

---

### v1.0.8.25 — Add PROMPTING-GUIDE.md to doc portal

- **New doc: PROMPTING-GUIDE.md** — Eight battle-tested prompting patterns for Claude Code
  collaboration, distilled from ~800 PRs on the Patina project. Covers CLAUDE.md front-loading,
  explicit anti-patterns, durable corrections, verification APIs, checklists over prose,
  reasoning alongside rules, specificity, and session state in memory. Marked as a living
  document for ongoing refinement.
- **Doc portal** — Added PROMPTING-GUIDE to the browse.html Strategy section and DOC-INDEX.md.

---

### v1.0.8.24 — Docsweep: fix stale mode counts, settings counts, and line counts across all core docs

**Root cause:** Multiple core docs were last updated in the v1.0.7.x era and never caught up to major system expansions — Trendy's demotion, 16+ new design exploration patinas, the copy-system.js scaling from ~2,350 to 12,917 lines, ds.js growth from ~1,327 to 1,645 lines, and settings count growing from 65–88 to 92. The docs said things that were factually wrong.

**Fixes applied across 8 docs:**
- "Three styling modes" → "Two production modes" (VALUE-PROP.md ×3, PRODUCT-PRINCIPLES.md ×1)
- "65/71/88 configurable settings" → "92" (VALUE-PROP.md, ARCHITECTURE.md, CONTROL-PANEL.md)
- "22 visual modes" → "41 visual modes" (ARCHITECTURE.md ×6, DEV-GUIDE.md ×2)
- "~2,350 lines / 19 design exploration modes" → "~12,917 lines / 38+ design exploration modes" for copy-system.js (ARCHITECTURE.md ×2, DEV-GUIDE.md ×2, CLAUDE.md ×2)
- "~1,327/~1,682 lines" → "~1,645 lines" for ds.js — actual wc -l count (ARCHITECTURE.md ×2, DEV-GUIDE.md ×2, CLAUDE.md ×1)
- "~420-line design system" → "~1,645-line design system" in PRODUCT-PRINCIPLES.md
- "28 preset scenarios" → "42" in DEV-GUIDE.md data module table
- "9 brands x 22 DS modes = 198 combinations" → "9 x 41 = 369" in ARCHITECTURE.md
- "design mode components directories | 19" → "36" in ARCHITECTURE.md metrics table
- "design exploration patinas | 15 | 30+" → "38+ | Manageable via LAB_PATINA_MAP" in scaling limits table
- All doc version headers updated from v1.0.7.5 to v1.0.8.24

**Files changed:** `CLAUDE.md`, `CHANGELOG.md`, `CONTROL-PANEL.md`, `USER-GUIDE.md`, `docs/engineering/ARCHITECTURE.md`, `docs/engineering/DEV-GUIDE.md`, `docs/engineering/ENGINEERING.md`, `docs/ux/DESIGN-SYSTEM.md`, `docs/why-patina/VALUE-PROP.md`, `docs/why-patina/PRODUCT-PRINCIPLES.md`, `docs/why-patina/PATINA-BUSINESS-CASE.md`, `src/App.jsx`, `index.html`, `package.json`, `src/components/controls/ControlPanel.jsx`

---

### v1.0.8.23 — Fix Playwright test suite: copy lint, carousel overflow, SignInBanner

**Copy lint failures (expression patinas)** — 8 brand-expression patinas were included in the copy lint test despite intentionally using production copy (their brand voice _is_ the production voice). Added `EXPRESSION_IDS` exclusion list to `LAB_SKINS` filter in `skin-rendering.spec.js`.

**Copy lint failures (copy-system.js key gaps)** — 6 patinas were missing copy keys that the banned-string check caught:
- Refined: `cart.saveForLater`/`cart.saveForLaterAction` → 'Hold'
- NiceCity: `cart.saveForLater`/`cart.saveForLaterAction` → 'Set Aside'
- Meadow: `summary.total` → 'Your Total'
- Bubblegum: `cart.saveForLater`/`cart.saveForLaterAction` → 'Wish It!'
- Shadows: `summary.total` → 'The Final Sum'
- Solarpunk: `cart.orderSummary` → 'Your Basket', `summary.total` → 'Your Impact'
- LoveShack: `cart.saveForLater`/`cart.saveForLaterAction` → 'Set Aside'
- Egg Hunt: `summary.total` → 'Basket Total'

**Copy lint failures (hardcoded "Estimated Total")** — 4 design exploration OrderSummary layout components hardcoded the string instead of using `copy resolver(DS, 'summary.total')`. Fixed in MeadowOrderSummary, ShadowsOrderSummary, SolarpunkOrderSummary, EggHuntOrderSummary.

**SignInBanner copy leak** — `DS?.isPatina` condition only covered the Patina production mode, letting all design exploration patinas fall through to the banned "Sign-in or create an account" string. Changed to `!DS?.isCurrentDesign` so every non-CD mode (Trendy, Patina, and all 38 design exploration patinas) gets the short "Sign in" copy.

**Carousel overflow test (timeout + false positives)** — Two issues: (1) 21 skins × ~2s each exceeds the default 30s timeout — added `test.setTimeout(120_000)`. (2) The overflow check didn't exclude elements inside `overflow: hidden/auto/scroll/clip` ancestors — added ancestor chain walk to detect visually contained elements.

**Files changed:** `src/App.jsx`, `index.html`, `package.json`, `src/components/layout/SignInBanner.jsx`, `src/data/copy-system.js`, `src/layouts/meadow/MeadowOrderSummary.jsx`, `src/layouts/shadows/ShadowsOrderSummary.jsx`, `src/layouts/solarpunk/SolarpunkOrderSummary.jsx`, `src/layouts/egg-hunt/EggHuntOrderSummary.jsx`, `tests/e2e/regression.spec.js`, `tests/e2e/skin-rendering.spec.js`

---

### v1.0.8.22 — Fix "Change" → "Change Address" / "Change Payment" in checkout

The address and payment section action links in Patina mode were showing bare "Change"
instead of "Change Address" and "Change Payment". Root cause: the toneStyle integration
pass wrote these keys as terse placeholders and never added the nouns.

Fixed in `copy-system.js` for 6 patina blocks where full labels are appropriate:
`patina`, `galleria`, `refined`, `meadow`, `bazaar`, `pbExpression`.

Left intentionally terse in character-driven patinas: `leather` (single-word imperative
`change` — terminal/machine voice).

---

### v1.0.8.21 — New doc: Challenging Conventional Wisdom

New strategic document in the Doc Portal. Five ecommerce conventions examined and
challenged, with Patina's design decisions as the counter-evidence:

1. **"Users don't read"** — they don't read bad writing; they read writing that earns it
2. **"Reduce clutter / above the fold"** — disorganized density is the problem, not depth; organized space can hold everything
3. **"Fewer steps = better conversion"** — speed vs. confidence; high-consideration purchases deserve ceremony
4. **"Social proof belongs on the product page"** — doubt peaks at payment, not before; reassurance belongs in checkout
5. **"Personalization requires a recommendation engine"** — rule-based persona awareness is more personal than inferred preferences

`docs/why-patina/CHALLENGING-CONVENTIONAL-WISDOM.md` added. Portal mirror +
`browse.html` Strategy section updated.

---

### v1.0.8.20 — Rename tool + tool terminology fixes

**New tool: `docs/tools/rename.cjs`**

Codebase-level term rename utility. Three-tier system: code files and structured
markdown (table cells, headings, backtick spans, code fences) are applied
automatically; prose paragraph text is printed for human review and requires
`--force` to apply. Prevents the "incoherent sentence" problem where a
common English word gets replaced in unexpected prose context.

```bash
npm run rename -- --from "DF" --to "DM" --case-variants   # dry-run
npm run rename -- --from "DF" --to "DM" --apply            # write Tier 1+2
npm run rename -- --verify "DF"                            # post-rename audit
```

Added `npm run rename` shortcut to `package.json`.

**Tool terminology fixes:**
- `patina-matrix-screenshots.cjs`, `patina-matrix-tests.cjs`, `take-screenshots.cjs`:
  display name `'Current Design'` → `'Today'` (internal `currentDesign` ID unchanged)
- `take-screenshots-v38.cjs`: file header comment + `console.log` output updated
- `visual-regression.cjs`: HTML report copy "skins...Current Design" → "patinas...Today"

**Docs:** `docs/tools/PATINA-TOOLS.md` updated with Rename section + npm shortcuts table.
Portal mirror synced.

---

### v1.0.8.19 — Dormify abbreviation corrected: DF → DM throughout

Dormify's official abbreviation is DM (not DF). Updated everywhere it appeared:

**Source code:**
- `src/data/brands.js`: `abbr: 'DF'` → `abbr: 'DM'`
- All 50 `BRAND_PREFIX` maps across CartItemRow files: `'dormify': 'df'` → `'dormify': 'dm'`
- `src/data/products/dormify.js`: SKU prefixes `DF-GC-*`, `DF-PGC-*`, `DF-SW-*` → `DM-*`
- `src/data/productImages.js`: `const DF` → `const DM`, `df-egift-card-faceplate` key → `dm-egift-card-faceplate`
- `src/data/chatFaq.js`: keyword `'df'` → `'dm'`; brand list updated
- `src/data/stores.js`, `src/data/shippingRates.js`: comments updated
- `src/utils/ds.js`: comment updated

**Documentation (source + portal mirror):**
- `docs/reference/BUSINESS-RULES.md`: brand table row, feature flag table column, exception list
- `docs/reference/GLOSSARY.md`: `| **DF** |` → `| **DM** |`
- `docs/engineering/DEV-GUIDE.md`: catalog entry, CTA map, color comment
- `docs/features/*/`: UAT test cases, REQUIREMENTS docs, PATINA-* tickets
- `CHANGELOG.md`, `USER-GUIDE.md`, `CART-BUILDER.md`: brand list references
- `CLAUDE.md`: product image section
- `.claude/private/IMAGE-TRACKER.md`: all table columns and coverage notes
- `public/docs/md/` and `dist/docs/md/`: portal mirror updated in sync

---

### v1.0.8.18 — Full toneStyle integration: checkout funnel + order confirmation

Every user-facing string in the checkout funnel and order confirmation now flows through
`copy resolver()` with toneStyle (fontFamily, casing, letterSpacing) applied to all section
headings. Every design exploration patina renders its own voice, font, and copy across the full flow.

**ConfirmationPage.jsx (65% → 100%):**
- Added `sc()` helper pattern (matching FurnitureConfirmationPage gold standard)
- Wired ~55 hardcoded strings through `sc('confirmation.*', fallback)` — headings,
  labels, buttons, delivery groups, payment summary, rewards, disclaimers, account
  creation, "You May Also Like" sidebar
- Applied `fontFamily: toneFont` to outermost wrapper (all text inherits)
- Applied `textTransform: toneCasing` + `letterSpacing: toneTracking` to 7 section headings

**CheckoutPage.jsx (90% → 100%):**
- Added `sc()` helper and extracted `toneFont`/`toneCasing`/`toneTracking` variables
- Wired 20 remaining hardcoded strings — phone validation, multi-ship, AVS, gift options,
  billing checkbox, promo code, SMS heading, order summary labels, error messages
- Standardized all 9 section headings to use `toneCasing` + `toneTracking`

**copy-system.js — Patina base block (~215 new keys):**
- Full `checkout.*` extended set (~140 keys): form fields, errors, navigation, security
  panel, split payment, gift options, remove/save, AVS, multi-ship, financing, processing
- Full `confirmation.*` set (~75 keys): thank-you headline, order details, delivery groups,
  payment, rewards, disclaimers, create account, sidebar, item card details
- Patina is the mother tone — warm, polished, premium. Her keys are the canonical fallbacks.

**copy-system.js — Refined overrides (~60 keys):**
- Voice-appropriate copy: "With gratitude" not "Thank you," "Continue Browsing" not
  "Continue Shopping," "Complimentary Delivery" not "Free Shipping," "Delivery Details"
  not "Shipping & Order Details," "Worth a Look" not "You May Also Like"
- Restrained, considered, understated luxury — matching the Refined cart experience

Mono, "EXECUTE_ORDER"), PB Expression (fallbacks work, zero blank strings). Zero console errors.

Files changed: `ConfirmationPage.jsx`, `CheckoutPage.jsx`, `copy-system.js`, version bump files

---

### v1.0.8.17 — Persona quality scrub: headshots, content, name collisions

CTO-ready persona scrub across both `docs/ux/PERSONAS.md` and `docs/ux/REGISTRANT-PERSONAS.md`.
All 37 persona images now locally hosted — zero Unsplash CDN dependency.

**Headshot replacements (37 images):**
- Replaced 9 mismatched headshots in PERSONAS.md — photos now match each persona's
  name, ethnicity, and age (Elena Vasquez, Priya Kapoor, Olivia Chen, Morgan Chen,
  Casey Liu, Sam Patel, Jamie Torres, James Hartwell, Jordan West)
- Replaced 13 photos in REGISTRANT-PERSONAS.md — eliminated 6 photos reused from
  PERSONAS.md, replaced couple "headshots" that showed empty chairs/random groups
  with actual couple photos, fixed Linda Hartwell (62yo retiree shown as young woman)
- Downloaded remaining 13 Unsplash images to local hosting
- All 37 images in `public/images/personas/` (808K total), zero CDN calls
- Marcus Williams (Memphis DC associate) no longer reuses Alex Rivera's photo

**Content fixes:**
- Fixed Olivia Brennan tautology: "40-year-old turning 40" → "39-year-old turning 40"
- Fixed Frank Cerrone (née Hartwell) saying Robert had "35 years of teaching" — he's
  an engineer (38 years)
- Fixed Diane Mitchell referencing Le Creuset and Emerson table — items not on Sarah
  & Michael's Pottery Barn registry
- Fixed Tom Weatherby saying "Pottery Barn" — Emily & James's registry is Williams-Sonoma
- Fixed Catherine & Ben age math: "both 23" in 2001 but Ben is 50 in 2026 (was 25)
- Removed "(see TODO)" from intro — Registry Completion Discount already shipped

**Name collision fixes:**
- Renamed registrant "Marcus Reid" → "Amir Patel" (collided with consumer persona)
- Renamed registrant "Hannah Torres" → "Maya Reyes" (identical full name as consumer persona)
- Renamed gift giver "Frank Hartwell" → "Frank Cerrone" (surname collision with Linda
  Hartwell and James Hartwell)
- Also renamed Hannah's mom from "Sofia" to "Carmen" (Sofia collision with Amanda Torres's wife)

Files changed: `docs/ux/PERSONAS.md`, `docs/ux/REGISTRANT-PERSONAS.md`, `PERSONAS.md`,
`public/images/personas/` (37 images), portal copies, version bump files

---

### v1.0.8.16 — Control Panel reorganization: Feature Gates section + section reorder

**Feature Gates section added.** Extracted 11 rarely-changed release gate toggles from 4
different sections (Checkout Flow, Furniture Checkout, Confirmation, Patina View Modes) into
a dedicated "Feature Gates" accordion section. Organized into 4 sub-groups: Checkout (Split
Tender, Financing Choice, Rush Shipping, Key Rewards Enrollment, Address Verification,
Concierge Assigned), Sign-In & Identity (Magic Link, A/B Address Book), Form UX (Select-All
on Focus, Use Different Address), and Layout (Split Screen A/B, Furniture Checkout).

**3 duplicate toggles eliminated.** Split Tender, Financing Choice, and Rush Shipping
previously appeared in both Checkout Flow and Furniture Checkout — now they live once in
Feature Gates.

**Seasonal & Showcase moved** to directly after Patina View Modes, giving production-ready
patinas top-of-panel visibility instead of being buried after page-aware sections.

**Section order is now:** Your Cart → Patina View Modes → Seasonal & Showcase → [page-aware
sections] → Feature Gates → design exploration → advanced design exploration.

**Why:** The Control Panel had grown to 92 settings across 13 sections, with release gates
scattered among active demo settings. Stakeholders had to hunt through Checkout Flow (~21
settings) to find the 6 settings they actually demo. Feature Gates centralizes the "set once
and forget" toggles, reducing Checkout Flow to ~12 focused settings.

---

### v1.0.8.15 — Exhaustive docsweep: cross-linking, broken refs, stats consistency

Comprehensive documentation audit across the entire doc corpus (~33 files touched).

**DOC-INDEX.md regenerated** from 253 stale entries to 527 entries reflecting every markdown
file on disk. Hand-crafted descriptions for hub docs, auto-generated for feature/ticket docs.
Version header updated.

**Cross-links added across 6 doc clusters.** Docs that referenced related concepts now link
to each other bidirectionally: GLOSSARY↔SCREEN-IDS, ARCHITECTURE→DEV-GUIDE+ACCESSIBILITY,
DARK-MODE→ARCHITECTURE+ACCESSIBILITY, USER-FLOWS→PERSONAS, DESIGN-SYSTEM→PERSONAS,
COPY-INVENTORY→PATINA-BUSINESS-CASE, VALUE-PROP→DESIGN-SYSTEM, data-layer docs→GLOSSARY+
BUSINESS-RULES+DEV-GUIDE.

**Broken references fixed.** IMPLEMENTATION-GUIDE.md pointed to nonexistent EVENT-CATALOG.md
(→ DATA-LAYER-REFERENCE.md). Screenshot paths in ~15 subdirectory docs used root-relative
`docs/screenshots/` instead of proper relative `../screenshots/` paths — all corrected.

**Stats synchronized.** Every doc now consistently reports: 92 settings (was 73/80/83/88 in
various docs), 17 personas (was 14/16), 180+ business rules (was 150+), 37 sections, 38
design exploration patinas. Counted from source: CONFIG_META array, PERSONAS.md, BUSINESS-RULES.md.

**Stale naming fixed.** VUE-PORT-STRATEGY.md still referenced `LAB_PATINA_MAP` (3 occurrences)
→ renamed to `ATELIER_MAP`. GLOSSARY.md inline code `design exploration.md` converted to proper link.

**Version headers updated** on all hub docs (README, CLAUDE.md, WHAT-IS-PATINA, CONTROL-PANEL,
VALUE-PROP, etc.) from various stale versions to v1.0.8.15.

**Files changed:** DOC-INDEX.md, CLAUDE.md, README.md, WHAT-IS-PATINA.md, CONTROL-PANEL.md,
USER-GUIDE.md, SHIVA.md, App.jsx, index.html, package.json, ControlPanel.jsx,
docs/reference/GLOSSARY.md, docs/reference/SCREEN-IDS.md, docs/reference/USER-FLOWS.md,
docs/reference/BUSINESS-RULES.md, docs/reference/flowcharts/12-other.md,
docs/engineering/ARCHITECTURE.md, docs/engineering/DARK-MODE-AND-LIGHT-MODE.md,
docs/engineering/DEV-GUIDE.md, docs/data-layer/IMPLEMENTATION-GUIDE.md,
docs/data-layer/DATA-LAYER-REFERENCE.md, docs/data-layer/MEASUREMENT-SURFACE.md,
docs/ux/DESIGN-SYSTEM.md, docs/ux/COPY-INVENTORY.md, docs/why-patina/VALUE-PROP.md,
docs/why-patina/VUE-PORT-STRATEGY.md, docs/why-patina/PRODUCT-PRINCIPLES.md,
docs/why-patina/DESIGN-SYSTEM-PLAN.md, docs/features/patina-control-panel/REQUIREMENTS.md,
docs/features/patina-control-panel/UAT.md

---

### v1.0.8.14 — Form autofill UX: select-all on focus + "Use a different" clear links

Two new quality-of-life behaviors for guest checkout form entry.

**Select-all on focus** (`selectAllOnFocus`, default on): every text input in InlineAddressForm
and InlinePaymentForm selects its full contents when the user tabs or clicks into the field.
Eliminates the need to triple-click before typing — the existing value is already selected,
ready to replace. Applies to all fields: name, street, city, state, ZIP, card number, expiry,
CVV, billing fields.

**"Use a different" clear links** (`useDifferentAddress`, default on): once a guest has filled
the address form, a contextual "Use a different address" link appears beneath it. Clicking it
clears all address fields so the user can start fresh without manually deleting each field.
InlinePaymentForm gets the equivalent "Use a different card" link below the card fields.
Both links are styled as low-profile action text — visible enough to find, quiet enough not
to compete with the primary flow.

**Control Panel**: two new toggles under Checkout Flow → Entry section (between Address Entry
and Name Field).

**Files changed:** App.jsx, CheckoutPage.jsx, InlineAddressForm.jsx, InlinePaymentForm.jsx,
ControlPanel.jsx, FurnitureCheckoutPage.jsx

---

### v1.0.8.13 — Guest checkout: full payment features + Change Payment link

Guest checkout now has full payment feature parity with signed-in checkout.

**Split tender**: guests can split across 2 cards. The "+ Split across 2 cards" link and
gift card/reward cert entry now render for guest checkout in both CheckoutPage and
FurnitureCheckoutPage. Previously gated behind sign-in status.

**"Change Payment" link**: InlinePaymentForm now shows a "Change Payment" link in its heading
row (blue, right-aligned with Apple Pay/PayPal/Affirm logos), matching the signed-in checkout
pattern. Clicking it opens PaymentMethodModal so the guest can switch payment methods.

**Billing checkbox**: the "Billing same as shipping" checkbox now has a full-row tappable
background with hover state. Border above billing section removed to eliminate double-line
effect with the input underline above it.

**Files changed:** CheckoutPage.jsx, InlinePaymentForm.jsx, FurnitureCheckoutPage.jsx

---

### v1.0.8.12 — Delivery Timeline, furniture item taxonomy, Quick Ship

New `DeliveryTimeline` component for furniture checkout — an elevated alternative to the
horizontal `MiniCalendarStrip` calendar, toggled via `deliveryWindowStyle` setting
(`'calendar'` vs `'timeline'`).

**Delivery Timeline:**
- Terra cotta (#b45630) date range hero with two-line descriptive copy
- Copy adapts to item type (made-to-order vs casegood) AND delivery method (WG vs Front Door)
- Dates change reactively when toggling between White Glove and Front Door delivery
- Both delivery windows generated at normalization time, selected at render time

**Furniture item taxonomy (3 categories):**
- **Made-to-order upholstered** (sofa, accentChair, sectional): 10–16 week lead times,
  White Glove only, not eligible for doorstep delivery. Copy: "Made to order — great
  things take time."
- **Quick Ship upholstered** (`quickShip: true`): returned made-to-order items in perfect
  condition, resold as-is. In stock, 2–4 week windows, still White Glove only (still a
  96" sofa). Copy: "Quick Ship — in stock and ready to go."
- **Casegoods** (dresser, bookcase, table, etc.): manufactured, 2–6 weeks, eligible for
  both White Glove and Front Door delivery

**Business rules:** §42 rewritten as "Made-to-Order vs Quick Ship vs Casegoods" with
delivery eligibility matrix, copy differentiation table, and Quick Ship business case.

Files changed: `DeliveryDetailCard.jsx`, `FurnitureCheckoutPage.jsx`, `App.jsx`,
`ControlPanel.jsx`, `BUSINESS-RULES.md`

---

### v1.0.8.11 — Fix error banner CTAs: context-aware actions for address vs payment errors

The error banner near Place Order showed "Try a different card" for ALL non-phone errors,
including address validation errors where it makes no sense. Now the CTA matches the error:

- **Address error** → "Fill in your address" (scrolls to address form)
- **Payment error** → "Try a different card" (opens payment modal)
- **Phone error** → inline phone input with Continue button (unchanged)

Fixed in both FurnitureCheckoutPage and CheckoutPage. Standard checkout already had
proper branching for payment/phone/default — added a specific `address` branch for
guest inline forms that scrolls to the form instead of opening the address book modal.

---

### v1.0.8.10 — Auto-populate White Glove phone from selected address

Signed-in users landing on checkout (standard or furniture) now have the White Glove
phone field pre-populated from their selected shipping address's phone number. Previously
the field was always blank even though the address had a phone — users could see a
"Phone number required" error when they'd expect it to already be filled.

Added a `useEffect` in App.jsx that watches `currentPage`, `selectedAddressId`, and
`isSignedIn`. When entering checkout as a signed-in user with an empty WG phone field,
it pulls the phone from the selected address. Also fires on address switches during
checkout so the phone stays synced. Never overwrites user input (only runs when empty).

The inline phone input in the error banner already shares state with the main phone
field via `onWhiteGlovePhoneChange` — typing in either location updates both, plus
saves to the address book.

**Root cause:** `whiteGlovePhone` was initialized as `''` and never auto-populated from
the selected address. Signed-in users always had a phone on their address, but it wasn't
wired to the WG phone state.

---

### v1.0.8.9 — Patina Pipeline Validator: comprehensive completeness audit script

New tool `docs/tools/design system validator` — validates 12 categories across ~30
checks per patina: TONE_STYLES, PATINA_COPY key coverage, rotating headlines,
design mode components files, DS registration, design mode ID resolver mapping, darkModeCss selectors,
DESIGN_MODE_NAMES, DESIGN_MODE_IDS, radio button wiring, docs, and chatFaq.

Added CLAUDE.md "New Patina Pipeline" rule requiring zero failures before PR.
Added `npm run audit:pipeline` alias. Documented in PATINA-TOOLS.md.

Current state: 23/40 patinas at zero failures, 80% overall. Seasonal patinas
have low copy coverage — that's the next improvement target.

---

### v1.0.8.8 — Fix guest checkout: validate address + payment before Place Order

Guest checkout in both Furniture Checkout and Standard Checkout allowed placing an order
without filling in any form fields — no address, no payment, not even a phone number.
The `handlePlaceOrder` functions only validated `whiteGlovePhone` but never checked
whether the guest had filled in their shipping address or payment information.

Added validation gates that fire before any payment processing:
- **Address check**: name, street, city, state, ZIP must all be non-empty
- **Payment check**: card number (≥13 digits), expiry, CVV must all be present
- Validation order: address → payment → phone → payment processing
- Error messages use `copy resolver()` for patina-specific tone, with Patina-warm
  fallbacks ("We need your delivery address") and neutral defaults

**Root cause:** Both checkout pages were forked from an early version that assumed
signed-in users (who always have a saved address + payment card). When guest checkout
was added, the inline forms were wired but no validation gate was added to
`handlePlaceOrder` / `handlePlaceOrderWithValidation`.

---

### v1.0.8.7 — FAB patina label: active mode name displayed next to gear button

Adds a pill label to the left of the draggable FAB gear button showing the active
patina's light/dark sub-name from DESIGN_MODE_NAMES (e.g., "Morning Meadow", "Batman",
with the FAB on drag, and updates reactively on mode switch.

Also: added missing `tr808` and `patina` entries to DESIGN_MODE_NAMES, fixed tooltip
that still said "Polished" instead of "Patina".

---

### v1.0.8.6 — P4 Coverage improvement: 636 copy system keys added across 48 patinas

Batch-added 16 missing copy keys to all 48 patinas in copy-system.js, bringing every
patina above 50% key coverage. Keys added: checkout.memphisDcLabel/Subtitle/Delivering,
confirmation.memphisDcPickupLabel/Heading/Instructions, confirmation.paymentBillingHeading,
measureGuide.label, modal.share.sentTo/recipientRequired/invalidEmail/sendError,
cart.categoryHeading, chrome.signUpHeading, chat.headerTitle, chat.headerSubtitle.

Voice-appropriate copy per patina group: zen (Japanese annotations), bubblegum (casual/cute),
shadows (moody), bazaar (marketplace), expedition33 (nautical). All other patinas use
professional voice matching their established tone.

---

### v1.0.8.5 — P3 Tone integration: ConfirmationPopover, CategoryGrid, ProductCarousel, SiteFooter, ChatWidget, furniture components

Wires `getToneStyle`/`copy resolver` into 7 shared components that were rendering
with hardcoded fonts and English-only copy regardless of active patina.

**ConfirmationPopover** — added DS prop, dark mode palette (bg, border, text, button
colors adapt), toneStyle fontFamily on message and button text. Updated callers in
CheckoutPage and FurnitureCheckoutPage to pass DS and wrap labels with copy resolver.

**CategoryGrid** — added DS prop (passed from CartPage), toneStyle fontFamily on "Shop
by Category" heading, wrapped with copy resolver.

**ProductCarousel** — added toneStyle fontFamily + casing to the default (production)
heading. design exploration patinas already delegate to design mode components.

**SiteFooter** — added toneStyle fontFamily to column headings and "Sign Up Now" button.
Wrapped email signup heading and button text with copy resolver.

**ChatWidget** — added toneStyle fontFamily to header title and subtitle. Wrapped both
with copy resolver keys (chat.headerTitle, chat.headerSubtitle).

**DeliveryDetailCard** — added getToneStyle import. Default rendering path now uses
toneStyle fontFamily instead of hardcoded INTER. Galleria branch keeps INTER.

**ProtectionPlanCard** — added getToneStyle import. Default rendering headline and
Galleria-conditional styles now fall through to toneStyle fontFamily.

---

### v1.0.8.4 — P2 Missing copy system keys: memphisDc, measureGuide, modal.share, confirmation

Defines missing copy system keys that are referenced in code but had no definitions across
11 patinas. Four categories of missing keys:

**modal.share.sentTo/recipientRequired/invalidEmail/sendError** — 4 validation/status keys
in this session).

**checkout.memphisDc*** — 3 Memphis DC pickup keys. Added to all 11 patinas with copy

**confirmation.memphisDc* + confirmation.paymentBillingHeading** — 4 confirmation page keys.
Added to all 11 patinas.

("Will It Fit the Chamber?"), tr808 ("check the specs"), meadow ("Will It Fit Your Garden?"),

---

### v1.0.8.3 — P1 ToneStyle fixes: flyout sub-components + checkout forms + copy system keys

Continues the P1 toneStyle audit backlog — wiring `getToneStyle`/`copy resolver` into all
remaining flyout sub-components and checkout form components.

**Flyout sub-components (ItemDetailScreen, AlternativesPanel, ProductCard, GroupSummaryScreen):**
- All headings, subtitles, labels, and CTA text now inherit patina fontFamily
- Section headings ("Out of Stock Item", "Partial Availability", etc.) wrapped with `copy resolver()` fallback
- AltCard "Replace with this item" / "Continue with this item" CTAs wrapped with copy system
- ProductCard labels (Item #, Qty, Total, Ships) wrapped with copy system

**Checkout forms (InlineAddressForm, InlinePaymentForm, KeyRewardsEnrollment):**
- Section headings ("Shipping Address", "Payment Method") inherit toneStyle fontFamily + casing
- Checkbox labels ("Use this address as billing", "Billing same as shipping") inherit fontFamily
- Key Rewards "Earn 2% back" and section label wrapped with copy system

**copy-system.js — 11 new flyout keys across 5 patinas:**
- Patina: heading.nla/partial/backorder, alternativesHeading, noAlternatives, replaceWithThis, continueWithThis, itemLabel, qtyLabel, totalLabel, shipsLabel
- Meadow: pastoral (No Longer Growing, Pick This One Instead)

---

### v1.0.8.3 — 5-zone CartItemRow layout across all design exploration patinas

Reorganized all 40 design exploration CartItemRow layouts into a consistent 5-zone structure.
Every patina's unique styling preserved — only element positions changed.

**5-zone layout pattern:**
1. **Product info** — name, SKU, price (unchanged)
2. **Actions** — QTY stepper + Remove / Save for Later (unchanged)
3. **Gift checkbox** — stays in details column with increased breathing room
   (`marginTop: 1.25rem`, `paddingTop: 1rem`, `borderTop` separator)
4. **Delivery bar** — shipping window + surcharge (unchanged position)
5. **Utility zone** — Measure Guide first, then Protection Plan checkbox, then
   What's Covered link. Consolidated below the delivery bar as a product-tools
   footer. Reading order: "check if it fits → then consider protection."

**Why:** Measure Guide and Protection Plan were scattered in different positions
across patinas — some had them in the action row, some stacked separately, some
mixed with the gift checkbox. The 5-zone pattern groups elements by conceptual
purpose (cart actions vs product tools vs delivery) and creates clear visual zones.

**40 files updated:** `_TemplateCartItemRow.jsx` + 39 design exploration patinas. Production
modes (Today/Patina) and 8 brand-expression patinas unchanged.

---

### v1.0.8.2 — P1 ToneStyle fixes: flyout tone integration + AllstateModal copy fix

First pass addressing the 393-issue toneStyle audit backlog, focused on modals and overlays.

**FlyoutContainer.jsx:**
- Added `getToneStyle` + `copy resolver` imports
- Flyout header title now renders with patina's fontFamily, casing, and letter-spacing
- Flyout subtitle inherits patina fontFamily
- Flyout body content inherits patina fontFamily

**FlyoutFooter.jsx:**
- Added `getToneStyle` + `copy resolver` imports
- All 7 CTA button labels now go through `copy resolver()` with fallback defaults:
  chooseSimilar, chooseSimilarMany, removeItem, removeAll, keepItem, keepAll, continueWith

**AllstateModal.jsx:**
- Fixed hardcoded "What's Covered" → `copy resolver(DS, 'modal.protection.whatsCovered')`

**copy-system.js:**
- Added 7 `flyout.*` copy keys to patina (Patina baseline)

---

### v1.0.8.1 — ToneStyle Auditor — visual + copy tone compliance tool

New standalone tool that audits every component across `src/components/`, `src/layouts/`,
and `src/furniture/` to ensure they correctly use the patina toneStyle system.

**5 audit checks:**
1. **Visual: Hardcoded fontFamily** — components setting fonts without `getToneStyle()`
2. **Visual: Missing tone integration** — components receiving DS but no `getToneStyle` / `copy resolver` imports
3. **Copy: Hardcoded English** — user-facing strings in components (not layouts) that bypass `copy resolver()`
4. **Copy: Undefined keys** — `copy resolver()` calls referencing keys that don't exist in copy-system.js
5. **Dark mode: Missing adaptation** — modal/overlay components without `isDark` checks

**Built-in copy key registry** — parses copy-system.js at runtime for instant lookups:
- `--lookup cart.heading` → shows the value for every patina that defines that key
- `--keys` → dumps all 661 copy keys grouped by section with patina counts
- `--coverage` → per-patina coverage bars (% of total keys defined)
- `--component AllstateModal` → audit a single component without scanning everything

**npm alias:** `npm run audit:tone`

---

### v1.0.8.0 — PUNC (Pick Up Near Campus) — PBT-exclusive campus pickup feature

New feature: Pottery Barn Teen students can ship dorm items to a WSI store near their college campus for free pickup.

**New files:**
- `colleges.js` — ~50 real US colleges with coordinates, typeahead search, proximity store lookup
- `PuncPickerFlyout.jsx` — 3-step right-sliding panel: college search → store selection → pickup date calendar
- `docs/features/punc-campus-pickup/` — REQUIREMENTS.md, UAT.md, JIRA-REGISTER.md (13 tickets)

**Cart page:**
- PUNC banner replaces SignInBanner for PBT (two states: sign-up CTA vs enrolled confirmation)
- "Pick Up Near Campus" delivery group with GraduationCap icon and PBT forest green accent
- Per-item PUNC delivery bar (college, store, pickup date, change/cancel action links)
- "Pick Up Near Campus" opt-in link on regular shipping items (PBT only)

**Checkout:**
- PUNC items grouped under "Pick Up Near Campus" delivery section
- DeliveryDatePicker extended with `mode='punc'` — any-day calendar (3-90 days), forest green styling, campus-specific copy

**Data layer:**
- `deliveryTypes.js` — `punc` delivery group type added to registry and DELIVERY_GROUP_ORDER
- `stores.js` — getAllStores() cross-brand function, lat/lng on all stores, national stores near campuses
- `roomPresets.js` — "Campus Move-In" preset (13 items, 11 PUNC-eligible)
- `eligibility.js` — `punc` attribute in registry, mutual exclusivity with other delivery methods

**Cart builder:**
- `punc` toggle in Delivery / Fulfillment attribute section
- PBT-only eligibility gating

**Control panel:**
- `puncEnabled` setting in Shopping Cart Features (boolean, default: true)

**Patina/Trendy styling:**
- PuncBanner fully mode-aware: warm `#faf9f7` background, forest green accent border, soft icon circle, getToneStyle() for font/casing, getPatinaCtaColor() for links
- Trendy mode: rounded icon circle; Today mode: flat + uppercase
- All design exploration skins inherit toneStyle automatically when on PBT

**Documentation (11 files updated):**
- BUSINESS-RULES.md — new §41 PUNC with full rule table, TOC updated
- GLOSSARY.md — PUNC + Campus Pickup terms
- USER-GUIDE.md — puncEnabled setting row
- DEV-GUIDE.md — PuncPickerFlyout in Component Registry
- UI-COMPONENT-INVENTORY.md — PuncPickerFlyout entry + side-panel flyouts list
- CLAUDE.md — PUNC in completed features
- TICKET-INDEX.md — PUNC row (13 tickets, total 551 across 29 features)
- DOC-INDEX.md — punc-campus-pickup section with 3 doc links
- jira-projects.json — PUNC project registered

---

### v1.0.2.7 — UX/quality sweep: copy, ARIA, brand data, dark mode, focus management

14 targeted fixes across 11 files.

**Copy fixes:**
- `CinematicIntro.jsx`: Removed stale TODO slide from the doc index.
- `CheckoutPage.jsx`: Server error title "Something went wrong" → "We couldn't complete your order".
- `CartItemRow.jsx`: ZIP input placeholder "ZIP" → "Enter ZIP code".

**Brand data:**
- `brands.js`: Added `contactPhone` and `contactAddress` per brand, and `smsMarketing` feature flag.
- `EmailPreviewModal.jsx`: Phone and address in confirmation email footer now read from `brand.contactPhone` / `brand.contactAddress` instead of hardcoded WE values.
- `SiteFooter.jsx`: SMS phone input and legal text gated on `brand.features.smsMarketing` (Rejuvenation and Green Row opt out).

**Accessibility:**
- `CheckoutPage.jsx`: Error banner now receives focus (`.focus()`) when it appears — not just scroll-into-view. Added `tabIndex="-1"` and `outline-none` to make it programmatically focusable.
- `CartOrderSummary.jsx`: Added `aria-live="polite"` to the promo code result area so screen readers announce apply/clear events.
- `GiftOptionsModal.jsx`: `aria-describedby="gift-notification-email-error"` always applied to email input; error element always rendered in DOM with `aria-live="polite"` for immediate announcement.
- `LoadingSpinner.jsx`: Added `role="status"` and `aria-label="Loading"` to both variants.

**Dark mode:**
- `LoadingSpinner.jsx`: Spinner ring colors adapt to `DS.isDark` (dark track/arc instead of gray-200/gray-500). Overlay backdrop uses `bg-black/50` in dark mode instead of `bg-white/60`.
- `SiteFooter.jsx`: Email and SMS inputs switch to dark-surface styles (`bg-[#2e2a27] border-gray-600 text-gray-200`) when `DS.isDark` is true.

**Polish:**
- `CheckoutSignInGate.jsx` + `SignInModal.jsx`: Extracted `WRONG_PASSWORD_MSG` as a module-level constant (replaces inline string literal). When that specific error shows, a "Forgot password?" link appears inline with the message.
- `InlinePaymentForm.jsx`: Card type badge uses `DS?.isTrendy` (optional chain) to prevent potential throw when DS is undefined.
- `AddressBookModal.jsx`: "Loading form..." Suspense fallback replaced with `<LoadingSpinner DS={DS} />`.
- `InlineAddressForm.jsx`: Autocomplete dropdown fades in/out with `transition-opacity duration-150` instead of abruptly appearing/disappearing.

---

### v1.0.2.6 — Screenshot tool rewrite: 3-tier mode system + comprehensive coverage

Complete rewrite of `docs/tools/take-screenshots.cjs` (1,824 → 2,330 lines). The tool now
supports 3 run modes via `--mode` flag, comprehensive modal/state/feature coverage, and
scales from ~90 screenshots (old) to ~350-550 depending on tier.

**New `--mode` CLI flag:**
- `production` (default): Current Design + Patina + 8 brand-expression patinas (10 modes)
- `design exploration`: production + 19 public design exploration patinas (29 modes)
- `full`: design exploration + 9 advanced design exploration patinas (38 modes total)

**Coverage expansion:**
- **Brands:** All 8 brands tested (was 3-5). Mastheads, footers, checkouts per brand.
- **Modals:** 11 modals (was 4). Added: gift card, personalization, share cart, allstate,
  protection plan, sign-in, legal privacy, onboarding.
- **Design system:** Core scaling group iterates every mode in the active tier. Expression
  modes auto-pair with their matching brand. Dark-first modes detected and handled.
- **States (new group):** 13 app states: sale mode, holiday, donation, registry, express
  checkout, BOPIS, guest form, split payment, chat, promo viz, saved-for-later, payment
  error, server error.
- **Dark mode (new group):** Systematic dark mode showcase for patina/galleria + always-dark design mode.
- **Special features (new group):** Share cart, furniture confirmation, credit card art,
  chat widget, Key Rewards, analytics panel.
- **GIFs:** Brand switch GIF expanded to all 8 brands. DS modes GIF capped at 6 frames per
  tier for file size.

**Architecture changes:**
- All groups accept `(page, ctx)` where ctx carries `{ modes, brands, repBrands, runMode }`
- `loadPreset('quickCart')` replaces `loadScenario('nla')` for general cart population
- `toggleDarkMode()` / `getBrandForMode()` / `setupCartAndNavigate()` helpers added

---

### v1.0.2.5 — Mother's Day patina: 100 rotating headlines

Added `MOTHERSDAY_HEADLINES` — 100 tone-matched rotating headlines for the Mother's Day
patina. Voice: warm, appreciative, emotionally resonant. Each headline invites the shopper
to find something meaningful for their mom with gentle forward motion ("we found," "worth,"
"something here," "come see"). Wired into `getHeadlinesForBrand()` routing and `modeKey`
ternary. Audit result: 99 good, 1 ok, 0 bad. A+ across all 38 arrays (3,789 total).

---

### v1.0.2.4 — Full headline audit: 128 aphorism rewrites across 6 arrays

Ran `headline-rewriter.cjs --audit` across all 3,689 headlines in 37 arrays. Found 128
flagged as `[aphorism]` — statement-like headlines lacking invitation energy ("come see
this" / "something is waiting"). Rewrote all 128 to pass the audit while preserving each
patina's voice:

- **SHARED_HEADLINES:** 36 rewrites (warm, brand-neutral invitation tone)
- **EXPEDITION33_HEADLINES:** 30 rewrites (nautical exploration, voyager's log)
- **TR808_HEADLINES:** 14 rewrites (drum machine firmware, technical-warm)
- **REFINED_HEADLINES:** 20 rewrites (minimal, architectural, considered)
- **EGG_HUNT_HEADLINES:** 20 rewrites (spring/Easter, whimsical garden-party)

Result: A+ ✨ — 0 bad, 2,620 good, 1,069 ok across all 37 arrays. Zero duplicates,
zero validation issues. Build passes clean.

---

### v1.0.2.3 — ShareCartModal: full patina toneStyle immersion

The Share Cart modal and SHARE link now fully participate in every patina's visual
identity and voice. Previously, the modal used generic fonts/copy in flyout mode and
the SHARE link on the cart page ignored toneStyle entirely.

**ShareCartModal.jsx:**
- `fontFamily` from `getToneStyle(DS)` applied to both flyout and standalone modes
  (inner content wrapper now carries the font style)
- All user-facing copy routed through `copy resolver()` with 15 new copy keys per patina
  (heading, tab labels, button text, input labels, placeholders, success/error messages)
- Tone casing (`uppercase` + letter-spacing) applied to tabs, buttons, labels, and descriptions
- Input fields inherit patina font family
- Dark mode close button uses proper dark palette colors

**Cart page SHARE link:**
- Now applies `toneStyle.fontFamily` and `toneStyle.casing` via inline style

**copy-system.js:**
- 15 share modal copy keys added for all 9 advanced design exploration patinas:

---

### v1.0.2.2 — Normalize item names at source + shared cart banner

**Item name normalization:**
Cart items had two competing name fields: scenario items used `name`, builder items
used `productName`. Four independent `normalizeItem()` functions in four page components
mapped between them, plus 7 defensive fallback chains in modals. Fixed at the source:
`useCart.js` now sets `name` on every item entering the cart through any path
(`ADD_ITEM`, `LOAD_CART`, `SET_ITEMS`). The `productName` field is preserved for
backward compatibility, but `name` is always present. No consumer needs to guess
which field to read.

**Shared cart banner (SHARE-007):**
When a cart is loaded from a shared URL (`?cart=...`), a subtle dismissible banner
appears: "Cart shared by a friend". Uses sky/blue palette (light mode) or warm dark
tones (dark mode). Supports patina-specific copy via `copy resolver(DS, 'cart.sharedBanner')`.

---

### v1.0.2.1 — Add rotating headlines for 6 missing patinas

Six design exploration patinas were falling through to generic brand headlines on the empty cart
has 100 voice-matched headlines:

- **Refined:** Understated editorial minimalism ("Your collection begins with a single, considered piece.")
- **Egg Hunt:** Springtime garden joy ("Your basket is empty — time to start the hunt!")

Added to `getHeadlinesForBrand()` routing and `modeKey` ternary. Total headlines: 3,692
across 37 patina arrays. Validated via `headline-rewriter.cjs --validate`.

---

### v1.0.2.0 — Share Your Cart: real Copy Link + Email via Cloudflare Worker

The Share Cart feature now works end-to-end. Both tabs in the ShareCartModal are real:

**Copy Link (SHARE-001 + SHARE-002):**
- "Copy Link" encodes the full cart into a compact URL: `?cart=SKU:QTY|FLAGS,...`
- Attribute flags: `p` (personalization), `g` (gift), `w` (warranty), `s` (sale), `b` (BOPIS)
- Quantity 1 is implicit (bare SKU), other quantities explicit (`PB-1010001:3`)
- URL stays under 2,000 characters for typical carts; falls back to truncation with a note
- Preserves presentation state (brand, mode, settings) via existing `s.*` param system
- On page load, `?cart=` param is parsed, SKUs resolved against the brand catalog, and cart
  reconstructed with correct names, prices, images, and attribute badges
- Cart param takes precedence over preset/scenario params (explicit share > demo presets)
- URL is cleaned after consumption via the existing URL sync mechanism

**Email (SHARE-003 + SHARE-004):**
- Cloudflare Worker (`magic-link-worker/`) extended with `POST /send-share-cart` endpoint
- Sends branded HTML email via Resend API with stone/charcoal Patina palette
- Email includes: brand name, sender line, item count + cart total, optional personal message,
  "View Cart" CTA button linking to the share URL
- Graceful error handling: network failures show "Couldn't send the email. Try copying the
  link instead." instead of crashing

**Files changed:**
- `src/utils/urlParams.js` — `encodeCartToUrl()` + `decodeCartFromUrl()` with catalog lookup
- `src/App.jsx` — Cart reconstruction in URL init useEffect, `decodeCartFromUrl` import
- `src/components/cart-page/ShareCartModal.jsx` — Real URL encoding + real API call
- `magic-link-worker/src/index.js` — Router refactor + `/send-share-cart` route
- `magic-link-worker/src/share-cart-template.js` — New branded email template
- `docs/features/share-cart/REQUIREMENTS.md` — 7-ticket requirements spec (SHARE-001–007)

**Bug fix:** Decoded cart items used `name` field but `normalizeItem()` in CartPage expects
`productName` for builder-path items (items with `productSku`). Changed to `productName`
so shared cart items display their real product names instead of "Unnamed Product."

---

### v1.0.1.2 — LegalModal: full patina immersion for all advanced design exploration patinas

The Terms & Conditions / Privacy Policy modal is now a fully immersive patina surface.

**Visual adaptation (all patinas):**
- Dark mode colors for headings, body, meta, borders, and close button
- Uppercase casing + letter-spacing for patinas that demand it
- Increased line-height (1.8) for readability in decorative fonts

**Content rewrite (9 advanced design exploration patinas):**
All 9 advanced design exploration patinas now have completely rewritten Terms and Privacy
content that matches their world and voice — not generic WSI legalese:

Also added `legal.termsTitle`, `legal.privacyTitle`, and `legal.close` copy system

---

### v1.0.1.1 — Fix broken legal links in all design exploration patinas

Legal text ("terms of use" and "privacy policy") in all 38 design exploration OrderSummary
components was rendered as plain, non-clickable text. The `onShowLegal` callback
was never passed from `CartOrderSummary.jsx` to any design mode components component, and
none of the 38 files wired their legal text to clickable buttons.

**Fixed:**
- Added `onShowLegal` prop to all 4 delegation paths in `CartOrderSummary.jsx`
- Updated all 38 design exploration OrderSummary files to accept `onShowLegal` and render
  "terms" and "privacy" as clickable `<button>` elements that open the LegalModal
  `terms of passage`, etc.

**Root cause:** design mode components components were originally scaffolded with static
legal text as a placeholder. The `onShowLegal` callback existed in the base
`CartOrderSummary` but was never forwarded to any design exploration slot.

Also in this release:
- **Refined delivery group fixes:** Added opaque `backgroundColor` to delivery headers
  (grid was bleeding through), added top padding so text isn't flush to the border,
  and fixed Complimentary Swatches showing a delivery truck icon instead of an envelope
- **Refined blueprint background:** Blueprint paper tint + graph paper grid + margin
  pencil sketches (draw-on animation over ~6 seconds)

---

### v1.0.1.0 — Refined SVG animation system

The Refined patina's illustrations are now alive. Three layers of animation bring every
hand-drawn SVG to life:

1. **Scroll-triggered draw-on** — illustrations draw themselves when they scroll into
   view (IntersectionObserver), not on mount. You actually see it happen.
2. **Ambient loops** — continuous subtle motion after draw-on: truck wheels spin, sparkles
   twinkle, envelopes float, flower stems sway, lamp shades glow, ribbon tails flutter,
   marching ants on progress paths. 10 distinct animation types.
3. **Staggered entrances** — cart items fade in sequentially within delivery groups.

Also added:
- **HandDrawnUnderline** — organic wavy underline that draws itself under section headings
  across all 5 layout components (delivery groups, order summary, product carousel,
  delivery detail card).
- **CelebrationBurst** — radiating lines + twinkling confetti dots (available for
  confirmation page).
- Product carousel images zoom subtly on hover with eased cubic-bezier timing.
- All animations respect `prefers-reduced-motion` — zero motion for users who need it.

15 new CSS keyframes, 2 new illustrations, IntersectionObserver-based scroll triggers
across all 15 existing illustrations. Every SVG now participates.

---

### v1.0.0.0 — Patina 1.0

Five weeks. Feb 12 to Mar 27, 2026.

What started as a question – "can checkout be beautiful?" – became a 3,400-file
decision environment with 9 brands, 41 design modes, 16,000 product images, and
every screen from cart to confirmation. No backend. No router. No state library.
Just React, Tailwind, and the conviction that checkout deserves better.

This isn't a prototype anymore. It's a tool that proves checkout can be brand-authentic,
accessible, and worth caring about – all at the same time. Every mode, every toggle,
every pixel exists so someone in a room can point at a screen and say "that one."

Go get 'em. 🎉

---

### v0.9.99.105 — Mother's Day patina: "I ❤️ Mom"

- **New design exploration patina:** `mothersday` — seasonal patina for Mother's Day (May 10, 2026).
  Heartfelt, warm, entertaining, loving. Light-first with opt-in dark mode.
- **Visual identity:** Warm cream/blush backgrounds (#fdf6f0), dusty rose accents (#d4869c),
  soft gold highlights (#c9a96e), Cormorant Garamond serif headings, DM Sans body.
- **5 design mode components components:** MothersdayCartItemRow, MothersdayOrderSummary,
  MothersdayDeliveryGroup, MothersdayProductCarousel, MothersdayDeliveryDetailCard.
  Heart icon motif throughout, warm personal copy tone.
- **~80 copy system keys:** "Gifts for Mom", "Ready to Make Her Day", "The Perfect Package",
  "Send the Love", "She's Going to Love It", "Need gift advice?" — every string written
  like a card, not a checkout.
- **Dark mode:** Full `.mothersday-dark` CSS selectors in darkModeCss.js. Dark palette uses
  deep warm burgundy-brown (#1e1518) with cream text (#f5ede8).
- **Registration:** Added to ds.js (isMothersday flag), DESIGN_MODE_IDS, ATELIER_MAP,
  VALID_MODES, Control Panel design exploration section, and all 5 design mode components delegation maps.
- **Requirements doc:** `docs/features/design exploration/mothers-day/REQUIREMENTS.md`

### v0.9.99.104 — Stack rewards card promo layout to prevent text overflow

- **Bug fix:** Credit card rewards promo banners in sidebar (CheckoutPage, FurnitureCheckoutPage)
  now use a stacked layout: card art + headline in a top row, message text and link below.
  Previously the side-by-side layout caused text to wrap to single words on narrow sidebars,
  especially in Le Creuset and other design exploration patinas with longer copy.
- **Template update:** `_TemplateOrderSummary.jsx` canonical template updated to use the
  stacked layout pattern (100px card width). All future patinas will inherit the fix.
- All 3 reward card variants fixed: Gold member (switch card), Silver member (upgrade pitch),
  and non-member (10% first-purchase promo).

### v0.9.99.103 — Fix dark mode flyouts/modals for all always-dark design mode design exploration patinas

- **Bug fix:** Dark mode CSS wrapper class now includes patina-specific class names
  patina identity in CSS selectors. Both page content and modal wrapper divs fixed.
- **Bug fix:** FlyoutContainer popup mode had hardcoded `bg-white` — now respects
  isDark with warm dark background (`#1e1b18`).
- **Enhancement:** Added `getToneStyle` (font family + casing) to CheckoutSignInGate,
  AddressVerificationModal, LegalModal, and MeasureGuideFlyout. These 4 modals now
  inherit the active patina's typography instead of using system fonts.
- **Enhancement:** CheckoutSignInGate "Continue as Guest" button now uses
  `copy resolver(DS, 'checkout.continueAsGuest')` for patina-specific labeling.
- **Root cause:** Modals were built for 3 production modes and never updated when
  always-dark design mode design exploration patinas were added. The dark wrapper class logic only had

### v0.9.99.102 — Docsweep + bugsweep: duplicate keys, stale terminology, doc accuracy

- **Bug fix:** Removed duplicate `textMuted` keys in 12 design exploration OrderSummary PALETTE
  Zen, Meadow, Shadows, Slab, Bauhaus, Bazaar, Bubblegum, Carbon Steel, Cast Iron,
- **Terminology cleanup:** Renamed all "skin" references to "patina" across 126+ layout
  files, templates, and `copy-system.js` header. Zero stale "skin" references remain.
- **DESIGN-GUIDELINES.md:** Fixed outdated "Dark Mode (Patina Only)" section — now
  correctly documents Galleria + 9 always-dark design mode patinas. Added design exploration mention.
  expressions). Updated settings count from 80 to 83.
- **CONTROL-PANEL.md:** Updated header from "80 settings, v0.9.99.75" to "83 settings,
  v0.9.99.101".
- **DEV-GUIDE.md:** Added Magic Link Worker docs, Memphis DC Pickup mention, updated
  Component Registry versions for App.jsx, ControlPanel, SignInModal, ds.js.
- **CLAUDE.md:** Fixed state flow missing `furnitureCheckout` + `furnitureConfirmation`.

### v0.9.99.101 — Real magic link email via Cloudflare Worker + Resend

- **New:** Magic link sign-in now sends a **real email** for `@wsgc.com` addresses.
  Non-wsgc emails continue to use the existing simulated flow.
- **Cloudflare Worker** (`magic-link-worker/`): validates domain, generates HMAC token,
  sends branded email via Resend API. CORS-restricted to GitHub Pages origin.
- **Client utilities** (`src/utils/magicLink.js`): `sendMagicLink()`, `validateMagicToken()`,
  `parseMagicLinkParams()`, `clearMagicLinkParams()`, `isRealMagicLinkEmail()`
- **Auto sign-in from URL:** App.jsx checks for `?magicToken=` on mount, validates the
  token (15-minute expiry), and completes sign-in automatically.
- **Email template:** Warm Patina-branded design with charcoal CTA button, 15-minute
  expiry notice, matching stone/sand palette.
- **Deploy required:** After merging, deploy the worker:
  ```
  cd magic-link-worker && npm install
  wrangler secret put RESEND_API_KEY && wrangler secret put TOKEN_SECRET
  wrangler deploy
  ```

---

### v0.9.99.100 — Add Refined to design exploration control panel

- **Fix:** Refined was registered in `ds.js` and wired into all consumer components but
  had no radio button in the design exploration section of the Control Panel — invisible to users.
- Added Refined radio button (warm stone dot, "Warm / Premium / Illustrated" descriptor)
- Added to `DESIGN_MODE_NAMES` (light: "Refined", dark: "Refined After Dark")
- Added to `skinLabel` map and status bar label map

---

### v0.9.99.99 — Refined Phase 3: design mode components Components

- **New design mode components (5 files):**
  - `RefinedCartItemRow.jsx` — Warm charcoal palette, DeliveryTruck/WhiteGloveHands/Storefront
    inline icons replacing Lucide icons, ShieldLine for protection plans
  - `RefinedOrderSummary.jsx` — "Your Order" heading with ProgressJourney animated
    header illustration, warm stone borders, Inter typography
  - `RefinedDeliveryGroup.jsx` — Large 64×48 illustration per delivery type with
    draw-on animation on render (ChefKnife for perishable, LaptopEnvelope for digital, etc.)
  - `RefinedProductCarousel.jsx` — 240px cards with DecorativeFlourish corner vine
    on hover (opacity 0→0.3), price scanline alignment, warm card borders
  - `RefinedDeliveryDetailCard.jsx` — HandDrawnCheck for checklist items, CalendarSmall
    next to delivery window, WhiteGloveHands header icon, radio card selection
- **Consumer wiring:** Lazy imports + design exploration map entries added to CartItemRow, CartOrderSummary,
  DeliveryGroup, ProductCarousel, and DeliveryDetailCard (furniture)
- **Refined is now fully rendered** — cart page, delivery groups, order summary, product
  carousels, and furniture delivery detail cards all use Refined's visual identity with
  hand-coded SVG illustrations. Dark mode and confirmation page illustrations are Phase 4-5.

---

### v0.9.99.98 — Refined Phase 2: SVG Illustration Library

- **New:** 13 hand-coded SVG illustration components in
  `src/layouts/refined/illustrations/index.jsx`:
  - **Delivery icons (6):** DeliveryTruck, WhiteGloveHands, Storefront, ChefKnife,
    LaptopEnvelope, DoorstepPackage — each with 20×20 and 64×48 size support
  - **UI elements (3):** ShieldLine (protection plans), HandDrawnCheck (checkmarks),
    CalendarSmall (delivery dates)
  - **Showcase (2):** ProgressJourney (3-stage package→truck→home animated header),
    DecorativeFlourish (corner vine for product card hover)
  - **Hero (2):** PackageRibbon (confirmation page, bow ties on animation),
    LivingRoom (empty cart, warm line drawing of furnished room)
- **Animation:** CSS-only `stroke-dasharray`/`stroke-dashoffset` draw-on effect via
  `.refined-draw-on` class. Respects `prefers-reduced-motion`. No JS animation loops.
- **Design specs:** 1.5px stroke weight, `currentColor` (dark mode adaptive), round
  linecap/linejoin, no fill by default, accent color fills on highlights only.
- **Phase 2 only:** Illustrations are built but not yet wired into design mode components
  components (that's Phase 3).

---

### v0.9.99.97 — Refined Phase 1: Framework registration

- **New design exploration skin:** Refined — Patina rebuilt as an design exploration patina, elevated with
  hand-coded SVG line art (coming in Phase 2). Design DNA: Aesop packaging meets Stripe.
- **DS tokens:** Full early-return DS block in `ds.js` with warm stone palette (`#faf9f7`
  canvas, `#2c2825` charcoal text, `#e8e5e1` borders), Inter font, generous spacing.
  Light + dark mode tokens. No rounded corners (Patina's child).
- **Copy:** 374 Refined-specific copy keys in `copy-system.js` + tone style registration.
  Voice: premium, warm, considered, quietly confident. "Complimentary Delivery" not
  "Free Shipping". "Your Order" not "Order Summary". No exclamation marks.
- **Control Panel:** Refined appears in the design exploration skin picker.
- **Phase 1 only:** No design mode components components yet — falls back to production rendering
  with Refined's palette and copy. SVGs and design mode components come in Phase 2-3.

---

### v0.9.99.96 — Memphis DC Pickup for eligible associates

- **New feature:** Memphis Distribution Center pickup option for eligible associates.
  Associates who work at or near the Memphis DC can ship orders to the DC for convenient
  workplace pickup instead of their home address.
- **New persona:** Marcus Williams (`marcus@wsi.com`) — warehouse operations lead at the
  Memphis DC, 12 years at WSI. The only associate with `memphisDcEligible: true`.
- **Checkout UI:** Checkbox appears above the shipping address card when all conditions
  are met: (1) Memphis DC Pickup toggle is on, (2) signed-in as Marcus, (3) cart has no
  White Glove / manufacturer-direct items. Matches production layout and copy exactly:
  "Pick up at the MEMPHIS Distribution Center" with manufacturer restriction subtitle.
- **Address override:** Checking the box locks the shipping address to the DC (4637 Sonoma
  Cove, Memphis, TN 38118). "Change Address" button and "Ship to Multiple Addresses" link
  both hide — it's an order-level choice, no splitting.
- **Confirmation page:** Current Design shows the DC address as "Pickup At" (matches
  production). Patina/design exploration adds a "Memphis Distribution Center" heading and pickup
  instructions (badge + confirmation email — a Patina enhancement over production).
- **Control Panel toggle:** `memphisDcPickup` (default off) in the Checkout Page section.
- **Requirements doc:** `docs/features/memphis-dc-pickup/REQUIREMENTS.md` with 12 requirements
  (MEMPHIS-001 through MEMPHIS-012), resolved questions, and persona definition.
- **Files:** `src/data/associateAccounts.js`, `src/App.jsx`, `CheckoutPage.jsx`,
  `ConfirmationPage.jsx`, `ControlPanel.jsx`, `docs/features/memphis-dc-pickup/REQUIREMENTS.md`

---

### v0.9.99.95 — 900 brand headlines for production modes

- **896 new brand headlines:** SHARED_HEADLINES (12 → 100) and all 8 brand pools in
  BRAND_HEADLINES (PB, WS, WE, PBK, PBT, MG, RJ, GR) expanded from ~30 each to ~100 each.
  These are the headlines Patina/Trendy mode uses — the ones stakeholders see first — and
  they were the weakest pool in the system while every design exploration patina had 100.
- **Root cause:** design exploration patinas each got 100 headlines via the headline-rewriter pipeline,
  but the production mode headline pools were never run through the same process. They had
  12 shared + ~30 per brand with heavy "Something/There is something" opener repetition,
  causing users to see 4 identical-feeling headlines in a row.
- **Total production headline count:** 918 (896 new + 22 existing Dormify).
- **Opener diversity:** Every pool now has varied sentence starters. The old PB pool had
  15/30 headlines starting with "Something" or "There is something."
- **Files:** `src/components/cart-page/CartPage.jsx`, `USER-GUIDE.md`, `DEV-GUIDE.md`

---

### v0.9.99.94 — Fix empty cart CTA priority across all modes

- **CTA hierarchy fix:** "Start Shopping" is now always the primary (filled) CTA on empty cart.
  It's the revenue action — the thing we most want the user to do. Secondary button adapts
  by context: guest → "Sign In" (recovery), signed-in → "Track My Order" (post-purchase).
- **Current Design:** Matches production exactly — "Start Shopping" (filled black) on top,
  "Sign In" / "My Account" (outlined) below.
- **Patina/Trendy:** Same priority but with branded colors and Patina copy overrides.
  Previously had Sign In / Track My Order as primary (backwards — those are recovery actions,
  not revenue actions).
- **Code cleanup:** Patina/Trendy path simplified from 4 branches (signed-in primary,
  signed-in secondary, guest primary, guest secondary) to 2 (one primary, one adaptive secondary).
- **Files:** `src/components/cart-page/CartPage.jsx`

---

### v0.9.99.93 — Match production empty cart styling in Current Design

- **Production parity:** Empty cart hero in Current Design now matches real PB production:
  large `text-3xl` heading with period ("Your cart is empty."), no subtitle copy, full-width
  black buttons ("START SHOPPING" / "MY ACCOUNT"), tight 2-gap spacing, `tracking-widest`.
- **Before:** `text-xl font-normal` heading (too small), subtitle text, branded colored buttons.
- **After:** Matches production screenshot — large heading, stark black/white buttons, minimal.
- **Patina/Trendy unaffected** — still get rotating headlines, contextual copy, branded buttons.
- **Files:** `src/components/cart-page/CartPage.jsx`

---

### v0.9.99.92 — Fix $199 White Glove shipping on Mark & Graham small items

- **Bug fix:** Three Mark & Graham home accent items (Cheese Board $98, Keepsake Box $149,
  Ceramic Catchall $68) were filed under the `diningTable` product catalog key, which maps
  to the `diningTable` item type — White Glove only, $199 metro flat rate. A cheese board
  is not a dining table.
- **Root cause:** MG's product catalog used `diningTable` as a catch-all key for "home
  accents" without considering that the item type system uses that key to determine delivery
  method and shipping cost.
- **Fix:** Moved all 3 items to the existing `dinnerwareSet` key (tabletop/parcel category,
  standard shipping). Merged with the 10 existing dinnerwareSet items. The cheese board now
  ships for ~$18 instead of $199.
- **Files:** `src/data/products/mark-and-graham.js`

---

### v0.9.99.91 — Egg Hunt patina: custom design pass for all 5 design mode components

- **Design pass:** Full custom styling for the Egg Hunt (Easter/spring) patina — all 5
  design mode components components rewritten with unique visual identity instead of generic defaults.
- **CartItemRow:** Horizontal card layout with rounded corners (20px), decorative Easter
  egg SVG accent, pill-shaped quantity stepper, pastel sale badges, sage green delivery text.
- **OrderSummary:** Basket icon header, rounded card (24px), dashed total separator,
  egg-shaped CTA button (50px radius), promo code with egg emoji, pastel rewards banner.
- **DeliveryGroup:** Pastel gradient header strip with decorative confetti dots, delivery
  type icons in rounded pastel containers, speckled Easter color palette.
- **ProductCarousel:** Rounded product cards (16px), circular scroll arrows, sale egg
  badge overlay, square aspect ratio images with hover transitions.
- **DeliveryDetailCard:** Rounded card (20px), rounded radio selectors (14px), sage green
  check icons, delivery window in pastel container, Easter-themed exclamatory copy.
- **Palette:** Warm spring colors — `#fdf8f0` page, `#e8a0d0` accent, `#8bc8a0` sage,
  `#f5c6d0`/`#c8e6c0`/`#d0d8f8`/`#f8e8b0`/`#e0c8f0` egg accent colors. Full dark mode
  palette with deep purples and muted pastels.
- **Typography:** Fredoka for headings, Nunito for body — playful but readable.

---


  via Ctrl+Shift+M. Each patina gets on-brand tinted backgrounds, adapted text colors,
  and consistent border/input/hover overrides via `.dark-first-light.<patina>` CSS injection.
- **Root cause:** `Tr808CartItemRow.jsx` used `item.key || item.itemNum` for 6 callbacks
  (onRemove, onSaveForLater, onUpdateQty ×2, onToggleProtection, onToggleGift) while the
  cart system expects `item.itemNum || item.productSku || item.key`. The reversed priority
  meant the key never matched the cart's item lookup.
  it didn't auto-enable dark mode.

---

### v0.9.99.88 — Fix Save For Later losing quantity display

- **Fix:** "Save for Later" card view showed hardcoded "QTY: 1" instead of the item's
  actual quantity. Row view didn't show quantity at all for multi-qty items.
- **Root cause:** Card view had `QTY: 1` as a string literal. Row view omitted qty entirely.
  The quantity data was correctly preserved in state — only the display was wrong.
- Items moved back to cart via "Move to Cart" retain their original quantity (already worked).

---

### v0.9.99.87 — Soften Le Creuset delivery group border accent

- **Fix:** Le Creuset skin delivery group header border was too heavy (3px solid enamel
  color created garish racing-stripe effect). Dialed back to `1px solid ${accent}40` —
  a subtle glaze-tinted hairline at 25% opacity that fits the refined cookware aesthetic.

---

### v0.9.99.86 — Sweep remaining left-border accents: design exploration skins + core components

- **Refactor:** Replaced `borderLeft: 3px solid` in 14 design exploration skin files + 3 core
  components with aesthetic-fitting alternatives per skin:
  - **Broadsheet** → double top rules (newspaper column breaks)
  - **Leather** → dashed bottom stitch
  - **Carbon Steel** → copper bottom rule
  - **Cast Iron** → heavy 4px bottom rule
  - **Le Creuset** → enamel-colored bottom accent
  - **Bazaar** → saffron bottom underline + full border on selected radio
  - **CartPage** → bottom accents for occasion banners
  - **MeasureGuideFlyout** → top accents for info boxes
  - **CartItemRow** → bottom accent for group gifting nudge
  Bauhaus CSS triangle geometry.

---

### v0.9.99.85 — Replace left-border accent pattern with mode-aware treatments

- **Refactor:** Eliminated the `borderLeft: 3px solid` pattern (the "designed by Claude"
  tell) across 11 instances in 8 files. Replaced with mode-specific treatments:
  - **Current Design:** No accent (flat, matches production WSI) — unchanged
  - **Patina:** Bottom border (editorial underline) for section headers; tint-only for detail boxes
  - **Trendy:** Tinted pill background for section headers; rounded + light full border for detail boxes
- **New DS tokens:** Added `DS.accent.sectionHeader(color)` and `DS.accent.detailBox(color)`
  in `ds.js` so components call centralized token functions instead of hand-rolling conditional
  inline styles. Each returns a mode-appropriate style object.
  intentionally untouched (they have their own design languages).

---

### v0.9.99.84 — Fix delivery status grid stacking in mobile Device Preview

- **Fix:** Delivery status bar ("In Stock & Ready to Ship" / social proof / "Switch to
  In-Store Pickup") now stacks single-column in mobile/tablet Device Preview instead of
  rendering as a broken two-column grid.
- **Root cause:** Same Tailwind `sm:` breakpoint issue as v0.9.99.83 — `sm:grid-cols-[auto_1fr]`
  fired in Device Preview because the real viewport is desktop-sized. Gated behind
  `isMobileLayout` so the grid stays single-column when it should.

---

### v0.9.99.83 — Fix mobile Device Preview cart item stacking

- **Fix:** Cart item rows in Device Preview (mobile/tablet) now properly stack vertically —
  large product image on top, details + price below. Previously, Tailwind `sm:flex-row`
  fired based on the real desktop viewport instead of the simulated device frame, pushing
  product details off-screen to the right.
- **Root cause:** Appending `flex-col` doesn't override `sm:flex-row` because responsive
  variants have higher specificity in Tailwind's generated CSS. Fix: conditionally omit
  `sm:` breakpoint classes when `isMobileLayout` is true.
- **No change to real mobile behavior** — on actual phones the viewport is genuinely narrow
  so `sm:flex-row` never fired; this fix only corrects Device Preview mode.

---


**Four new LAB patinas**, easter egg engine with 19 effects, 24 LAB personas, and sweep
protocol fixes across WCAG, config, and CSS.

  double-border cards, acidic yellow-green prices (dark) or old money gold on warm ivory (light).
  DC addresses, bat signal easter egg. Danny Elfman score energy.
- **Leather patina** — Retoned to lived-in sofa warmth. Georgia serif headings, dashed
  "stitching" borders, brass hardware accents. Dark mode: worn black hide with cream
  stitching. Light mode: warm tan saddle leather with honey gold.
- **Carbon Steel patina** — Professional kitchen aesthetic. DM Sans headings, thin metallic
  borders, hot copper accents on blue-black (dark) or brushed steel (light). Kitchen brigade
  copy tone ("86 It", "Fire the Order", "The Ticket").
- **Cast Iron patina** — Generational, heavy, honest. Libre Franklin headings at 600-700
  weight, thick 3px solid borders, warm ember accents. Built to last. Copy tone: "Toss Out",
  "Settle Up", "The Tally".
- **Easter egg engine** — 19 effects system for patina-specific hidden interactions
- **LAB personas** — 24 named personas for patina testing with backstories and test emails
- **PATINAS-TEST-DATA.md** — Comprehensive test data reference for all patina combinations
- **patinaTone API** — Wired to 10 modals for patina-aware copy across the full checkout flow
  light mode toggle via Ctrl+Shift+M
- **~360 copy resolver call sites** — Every user-facing string in patina layouts uses centralized copy
- **80 settings** — Control panel expanded with new patina toggles and configuration options
- **Sweep protocol fixes:**
  - WCAG: textDim contrast upgraded to textMuted for all interactive elements (buttons, links,
  - Solarpunk: 0.5rem font sizes bumped to 0.6875rem minimum (2 files)
  - configSchema: PROTOTYPE_VERSION updated to 0.9.99.75
  - Cast Iron: added missing `.cast-iron.patina-dark` CSS background rule

---

### v0.9.99.74 — design exploration Framework: 18 patinas, Playwright tests, full copy audit

**The design exploration Framework** — design mode components architecture enabling 18 styling modes from one
component tree. 13 LAB patinas built in a single session, each with unique visual identity
and tone-matched copy across all 75 layout components.

- **18 styling modes** — 3 production (Current Design, Trendy, Patina) + 15 experimental
- **75 design mode components components** — 5 host components delegate to patina-specific lazy-loaded
  alternates via LAB_PATINA_MAP loop pattern. Each patina: CartItemRow, OrderSummary,
  DeliveryGroup, ProductCarousel, DeliveryDetailCard
- **copy-system.js** — Centralized copy system: 74+ keys across 15 patinas, `copy resolver(DS, key)`
  with null-fallback semantics
- **Full copy audit** — Every user-facing string in all 75 layout components tone-matched
  to each patina's voice. Copy lint test catches generic strings leaking into LAB patinas.
- **SignInBanner** — All 15 patinas have unique sign-in/signed-out copy matching their tone
- **Patinaintro popup** — Centered placard when selecting a LAB patina, with toggle
- **Patinaimage filter** — CSS filters tint product images per patina aesthetic
- **Playwright Test suite** — 122 tests across 4 spec files (checkout-flow, patina-rendering,
  regression, accessibility). Copy lint test for all 15 LAB patinas.
- **E2E test harness** — `patina-matrix-tests.cjs` runs 288 test combinations (16 personas ×
  18 patinas). Marketing screenshot generator: `patina-matrix-screenshots.cjs`
- **E2E UAT document** — 100 test cases (TC-E2E-001 through TC-E2E-100) with automation commands
- **Furniture checkout routing** — All non-CD/non-Trendy modes now route to FurnitureCheckoutPage
- **Dark mode toggle** — Ctrl+Shift+M works for all LAB modes
- **Carousel padding** — All 12 LAB patina carousels now have proper horizontal padding
- **design exploration→Galleria rename** — Full codebase rename (28 src files, 6 doc files)
- **Architecture audit** — WCAG 42/42, import audit clean, prop chains verified, DS flags present
- **Docs updated** — ARCHITECTURE.md, ENGINEERING.md, DEV-GUIDE.md, USER-GUIDE.md,
  design exploration.md (framework doc), DOC-INDEX.md (248 files), SCREEN-IDS.md (clickable links),
  BIZ-RULES-CHEAT-SHEET-QUIZ.md (60 email-ready questions)

---

### v0.9.99.71 — Remove design exploration mode

- **design exploration removed from main codebase** — Moved to separate development branch for layout
  slot architecture work. All design exploration-specific code saved to `.claude/private/design exploration-SAVED-CODE.md`
  for reference. The app reverts to a three-mode design system (Current Design, Trendy, Patina).
- **Removed:** design exploration token block and ATELIER_DARK palette from `ds.js`, `.design exploration` and
  `.design exploration-dark` CSS from `index.css` and `darkModeCss.js`, Inter font from Google Fonts load,
  design exploration radio button from Control Panel, `editorial` copy tone, design exploration furniture checkout
  routing, `docs/features/patina-squared/` directory.
- **Preserved:** `DS.isAtelier` still returns `false` so no component crashes on the property check.

### v0.9.99.70 — design exploration mode (Patina Squared)

- **design exploration: fourth styling mode** — Ultra-minimal luxury editorial design proving the DS
  token layer is genuinely mode-agnostic. Same 68+ components, completely different visual
  identity. Inter typeface, vast whitespace (space-y-10 sections, p-8 cards), hairline
  gray-100 borders, uppercase micro-labels with 0.2em tracking, font-light headings. No
  shadows, no gradients, no rounded corners.
- **Inter font** — Added Inter (300/400/500/600) to Google Fonts load. Applied globally
  when design exploration is active via `.design exploration` CSS class, overriding brand fonts.
- **design exploration dark mode** — Cool near-black palette (#0a0a0a canvas, #141414 surfaces) with
  neutral grays. Distinct from Patina's warm charcoal. Toggled via Ctrl+Shift+M.
- **Editorial copy tone** — Fourth copy tone `editorial` derived from design exploration mode. Cool,
  precise, minimal — confident and understated.
- **Furniture checkout routing** — design exploration routes White Glove carts to Furniture Checkout
  (same as Patina).
- **Control Panel** — Fourth radio button "design exploration" with black dot indicator and
  "Minimal / Editorial / Precise" tagline.
- **Requirements doc** — `docs/features/patina-squared/REQUIREMENTS.md` with design
  principles, mode flags, acceptance criteria.

### v0.9.99.69 — Screen ID Navigation API

- **Screen ID Navigation API** — Every screen state in Patina is now addressable by a unique
  Screen ID via `window.__PATINA.goToScreenId(id)`. Supports 60+ registered states across
  cart pages, checkout pages, furniture checkout, confirmation pages, modals, flyouts,
  sign-in gate screens, and dev tools. Each styling mode (Current Design, Trendy, Patina,
  Patina Dark) has dedicated Screen IDs for key pages.
- **URL deep linking** — `?screenId=CART-PATINA-DARK` navigates directly to any registered
  screen state on page load, taking precedence over other URL params.
- **Discovery API** — `listScreenIds()` returns all registered IDs, `getScreenId(id)` returns
  the registry entry for inspection.
- **New coding rule** — "Every Screen Gets a Screen ID" added to CLAUDE.md. All new pages,
  modals, and flyouts must be registered in `src/data/screenIds.js`.
- **New file** — `src/data/screenIds.js` is the centralized registry mapping Screen IDs to
  navigation state (page, settings, scenario, modal, flyout configuration).

### v0.9.99.68 — Bug fixes from persona testing + credit card art

- **Fix 8 bugs from persona testing** — Gold tier business rule enforcement, checkout page
  fixes, and furniture checkout corrections identified through persona-based testing sessions.
- **Credit card art** — Saved payment cards now display brand wordmarks with randomized
  color palettes, giving the payment section a polished, realistic appearance.

### v0.9.99.67 — Container query foundation (replace .mobile-layout CSS)

- **Replaced `.mobile-layout` CSS rules with `@container` queries** — Collapsed 42 duplicated
  CSS rules (`.mobile-layout .foo { ... }` + `@media (max-width: 767px) { .foo { ... } }`)
  into a single `@container (max-width: 767px) { ... }` block. Container queries fire based
  on the container's width, not the browser viewport, so the same rules work in device preview
  (375px frame), real mobile (narrow viewport), and correctly skip on wide desktop.
- **Added `container-type: inline-size`** to both the desktop `<main>` element and the device
  frame scroll container in App.jsx, enabling `@container` rules in all rendering contexts.
- The `.mobile-layout` class remains on the device frame div for IntersectionObserver use —
  only the CSS styling rules were migrated.

### v0.9.99.66 — Flatten financing section + restore Patina-only routing

- **Removed nested border container from financing section** — The "How would you like to be
  rewarded?" financing choice (Earn 5% vs Pay Over Time) was wrapped in a bordered `<div>`
  inside the already-bordered payment card, creating a box-inside-box on mobile. Replaced the
  middle border container with a subtle top-border divider line (`border-top` + spacing),
  keeping the two option buttons as the only bordered elements inside the card. Follows the
  new "No Boxes Inside Boxes" CLAUDE.md rule.
- **Restored Patina-only Furniture Checkout routing** — Furniture Checkout is a Patina-exclusive
  feature. The previous PR (#424) incorrectly removed the `stylingMode === 'patina'` gate,
  allowing Current Design and Trendy to route to Furniture Checkout. Restored the gate so
  only Patina mode routes White Glove items to Furniture Checkout; Current Design and Trendy
  always use the standard checkout regardless of cart contents.

### v0.9.99.65 — Furniture checkout mobile polish

- **Larger product images on mobile** — Furniture checkout item images increased from 200px
  to 260px tall on mobile, giving furniture products the generous visual showcase a premium
  brand deserves.
- **Gift card input overflow fix** — The gift card / reward certificate input row (card number +
  PIN + Apply button) overflowed at 375px. Added `flex-wrap` and `min-w-0` so inputs shrink
  gracefully. Removed the `maxWidth: 224px` constraint that prevented proper flex behavior.
- **Overflow containment** — Added `overflow-x-hidden` to the furniture checkout root and
  `min-w-0 overflow-x-hidden` to the `<main>` wrapper to prevent any child content from
  pushing the page wider than the viewport on mobile.
- **Cleaned up duplicate version lines** — Removed accumulated duplicate `// Version:` lines
  in App.jsx and duplicate `<meta name="patina-version">` tags in index.html.

### v0.9.99.64 — Furniture checkout mobile responsiveness

- **Stacked product cards on mobile** — Furniture checkout items now display with a full-width
  product image (200px tall) stacked above the product name, price, and line total. Desktop
  retains the side-by-side layout with large images. Both FurnitureCheckoutPage and
  FurnitureConfirmationPage updated with the same pattern.
- **Header icons-only on mobile** — "SECURE CHECKOUT" and "Cart (N)" text labels hidden in
  device preview and real mobile, showing only Lock and Cart icons. Uses `isMobileLayout`
  conditional since Tailwind `sm:` breakpoints don't fire inside the device preview frame.
- **Header spacing** — Increased mobile padding from `px-3` to `px-4` with `gap-3` so Lock
  and Cart icons aren't flush against viewport edges.
- **Reduced body gutters** — Furniture checkout body uses 8px side padding on mobile (via CSS
  `.furniture-checkout-body` override) instead of the desktop 48px.
- **Compact mobile total** — "Your Total" summary bar now visible on mobile using
  `isMobileLayout` instead of the Tailwind `md:hidden` breakpoint that fails in device preview.
- **Sidebar always visible** — Order summary sidebar renders on mobile (stacked above the main
  content via CSS ordering) instead of being hidden with `hidden md:block`.
- **Print button hidden on mobile** — FurnitureConfirmationPage hides Print Confirmation
  button on mobile, matching the standard confirmation page behavior.
- **CSS overrides** — `.mobile-layout .furniture-item-img` updated from 100×100 forced size
  to `width: 100%; height: 200px` for the stacked layout. Mirrored in `@media (max-width: 767px)`.

### v0.9.99.63 — Confirmation page mobile polish + CLAUDE.md stacking rule

- **Print button hidden on mobile** — "Print Order Details" button removed from mobile
  confirmation page since phones don't have printers. Preview Email remains visible.
- **Progress indicator centering** — Added `px-6` horizontal padding so the Cart → Checkout →
  Confirmed stepper doesn't touch viewport edges on narrow screens.
- **Button polish** — Smaller text (`text-[0.6875rem]`), `whitespace-nowrap` to prevent
  word-wrapping into tall blocks, removed left margin on mobile for proper alignment.
- **CLAUDE.md** — Added "Stack on Small Viewports" coding rule: prefer vertical stacking
  over broken horizontal layouts on 375px viewports.

### v0.9.99.62 — Mobile masthead and checkout header responsiveness

- **Masthead logo** — Scales down on mobile viewports: `h-4` (<640px), `h-6` (sm), `h-7`
  (md+). Text fallback logo also scales from `text-lg` to `text-2xl`. Max-width constrained
  to `140px` on mobile to avoid overlapping icons.
- **Masthead padding** — Tighter horizontal padding on narrow screens (`px-3 sm:px-4 md:px-8`)
  and tighter icon gaps (`gap-2 sm:gap-3 md:gap-5`).
- **UtilityBar** — Now shows at `sm` (640px+) instead of `md` (768px+), matching the
  breakpoint where the masthead switches to desktop layout. Padding also responsive.
- **CheckoutPage header** — Logo uses responsive `h-4 sm:h-6` classes instead of
  `isMobileLayout`-only inline style. Padding tightened for mobile. Text fallback scaled.
- **FurnitureCheckoutPage header** — Same responsive logo sizing, "Secure Checkout" text
  hidden below `sm`, "Cart (N)" text hidden below `sm`, padding responsive.

### v0.9.99.60 — Address carousel left arrow + Patina sign-in banner copy

- **Left scroll arrow** — The Current Design address carousel on the checkout shipping
  section now has a left arrow button for scrolling back, matching the existing right arrow.
- **Sign-in banner copy** — Patina mode uses warmer copy: "Sign in to make checkout even
  easier — your addresses, payment methods, and rewards are all waiting for you." Current
  Design and Trendy keep the original transactional copy.
### v0.9.99.61 — Migration sweep: remove all `isMobilePreview` prop drilling

- **125 → 8 occurrences** — Removed `isMobilePreview` prop from 18 component files.
  All components now use `useMobileLayout()` context hook instead of accepting the
  prop from their parent. The remaining 8 references are in App.jsx (computation +
  context provider), MobileLayoutContext.jsx (definition), and ControlPanel.jsx (comment).
- **Prop drilling eliminated** — SiteChrome no longer forwards `isMobilePreview` to 8
  child components. App.jsx no longer passes it to CartPage, CheckoutPage,
  ConfirmationPage, Flyout, or any other component.
- **Components migrated:** UtilityBar, PrimaryNav, CategoryNav, Masthead, SiteFooter,
  ProductCarousel, SiteChrome, CartPage, CartItemRow, CategoryGrid, StorePickerFlyout,
  CheckoutPage, ConfirmationPage, MultiShipPanel, SMSSettingsPanel, Flyout,
  FlyoutContainer, App.jsx.
- **Zero behavior change** — every `isMobilePreview` was renamed to `isMobileLayout`
  and sourced from context instead of props. CSS `.mobile-layout` rules from v0.9.99.58
  continue to handle all visual overrides.

---

### v0.9.99.58 — Mobile layout foundation: `.mobile-layout` CSS class system

- **New architecture:** Replaces the fragile `isMobilePreview` JSX conditional pattern with a
  CSS `.mobile-layout` class applied to the device frame wrapper div. All mobile layout
  overrides are now CSS descendant selectors in `index.css`, not JavaScript ternaries.
- **`MobileLayoutContext`** — New React context (`src/contexts/MobileLayoutContext.jsx`)
  provides `useMobileLayout()` hook for the ~5 components that need JS-level mobile awareness
  (hiding nav, computing flyout widths). Eliminates prop drilling through 19 files.
- **Semantic CSS classes** added to key layout containers (no behavior change on their own):
  `checkout-columns`, `checkout-main`, `checkout-sidebar`, `checkout-item-row`,
  `checkout-item-img`, `checkout-item-name`, `checkout-item-price`,
  `checkout-payment-header`, `checkout-payment-actions`, `checkout-financing-grid`,
  `checkout-sms-header`, `checkout-address-header`, `checkout-header`,
  `checkout-header-text`, `checkout-logo`, `checkout-footer-legal`,
  `cart-columns`, `cart-main`, `cart-sidebar`, `cart-item-actions`, `delivery-status-grid`.
- **Mobile CSS overrides** — 25+ rules in a new `/* ── Mobile Layout Overrides ──── */`
  section: column stacking, sidebar reordering, compact item cards (80px images, 13px name,
  14px price), payment section stacking, financing single-column, SMS/address header stacking,
  header icon-only mode (16px logo), footer stacking, delivery grid tighter gaps.
- **Real mobile viewport mirror** — `@media (max-width: 767px)` duplicates all rules so
  real phone browsers get the same layout as device preview.
- **fontScale compound overrides** — `.font-scaled .mobile-layout` rules for MG (12px name,
  40px price min-width, 13px price text) prevent 1.22× inflation from breaking mobile layout.
- **Foundation PR** — This sets up the CSS infrastructure. PR 2 (migration sweep) will remove
  all 120+ `isMobilePreview` JSX conditionals and switch to this CSS-first approach.

---

### v0.9.99.57 — Mobile cart layout fixes (iPhone 13 mini)

- **Action links wrapping** — "Remove | Save for Later | Make Sure It Fits" row was using
  `whitespace-nowrap`, causing "Make Sure It Fits" to be cut off on 375px viewports. Changed
  to `flex-wrap` so links wrap gracefully to a second line on narrow screens.
- **Gift card message overflow** — Gift card details box (To/From/message) could overflow its
  container on narrow screens. Added `break-words` to allow long messages to wrap within the
  border.
- **Protection plan layout** — Allstate "Worth Protecting" label with shield icon, checkbox,
  and text was wrapping awkwardly on mobile. Tightened gap from `gap-2.5` → `gap-2`, reduced
  shield icon from 18px → 16px, and added `min-w-0` on the text div so it shrinks properly
  within the flex container.
- **Root cause:** All three issues stem from fixed-width flex children that don't yield space
  on narrow viewports. The cart page was tested at 375px device preview but the iPhone 13 mini
  has even less effective content width due to safe area insets.
- **"This is a gift" checkbox** — Text "This is a" / "gift" split across lines. Added
  `whitespace-nowrap` to the label span so it stays on one line.
- **BOPIS delivery block** — "Change Store | Switch to Shipping" links cramped. Reduced
  grid `gap-x` from 8 to 4 and added `min-w-0` on the store address column.
- **Checkout payment card** — "Change Payment" link cut off on the right. Changed the payment
  card header to `flex-col sm:flex-row` so it stacks vertically on mobile with actions below
  the card info. Payment method logos (Apple Pay, PayPal, Affirm) align left on mobile.
- **Checkout "Change Address"** — Link sat side-by-side with the address text, getting cramped.
  Changed to `flex-col sm:flex-row` so the link drops below on mobile.
- **Checkout item images** — Reduced mobile size from 100×100 to 80×80 to give more room for
  product name and price text on 375px viewports.
- **"+ Add Gift Cards..." link** — Added `text-left` to prevent centering from parent.
- **Root cause:** All issues stem from fixed-width flex children and `justify-between` layouts
  that don't yield space on narrow viewports.

---

### v0.9.99.56 — A/B Address Book Test (Current Design)

- **New setting: `abAddressBook`** — Control Panel toggle (Address & Payment Entry → A/B
  Address Book, default Off). When ON in Current Design mode for signed-in users, replaces
  the inline address carousel with a simplified shipping step:
  - Default address displayed in a single card with "Change >" link
  - "Enter Shipping Address" heading with "Select Existing Address >" link
  - Both links open the AddressBookModal (respects global Popup/Flyout `modalDisplay` setting)
  - "Use this address as my billing information" checkbox below the address card
  - "Other Shipping Options" section with "Ship to multiple addresses" row
  - Falls back to inline form for guest users (no default address available)
- **When OFF:** Existing carousel behavior with 2+ address cards, radio selection, scroll
  arrows, + Add New Address button — unchanged from prior versions.
- **TODO.md cleaned up** — Removed completed Furniture Checkout and prefers-reduced-motion
  items. Added A/B Address Book Test as a new active item.

---

### v0.9.99.55 — Respect prefers-reduced-motion for all animations

- **CSS global rule** — Already existed in `index.css` (lines 569–582): kills all CSS
  animations, transitions, and scroll-behavior when the OS "Reduce motion" setting is active.
- **JS-driven animations guarded** — Three JS animation systems now check
  `window.matchMedia('(prefers-reduced-motion: reduce)')`:
  - **RotatingHeadline** (`CartPage.jsx`) — stops `setInterval` cycling, shows first headline
  - **Page transitions** (`App.jsx`) — instant page swap, no 650ms fade-out/250ms fade-in
  - **Brand crossfade** (`App.jsx`) — instant brand switch, no 150ms opacity dip
- **WCAG 2.1 §2.3.3** (Animation from Interactions) — now fully compliant across both CSS
  and JS animation layers.

---

### v0.9.99.54 — Center brand logo in Current Design checkout header

- **Logo off-center fix (checkout)** — In Current Design mode, the checkout header hides the
  "Secure Checkout" link (left side) but keeps the Cart icon (right side), causing the brand
  logo to sit left of center in the `justify-between` flex layout. Fixed by adding an invisible
  spacer on the left that mirrors the Cart icon's dimensions, keeping the logo perfectly centered.
  Trendy/Patina are unaffected (they have "Secure Checkout" on the left to balance).
- **Logo off-center fix (sign-in gate)** — Same issue on the CheckoutSignInGate full-page layout.
  Added matching invisible spacer to keep the logo centered between the left edge and CART button.
- **Root cause:** The 3-column header layout (`justify-between`) needs elements on both sides
  to center the middle child. Hiding or omitting the left element without a spacer shifted the
  logo left.

---

### v0.9.99.53 — USER-FLOWS.md comprehensive rewrite (89 → 116 flows)

- **27 new flows added** across all 6 layers:
  - Layer 2: Share Cart (link + email) — 2 flows
  - Layer 3: Address autocomplete, Add New Address in AddressBookModal, split payment
    detail + removal — 3 flows
  - Layer 4: Email preview, print order, create account post-purchase, split payment
    on confirmation, financing on confirmation — 5 flows
  - Layer 6: Furniture Checkout (10 flows: auto-route, delivery cards, inline protection
    plans, coverage details inline/modal, order review, support banner, B2B/associate in
    furniture, furniture confirmation), Chat Widget (5 flows: open, checkout question,
    Patina question, unrecognized question, close), Dark Mode (expanded), Device Preview
    (3 flows: mobile/tablet/exit), Measure Guide — 20 flows
- **Updated existing flows:** Split payment (3.6) expanded with CBCC recognition details,
  furniture routing (6.13-6.14) replaced with comprehensive furniture checkout section.
- **Flow count summary updated:** 89 → 116 total flows.

---

### v0.9.99.52 — Current Design confirmation parity + ARCHITECTURE chat agent docs

- **Confirmation page fix** — Current Design confirmation page no longer shows "Order now
  for delivery" (cart-page language inappropriate for a placed order) or the "✓ In Stock &
  Ready to Ship" checkmark. Replaced with production-accurate layout: "Free Shipping" label,
  "Estimated Standard Delivery:" heading, and bold delivery date range — matching the
  production PB confirmation page screenshot.
- **ARCHITECTURE.md** — Added "Design Specialist Chat Agent" section documenting the FAQ
  knowledge base architecture: two knowledge layers (PATINA_FAQ + CHECKOUT_FAQ), priority-
  weighted keyword matching formula, rotating fallbacks, and no-persistence design.

---

### v0.9.99.50 — Furniture Checkout polish: coverage details, B2B/associate, Add New Address

- **"What's covered" wired** — ProtectionPlanCard now has two coverage display modes
  controlled by a new `coverageDisplay` setting (Control Panel → General Layout → Coverage
  Details). **Inline** mode expands category-specific coverage details (covered, not covered,
  claim process, terms) directly below the protection plan card — confidence-first UX. **Modal**
  mode opens the two-panel AllstateModal (respects the global Popup/Flyout `modalDisplay`
  setting). Coverage data pulled from `protectionPlanData.js` via `getCoverageDetails()`.
- **B2B account support** — Furniture Checkout now receives `b2bAccount` and `associateAccount`
  props from App.jsx. B2B accounts show a company banner with tier badge, tier discount on
  subtotal, and tax exemption alerts (with state-specific messaging). Associate accounts show
  employee banner and per-item associate discount. Pricing adjusts correctly: B2B and associate
  discounts are mutually exclusive (B2B takes precedence), applied after promo codes.
- **"Add New Address" in AddressBookModal** — The previously non-functional button now opens
  an InlineAddressForm inside the modal with full address autocomplete (suggestions, keyboard
  nav, "Powered by Bing Maps"). Users enter name, street, city, state, zip, phone, then save.
  New address is added to the saved list and auto-selected. Cancel returns to the address list.
- **Addresses state upgrade** — `addresses` in App.jsx changed from `useMemo` to `useState`
  so new addresses can be added at runtime.

---

### v0.9.99.51 — Smart Chat Agent: FAQ knowledge base with 50+ topics

- **FAQ knowledge base** — New `src/data/chatFaq.js` with 50+ FAQ entries across two layers:
  checkout questions (shipping, returns, payment, protection plans, promo codes, gift options,
  inventory, Key Rewards, donations, B2B/associate, tax) and Patina meta-questions (what is
  Patina, modes, brands, control panel, cart builder, scenarios, keyboard shortcuts, easter
  eggs, accessibility, device preview, personas, tech stack, design system, flyout system).
- **Priority-weighted matching** — Each FAQ entry has keywords and an optional priority score.
  The matching engine scores entries by priority × 100 + keyword match count, so specific
  multi-keyword matches beat generic single-keyword ones (e.g., "split payment" beats "payment").
- **Rotating fallbacks** — When no FAQ match is found, the chat cycles through 4 varied
  fallback responses instead of repeating the same "call someone" message.
- **ChatWidget upgraded** — Replaced inline RESPONSES/KEYWORD_MAP with `matchFaq()` from
  chatFaq.js. Welcome message updated to mention both checkout and Patina knowledge.

---

### v0.9.99.49 — Dedicated gifting card option on checkout

- **New `giftOptionsDisplay` setting** — Toggle between `Button` (existing inline button in
  the shipping address section) and `Card` (dedicated gifting card between delivery groups and
  payment). Control Panel toggle: General Layout → Gift Options.
- **Dedicated gifting card** — When set to `Card`, a standalone card appears between the
  delivery items and SMS/payment sections. Features a brand-colored accent line, gift icon,
  warm heading ("Make it a gift"), inviting copy, and an "Add Gift Options" CTA. After gifts
  are added, shows a confirmation state with checkmark, item count, and "Edit" link.
- **Both checkouts** — Works in both the main checkout (CheckoutPage.jsx) and the furniture
  checkout (FurnitureCheckoutPage.jsx).
- **Dark mode compatible** — Card adapts to Patina dark mode automatically.
- **Default: Button** — Existing behavior preserved. Card is opt-in via the toggle.

---

### v0.9.99.50 — Furniture checkout dark mode, WCAG audit, documentation sweep

- **Furniture checkout dark mode** — Full dark palette adaptation for the standalone furniture
  checkout sandbox (`/patina/furniture/`). All 6 furniture components updated: FurnitureApp
  (runtime CSS injection + brand color adaptation), FurnitureCheckoutPage (dark canvas, adapted
  delivery cards), DeliveryDetailCard (warm window bar, adapted checklist), ProtectionPlanCard
  (dark card surface, toggle colors), OrderReviewSection (adapted review cards), SupportBanner
  (dark banner with adapted links).
- **Dark mode CSS utility** — Extracted `darkModeCss.js` for shared dark mode runtime CSS
  injection across both main app and furniture sandbox.
- **CartItemRow updates** — Minor refinements for WCAG compliance and dark mode consistency.
- **App.jsx updates** — Wiring for furniture checkout dark mode routing and state management.
- **Documentation sweep** — Comprehensive update across DEV-GUIDE.md (Component Registry
  versions, new Furniture Checkout Architecture section with annotated diagrams and animated
  GIFs), UI-COMPONENT-INVENTORY.md (6 new furniture component entries with screenshot
  references, dark mode cross-reference, brand-aware table, component type table), and
  CHANGELOG.md.
- **New screenshots** — 10 new screenshots documenting the furniture checkout flow (light and
  dark mode), delivery detail cards, protection plans, rush shipping, and order review. 1 new
  annotated anatomy diagram. 2 new animated GIF walkthroughs (checkout flow + dark mode toggle).
- **7 files changed:** App.jsx, CartItemRow.jsx, FurnitureApp.jsx, FurnitureCheckoutPage.jsx,
  DeliveryDetailCard.jsx, ProtectionPlanCard.jsx, OrderReviewSection.jsx, SupportBanner.jsx,
  plus new `darkModeCss.js` utility.

---

### v0.9.99.48 — WCAG contrast fixes across dark mode palette, icons, and placeholders

- **Dark mode palette (ds.js):** Bumped `textSecondary` from `#b8b0a8` to `#c4bcb4` (4.5:1
  on card bg `#242120`), `border` from `#3a3533` to `#4a4543` (3:1 on card/input bg), and
  `textMuted` from `#7a726b` to `#8a827b` for improved placeholder contrast. Updated all
  inline Tailwind `border-[#3a3533]` references in modal/card/flyout tokens to match.
- **PersonalizationModal:** Future/inactive step indicator text changed from `text-gray-300`
  to `text-gray-400`; step number circles from `text-gray-400` to `text-gray-500`.
- **Calendar components (DeliveryDatePicker, GiftCardModal):** Day-of-week headers changed
  from `text-gray-400` to `text-gray-500`; disabled nav button text from `disabled:text-gray-200`
  to `disabled:text-gray-400`.
- **Placeholder colors:** Updated `placeholder:text-gray-300` to `text-gray-500` in
  SMSSettingsPanel; `placeholder:text-gray-400` / `placeholder-gray-400` to gray-500 in
  InlineAddressForm, SiteFooter, and Masthead.
- **Icon colors:** CreditCard and ChevronDown in InlinePaymentForm, Phone icons in
  SMSSettingsPanel, Search icon and ChevronRight in Masthead all changed from `text-gray-400`
  to `text-gray-500` for WCAG 3:1 non-text contrast.
- **9 files changed:** ds.js, PersonalizationModal, DeliveryDatePicker, GiftCardModal,
  SMSSettingsPanel, InlineAddressForm, InlinePaymentForm, SiteFooter, Masthead.

### v0.9.99.47 — Dark mode CTA button contrast + dynamic text color

- **Distinct CTA colors for all 8 brands in dark mode** — Previously 5 brands (WE, PBK,
  PBT, RJ, GR) reused their light `ui` color as the `cta` color, producing washed-out,
  passive-looking buttons that didn't read as actionable CTAs. Each brand now has a
  separate, bolder CTA color tuned for visual weight and WCAG AA compliance:
  - WE: `#e0d5c8` warm linen (dark text, 12.3:1)
  - PBK: `#4a90b8` deeper sky blue (dark text, 5.1:1)
  - PBT: `#4a7f56` deeper sage (white text, 4.7:1)
  - RJ: `#527a8a` steel blue (white text, 4.7:1)
  - GR: `#7d6d5c` deep walnut (white text, 5.0:1)
  - MG: brightened from `#6b3fa0` → `#7c4fbf` (white text, 5.6:1, button vs canvas 3.2:1)
- **Dynamic CTA text color** — `getDarkBrandColor()` now calculates `ctaText` using WCAG
  relative luminance: dark text (`#1a1714`) on light CTAs, white (`#ffffff`) on dark CTAs.
  Exposed as `DS.darkColors.brandCtaText`. All 20+ components updated to use
  `adaptedCtaTextColor` instead of hardcoded `text-white` on CTA button backgrounds.
- **MG button height** — `fontScale: 1.22` was inflating empty cart CTA buttons to 63px
  (vs 44px on PB). Added `paddingBlock: '0.75rem'` override on empty cart buttons to keep
  them proportional (~54px on MG, ~45px on PB).
- **Rotating headline layout stability** — Wrapped the `RotatingHeadline` component in a
  `min-h-[4rem] flex items-center` container so buttons don't jump when headlines wrap/unwrap
  between rotation cycles on narrow viewports.
- **16 files changed** across cart-page, checkout, flyout, layout, onboarding, and ds.js.
- **Root cause:** v0.9.99.46 fixed which colors were used (plumbing) but didn't audit the
  actual hex values or text-on-background contrast. Several brands had CTAs that technically
  passed WCAG contrast ratios but looked like disabled/decorative elements, not buttons.

---

### v0.9.99.46 — Dark mode WCAG contrast sweep (22 components)

- **Comprehensive dark mode contrast fix** — Audited and fixed ~150+ inline style locations
  across 22 component files where brand colors (especially near-black PB `#111827`) were
  used without dark mode adaptation. In dark mode, these elements were invisible against
  the dark canvas (`#1a1714`). Each component now derives `isDark`, `adaptedUiColor`, and
  `adaptedCtaColor` from `DS.darkColors` and uses them for all inline styles.
- **Files fixed:** CartPage, CartItemRow, CheckoutPage (remaining gaps), SignInModal,
  CheckoutSignInGate, AllstateModal, ProtectionPlanModal, PersonalizationModal,
  ShareCartModal, SMSSettingsPanel, MultiShipPanel, LegalModal, StorePickerFlyout,
  GiftCardModal, OnboardingModal, SiteFooter, SiteChrome, Masthead,
  FlyoutContainer, FlyoutFooter, AlternativesPanel, ItemDetailScreen, Flyout.
- **Pattern used:** `const adaptedUiColor = isDark ? (DS?.darkColors?.brandUi || '#b8a99a') : uiColor`
  for text/borders, `adaptedCtaColor` with `brandCta` for button backgrounds needing
  white-text contrast. Graceful fallback when `DS` is undefined.
- **Root cause:** Components were written before dark mode existed and never revisited.
  Inline styles with `color: uiColor` or `backgroundColor: brandColor` override CSS,
  so runtime dark-mode CSS injection couldn't fix them.

---

### v0.9.99.45 — Remove "prototype" language across the entire codebase

- **Patina is a checkout simulator, not a prototype.** Comprehensive audit and replacement
  of ~295 occurrences of the word "prototype" across source files, documentation, feature
  specs, HTML meta tags, and CSS comments. Patina is now consistently referred to as a
  "checkout simulator" or simply "Patina" everywhere.
- **Source code:** `⚠️ PROTOTYPE SHORTCUT:` markers → `⚠️ SIMULATION SHORTCUT:` (12 occurrences
  in App.jsx, CheckoutPage.jsx, pricing.js, addresses.js). All code comments updated.
- **User-facing strings:** Onboarding walkthrough copy, ControlPanel descriptions, email
  preview disclaimer, and the "← Back to Main Prototype" link (now "← Back to Patina")
  all updated.
- **HTML meta tags:** `prototype-version` → `patina-version`, `prototype-variant` →
  `patina-variant` in both index.html files.
- **Documentation:** Every doc file updated — ARCHITECTURE, TECHNICAL-STRATEGY, VALUE-PROP,
  ENGINEERING, PATINA-BUSINESS-CASE, SETUP, BUSINESS-RULES, ACCESSIBILITY, README,
  DESIGN-GUIDELINES, DESIGN-SYSTEM, DESIGN-SYSTEM-PLAN, USABILITY, PRODUCT-PRINCIPLES,
  GLOSSARY, PERSONAS, SCREEN-IDS, DEV-GUIDE, USER-GUIDE, UI-COMPONENT-INVENTORY,
  DETAILED-REQUIREMENTS, USER-FLOWS, COPY-INVENTORY, CLAUDE.md, and TODO.md.
- **Feature specs:** 16 feature requirement docs updated in docs/features/.
- **CHANGELOG.md left untouched** — historical entries preserve the language that was
  accurate at the time they were written.
- **TODO.md:** Marked the "audit prototype references" TODO as complete.

---

### v0.9.99.44 — Brand-specific empty cart rotating headlines

- **Expanded brand headlines** — Moved generic home/furniture headlines out of `SHARED_HEADLINES`
  and redistributed them into the appropriate brand-specific arrays where they fit best.
  Shared pool trimmed from 24 to 12 truly universal lines; brand pools grew by 8–10 each.
- **Deeper brand personality** — Each brand's headline set now leans harder into its identity:
  PB Kids = nursery, baby steps, first naps; PB Teen = dorm life, main character energy, game
  room goals; Williams Sonoma = mise en place, cast iron heirlooms, pasta night; Mark & Graham =
  monograms, three-letter initials, travel personalization; Rejuvenation = Portland craft,
  heritage hardware, period fixtures; Green Row = second life, pre-loved, conscious choices;
  West Elm = mid-century, sustainability, craft meets conscience; Dormify = twin XL, 200 sq ft,
  roommate half.
- **Total headline count: 255** — 12 shared + 243 brand-specific across 9 brands (29 each for
  PB/WS/WE/PBK/PBT, 27 MG, 25 RJ, 23 GR, 23 DM).

---

### v0.9.99.43 — Simulated address autocomplete on shipping form

- **Address autocomplete** — When typing 2+ characters in the Street Address field during
  guest checkout, a dropdown of matching address suggestions appears (simulating Bing Maps
  integration). Selecting a suggestion auto-populates street, city, state, and zip fields.
  Name and phone are left for the user to enter manually.
- **Static address pool** — 20 diverse US addresses cover common prefixes ("123", "Oak",
  "Main", "Park", "100", etc.) so most typed inputs produce results.
- **200ms debounce** — Simulates network latency for realistic feel.
- **Keyboard navigation** — Arrow keys to highlight, Enter to select, Escape to dismiss.
- **Click-outside dismiss** — Dropdown closes when clicking anywhere else on the page.
- **All design modes** — Current Design (sharp corners, gray border), Trendy (rounded,
  shadow), and Patina (sharp corners, warm styling) each get appropriate dropdown styling.
- **Accessibility** — `role="combobox"`, `role="listbox"`, `role="option"`,
  `aria-autocomplete="list"`, `aria-expanded`, `aria-selected` attributes.
- **"Powered by Bing Maps"** — Footer text in dropdown simulates real integration branding.

---

### v0.9.99.42 — Hide promo code section from Current Design cart page

- **"Have a promo code?" removed** — The expandable promo code input section on the cart
  page's Order Summary sidebar is now hidden in Current Design mode. Production PB does not
  have this feature on the cart page. Patina and Trendy modes are unaffected.
- Also cleaned up redundant `!DS?.isCurrentDesign` checks on Ticket icons inside the now-
  gated promo section.

---

### v0.9.99.41 — Current Design order confirmation production parity

- **Section headers** — "SHIPPING ORDER DETAILS" and "PAYMENT & BILLING INFORMATION" now
  render as bold uppercase text (matching production PB), not dark background bars or accent-
  bordered Patina-style headers.
- **"PAYMENT METHODS"** header restyled to bold uppercase at larger size for Current Design.
- **"SHIPPING TO" / "DELIVERY AND GIFT OPTIONS"** sub-headers styled as small bold uppercase
  with tracking, matching production layout.
- **Delivery group headers** ("SHIP TO HOME", "WHITE GLOVE DELIVERY") now bold uppercase in
  Current Design.
- **Stock status** — Each item card in Current Design now shows "✓ In Stock & Ready to Ship"
  with estimated delivery date range below, matching production.
- **"NEED HELP? CALL"** banner added above the confirmation content in Current Design.
- **Guest badge hidden** — The "GUEST" badge next to order number is now Patina/Trendy only;
  production doesn't show it.
- **Print button** uses red (`#c41230`) in Current Design, matching production.
- **Create Account section** — Heading changed to "SET A PASSWORD FOR REWARDS TRACKING &
  FASTER CHECKOUTS" with expanded description copy and Confirm Password field. Submit button
  is red. All Current Design only.
- **Gift Message** field added to "Delivery and Gift Options" in Current Design.
- **Phone + email** added to both shipping and billing address blocks in Current Design.
- **Sidebar "YOU MAY ALSO LIKE"** — Added BESTSELLER badge and heart/wishlist icon on each
  recommendation card in Current Design, matching production.
- **Disclaimer text** updated to match production copy (non-italic, split into sentences,
  with Pottery Barn Credit Card Rewards note).
- **"Give us feedback about this page"** link added at the bottom in Current Design.
- **Key Rewards earned banner** hidden in Current Design (not a production feature).
- **Estimated Delivery Date** header text resized to `text-sm` in Current Design (was
  `text-xl`), matching production's compact date display.

---

### v0.9.99.40 — Measure guides, magic link toggle, settings count

- **Measure Guide flyout** — New "Measure Guide" link on furniture, rug, and chandelier cart
  items (Patina mode only). Opens a product-specific flyout with interactive measurement
  checklist, parsed product dimensions, category-specific tips, and pro tips. 10 item
  categories supported: sofa, dining table, bed frame, dresser, accent chair, bookcase,
  desk, desk chair, rug, and chandelier. Each guide has a unique title, subtitle, 4-5
  checklist items with detail text, and a pro tip. Checklist items are interactive — users
  tick off measurements as they go, with a celebration state when all are checked.
- **Measure Guide data** — New `src/data/measurementGuides.js` with rich, product-specific
  content for all 10 categories. Checklists include clearance measurements, delivery path
  checks, and furniture-specific gotchas (e.g., king mattresses in stairwells, chandelier
  weight ratings, rug sizing rules).
- **Measure Guide control panel toggle** — New "Measure Guides" toggle in Shopping Cart
  Features section. On by default. When off, "Measure Guide" links are hidden from cart items.
- **Magic Link control panel toggle** — New "Magic Link Sign-In" toggle in General Layout
  section. On by default. When off, the "Email me a sign-in link" passwordless option is
  hidden from both CheckoutSignInGate and SignInModal (password and forgot password screens).
- **Settings count updated** — CinematicIntro slideshow stat updated from "35+" to "45+"
  settings to reflect the actual count (now 46 with the two new toggles).

---

### v0.9.99.39 — Dark mode keyboard shortcut

- **Ctrl+Shift+M toggles dark mode** — New keyboard shortcut to toggle between light and dark
  mode without reaching for the Control Panel. Only active when Patina styling is selected
  (dark mode is exclusive to Patina). No-op in Current Design and Trendy modes.
- **Keyboard shortcut hints updated** — Control Panel Debug Tools section now lists the new
  Ctrl+Shift+M shortcut alongside existing D, E, P, L shortcuts.

---

### v0.9.99.38 — MG readability, pricing audit, dark mode polish, furniture routing

- **Checkout price display hierarchy** — Fixed inverted price sizing: the line total
  (unit × qty) now renders as `text-lg font-bold` (dominant), while the unit price renders
  as `text-sm font-medium` (secondary). Shows "each" suffix when qty > 1. Root cause: line
  total was hardcoded at `fontSize: '15px'` (fixed pixels, immune to fontScale), while unit
  price inherited the parent's scaled font — making the unit price visually larger than the
  total. Both now use rem-based Tailwind classes that scale with fontScale.
- **MG fontScale on `<html>` root** — Moved fontScale from a `<div>` inline style to
  `document.documentElement.style.fontSize` via useEffect. Tailwind's rem-based classes
  (`text-sm`, `text-xs`, etc.) reference `<html>` root, not parent divs — so the previous
  approach had zero effect on most text. MG fontScale 1.22 now scales ALL text globally.
- **No fixed pixel font sizes** — Converted all `text-[Xpx]` to rem-based equivalents
  across CheckoutPage, CartItemRow, and CartOrderSummary (~50 instances). Fixed pixel
  sizes bypass fontScale; rem values scale with the `<html>` root. New rule codified in
  CLAUDE.md. Mapping: 10px→0.625rem, 11px→0.6875rem, 13px→0.8125rem, 15px→0.9375rem.
- **Shipping Speed section hidden when ineligible** — The "Shipping Speed" card (Standard
  vs Next-Day Rush) is now only shown when rush is eligible. Previously showed even when
  all items blocked rush, wasting space with a single uncheckable option.
- **Shipping restriction dark mode contrast** — The amber shipping restriction banner
  (PO Box / AK-HI) and sky-blue address verification banner now use dark-adapted
  backgrounds, borders, and text colors in dark mode. Was completely washed out.
- **Catalog pricing audit** — Fixed ~26 items across 6 brands with unrealistic prices.
  MG Ceramic Catchall $1,429→$68, MG Keepsake Box $2,019→$149, PBK Crib Sheet $1,219→$49,
  PBT Desk Lamps $1,779→$189, WS Hand Lotion $89→$29, GR Sofa Topper $1,669→$89, PB
  Lamps $449-549→$219-299. All prices now match real-world product categories.
- **Dark mode polish** — MG deep purple (`#2C1654`) invisible on dark backgrounds. Fixed:
  financing card borders use `adaptedBrandColor` (lightened wisteria `#a78bca`), separated
  MG dark CTA (`#6b3fa0`) from UI color for proper button contrast. Gold Member text
  uses bumblebee yellow `#F5D060` in dark mode. Gold/Silver badges adapted. Split payment
  panel text colors adapted. Affirm logo inverted. Promo banner fonts scaled up.
- **Split tender CBCC recognition** — `usingKeyCard` now checks both primary and secondary
  cards in split payment. If either card is a Key Rewards Visa: earn rate = 5%, free
  shipping qualifies, Gold promo banner activates. Business rules: auth ordering (CBCC
  last), even $0.01 on CBCC triggers WS free shipping.
- **Furniture checkout routing restored** — Furniture-only orders (`activePresetId ===
  'furnitureOnly'`) redirect to `/patina/furniture/` standalone sandbox via
  `window.location.href`.
- **Version bump** — v0.9.99.37 → v0.9.99.38 in all 4 locations.

### v0.9.99.37 — Dark mode for Patina + confirmation page address fix

- **Dark mode** — Full dark mode implementation for Patina styling mode. New "Dark Mode"
  toggle in Control Panel (Patina only). Runtime CSS injection via `<style>` tag inside
  `.patina-dark` wrapper — bypasses Tailwind v4 `@layer` specificity. Dark palette: page
  canvas `#1a1714`, card surfaces `#242120`, elevated `#2e2a27`, primary text `#f5f0eb`,
  muted `#b8a99a`. All 20 component files updated.
- **DS token layer** — Added `isDark`, `darkBg`, `darkCard`, `darkBorder`, `darkText`,
  `darkMuted` tokens to `ds.js`. Modal/flyout containers, headers, and overlays all receive
  dark-aware tokens. New `getDarkBrandColor(brandId)` returns warm complementary brand
  colors for dark surfaces (near-black PB/WE colors invisible on dark canvas).
- **Modal dark mode wrapper** — Modals render as siblings at App.jsx level, outside
  `pageContent`'s `.patina-dark` div. Added second `.patina-dark` wrapper around all
  modal/overlay rendering so dark mode CSS applies to modals, flyouts, and overlays.
- **Site chrome dark mode** — UtilityBar, Masthead, PrimaryNav, CategoryNav, SiteChrome,
  SignInBanner all receive dark backgrounds and adapted text/border colors in dark mode.
- **Confirmation page address fix** — `goToConfirmation()` dev API was showing hardcoded
  "Shiva Harris, 123 Main St". Now uses real selected checkout address from state, real
  email from signed-in user, and real cart items snapshot.
- **Confirmation page dark mode** — All 12 remaining `brandColor` inline usages replaced
  with `adaptedBrandColor`. Hero section, progress stepper, Create Account form, section
  headers, and "Your Savings" line all dark-mode-aware.
- **Checkout page dark mode** — Savings/discounts lines keep `text-red-600` unconditionally
  (CSS `!important` override handles dark adaptation to salmon `#fca5a5`). Removed broken
  inline style hacks that fought with `* { color: inherit }` wildcard.
- **Cart page dark mode** — CartOrderSummary savings/promo lines fixed same pattern.
  CartItemRow, DeliveryGroup, CartPage all dark-mode-aware.
- **Flyout dark mode** — FlyoutFooter disabled button colors adapted for dark surfaces
  (`#3a3533` bg, `#7a726b` text instead of light grays).
- **AddressBookModal dark mode** — Scroll-fade gradient, link colors (`effectiveLinkColor`
  pattern), all adapted for dark surfaces.
- **Radio/checkbox accent** — `accent-color: #b8a99a` for native inputs in dark mode
  (warm taupe instead of browser-default blue).
- **"Update Required" label** — Payment card previously labeled "Declined" now shows
  "Update Required" — declined is a transaction-level event, not a card status.
- **Business rule codified** — "Visa = Gold by Definition": Key Rewards Visa holders are
  Gold members by definition. Card approval auto-enrolls at Gold tier.

### v0.9.99.36 — Guest checkout form parity + section layout fixes

- **Guest form production parity** — Current Design guest checkout now matches production PB
  layout: Email field (read-only, pre-filled from sign-in gate) at top, single Full Name field
  (overrides splitName setting), Street Address, Apt/Suite/Unit (half-width), City/State/ZIP
  row, and Phone field. No redundant "Shipping Address" heading (section header provides context).
  Patina/Trendy unchanged: show "Checking out as" subtext, respect splitName, no phone/email fields.
- **Continue button inside section box** — Both Section 1 and Section 2 Continue buttons now
  render inside their respective `DS.card.section` white bordered box, matching production layout.
  Previously they sat outside the card wrapper.
- **Gifting moved to Section 2** — In Current Design, Gift Options (with "Gifting" heading and
  description) now lives in Section 2 (Delivery & Gift Options) where it belongs, not in Section 1
  (Shipping Address). Includes separator border above. Patina/Trendy keep Gift Options in
  Section 1 (their existing signed-in address card layout).
- **Phone field in guest address** — Added `phone` to `guestAddress` state in App.jsx for the new
  form field. Reset on order placement.

### v0.9.99.35 — Inline address cards + shipping speed selector + TODO cleanup

- **Inline address cards** — Signed-in users in Current Design now see address cards with
  radio buttons inline on the checkout page (matching production PB layout). Two cards
  side-by-side with name, street, city/state/zip, masked phone, "Default Shipping" /
  "Set as Default Shipping", and "Edit" links. "+ Add New Address" button and "Use this
  address as my billing information" checkbox below. New `onSelectAddress` prop wired
  through App.jsx → CheckoutPage.jsx. Patina/Trendy keep the existing "Delivering to"
  heading with "Change Address" link.
- **Shipping speed selector** — Current Design now shows "Choose your delivery option:"
  heading (no Truck icon) with simplified "Next Day +$27.50" label (no Zap icon, no amber
  styling). Matches production PB format. Patina/Trendy keep the styled "Shipping Speed"
  header with Truck icon and "Next-Day Rush" with Zap.
- **TODO.md cleanup** — Marked all completed items (H1–H7, M1–M8, L1–L5, S1–S8, confirmation
  page) with version references. Added remaining items: inline address cards (now done) and
  shipping speed selector (now done). Added version history table.

### v0.9.99.34 — Structural checkout layout parity for Current Design

- **White bordered section boxes** — `DS.card.section` token changed from empty string to
  `'bg-white border border-gray-200 p-6'` for Current Design, matching production's white
  card wrappers around each checkout section's content
- **Two-column address summary** — Collapsed shipping section now shows "Shipping To" bold
  label on left, name / street+city+state+zip / masked phone on right, inside a bordered box
  (matching production layout instead of stacked vertical)
- **DGO read-only collapsed state** — When advancing to Payment (step 3), section 2 now
  shows delivery groups and items in read-only mode: product images, names, prices, delivery
  dates all visible, but interactive controls hidden (Gift Options button, shipping speed
  selector, White Glove phone input, CYODD calendar). "Edit" link re-expands the section.
- **Delivery date format** — "ESTIMATED DELIVERY DATE" uppercase bold label with shipping
  method right-aligned ("Standard (3 day select)" / "Unlimited Flat Rate Delivery") and bold
  date below, matching production format
- **"Fast Free Shipping"** — Italic label added below each Ship-to-Home item in Current Design
- **"3. Payment" numbered header** — Added numbered heading with bottom border, consistent
  with sections 1 and 2. Payment is always the active/terminal step.
- **Gifting subsection** — "Gifting" heading + "Add message and gift wrap." description text
  above the Gift Options button in Current Design, matching production DGO layout

### v0.9.99.33 — Fix ungated split-payment card art on confirmation page

- **Second card CreditCardSVG gated** — In split payment, the second card's tilted SVG art
  was not hidden in Current Design (only the primary card was gated). Now both card art
  elements are gated behind `!DS.isCurrentDesign`.

### v0.9.99.32 — Current Design degradation: confirmation page production parity

- **Progress stepper hidden** — Cart → Checkout → Confirmed indicator not in production
- **Success header simplified** — No animated checkmark circle or gradient; heading changed
  to production copy ("Thanks! Your order's all set!"), uppercase bold; order number and
  email receipt copy match production verbatim
- **Fade animations removed** — All `fade-slide-up` classes stripped in Current Design
- **Preview Email button hidden** — Not in production, Patina/Trendy enhancement only
- **Print button restyled** — Brand-colored fill (matching production red "PRINT ORDER
  DETAILS" button) instead of outlined white
- **Container width narrowed** — 1100px max-width (matching checkout page)
- **Section headings match production** — Uppercase bold tracking-wide (`text-base font-bold
  uppercase`) instead of sentence-case `text-lg font-semibold`
- **Order summary icons gated** — Package, Truck, Check, Tag icons hidden on total lines
- **Credit card art hidden** — Tilted SVG card removed; text-only "Visa ending in XXXX"
- **Rewards gradient flattened** — Gold gradient banner → flat gray in Current Design
- **Payment Methods heading** — Uppercase bold to match production

### v0.9.99.31 — Current Design degradation: cart-side + checkout width

- **Teal → sky** — eGift card "Delivered via Email" text in CartItemRow changed from
  forbidden `text-teal-600` to `text-sky-600` (CLAUDE.md §23: no green/teal on site UI)
- **Registry badge rounded-full** — Gate `rounded-full` on gift registry ribbon badge
  behind `DS.isTrendy` in CartItemRow
- **Saved for Later carousel** — Gate `rounded-full` on arrow buttons and heart overlay
  behind `DS.isTrendy` in CartPage
- **Cart fade animations** — Skip `content-fade-in/out` transition classes in Current
  Design mode (production checkout doesn't animate cart transitions)
- **Checkout container width** — Narrow header/body/footer `maxWidth` from 1440px to
  1100px in Current Design to match production PB checkout proportions

### v0.9.99.30 — Current Design degradation: checkout LOW priority polish

- **Fade-in animations** — Gate `content-fade-in` class on checkout empty state and
  server error state behind `!DS.isCurrentDesign`. Production has no entrance animations.
- **Footer layout** — Current Design footer now matches production: stacked layout with
  copyright on top, legal links below left-aligned with pipe separators ("Terms & Conditions |
  Privacy Policy | Accessibility | Legal Statement"). Trendy/Patina keep the spread layout
  with styled blue links.

### v0.9.99.29 — Current Design degradation: checkout MEDIUM priority

- **B2B banner** — Gate `rounded-lg` behind `DS.isTrendy`. Current Design renders with
  sharp corners matching production.
- **Tax exempt badge** — Gate `rounded-full` behind `DS.isTrendy`. Square badge in
  Current Design and Patina.
- **Address verification cards** — Gate `rounded-lg` on both Original and Suggested
  address cards behind `DS.isTrendy`.
- **Security modal trust cards** — Gate `rounded` on all 4 trust badges and footer
  behind `DS.isTrendy`. Patina gets sharp edges.
- **White Glove banner** — Swap `brandTint()` → neutral gray (`#f9fafb` bg, `#e5e7eb`
  border, `#6b7280` icon) in Current Design. Production doesn't use brand-tinted banners.
- **CYODD banner** — Same neutral gray treatment as White Glove in Current Design.
- **Confirmation popovers** — Hide "Leave checkout?" and "Back to cart?" popovers in
  Current Design. Logo is non-interactive; Cart link navigates directly back to cart.
  Production checkout has no confirmation prompts on these actions.

### v0.9.99.28 — Current Design degradation: checkout HIGH priority

- **Checkout order summary icons** — Gate all Lucide icons (Package, Tag, Truck, Building2,
  UserCheck, Zap) in the checkout order totals sidebar behind `!DS.isCurrentDesign`.
  Production PB checkout uses plain text labels with no icons on summary lines.
- **Green → gray in security modal** — Replace `text-green-600`/`text-green-700` with
  `text-gray-600`/`text-gray-700` in Current Design mode on the Lock and ShieldCheck icons.
  This also fixes a CLAUDE.md "No Green on the Site" rule violation. Patina/Trendy correctly
  use sky-600/sky-700 (unchanged).
- **Key Rewards gradient badges → flat** — Gold and Silver tier badges on the checkout
  payment section now use a flat `bg-gray-100` with `border-gray-200` in Current Design
  instead of linear-gradient backgrounds. The gradient remains for Patina/Trendy.
- **Checkout empty state emoji hidden** — The 🛒 emoji in the checkout empty state is
  a Patina embellishment. Hidden in Current Design mode (production has none).

---

### v0.9.99.27 — Current Design degradation: cart-side gating

- **Order summary icons** — Gate all Lucide icons (Package, Tag, Ticket, Truck, Check) in
  CartOrderSummary behind `!DS?.isCurrentDesign`. Production PB cart uses plain text labels
  with no icons on summary lines.
- **Heading weights** — "Order Summary" heading: `font-light` → `font-bold` in Current Design.
  "Shopping Cart" heading: `font-light` → `font-normal`. Both now match production PB.
- **SHARE button hidden** — Cart page SHARE button (with Share2 icon) is a Patina feature
  that doesn't exist in production. Now hidden in Current Design mode.
- **Donation widget hidden** — Charity donation widget in cart sidebar is a Patina feature.
  Now hidden in Current Design mode.
- **Promo section icons** — Ticket icons in promo code section (expand toggle, applied pill,
  promo discount line) gated behind `!DS?.isCurrentDesign`. Input UX preserved.

---

### v0.9.99.26 — Fix TDZ crash: findCartItem declaration order

- **Bug fix** — `findCartItem` was declared after BOPIS handlers (`handleSelectStore`,
  `handleSwitchToShipping`) that reference it, causing a "can't access lexical declaration
  before initialization" ReferenceError in production builds. Moved the declaration above
  its first usage.
- **Root cause** — A refactor moved `findCartItem` below the BOPIS handler block. Vite's
  production bundler (Rollup) preserves declaration order strictly, triggering the temporal
  dead zone error that dev mode's looser hoisting masked.

---

### v0.9.99.25 — Random Order Difficulty at checkout

- **Random Order Difficulty** — ~1 in 100 checkout transitions now randomly triggers an
  inventory problem (NLA, backorder, or partial availability) on 1–3 cart items, simulating
  the real-world experience where availability issues surface at checkout time. The flyout
  opens automatically on the checkout page for the customer to resolve the problem.
- **Weighted difficulty profiles** — Single-type difficulties (NLA 35%, backorder 30%,
  partial 20%) are most common. Combo scenarios (NLA+backorder, NLA+partial, etc.) occur
  ~15% of the time for realism.
- **Smart guards** — The random trigger only fires for non-scenario carts (scenario carts
  have their own flyout triggers), skips carts with fewer than 2 items, never affects
  donations, and never marks all items as unavailable.
- **Glossary: Order Difficulty** — Added definition to the Inventory & Availability section.

---

### v0.9.99.24 — Promo Viz: inline per-item promo messaging

- **New setting: Promo Viz** — Toggle in Shopping Cart Features that enables inline promo
  messaging at the item level. When a promo code is applied (via Order Summary), each
  eligible cart item shows a small amber-colored message encouraging the customer to use
  the code (e.g., "Use code SAVE10 to save an additional 10% on this item").
- **Eligibility filtering** — Promo messages are suppressed for clearance, final sale,
  personalized/monogrammed items, gift cards, donations, and free swatches, matching
  real-world promo exclusion rules.
- **Three promo message types** — Percent-off ("save an additional X%"), flat dollar
  ("save $X on your order"), and free shipping ("free shipping on qualifying orders")
  each get distinct copy tailored to their discount type.

---

### v0.9.99.23 — Gift card cross-brand redemption UI

- **GiftCardModal info note** — Added a subtle info banner below the gift card art preview
  explaining that gift cards from any WSI brand are accepted (Pottery Barn, Williams Sonoma,
  West Elm, and more). Includes a note that cross-market redemption (US / Canada) is not
  available. Uses stone-toned styling with Info icon, consistent with existing modal design.
- **Checkout gift card tooltip** — Added an Info icon with native title tooltip next to the
  "Gift Card / Reward Certificate" label in the checkout expandable promo section. Hover
  reveals that gift cards are accepted cross-brand within the US.

---

### v0.9.99.22 — Current Design: sign-in gate, payment tabs, sidebar thumbnails

- **Two-column sign-in gate** — Current Design now renders a full-page production-faithful
  sign-in gate when guests click Checkout: left column "ACCOUNT SIGN IN" with email/password
  form, "Keep me signed in" checkbox, dark red SIGN IN button, and "Forgot your password?"
  link; right column "GUEST CHECKOUT" with button + B2B member section. Includes production
  footer with feedback link, Terms/Privacy/Accessibility/Returns, and copyright. Replaces
  the contextual modal/flyout that Patina and Trendy modes use.
- **Payment type tabs** — Guest checkout payment form in Current Design now shows tabbed
  payment options (Credit Card | PayPal | Venmo | Apple Pay | Affirm) matching production.
  Non-credit-card tabs show a redirect placeholder. "Split payment with a second card" link
  added below card fields.
- **Payment step extras** — Current Design step 3 now includes Billing Address summary
  ("Same As Shipping Address" + Edit), expandable Promo Code, and expandable "Apply Key
  Rewards and Gift Cards" — matching production PB layout.
- **Order Summary thumbnails** — Checkout sidebar in Current Design now shows a collapsible
  "Your Order (X items)" section with 52px product thumbnails, quantities, and prices for
  each item — matching production where the sidebar previews the full order.
- **Narrower Continue buttons** — Current Design step-advance buttons narrowed from
  full-width to centered `px-16` to match production proportions.
- **Ugly credit card promo (checkout)** — Checkout sidebar promo banner in Current Design
  now shows the same plain bordered tile as the cart (tiny card, plain text, fine print wall)
  instead of the fancy gradient version.
- **Production footer elements** — Checkout footer in Current Design now includes "Give us
  feedback about this page" link and "Need Help? Call 877.812.6235 / SECURE CHECKOUT" bar.
- **PERSONAS.md** — New document with 14 fully fleshed-out user personas with Unsplash
  headshots, backstories, and testing guidance.
- **ACCESSIBILITY.md** — Fixed contradictory copy in "Prototype Context" section that
  referenced gaps after stating all gaps were closed.
- **Line count updates** — Updated ENGINEERING.md, ARCHITECTURE.md, and
  TECHNICAL-STRATEGY.md from ~53,000 to ~56,000 source lines.
- **VALUE-PROP.md** — Added sign-in gate and payment tab comparisons to the
  Current Design vs Patina contrast list.

### v0.9.99.21 — Current Design: production parity

- **Stepped accordion checkout** — Current Design mode now renders a 3-section numbered
  accordion (1. Shipping Address → 2. Delivery & Gift Options → 3. Payment) that mirrors
  the real production PB checkout. Only one section expands at a time; completed sections
  collapse to a summary with an "Edit" link. Patina and Trendy modes are completely
  unaffected — they continue showing all sections simultaneously.
- **Boxed form inputs** — Current Design inputs switched from underline style to full-border
  boxed inputs (`border border-gray-300`) matching production. Patina retains its elegant
  bottom-border underlines; Trendy keeps rounded boxed inputs.
- **TBD shipping & tax** — Cart order summary in Current Design now shows "Shipping &
  Processing: TBD" and "Tax: TBD" instead of calculated values, matching the production
  cart page behavior where totals aren't computed until checkout.
- **Boring credit card promo** — Cart sidebar in Current Design shows a plain bordered box
  with card art + "You could earn up to $X (10% back in rewards)" text — a faithful
  reproduction of the uninspiring production promo tile. Stark contrast with Patina's
  gradient animated version.
- **No section cards** — New `DS.card.section` token returns empty string for Current Design,
  removing card wrappers from checkout sections. Patina/Trendy retain their card styling.
- **No header accent** — Current Design checkout removes the colored header accent line,
  matching the plain production header.
- **Production reference screenshots** — 7 screenshots of the real PB production checkout
  stored in `docs/screenshots/production-reference/` for ongoing parity reference.
- **Value proposition contrast** — The deliberate gap between Current Design (production
  reality) and Patina (what could be) is now the prototype's most persuasive feature.
  Toggle between modes to see the difference that thoughtful design makes.

### v0.9.99.20 — Checkout polish: rush copy, name fields, image count

- **Rush shipping copy** — Softened next-day rush description from blunt cost-focused copy
  to "Need it sooner? Get it by tomorrow." — simple, elegant, no price anxiety.
- **4 PM PT cutoff note** — When rush/next-day shipping is selected, a conditional amber
  note appears: "Order by 4:00 PM PT for next-day delivery" with a clock icon. Surfaces
  the business rule from BUSINESS-RULES.md §23 that was never shown in the UI.
- **Full Name / Split Name toggle** — New control panel setting (Address & Payment Entry
  section). WSI uses a single "Full Name" field (current system constraint) — this is now
  the default. Toggle to "Split Name" to separate into First Name and Last Name fields.
  Applies to both shipping address (InlineAddressForm) and billing address
  (InlinePaymentForm). Confirmation page resolves the correct name based on the setting.
- **Product image count** — CinematicIntro count-up target updated from 15,947 to 16,000
  (displays as "16,000+"). Actual on-disk count is 16,024.

### v0.9.99.19 — Order summary fine-print alignment

- **Affirm + disclaimer unified** — Merged the Affirm financing line and price disclaimer
  into a single cohesive fine-print block below the checkout CTAs, both left-aligned to the
  button edges. Removes the jarring centered-vs-indented misalignment.
- **Affirm text bump** — Increased from 12px to 13px for better readability and visual
  hierarchy between the legal consent text (12px) above and the disclaimer (10px) below.
- **Legal text alignment** — Shifted legal consent text to match button left edge (removed
  `pl-[36px]`). Legal must appear above CTAs per legal requirement; comment updated.
- **Disclaimer line break** — Split two-sentence disclaimer into separate lines for clarity.
- **No orphan words** — Added `whitespace-nowrap` on "Prequalify now" to prevent wrapping.

### v0.9.99.18 — Protection plan sell & cart polish

- **Protection plan photos** — Replaced SVG accident vignettes with real stock photography
  (Unsplash, free commercial use) in the protection plan modal/flyout. 6 category-specific
  "life happens" images: wine glass splash (upholstered), coffee stain (hard surface), spilled
  coffee (rug), shattered glass (lighting), kitchen flour mess (electrics), paint-covered hands
  (kids/PBK/PBT/Dormify). Brand-aware image selection: PBK, PBT, and Dormify get kid-specific
  imagery regardless of item category.
- **Protection plan CTA overhaul** — Generic "Continue" button replaced with brand-specific
  action verbs ("Protect It", "Safeguard It", "Kid-Proof It", "Keep It Flawless", "Preserve It",
  "Dorm-Proof It") + pricing ("for $XX"). Stacked button layout: primary CTA + "Not Now"
  secondary. Functional "add plan" button wired through App.jsx → Flyout.jsx.
- **Category headlines** — Unified "For every '___' moment" pattern across all 6 plan categories:
  'oh no', 'oops', 'not the rug!', 'watch out!', 'did that just happen?', "it wasn't me!".
  Section headers ("WHAT'S COVERED" / "WHAT'S NOT COVERED") changed to uppercase tracking to
  differentiate from bullet-point checkmarks.
- **Checkbox DS gating** — Gift and Allstate checkboxes now gate `rounded` behind `DS?.isTrendy`
  (Patina and Current Design get sharp corners, Trendy gets rounded).
- **White Glove sublabel alignment** — Fixed "Delivered to the room..." text alignment from
  `ml-[25px]` to `ml-[36px]` to align with larger WhiteGlove icon.
- **Legal text polish** — Cart sidebar legal text bumped to `text-xs`, left-aligned with
  `pl-[36px] pr-6`, links on same line via `<br />` separator.

### v0.9.99.17 — Cinematic welcome intro

- **CinematicIntro overlay** — Full-screen, auto-advancing 9-slide welcome experience
  that plays on first visit (~60s). Apple keynote-style: big bold Playfair Display headlines,
  staggered fade-in animations, animated counter (15,947+ images), and progress bar.
  localStorage-gated (`patina-intro-seen`) — shows once per browser.
- **Slide narrative** — Sells the full breadth of Patina, not just one feature: title card,
  vision statement, 9 brands, 15K+ images, complete checkout flow, edge cases (9 feature
  pills), 3 design languages, 35+ settings, 29 business rules, cart builder, documentation
  stats, and a "Get Started" CTA.
- **Navigation controls** — Click anywhere to advance, arrow keys to navigate, Escape to skip,
  "Skip Intro" button, "Get Started" CTA on final slide.
- **Dev API** — `window.__PATINA.replayIntro()` clears localStorage and replays the intro.
- **Lazy-loaded** via `lazyRetry()` — zero impact on initial bundle when intro is already seen.

### v0.9.99.16 — Annotated screenshots + animated GIF walkthroughs

- **Annotation engine** — New declarative annotation system in `take-screenshots.cjs` renders
  professional anatomy diagrams with 5 overlay types: numbered callouts with connector lines,
  color-coded zone overlays with labels, bottom legends, inline badges, and dashed dividers.
  Uses a 6-color palette (slate, sky, amber, purple, rose, teal) that avoids all brand colors.
  Annotations are injected as HTML/CSS overlays via `page.evaluate()` before screenshotting.
- **GIF engine** — `captureGif()` function captures multi-frame PNG sequences, composites a
  step indicator bar (progress dots + step label) at the bottom of each frame, scales to
  half resolution, and assembles animated GIFs using `gif-encoder-2`. All GIFs loop forever.
- **21 annotated screenshots** across 4 groups:
  - Component Anatomy (6): CartItemRow, CheckoutPage zones, Flyout, CartPage zones, ControlPanel, SiteChrome
  - Flow Diagrams (5): cart-to-checkout, checkout-place, confirmation, NLA trigger, NLA group
  - Design System (6): Current Design/Trendy/Patina labels, PB/WS/WE brand identity
  - Business Rules (4): pricing breakdown, delivery types, sale mode, holiday mode
- **5 animated GIF walkthroughs**: cart-to-confirmation (4 frames), NLA resolution (4 frames),
  brand switch (4 frames, PB→WS→WE→PBK), DS modes (3 frames), cart builder (4 frames)
- **Documentation enriched** — Annotated screenshots and GIFs embedded in 7 docs:
  UI-COMPONENT-INVENTORY, USER-FLOWS, DEV-GUIDE, BUSINESS-RULES, USER-GUIDE, CART-BUILDER, USABILITY
- **New dependencies**: `gif-encoder-2`, `pngjs`, `canvas` (dev only)

### v0.9.99.15 — Screenshot documentation for all docs

- **Automated screenshot capture** — New Playwright script (`docs/tools/take-screenshots.cjs`)
  captures 40 screenshots across 14 groups: cart page, cart builder, checkout, flyout system,
  modals, control panel, site chrome, brand comparison, design system modes, confirmation page,
  dev tools, mobile/tablet viewports, category grid, and onboarding. Screenshots are saved to
  `docs/screenshots/` at 2x retina resolution.
- **Enhanced dev API** — `window.__PATINA` now exposes 10 new methods: `openModal()`,
  `closeModals()`, `openControlPanel()`, `closeControlPanel()`, `openCartBuilder()`,
  `closeCartBuilder()`, `setDemoMode()`, `triggerFlyout()`, `setSwatchCheckout()`. Enables
  programmatic control of all UI states for automated testing and screenshot capture.
- **Documentation enriched** — Screenshots embedded in 15 markdown docs: USER-GUIDE (10-12),
  CART-BUILDER (5-6), UI-COMPONENT-INVENTORY (8), ACCESSIBILITY (3-4), USER-FLOWS (7),
  USABILITY (4-5), DEV-GUIDE (4-5), SCREEN-IDS (3), BUSINESS-RULES (3), COPY-INVENTORY (2),
  VALUE-PROP (2), GLOSSARY (1), PATINA-BUSINESS-CASE (1), ENGINEERING (1), TECHNICAL-STRATEGY (1).
  Every screenshot has descriptive alt text.

### v0.9.99.14 — Free Swatch Checkout + ConfirmationPage fix

- **Free Swatch Checkout** — Lightweight $0 checkout flow for free swatch items. "Order
  Swatches Only" CTA appears in the Free Swatches delivery group header on the cart page.
  Clicking it enters swatch-only checkout mode: only swatch items shown, no payment section,
  no gift options, no SMS, CTA reads "REQUEST FREE SWATCHES." Processing is 600ms (no card
  auth). Confirmation page shows "Your free swatches are on the way!" with order number
  prefix '7'. Payment section shows "No payment required — free swatches."
- **Swatch item removal** — After placing a swatch order, only swatch items are removed from
  the cart; regular items are preserved. New `REMOVE_BY_TYPE` reducer action in useCart.js.
- **Cart Builder preset** — "Free Swatches" preset added to Quick Carts section (39 total
  presets). Loads 4 free swatch items at $0 each. Available for PB, WE, PBK, PBT, RJ.
- **Cart Builder fix** — Loading a builder cart now clears any previously loaded scenario
  items. Previously, `activeCartItems` would show stale scenario data because
  `flyout.flyoutState.cartItems` took priority over builder items.
- **ConfirmationPage crash fix** — `calculateOrderTotals()` referenced `orderData` which was
  not in scope (standalone function, not a component method). Added `orderData` as a third
  parameter. Also fixed `rushSurcharge` variable not being accessible in the render — now
  returned from the totals object as `totals.rushSurcharge`.
  **Root cause:** Rush shipping feature (v0.9.99.13) added `orderData?.shippingSpeed` check
  inside a standalone function that only received `items` and `address` parameters.
- **USER-FLOWS.md moved to root** — Relocated from `docs/USER-FLOWS.md` to project root for
  consistency with other top-level docs. Added 4 new swatch checkout flows (3.16–3.19),
  renumbered subsequent flows.

### v0.9.99.13 — Rush Shipping (Next-Day) feature

- **Rush Shipping selector** — New "Shipping Speed" card on checkout between address and
  payment sections. Radio buttons for Standard Shipping (5–10 business days) and Next-Day
  Rush (+$27.50 flat surcharge). Next-day is grayed out with item-level blocker callouts
  when the cart contains ineligible items (White Glove, Doorstep, perishable, digital,
  BOPIS, Ship to Store, backorder, or free swatch items).
- **Order-level all-or-nothing eligibility** — `getNextDayEligibility()` in eligibility.js
  checks every cart item; if any single item uses an ineligible delivery type, the entire
  order is blocked from rush shipping. Returns blocker details (item name + reason).
- **Surcharge integration** — $27.50 surcharge added to effective shipping when next-day
  is selected and eligible. Order summary shows "⚡ Includes +$27.50 next-day rush" as a
  breakout note below the shipping line. Total updates in real time.
- **Auto-reset** — If the cart changes and next-day becomes ineligible (e.g., user adds a
  WG item), shipping speed automatically resets to standard.
- **Confirmation page** — Order confirmation shows "⚡ Next-Day Rush Shipping" under the
  shipping method when the order was placed with rush shipping. Rush surcharge is included
  in the shipping total on the confirmation summary.
- **Tone-aware copy** — Patina mode shows "Get it tomorrow — a flat surcharge on top of
  your standard shipping"; Current Design/Trendy shows functional copy.
- **State management** — `shippingSpeed` state lives in App.jsx (order-level, like
  `financingChoice`), passed as props to CheckoutPage, snapshotted in orderData on
  Place Order, reset to 'standard' after order placement.
- **Normalizer enrichment** — CheckoutPage item normalizer now produces `deliveryGroupType`
  for both scenario and builder items, enabling accurate rush eligibility checks.

### v0.9.99.12 — Close all 5 WCAG ARIA gaps

- **`aria-invalid` + `aria-describedby`** — Form fields in error state now carry
  `aria-invalid={true}` and `aria-describedby` linking to their error message element.
  Applied to: GiftCardModal (email, delivery date), GiftOptionsModal (notification
  email), CheckoutPage (promo code, gift card, split payment amount).
- **`aria-required="true"`** — All required form fields now declare themselves as
  required to screen readers. Applied to: SignInModal, CheckoutSignInGate (all inputs
  via shared `inputField` helper), InlineAddressForm (name, street, city, state, ZIP),
  InlinePaymentForm (card number, expiry, CVV, cardholder name), GiftCardModal (email,
  delivery date), GiftOptionsModal (notification email).
- **`aria-expanded`** — Toggle buttons that expand/collapse sections now carry
  `aria-expanded={isOpen}`. Applied to: ControlPanel `Section` component (all 12+
  accordion sections), CheckoutPage (promo/gift card section), CartOrderSummary
  (promo code input), GiftCardModal (delivery date calendar).
- **Tooltip ARIA** — ControlPanel `Tooltip` component now renders with `role="tooltip"`
  and a unique `id`, with `aria-describedby` on the trigger linking to the tooltip.
- **`aria-current`** — Active brand button in ControlPanel brand selector carries
  `aria-current="true"` for screen reader announcement.
- **ACCESSIBILITY.md** — All 5 gaps moved from "Known Gaps" to implemented sections.
  No known WCAG 2.1 AA gaps remain.

### v0.9.99.11 — Breakpoint consistency + Device Preview support for flyout panels

- **isMobilePreview wired into 3 panels** — StorePickerFlyout, SMSSettingsPanel, and
  MultiShipPanel now accept `isMobilePreview` prop so they correctly render as bottom-sheets
  in Device Preview mode. Previously they only checked `window.innerWidth`, ignoring the
  simulated mobile viewport.
- **ControlPanel mobile detection consolidated** — Replaced dual detection (useState init
  with `innerWidth < 768` + matchMedia listener with `max-width: 767px`) with a single
  `matchMedia` source for both init and reactive updates.
- **Breakpoint table normalized** — UI-COMPONENT-INVENTORY.md table now uses consistent
  format: `md (768px)` for Tailwind breakpoints, raw pixels for non-Tailwind thresholds.
  Updated isMobilePreview column to reflect the 3 newly-wired panels.

### v0.9.99.10 — Copy tone tied to styling mode; empathy pass on all user-facing copy

- **Copy Tone → Styling Mode:** Copy tone is no longer a separate setting. It's now derived
  from styling mode — Current Design uses Functional tone (corporate, direct), Trendy uses Casual
  (friendly, approachable), Patina uses Warm (empathetic, premium). The Copy Tone toggle has
  been removed from both dev mode and demo mode panels.
- **Copy empathy pass:** Rewrote ~27 user-facing strings across 8 files for warmer, more
  empathetic tone. Removed flippant language ("Bummer," "a goner," "taking their sweet time,"
  "hit a wall"), replaced "cannot" policy warnings with explanatory language ("Because this
  item is personalized just for you..."), softened error headings ("Payment Failed" →
  "We couldn't process this payment"), and upgraded the $99,999 order ceiling message to
  concierge-level language.

### v0.9.99.9 — Comprehensive user flows document

- **User Flows document** — Added `docs/USER-FLOWS.md`: a complete catalog of 86 user-facing
  flows organized into 6 layers (Identity & Sign-In, Cart, Checkout, Confirmation, Inventory
  Resolution, Cross-Cutting). Covers every action a guest, signed-in, B2B, associate, and
  rewards-tier user can take — from empty cart through order confirmation. Includes test
  account reference appendix and flow count summary. Complements the existing NLA/XBO UAT.
- **Key Rewards test accounts** — Added `@rewards.com` email pattern for deterministic
  rewards tier testing (`gold@rewards.com`, `silver@rewards.com`, `none@rewards.com`).
  Same convention as `@b2b.com` and `@wsi.com`. Signs in with the correct persona
  name, overrides the session tier, and switches the default payment card to match. Tier
  resets to the session persona on sign-out.

### v0.9.99.8 — QA sweep: bug fixes and cleanup

- **Gift wrap price mismatch** — `GIFT_WRAP_PRICE` constant was `6.95` but the UI hardcoded
  `$9.50`. Fixed constant to `9.50` and made the display use the constant dynamically.
  Root cause: price was updated in the UI string but not in the constant.
- **Protection plan $0 guard** — Builder items with `basePrice: 0` and `warrantyEligible: true`
  would show a `$0` protection plan. Added `effectivePrice > 0` guard to `showProtectionPlan`.
- **handleSignIn stale closure** — `cart` was referenced inside the callback but missing from
  the `useCallback` dependency array. Added `cart` to deps to prevent stale closure bugs
  when stripping B2B protection plans.
- **Unused imports** — Removed `getTierDiscount` and `getTaxExemption` from App.jsx (imported
  but never used since B2B simplification).
- **"Gift for" orphan word** — Registry label below product image could wrap to two orphaned
  words. Changed `max-w-full` to `whitespace-nowrap` to prevent wrapping.
- **Gift wrap header copy** — Changed "+$9.50 per item" to "+$9.50 each" in the flyout gift
  wrap section for consistency with the modal.
- **Deleted sessionPersistence.js** — Orphaned utility file, only referenced in a commented-out
  import. Removed the file and cleaned up the dead import comment in App.jsx.

### v0.9.99.7 — Room presets, WCAG focus traps, polish

- **5 new room presets** — Added Under $500, Gift Basket, Housewarming, Weekend Host, and
  Outdoor Living presets to the Cart Builder (total now 38). Budget and gifting presets in
  Quick Builds, entertaining and outdoor presets in Events.
- **Dormify cleanup** — Removed all `'dormify'` references from preset brand arrays (~13
  locations) since the brand is disabled with zero product images.
- **Expanded brand coverage** — Rejuvenation added to Dining Room preset, Mark & Graham
  added to Bathroom and Master Bedroom presets where their catalogs support it.
- **Focus trap hook** — New `useFocusTrap(ref)` hook in `src/hooks/useFocusTrap.js`. Locks
  Tab/Shift+Tab cycling inside a container, saves and restores previous focus on mount/unmount.
  Wired into all 8 modal/flyout components (AddressBook, Payment, Gift Options, Legal, Gift
  Card, Personalization, Checkout Sign-In Gate, Flyout). WCAG 2.1 §2.4.3 compliance.
- **Heading hierarchy** — Empty cart `<h1>` demoted to `<h2>` in CartPage (filled cart keeps
  `<h1>`). Ensures single `<h1>` per page state.
- **Color contrast hardening** — Upgraded ~29 instances of `text-gray-400` to `text-gray-500`
  across CheckoutPage, CartPage, GiftCardModal, CheckoutSignInGate, and GiftOptionsModal.
  Only informational body copy changed — icons, decorative text, and disabled states left as-is.
- **Form label associations** — Added `htmlFor`/`id` pairings to GiftCardModal (6 fields)
  and GiftOptionsModal (email field) for screen reader association.
- **Modal entrance animation** — Subtle fade-in + scale (200ms) on all modal containers via
  new `.modal-entrance` CSS class. Respects `prefers-reduced-motion`.
- **Keyboard shortcut hints** — Control Panel Debug Tools section now shows Ctrl+Shift+P
  (Pineapple Explosion) and Ctrl+Shift+L (Reticulating Splines) shortcuts (dev mode only).
- **Category tile hover** — Empty cart category grid tiles now have hover lift + shadow
  transition for better interactivity feedback.
- **LoadingSpinner component** — Created missing `src/components/shared/LoadingSpinner.jsx`
  that was referenced by App.jsx but not included in the previous merge.

---

### v0.9.99.6 — 500 error recovery, WCAG 2.1 AA, architecture docs

- **500 error recovery screen** — New "Something went wrong" full-page crash recovery takeover
  on the checkout page, triggered by a "Simulate Server Error" toggle in the Control Panel.
  When enabled, clicking Place Order displays a branded error screen with error details (Error
  500, timestamp, cart status, item count, reference ID), recovery actions (Try Again, Return
  to Cart), and a help phone number. Uses brand color accents for the error icon and primary
  CTA button.
- **WCAG 2.1 AA accessibility** — Comprehensive accessibility remediation across the prototype:
  - `prefers-reduced-motion: reduce` media query kills all animations and transitions
  - Skip link ("Skip to main content") with `<main id="main-content">` landmark
  - `:focus-visible` global focus indicator (2px solid blue outline) for keyboard navigation
  - `role="dialog"` + `aria-modal="true"` + `aria-label` on all 9 modal/flyout components
  - Escape key handler on all modals (AddressBook, Payment, Gift Options, Legal, etc.)
  - `role="alert"` on checkout error banner, server error screen, promo/gift card error messages
  - `role="status" aria-live="polite"` on flyout confirmation toasts
  - `aria-label` on all icon-only buttons (close buttons, cart, account icons in Masthead)
- **ARCHITECTURE.md** — New detailed architecture document covering system topology, state
  management, hook architecture, data layer, design system, component tree, navigation,
  code splitting, CSS architecture, utilities, dev tools, build/deploy, performance
  characteristics, and architectural decision log. Written for senior engineering review.
- **DESIGN-SYSTEM.md** — New design system documentation covering the three styling modes
  (Current Design, Trendy, Patina), token categories, usage patterns, and conventions.

---
### v0.9.99.5 — Loading & skeleton states

- **Product image shimmer** — Product images throughout the prototype now fade in smoothly
  over a shimmer placeholder instead of popping in. The existing `.shimmer` CSS animation
  (previously unused) is now applied to image containers in CartItemRow, ProductCarousel,
  flyout ProductCard, and CategoryGrid. Images render at `opacity:0` and transition to
  `opacity:1` on load via inline `onload` handlers, with the shimmer background showing
  through during loading. No React state or component migration needed — pure CSS approach.
- **Suspense fallback spinners** — Four key `<Suspense>` boundaries now show a loading
  spinner instead of blank space while lazy-loaded chunks load: CartBuilder (overlay),
  Flyout (overlay), ConfirmationPage (inline), MasterCardList (inline). The remaining 15
  modal/small-component boundaries keep `fallback={null}` since they load fast enough that
  a spinner flash would be worse than a brief blank.
- **Brand switching crossfade** — Switching brands via the Control Panel or dev API now
  triggers a brief crossfade (150ms fade-out → 250ms fade-in) instead of an instant jarring
  swap. Colors, fonts, logos, and navigation all transition smoothly between brands.
- **LoadingSpinner component** — New shared component at `src/components/shared/LoadingSpinner.jsx`
  with `overlay` and `inline` variants, using the existing `.spinner` CSS animation.
- **Shimmer CSS fix** — Removed hardcoded `border-radius: 4px` from `.shimmer` class to
  comply with the no-rounded-corners rule for Current Design and Patina modes.

---

### v0.9.99.4 — Print-friendly confirmation page

- **Print styles** — Comprehensive `@media print` rules in `index.css` produce clean,
  ink-optimized output when printing confirmation pages. Hides all interactive chrome
  (Control Panel, FAB, site navigation, footer, modals, flyouts, debug badges, device
  preview frame) while preserving order details, delivery groups, item cards, and payment
  summaries.
- **Main ConfirmationPage** — Print button, Preview Email button, Continue Shopping button,
  progress indicator, Create Account section, and "You May Also Like" sidebar hidden via
  `no-print` class. Order number, shipping details, item cards, and payment info print cleanly.
- **FurnitureConfirmationPage** — Print/Preview Email buttons and "Start Over" section
  (including sandbox disclaimer) hidden. Delivery groups, protection plan badges, payment
  summary, and "What's Next" section print for reference.
- **SiteChrome** — All site navigation (UtilityBar, Masthead, PrimaryNav, CategoryNav) and
  footer wrapped in `no-print` containers so they disappear on print across all pages.
- **Print optimizations** — Animations/transitions disabled, box-shadows removed, large
  background colors stripped for ink savings, product images constrained to 200px max,
  smart page-break rules prevent splitting item cards across pages.

---

### v0.9.99.3 — URL deep linking + config import

- **URL deep linking** — The prototype's full presentation state is now encodable in the
  URL. First-class params for common state (`brand`, `mode`, `page`, `scenario`, `preset`,
  `demo`, `device`, `signedIn`, `user`, `brandColor`) plus a generic `s.*` prefix for any
  of the 38+ settings (e.g., `?s.holidayMode=1&s.saleMode=1`). URL params override
  localStorage, so shared links produce exact intended state.
- **Live URL sync** — The address bar updates in real-time via `history.replaceState()` as
  settings, brand, or page change. Only non-default values appear in the URL; default state
  shows a clean `/patina/` path with no query string.
- **Config import** — New "Import Config" button in the Debug Tools panel accepts a
  previously exported JSON config file and restores brand, settings, and cart state. Paired
  with the existing "Export Config" button, this completes the save/share/restore circuit.
- **Copy Link button** — New button in Debug Tools copies the current shareable URL to
  clipboard with "Copied!" feedback. Quick alternative to full JSON export for sharing
  settings-only state.
- **Share URL in exported JSON** — The `meta.shareUrl` field in exported config files now
  contains the shareable deep link URL, connecting the two sharing mechanisms.
- **ShareCartModal deep link params** — Share Cart URLs now include all active deep link
  params (brand, mode, settings, etc.) so recipients see the same presentation state.
- **Dev API extensions** — `window.__PATINA.getShareUrl()` returns the current shareable
  URL; `window.__PATINA.copyShareUrl()` copies it to clipboard.
- **New utility**: `src/utils/urlParams.js` — `parseUrlParams()`, `buildUrlParams()`, and
  `buildShareUrl()` for URL ↔ state serialization.

---

### v0.9.99.0 — Session persistence (localStorage)

- **Full session persistence** — All state is automatically saved to localStorage and
  restored on page refresh. Cart items (both scenario and builder), settings, brand,
  current page, sign-in status, checkout selections, and saved-for-later items survive
  browser refresh. Confirmation and Master Card List pages reset to cart on restore.
- **Lazy `useState` initializers** — ~22 state variables use `getInitialValue()` from a
  new `sessionPersistence.js` utility, ensuring the first render has correct state
  (no flash of defaults). Cart items restored via mount `useEffect` because hooks own
  their initial state.
- **Auto-save** — Single debounced `useEffect` (500ms) watches all persisted state.
  An `isRestoring` ref prevents save during mount restore.
- **Schema versioning** — Payload includes `schemaVersion` field. Mismatched versions
  silently discard saved data and start fresh.
- **Reset Session button** — New "Reset Session" button in Debug Tools section (dev mode
  only) clears localStorage and hard-reloads the page.
- **Cart ID collision fix** — `useCart.js` now uses timestamp-prefixed IDs
  (`cart-{timestamp}-{seq}`) to prevent collisions when adding items to a restored cart.
- **URL param priority** — `?scenario=` and `?page=` URL params still override saved
  state, preserving shareable deep links.
- **Never persisted** — Guest payment card data, modal visibility flags, animation state,
  easter eggs, and flyout internal state are never saved to localStorage.

---

### v0.9.98.4 — Share Cart modal

- **Share Cart modal** — New two-tab modal accessible from the SHARE link on the cart page.
  - **Copy Link tab** — Generates a realistic-looking URL. Simple carts get `?cart=SKU1,SKU2`;
    complex carts (personalized, gift, BOPIS items) get `?cartId=sc-{hash}`. Click "Copy Link"
    to copy to clipboard; button flips to "Copied!" for 2 seconds.
  - **Email tab** — Recipient email (required, validated), sender email (optional), message
    (optional, 200 char max with counter). Simulated send with spinner, then success state
    with "Sent to {email}" confirmation and "Share with someone else" reset link.
- **Dual render mode** — Supports both popup (centered modal) and flyout (slide-in panel)
  via the existing `modalDisplay` setting. Uses `renderMode` prop pattern from other modals.
- **DS-aware styling** — Tab pills, URL container, success icon all respect Trendy rounded
  corners. Patina/Current Design render with sharp edges.

---

### v0.9.98.3 — Bugfix sweep

- **Brand switch notification** — Switching brands now shows an amber notification when cart
  items are dropped because the new brand doesn't carry that category.
- **Associate + B2B stacking guard** — Added explicit guard preventing associate discount
  from stacking with B2B tier discount (email domains already prevent overlap, but now
  code-level protection exists).
- **Processing shimmer rounded corners** — Gated `rounded-lg` behind `DS.isTrendy` on the
  checkout processing shimmer div (was hardcoded, violating Patina/Current Design design rules).
- **Gift card credit cap** — Replaced magic `subtotalAfterPromo + 100` estimate with the
  actual computed `totalBeforeGiftCard` for accurate capping.
- **Dev API useEffect** — Added proper dependency array to `window.__PATINA` setup effect
  (was re-running on every render unnecessarily).
- **Toast ID collision** — Replaced `Date.now() + Math.random()` with string-based ID
  (`toast-{timestamp}-{random}`) to prevent potential collision on rapid actions.

---

### v0.9.98.2 — Associate account persona + order summary enhancements

- **Associate account persona** — New user type (`@wsi.com` domain) with tiered
  discount: 40% off standard items, 20% off electrics, 20% off sale items. Promo code field
  locks when associate is signed in with warm Patina-mode copy. Distinct "Associate Discount"
  line in Order Summary.
- **Gift card / reward cert split** — Previously combined as "Gift Cards / Certs (N)" in
  Order Summary; now displayed as separate line items with independent counts and totals.
- **New data module** — `src/data/associateAccounts.js` following the `b2bAccounts.js` pattern.

---

### v0.9.98.1 — VALUE-PROP.md stakeholder document

- **VALUE-PROP.md** — New stakeholder value proposition document. Enumerates every problem
  Patina has helped identify, prototype, or solve — organized by theme: Inventory Resolution UX,
  Edge Case Discovery, Business Rule Documentation, Cross-Brand Consistency, Checkout Confidence
  Signals, Presentation & Demo Power, Design System Exploration. Appendix lists specific
  production bugs and gaps Patina surfaced.
- **CLAUDE.md** — Added VALUE-PROP.md to project structure tree + Files to Read First (#7).
  Updated business rules section count (28→29) and glossary term count (~80→~115).

---

### v0.9.98.0 — B2B Allstate protection plan suppression

- **B2B Allstate suppression** — B2B/trade accounts are now ineligible for Allstate protection
  plans. When a B2B user is signed in, the "Add Protection Plan" row is hidden on all cart items.
- **Protection plan persistence** — Protection plan state is now persisted to cart item attributes
  (`attributes.protectionPlan`) via `updateAttributes`, replacing the previous cosmetic-only
  local `useState` toggle. Added `STRIP_PROTECTION_PLANS` reducer case + `stripProtectionPlans`
  callback in `useCart.js`.
- **B2B sign-in side-effect** — Demonstrates the real production bug: if a guest adds protection
  plans, then signs in as a B2B account, plans are automatically stripped. An amber notification
  banner informs the user (auto-dismisses after 8s). Works from both the sign-in banner and
  the checkout gate.

---

### v0.9.97.9 — Gift card market constraint + B2B Allstate rule + Sale banner fix

- **Gift card cross-brand market constraint** — Codified in BUSINESS-RULES.md §6 and §15:
  gift cards are cross-brand within the same market (US ↔ US, CA ↔ CA) but cross-market
  redemption (US ↔ CA) is not allowed.
- **B2B protection plan ineligibility** — New subsection in §7: B2B/trade accounts cannot
  purchase Allstate plans. Documents the production bug where plans are not removed on B2B
  sign-in (guest adds plan → signs in as B2B → plan silently stays). Includes notification
  requirement for when plans are auto-removed. Cross-reference added to §18.
- **Sale Event banner simplified** — Removed fake SAVE40 promo code and unrealistic triple-
  stacked offers. New copy: "Save on select furniture, bedding, and decor. Free shipping on
  qualifying orders."

---

### v0.9.97.8 — Glossary expansion + business rules update

- **Glossary expanded from ~80 to ~115 terms** — Added 37 new terms sourced from WSI IT
  Terms, Business Terms, and UX glossary documents. New sections added: "Systems & Tools"
  (10 terms) and "Product & Merchandising" (expanded from "Product & Cart" with 11 new
  terms). "WSI Brands" expanded to "WSI Brands & Organization" with DTC, RTC, B2B, Concept
  Code, and Design Crew. Delivery section gained ship modes (CMO, SS, FN, DS, SFS, BOSFS),
  delivery date acronyms (AODD, ECDD, Quick Ship), and perishable vendors (Neesvigs, Corky's).
  Payment section gained BORA, CBCC, EPS, PLCC.
- **Business rules codified (Round 6 Q&A)** — Added 6 new subsections to BUSINESS-RULES.md:
  §11 "Only X Left" threshold mechanism (per-category, per-brand JSON config), §15 Promo
  Admin Gateway architecture (IT-authored vs Brand Ops-authored, not cross-brand), §18 Trade
  tax exemption (resale certificates via Salesforce), §25 Inventory cache & reservation
  mechanics (debate about reservation timing), §25 full 10-step Guest Checkout flow, §6
  Subscriptions/recurring orders (not offered).

---

### v0.9.97.7 — Cart Builder user guide

- **New CART-BUILDER.md** — Comprehensive user-friendly guide for the Cart Builder feature.
  Covers Quick Start mode (all 33 presets across 4 sections with item counts and
  descriptions), Custom Cart mode (40 item types, attribute customization, product
  cycling), brand-awareness behavior, and usage tips. Written for end users and demo
  presenters, not developers.

---

### v0.9.97.6 — Error triggers moved from promos to cards & addresses

- **Payment decline via card** — Added 2 decline-trigger cards to `paymentCards.js`
  (Visa ***0002, Mastercard ***9999) with `triggerError: 'decline'` field. Selecting
  either card and clicking Place Order shows a payment decline error banner. Guest
  checkout matches on last-4 digits via exported `DECLINE_LAST4` set.
- **Address verification via address** — Added 2 AVS-trigger addresses to `addresses.js`
  (1 Infinite Loop, 123 Test Street) with `triggerError: 'address'` field. Selecting
  either and clicking Place Order shows "Did you mean?" suggestion modal.
- **Removed DECLINE/BADADDR promo codes** — Error triggers no longer use promo codes.
  Deleted from the promo map, promo hint text, and all documentation.
- **Docs** — Updated TEST-DATA.md (added error cards + addresses, removed DECLINE/BADADDR
  promos), BUSINESS-RULES.md (updated promo table + error states section).

---

### v0.9.97.5 — TEST-DATA.md overhaul + gift card validation

- **TEST-DATA.md rewritten** — Removed developer-only content (Dev API, brand list, room
  preset IDs). Added full guest checkout card numbers (Visa, MC, Amex, Discover with CVVs),
  specific gift card test numbers (16-digit + 8-digit PIN), reward certificate test numbers
  (12-digit), B2B account table, and expanded persona descriptions with "What You'll See"
  column. All content now targets end users, not developers.
- **Gift card/reward cert validation** — Tightened `handleApplyGiftCard` in CheckoutPage
  to enforce real format rules: gift cards require exactly 16 digits + 8-digit PIN, reward
  certs require exactly 12 digits. Previously accepted any 4+ digit input. Inline error
  messages shown when format is wrong. Updated BUSINESS-RULES.md prototype implementation
  note to match.

---

### v0.9.97.4 — Order summary savings clarity

- **Savings layout restructured** — Flipped the order in `CartOrderSummary` so savings
  appear *above* the subtotal, not below it. The old layout (Subtotal → Your Savings)
  made it look like savings would be deducted from the subtotal, when the subtotal already
  reflected the discounted prices. New layout: Regular Price → Your Savings → Subtotal.
  The subtotal now reads as the *result* of the savings, not the input. When there are no
  sale items, the summary collapses to just the subtotal line (no regular price / savings).

---

### v0.9.97.3 — Bug fixes + isV2 → isTrendy rename

- **Apple sign-in crash fix** — Fixed blank screen crash when signing in via Apple/Google
  from the cart page banner. Root cause: `useInlineForms` referenced `settings` before its
  `const` declaration (Temporal Dead Zone). Moved the declaration below `settings`. When
  `isSignedIn` was false, `&&` short-circuited past the TDZ; social sign-in flipped it to
  true, triggering the crash on re-render.
- **Payment icon opacity** — Removed `opacity-60` from Apple Pay, PayPal, and Affirm icons
  in `InlinePaymentForm.jsx` so they render at full clarity.
- **CartItemRow remove prompt** — Improved inline "Remove this item?" prompt: bumped from
  `text-xs` to `text-sm`, added underlines and transition effects, changed "Yes/No" to
  "Yes, remove / Keep" with a pipe separator for better scannability.
- **Checkout remove modal polish** — Redesigned the `confirmDeleteItem` modal: replaced
  emoji header with brand accent strip + Trash2/BookmarkIcon, larger buttons, bigger item
  preview, backdrop blur, DS-aware border radius (Trendy only).
- **`isV2` → `isTrendy` rename** — Renamed the Design System mode identifier from `isV2` to
  `isTrendy` across the entire codebase (ds.js + 6 component files + ControlPanel + App.jsx).
  The `'v2'` styling mode string is now `'trendy'` everywhere. Legacy `'v2'` callers are
  still handled via backward-compat shim in `createDS()`.
- **Rounded corners rule** — Added explicit CLAUDE.md rule: Patina and Current Design never get
  rounded corners. Only Trendy (`DS.isTrendy`) may use `rounded-*` or `borderRadius`.
- **Docs** — Updated DEV-GUIDE.md, UI-COMPONENT-INVENTORY.md, and CLAUDE.md to reflect
  the Trendy rename and the new design rule.

---

### v0.9.97.2 — User Guide reframing

- **USER-GUIDE.md** — Reframed the guide around Patina as the product identity. Title changed
  from "User Guide — WSI Checkout Prototype" to "Patina — User Guide." Opening section renamed
  to "What Patina Is," language throughout shifted from clinical prototype terminology to
  product-oriented language. "The Interface" → "Getting Around." Subtle tone adjustments
  throughout to treat Patina as the thing, not just a tool about a thing.

---

### v0.9.97.1 — Import cleanup

- **EmailPreviewModal.jsx** — Removed unused `generateCreditCardSVG` import.
- **FurnitureConfirmationPage.jsx** — Added missing `.js` extension to `productSvg` import
  for consistency with codebase convention.

---

### v0.9.97.0 — Final polish + integration verification

- **Dead code cleanup** — Removed unused `getItemType` function and `ITEM_TYPES` import from
  `FurnitureConfirmationPage.jsx`. The function was calling `.find()` on an object (bug), but
  was never called anyway (dead code).
- **DEV-GUIDE.md** — Updated Component Registry with "Last Modified" versions for all files
  touched across v0.9.96.4–v0.9.96.9: App.jsx, CheckoutPage.jsx, ConfirmationPage.jsx,
  FurnitureConfirmationPage.jsx, ControlPanel.jsx, eligibility.js, pricing.js, shippingRates.js,
  index.css. Added new file entries: EmailPreviewModal.jsx, AllstateModal.jsx, b2bAccounts.js.
- **USER-GUIDE.md** — Added documentation for the Email Preview feature on the confirmation page.
- **Build verification** — Clean build passes with no errors.

---

### v0.9.96.9 — Email preview + furniture confirmation polish

- **EmailPreviewModal** — New `EmailPreviewModal.jsx` component renders a styled HTML email
  mockup after placing an order. Framed as "inbox preview" with email client chrome (From/To/Subject
  bar), brand-colored header banner with logo font, animated checkmark, order summary grouped by
  delivery type, shipping address + payment card, and branded footer with customer service number.
  Accessible from a "Preview Email" button on both ConfirmationPage and FurnitureConfirmationPage.
- **Confirmation Page email button** — Added brand-colored "Preview Email" button with Inbox icon
  next to the existing "Print Order Details" button in the success header. Both buttons are now
  in a flex row for clean alignment.
- **Furniture Confirmation polish** — Updated FurnitureConfirmationPage to match main
  ConfirmationPage visual quality: animated `confirmation-check` circle with brand gradient,
  `fade-slide-up` entrance animations on header elements, `Package` icon in checkmark,
  brand font on headline, and styled button row (Print + Preview Email). Previously used a
  static square checkmark with border — now uses the same rounded gradient + shadow treatment.

---

### v0.9.96.8 — B2B checkout: tax exemption + tier discount

- **B2B account data** — New `b2bAccounts.js` with 4 test accounts: alex@b2b.com (Gold, CA/NV),
  morgan@b2b.com (Diamond, CA/OR/WA), jordan@b2b.com (Platinum, CA/NY/TX/FL), sam@b2b.com
  (Gold, TX only). Each has company name, tier level, and state-specific tax exemption certificates.
- **B2B detection** — Sign-in flow auto-detects B2B accounts by email. B2B state flows from
  App.jsx → CheckoutPage as `b2bAccount` prop.
- **Tier discount** — Auto-applied system promo: Gold (10%), Diamond (15%), Platinum (20%).
  Tier name is never shown — customer sees "Business discount applied" in the order summary
  with the discount amount. Applied after promo discounts, before tax.
- **Tax exemption** — When the B2B account has a tax certificate for the shipping state,
  a clickable "Apply tax exemption (Cert: TX-CA-2025-...)" link appears below the tax line.
  Clicking it zeroes tax and shows "(Exempt)" label. When shipping to a non-covered state,
  a subtle hint lists available exemption states.
- **B2B account banner** — Sky-tinted banner at top of checkout shows company name, discount
  tier, and "TAX EXEMPT" badge when applicable.
- **Exports:** `getB2BAccount(email)`, `getTierDiscount(account)`, `getTaxExemption(account, state)`.

---

### v0.9.96.7 — Loading states, card decline UX, address validation

- **Shimmer loading animation** — New `.shimmer` CSS class in `index.css` with smooth gradient
  pulse. Applied during promo code verification (400ms delay) and Place Order processing
  (shimmer bars in order summary area while card is being authorized).
- **Promo code loading state** — Apply button shows spinner + "Applying" text, shimmer
  placeholder below input while code is being verified. Prevents double-click.
- **Enhanced card decline banner** — Error banner now includes "Try a different card" link
  (opens PaymentMethodModal) and "Retry" link (re-attempts Place Order). Action links are
  contextual: payment errors show card + retry, address errors show "Edit address" link.
- **Address validation suggestion** — BADADDR promo code now triggers a "Did you mean...?"
  inline suggestion card instead of a generic error. Shows original vs suggested address
  side by side with selectable cards. "Edit address manually" link opens AddressBookModal.
  Suggested address auto-generates a plausible correction from the original.
- **Processing shimmer overlay** — Appears between error banner and legal text while
  Place Order is processing, with spinner and "Processing your order..." text + 3 shimmer bars.

---

### v0.9.96.6 — Shipping speed selection + address restrictions

- **Shipping speed selector** — New radio group in checkout (Standard / Expedited / Express) for
  parcel items. Standard is base rate; Expedited is 1.75×; Express is 3×. Speed multiplier
  applied in `calculateShipping()` via new `shippingSpeed` option. Each tier shows delivery
  window (5-10 / 3-5 / 1-2 business days) and total cost.
- **SHIPPING_SPEEDS constant** — New export in `shippingRates.js` with id, label, description,
  multiplier, and day ranges for each tier.
- **Ship restriction detection** — New `getShipRestrictions(items, address)` in `eligibility.js`.
  PO Box addresses block all items; AK/HI addresses block furniture (White Glove / Doorstep).
  Returns restriction type, reason text, and affected items list.
- **Restriction alert UI** — Elegant amber inline alert in checkout when restrictions apply.
  Shows affected items list, reason text, "Change Address" and "Return to Cart" action links.
- **Speed selector hidden** when all shipping is free (promo or CBCC) or cart is WG-only.

---

### v0.9.96.5 — Allstate two-panel modal

- **New AllstateModal component** — Replaces the single-panel ProtectionPlanModal with an elegant
  two-panel slide design for the "What's Covered" popup.
- **Panel 1 (Overview):** Category-aware hero image from `public/images/products/category/`,
  headline and subtitle tuned per plan category (upholstered, hardSurface, lighting, rug, electric),
  four feature highlight checkmarks, Allstate logo + plan name + price + monthly breakdown,
  "See full plan details" link, ADD PROTECTION / NO THANKS action buttons.
- **Panel 2 (Details):** Smooth slide transition, back arrow, full "What's Covered" and
  "What's Not Covered" lists from `protectionPlanData.js`, new "Good to Know" tips section
  with category-specific advice, claim process steps, legal fine print with T&C link.
- **Inline Allstate shield logo** — Custom SVG component renders crisp at any size.
- **Flyout mode unchanged** — The old `ProtectionPlanBody` export from `ProtectionPlanModal.jsx`
  is still used by `Flyout.jsx` for the side-panel rendering.

---

### v0.9.96.4 — Copy & voice audit

- **Legal text warmed up** — "By placing an order, you are agreeing to our..." replaced with
  "Your order is protected. By continuing, you agree to our..." across CheckoutPage and
  FurnitureCheckoutPage. Leads with reassurance, not obligation.
- **Error messages softened** — Promo code error now reads "Hmm, that code didn't work..." instead
  of "Invalid promo code." Payment decline and address errors use gentler, more helpful language.
- **Empty cart rewritten** — "Your cart is empty." → "Your cart is waiting." with warmer follow-up
  copy that feels inviting rather than clinical.
- **Confirmation page polished** — "Thank you! Your order is all set!" → "Thank you — your order
  is on its way!" and "A confirmation email was sent to" → "We sent a confirmation to."
- **Toast notifications fixed** — Changed green (`bg-green-50`) to amber (`bg-amber-50`) to comply
  with the No Green rule. Added "All set —" prefix to flyout resolution messages.
- **Save-for-later dialog softened** — "Don't worry" → "No worries — we'll keep this safe..."

---

### v0.9.96.3 — Documentation: TEST-DATA.md + COPY-INVENTORY.md

- **TEST-DATA.md** — Comprehensive reference for all demo test data: saved payment cards
  (3 cards with special behaviors), promo codes (8 codes including error triggers), gift card
  rules, test personas (8 with rewards tiers), address behaviors (AK/HI surcharge), scenarios,
  room presets (33), brands (9), keyboard shortcuts, and dev API.
- **COPY-INVENTORY.md** — Catalog of every user-facing string organized by component: cart page,
  checkout page, confirmation page, flyout system, cart item row, modals, payment features,
  and site chrome. Includes IDs for tracking, notes on brand-conditional copy, and flags for
  strings needing voice audit rewrites. ~200 strings cataloged.

---

### v0.9.96.2 — Shared utilities extraction + component split

- **Shared formatting utilities** — Created `src/utils/formatting.js` with `formatCurrency`,
  `formatPrice`, `getTextColor`, and `brandTint`. Replaced local definitions across ~20 files
  with shared imports, eliminating identical function copies duplicated across the codebase.
- **Shared delivery utilities** — Created `src/utils/delivery.js` with `parseDeliveryDates`
  and `consolidateDeliveryWindows`. Replaced local definitions in CheckoutPage, ConfirmationPage,
  and CartPage. The shared `consolidateDeliveryWindows` accepts an optional `formatRange`
  function for callers with custom date formatting needs.
- **InlineAddressForm extracted** — Split ~155 lines from CheckoutPage into its own component
  at `src/components/checkout/InlineAddressForm.jsx`. Includes US_STATES constant (exported
  for reuse by InlinePaymentForm's billing address section).
- **InlinePaymentForm extracted** — Split ~200 lines from CheckoutPage into its own component
  at `src/components/checkout/InlinePaymentForm.jsx`. Card type auto-detection, billing address
  toggle, and express checkout logos all preserved.
- **CheckoutPage slimmed** — Net reduction of ~400 lines from CheckoutPage.jsx through
  extraction of delivery utils, address form, and payment form. Main chunk size reduced by 1 kB.

---

### v0.9.96.1 — Code health: cleanup, perf fix, shared constants

- **Unused imports removed** — Cleaned 10 unused imports across 6 files (CheckoutPage,
  CartPage, CartItemRow, ConfirmationPage, CartBuilder, FurnitureCheckoutPage).
- **Flyout setter stability fix** — Wrapped 28 setter functions in `useFlyoutState.js`
  with `useMemo` so they're referentially stable across renders. Previously, every render
  created 28 new function references, defeating all `useCallback` wrapping downstream.
- **Shared constants** — Created `src/utils/constants.js` with `SF_TAX_RATE`, `LINK_COLOR`,
  and `MONTH_ABBR`. Replaced hardcoded values across 7 files with shared imports.
- **Sale Event preset fix** — Items with `hasSale: true` now also set `attributes.onSale`
  so they're recognized as on-sale throughout the attribute system (sale badges, strikethrough).
- **Stale comment removed** — `useFlyoutState.js` header updated.
- **Console.warn removed** — `configSchema.js` no longer warns for unrecognized item shapes.
- **Van Ness HQ removed** — 3250 Van Ness Ave removed from BOPIS store list.

---

### v0.9.96.0 — Three Payment Features: CBCC Free Shipping, Financing Choice, Split Payment

**What changed:**
1. **CBCC Free Shipping at Williams-Sonoma** — When paying with Key Rewards Visa at the WS brand, standard parcel (UPS) shipping is automatically free. Promotional banner shows savings amount. White Glove and doorstep shipping are NOT included. Order summary shows strikethrough original shipping cost.
2. **$750+ Financing Choice** — When using Key Rewards Visa with merchandise subtotal ≥ $750, a two-option choice card appears: earn 5% rewards (default) or 12-month 0% interest financing (forfeits rewards). Elegant side-by-side radio selector with brand-colored accents. Order summary promo tile updates to show financing confirmation. Mutually exclusive with split payment.
3. **Split Payment (2 Credit Cards)** — Customers can split their order across 2 different credit cards. Full amount defaults to Card 1; customer enters a dollar amount for Card 2, which auto-deducts from Card 1. Live validation ensures amounts sum to order total. PaymentMethodModal supports secondary mode (excludes primary card, hides PayPal/ApplePay/Affirm). Works for both signed-in (saved cards) and guest (manual entry) users. Order summary shows per-card breakdown. Confirmation page shows dual card art.

**Why:** Approaching v1.0 — these are real WSI checkout features that demonstrate key payment capabilities: card-based shipping perks, financing alternatives, and split tender.

**Files changed:**
- `src/data/paymentCards.js` — Added `isCbccFreeShippingEligible()`, `isFinancingEligible()`, `calculateMonthlyPayment()` helpers
- `src/App.jsx` — New state: `financingChoice`, `splitPayment`, `showSecondCardModal`; wrapped `setSelectedPayment` to reset on card change; updated `handlePlaceOrder` snapshot
- `src/components/checkout/CheckoutPage.jsx` — CBCC free shipping detection + banner, financing choice card UI, split payment UI with live validation, order summary updates
- `src/components/checkout/PaymentMethodModal.jsx` — New `mode`/`excludeCardId` props for secondary card selection
- `src/components/checkout/ConfirmationPage.jsx` — Split payment dual card display, financing confirmation
- `docs/reference/BUSINESS-RULES.md` — Added §17 CBCC free shipping, §17 financing choice, §25 split payment rules

---

### v0.9.95.4 — Sign-in UX improvements + reward earnings comma formatting

- **Pre-populated email**: Sign-in modals (both SignInModal and CheckoutSignInGate) now
  pre-populate the email field with the session persona's email address, removing the need
  to type it during demos.
- **Magic link promoted**: The "Email me a sign-in link" option is now shown directly on
  the password-entry screen (with an "or" divider), rather than buried behind "Forgot your
  password?". Forgot Password is still accessible as a smaller link below the magic link
  button. Applied to both SignInModal and CheckoutSignInGate.
- **Reward earnings formatting**: All reward dollar amounts in credit card promo sections
  now use `formatCurrency()` for comma-separated thousands (e.g., `$1,234` not `$1234`).
  Fixed in CheckoutPage, ConfirmationPage, and FurnitureCheckoutPage.
- **No-green fix**: SignInModal magic link confirmation screen replaced green (`bg-green-50`,
  `text-green-500/600`) with brand-aware colors (same pattern as CheckoutSignInGate).

---

### v0.9.95.3 — Confirmation header DS adoption + spacing + dev API

- **DS adoption**: The order confirmation success header now responds to Patina mode —
  adds a subtle container with brand-colored top accent, brand-tinted checkmark circle,
  lighter typography (`text-2xl font-light`), and softer dividers. Current Design mode unchanged.
- **Spacing**: More breathing room throughout — larger checkmark (44→48px), wider column
  gaps, roomier form fields (`max-w-[260px]`), taller CTA button, more vertical margin.
- **Dev API**: Added `window.__PATINA` object in App.jsx for programmatic testing —
  `goTo()`, `goToConfirmation()`, `loadScenario()`, `setBrand()`, `setSetting()`.
  Enables direct page/state navigation from preview tools without UI traversal.
- **CLAUDE.md**: Updated Visual Verification section to document the dev API.

---

### v0.9.95.2 — Route Furniture Only preset to /furniture sandbox
- **What:** When the "Furniture Only" Quick Start preset is loaded and the user clicks
  Checkout, the app navigates to the `/furniture/` sandbox instead of the standard checkout.
- **Why:** Creates a natural on-ramp from the main prototype to the furniture-specific
  checkout experience — no need to explain to stakeholders how to find the sandbox.
- **Changes:**
  - New `activePresetId` state in App.jsx — detects single-preset carts from CartBuilder
  - `handleProceedToCheckoutWithCeiling` checks for `furnitureOnly` and redirects
  - Reset on cart clear

---

### v0.9.95.1 — Inline form contrast fix
- **What:** Improved readability of inline checkout form fields.
- **Why:** Placeholder text (`gray-300`) was nearly invisible against white backgrounds
  in Current Design/Patina mode. Labels (`gray-400`) were also too light to scan comfortably.
- **Changes:**
  - Current Design/Patina placeholder: `text-gray-300` → `text-gray-400`
  - Current Design/Patina labels: `text-gray-400` → `text-gray-500`
  - V2: added explicit `placeholder:text-gray-400` for consistency
- **Root cause:** Original DS tokens prioritized visual subtlety over legibility.

---

### v0.9.95.0 — Contextual phone collection
- **What:** Pulled phone number out of address collection and made it contextual.
  Phone is now collected only where there is a genuine reason: White Glove delivery
  scheduling (carrier needs to call) and SMS opt-in (customer wants texts).
- **Why:** Phone number is a speed bump in address collection — address autocomplete
  can't populate it, and most shipping methods don't need it. By collecting it at the
  point of relevance, we explain *why* we're asking and reduce friction everywhere else.
- **Changes:**
  - New `whiteGlovePhone` and `smsPhone` state in App.jsx (two separate fields,
    two separate contexts)
  - Removed phone field from InlineAddressForm (no longer part of address entry)
  - Added phone input inside White Glove delivery group in CheckoutPage with contextual
    copy: "Our delivery team will call to schedule your in-home delivery"
  - Rewrote SMSSettingsPanel: replaced hardcoded `(415) 820-****` with actual phone
    input, edit mode, and "Use delivery phone" convenience link
  - Updated SMS section on checkout page to display actual `smsPhone` (masked) or
    "No phone added" instead of fake number
  - Pre-fill from saved address: when signed-in user picks an address, both phone
    fields auto-populate (only if empty, so user edits aren't overwritten)
  - Confirmation page: removed phone from generic address display, added "Delivery
    Contact" line under White Glove delivery group header
  - Removed `phone` from `guestAddress` state shape

---

### v0.9.94.1 — Elegant inline form styling with DS tokens
- **What:** Rewrote InlineAddressForm and InlinePaymentForm to use new DS form tokens
  instead of hand-rolled input classes. Current Design/Patina modes now render bottom-border-only
  inputs (clean, minimal, editorial). V2/Trendy keeps full bordered+rounded inputs.
- **Why:** Original implementation had full-width boxed inputs with fixed pixel widths —
  looked rigid and inelegant. Rounded corners were also leaking into Current Design/Patina modes.
- **Changes:**
  - Added `DS.input.inline`, `DS.input.inlineLabel`, `DS.input.inlineSelect`,
    `DS.input.inlineSpacing`, `DS.input.inlineMaxWidth` tokens to `ds.js`
  - Replaced fixed `w-XX` pixel widths with proportional `flex-[N]` ratios
  - Form containers capped at `max-w-md` instead of `max-w-lg`
  - Labels in Current Design/Patina: uppercase, tracked, 11px — minimal and refined
  - No rounded corners on any form input in Current Design or Patina mode
  - Wider gaps between fields in underline mode (`gap-6`) vs boxed (`gap-3`)
  - Icon positioning adapts: flush-left in underline mode, padded in V2

### v0.9.94.0 — Guest Checkout with Inline Address & Payment Forms

- **Feature**: Guest checkout now renders inline address and payment forms instead of
  modal-based selection from saved entries. Two new local components in `CheckoutPage.jsx`:
  - **InlineAddressForm** — Full address entry with first/last name, street, apt/suite,
    city, state (dropdown with all 50 US states + DC), ZIP, and formatted phone. Two modes:
    `inline` (all fields visible immediately) and `autocomplete` (search bar that expands
    to the full form on focus). Shows guest email at top when available.
  - **InlinePaymentForm** — Card number with auto-formatting (Visa/MC 4-4-4-4, Amex 4-6-5),
    expiry (MM/YY), CVV (masked, 3 or 4 digits for Amex), cardholder name, and auto-detected
    card type badge (Visa/Mastercard/Amex/Discover from number prefix). Includes "Billing
    address same as shipping" checkbox with expandable billing form, and express checkout
    logos (Apple Pay, PayPal, Affirm).
- **Formatting utilities**: `formatPhoneInput`, `formatCardNumber`, `formatExpiry`, and
  `detectCardType` added to `pricing.js` for shared input formatting across the inline forms.
- **Control Panel**: New "Address & Payment Entry" accordion section on the checkout page
  with two settings:
  - **Address Entry** (Inline Form / Autocomplete) — controls the address form mode
  - **Inline for Signed-In** (Off / On) — allows signed-in users to use inline forms too
- **App.jsx state**: `guestAddress` and `guestPayment` state objects for inline form data,
  plus `useInlineForms` derived boolean (true when guest email is set or inlineForSignedIn
  is enabled for signed-in users). `handlePlaceOrder` now snapshots guest form data into the
  order, includes `isGuestOrder` flag, and resets guest form state after snapshot.
- **ConfirmationPage**: Payment info display now handles guest inline payment objects (with
  `cardNumber` field) in addition to the existing string-based payment card IDs. Guest orders
  show a subtle "GUEST" badge next to the order number.
- **Settings**: `addressEntryMode` (`inline` | `autocomplete`) and `inlineForSignedIn`
  (boolean) added to default settings and CONFIG_META.
- **Files modified**: `App.jsx`, `CheckoutPage.jsx`, `ConfirmationPage.jsx`,
  `ControlPanel.jsx`, `pricing.js`

### v0.9.93.0 — Custom WhiteGloveIcon + brand color refactor + furniture sandbox polish

- **Feature**: Custom `WhiteGloveIcon` SVG component (`src/components/icons/WhiteGloveIcon.jsx`)
  replacing the Lucide `HandHelping` icon across the entire codebase. Two delivery workers
  carrying a sofa — purpose-built for the White Glove delivery concept.
- **Architecture**: Hot-swappable icon artwork — SVG paths live in a separate
  `whiteGloveArtwork.jsx` file. To change the icon for any brand, replace that one file.
  The shell component handles size/style/className and never needs editing.
- **Icon sizing**: WhiteGloveIcon uses conditional larger sizes (24–32px) vs standard Lucide
  icons (15–18px) across all delivery group renderers, since the detailed SVG needs more
  pixels to stay legible.
- **Brand colors**: PB `primaryColor` changed to `#000000`, WS `primaryColor` changed to
  `#111827`. New `ctaColor` brand field for Checkout and Place Order buttons (PB: `#990000`
  crimson, WS: `#af1a31` red). Only 3 CTA buttons consume `ctaColor`; all other UI uses
  `primaryColor`. `getBrand()` resolves `ctaColor` with fallback to `primaryColor`.
- **Furniture sandbox**: Delivery method radio cards in `DeliveryDetailCard.jsx` styled as
  prominent selection cards with brand-tinted borders and backgrounds. Removed all rounded
  corners (`rounded-sm`, `rounded-full`) from DeliveryDetailCard for flat styling consistency.
- **Sharp SVG**: Sofa paths use `strokeLinecap="square"` and `strokeLinejoin="miter"` —
  no rounded corners in the icon artwork.
- **Files added**: `WhiteGloveIcon.jsx`, `whiteGloveArtwork.jsx` (in `src/components/icons/`)
- **Files modified**: `DeliveryGroup.jsx`, `CheckoutPage.jsx`, `ConfirmationPage.jsx`,
  `FurnitureCheckoutPage.jsx`, `DeliveryDetailCard.jsx`, `OrderReviewSection.jsx`,
  `CartOrderSummary.jsx`, `brands.js`, `deliveryTypes.js`, `eligibility.js`

---

### v0.9.92.1 — Furniture sandbox: visual polish fixes

- **Fix**: Removed `<SiteChrome>` wrapper from cart page in `FurnitureApp.jsx` — was causing
  a double masthead (Sandbox banner + full UtilityBar/Masthead/PrimaryNav/CategoryNav).
- **Fix**: Switched `stylingMode` from `'v2'` to `'patina'` — V2 mode added `rounded-lg` to
  buttons and cards, which looks wrong for WSI checkout (should be flat/sharp). Patina mode
  gives the premium feel (warm tones, generous spacing) without rounded corners.
- **Fix**: Changed `pbLinkColor` from `'lilac'` to `'default'` — lilac action links are a
  PB-specific experiment and don't belong in the furniture sandbox.
- **Fix**: Removed stray `rounded-lg` on confirmation dialog and `rounded` on Start Over
  button to maintain flat styling consistency.
- Removed unused `SiteChrome` import from `FurnitureApp.jsx`.

---

### v0.9.92.0 — Furniture Checkout: confidence-first checkout experience

- **Feature**: Dedicated `FurnitureCheckoutPage.jsx` for the furniture sandbox at
  `/patina/furniture/`, replacing the shared `CheckoutPage.jsx` with a checkout flow
  designed for high-consideration furniture orders.
- **Philosophy**: "Confidence over speed" — wider spacing, richer delivery detail,
  deliberate review moment before Place Order, warmer copy throughout.
- **4-step progress**: Cart → Checkout → Review → Confirmation (standard has 3 steps).
  The extra "Review" step signals that this checkout values careful consideration.
- **DeliveryDetailCard**: White Glove items get rich delivery cards with visual delivery
  window bar, "What's included" checklist (room delivery, assembly, packaging removal),
  scheduling note, and optional doorstep delivery switch for eligible items.
- **ProtectionPlanCard**: Inline protection plan cards (not checkboxes) for furniture items
  with coverage details, brand-tinted selected state, and toggle button. Plans priced at
  ~11% of effective unit price (same formula as CartItemRow).
- **OrderReviewSection**: Dedicated "Review Your Order" summary before Place Order —
  each item with delivery method/window and protection status, shipping address, payment
  method, and condensed totals. The "let's make sure everything is perfect" moment.
- **SupportBanner**: Persistent "Questions about your order?" bar with phone number and
  Design Specialist chat link, placed between payment and items sections.
- **Visual changes**: Larger product images for furniture (300px vs 250px), wider section
  spacing (space-y-8 vs space-y-6), 12-unit sidebar gap, Lock icon on Place Order button,
  "Your order details are confirmed above" reassurance text.
- **White Glove items first**: Delivery groups reordered to show furniture (White Glove)
  before standard shipping — the most important items appear at the top.
- **Simplified**: No multi-ship, registry, flyout toasts, CYODD, or promo code sections
  (furniture sandbox focuses on delivery confidence, not feature completeness).
- **New files**: `FurnitureCheckoutPage.jsx`, `DeliveryDetailCard.jsx`,
  `ProtectionPlanCard.jsx`, `OrderReviewSection.jsx`, `SupportBanner.jsx` (all in
  `src/furniture/`).
- **Modified**: `FurnitureApp.jsx` (swapped `CheckoutPage` → `FurnitureCheckoutPage`).

---

### v0.9.91.0 — Furniture Checkout sandbox entry point

- **Feature**: Added a second Vite entry point at `/patina/furniture/` for exploring
  personalized checkout funnels for furniture buyers vs. non-furniture buyers.
- **Architecture**: Multi-page Vite build via `rollupOptions.input` — both the main
  prototype and the furniture sandbox deploy from the same GitHub Actions push.
- **New files**: `furniture/index.html` (entry HTML), `furniture/main.jsx` (React mount),
  `src/furniture/FurnitureApp.jsx` (independent App root with furniture-tuned defaults).
- **Sandbox features**: Brand-colored "Sandbox" banner at top, "Load Furniture Cart"
  quick-loader (3 White Glove furniture items + 1 accessory), link back to main prototype.
- **Defaults tuned for furniture**: V2 styling, delivery group borders, PB as default brand,
  sort by delivery type, styled details boxes, "calculated at checkout" shipping display.
- **Isolation**: Shares all existing components, hooks, data, and styles from `src/` but
  has its own state and settings — changes in the sandbox never affect the main prototype.
- **URLs**: Main = `/patina/`, Furniture = `/patina/furniture/`

---

### v0.9.90.2 — Brand color refactor: ctaColor + PB/WS color swap

- **Feature**: Added `ctaColor` brand field — allows Checkout and Place Order buttons to use
  a different color from the brand's primary chrome color. Falls back to `primaryColor` if
  not set, so all other brands are unaffected.
- **PB**: primaryColor → `#000000` (pure black), ctaColor → `#990000` (deep crimson)
- **WS**: primaryColor → `#111827` (near-black), ctaColor → `#af1a31` (WS red)
- Only 3 buttons use ctaColor: Cart CHECKOUT, and both Place Order buttons on checkout.
  All other brand-colored UI (headers, flyout bars, Apply buttons, etc.) still uses primaryColor.

---

### v0.9.90.1 — CYODD Cart Builder preset

- **Feature**: Added "Perishable Order" preset to Cart Builder (Quick Carts section). WS-only
  preset loads 3 perishable food items + 2 non-perishables, creating a mixed delivery group cart
  that triggers the CYODD (Choose Your Own Delivery Date) calendar picker in checkout.

---

### v0.9.90.0 — BOPIS moved from scenarios to Cart Builder

- **Feature**: BOPIS is now a Cart Builder preset ("Quick Carts" section) instead of an
  NLA/XBO flyout scenario. Hand-curated per-brand items load via the new `isFixedCart` flag
  in `buildPresetCart()`, which skips catalog resolution and uses items as-is.
- **Store auto-assignment**: `handleLoadCart()` now detects BOPIS items and auto-assigns the
  brand's default store, so the cart shows realistic "In-Store Pickup" delivery groups.
- **Cleanup**: Removed `BOPIS_CARTS`, `getBopisCart()`, and the `bopis` scenario from
  `scenarios.js`. Removed BOPIS-specific filtering from ControlPanel and brand-switch logic
  from App.jsx. The `?scenario=bopis` URL parameter no longer works.

---

### v0.9.89.4 — Flyout card layout fixes + carouselExpand default

- **Fix**: Stacked alternative cards in the flyout no longer truncate product names. Moved the
  CTA button below the item info instead of a cramped third column — names now display fully.
- **Polish**: Reduced flyout card hover/selected border from 3px to 2px for a cleaner look.
- **Default change**: `carouselExpand` now defaults to `false` (flyout stays at normal width
  on alternative screens instead of auto-widening to 50vw).

---

### v0.9.89.3 — Gift icon size bump

- **Polish**: Increased "This is a gift" icon from 12px to 14px in `CartItemRow.jsx` for
  better visual balance with the label text.

---

### v0.9.89.2 — AlternativesPanel cleanup + StorePickerFlyout DS adoption

- **Cleanup**: Removed dead `SelectionButton` component from `AlternativesPanel.jsx` — tile
  rendering is inline in `AltCard`. Updated file header comments to document current behavior
  (clickable buttons, 3px border hover/selected states, checkmark mode flow).
- **DS adoption**: `StorePickerFlyout.jsx` replaced `includes('rounded-lg')` hacks with
  proper DS tokens — flyout container uses `DS.modal.flyoutContainer`, buttons use
  `DS.button.flyout()`, inputs use `DS.input.small`. V2 toggle now works correctly.
- **TODO**: Added `TODO.md` tracking remaining flyout click-to-select verification.

---

### v0.9.89.1 — Welcome banner shows first name only

- **Fix**: `SignInBanner.jsx` now displays only the user's first name in the welcome-back
  message (e.g., "Hello, and welcome back Michael") instead of the full name.
- **Root cause**: Social sign-in (Google/Apple) via the checkout gate constructed the user
  name as `"FirstName LastName"` from `SESSION_USER`, and the banner displayed it verbatim.
  Real e-commerce sites greet by first name only.

---

### v0.9.89.0 — Magic link + forgot password flow in Checkout Sign-In Gate

- **Feature**: Added full forgot password flow to `CheckoutSignInGate.jsx` — previously
  had a simplified inline "We've sent a reset link" message; now has the same 4-screen
  flow as `SignInModal.jsx`: method selector (reset code vs. magic link), 6-digit code
  entry, magic link confirmation, and new password creation.
- **Brand-tinted confirmation**: Magic link "Check Your Email" screen uses `brand.uiColor`
  for the checkmark icon instead of hardcoded green (follows the "no green on site" rule).
- **Back navigation**: Full header back-arrow support across all new screens. Magic link
  screen omits the header back arrow (body "Back to Sign In" button handles it).
- **Screen IDs**: 4 new badges — `MODAL-CHECKOUT-GATE-FORGOT`, `MODAL-CHECKOUT-GATE-CODE`,
  `MODAL-CHECKOUT-GATE-MAGIC`, `MODAL-CHECKOUT-GATE-NEWPASS`.
- **Business rule preserved**: Sign-in via password reset at checkout gate still does NOT
  restore saved-for-later items (same as regular checkout gate sign-in).
- **Docs**: Updated `docs/features/magic-link/REQUIREMENTS.md` with 3 new tickets
  (JIRA-106–108) and `UAT.md` with 7 new checkout gate test scenario sections.
- **Files**: `CheckoutSignInGate.jsx` (expanded from 3→7 screens), `REQUIREMENTS.md`,
  `UAT.md`, version bump (4 files).

---

### v0.9.88.4 — Flyout tile interactions + CTA button styling + CLAUDE.md rules

- **Clickable tiles**: Alternative product tiles in `AlternativesPanel.jsx` are now full
  `<button>` elements instead of `<div>`s. Entire tile is clickable to select.
- **Hover/selected borders**: Constant 3px border (transparent at rest, brand color on
  hover/selected) avoids layout jitter. Gray `outline: 1px solid` provides visible edge.
- **Selected state copy**: Per-card CTA changes from "Replace with this item" to
  "✓ Continue with this item" when selected.
- **CTA copy refinement**: Unified 4 flyout CTAs — Remove item(s), Keep item(s),
  Update Qty to X for $Y, Choose Similar Item(s). Per-card buttons say "Replace with
  this item" (unselected) / "Continue with this item" (selected).
- **Remove link → button**: NLA per-item and Partial pre-alts "Remove item" links
  converted to secondary buttons. (Partial with-alts and Backorder with-alts still pending.)
- **CLAUDE.md**: Added "Visual Verification" rule — never navigate UI or take screenshots;
  let the user handle visual verification.
- **Known issue**: Clicking alternative tiles triggers swap instead of select in some
  scenarios — will be fixed in next version.

---

### v0.9.88.3 — Flyout alternatives fix + CTA copy + defaults

- **Bug fix**: NLA/XBO flyout suggestions screens showed "no results" for all scenarios.
  Root cause: `Flyout.jsx` called `getAlternatives(currentItem.itemNum)` passing only a
  string itemNum with no brandId, so the dynamic brand-specific alternative generation
  path always returned `[]`. Fix: use `logic.getAlternativesForCurrent(isGroupedMode)`
  which passes the full item object + brandId.
- **CTA copy**: Replaced "See In-Stock Alternatives" with "See Similar In-Stock Items"
  on NLA group summary and partial pre-alternatives screens, aligning with the backorder
  pattern ("See Similar Ready To Ship Items").
- **Single-item skip**: When only 1 NLA or backorder item exists, the flyout now skips
  the group summary screen and goes directly to the item detail/suggestions screen.
- **Default changes**: `suggestionLayout` default changed from `carousel` to `stacked`;
  `modalDisplay` default changed from `popup` to `flyout`.

---

### v0.9.88.2 — UI Component Inventory documentation

- **New doc**: Added `docs/reference/UI-COMPONENT-INVENTORY.md` — comprehensive inventory of all
  45 UI components across 8 directories. Each entry documents: what it renders, key props,
  DS token usage, brand awareness, responsive behavior, and visual states/variants.
- Includes master summary table with brand/DS/mobile/type columns for quick reference.
- Covers: cart-builder (4), cart-page (6), flyout (8), checkout (11), layout (8),
  controls (1), dev tools (2), easter eggs (2), onboarding (2).

---

### v0.9.88.1 — Protection plan layout + action link wrapping fix

- **Fix**: Allstate protection plan text in Current Design mode now renders on a single line
  ("Add: 3-year Allstate Protection Plan for $X What's covered") on desktop viewports.
  Previously the text wrapped because the middle column was too narrow.
- **Fix**: "Remove | Save for Later" action links no longer wrap — added `whitespace-nowrap`
  to the action links container.
- Reduced price column `minWidth` from 140px to 80px on desktop, giving the details column
  ~60px more horizontal room.
- Current Design vs Trendy/Patina rendering split: Current Design gets a single `<p>` with inline "Add:"
  prefix; Trendy/Patina keeps the two-line layout with branded headline.
- Mobile: wraps gracefully at 375px, no overflow.

---

### v0.9.88.0 — Unified flyout CTA button copy

- **Flyout CTA cleanup**: Unified all flyout action button labels to a single, clean set —
  no more setting-driven variants. Every action type now has exactly one label:
  - **Remove** (all types): "Remove item" (was "Remove Item & Continue" / "Save Item for Later")
  - **Remove All** (grouped NLA): "Remove all items"
  - **Keep** (backorder): "Keep this item" (was tone-dependent variants)
  - **Keep All** (grouped backorder): "Keep all items"
  - **Partial reserve**: "Update Qty to X for $Y" (was "Reserve X Items" / "Reserve X Items instead")
  - **Choose replacement**: "Choose this" (unselected) → "✓ Selected" (selected) — replaces
    "Replace with This" / "Swap to This Item" / "Ship This Instead" variants
- **New `SelectionButton` component** in AlternativesPanel — replaces the old `CheckmarkCircle`
  overlay with a proper button that shows "Choose this" (brand-colored) or "✓ Selected"
  (dark gray with check icon). Works in both replace and checkmark selection modes.
- **Removed 3 settings** that are now unnecessary (single behavior, no variants):
  - `swapCTAMode` — was 'single' / 'per-state', always "Choose this" now
  - `removeAction` — was 'remove' / 'save', always "Remove item" now
  - `partialReserveInstead` — was true/false suffix toggle, new "Update Qty" format now
- Settings removed from: App.jsx defaults, ControlPanel CONFIG_META, ControlPanel UI
  (both dev and demo panels), Flyout prop threading.
- **`backorderTone` kept** — still controls subtitle text, badge text, section headings,
  and delivery estimate callout. Only its effect on the Keep button label was removed.
- Files: FlyoutFooter.jsx (rewrite), AlternativesPanel.jsx, ItemDetailScreen.jsx,
  Flyout.jsx, App.jsx, ControlPanel.jsx

---

### v0.9.87.7 — Sign-in greeting: use first name only

- **Fix**: The welcome-back banner after sign-in was showing the user's full name
  ("Welcome back Priya Kapoor") or email prefix ("Welcome back priya.kapoor") depending
  on the sign-in method. Both feel impersonal. Now all sign-in paths — email/password,
  social (Google/Apple), and account creation — consistently use just the first name
  from the session persona ("Welcome back Priya").
- Root cause: `completeSignIn()` fell back to `email.split('@')[0]` for password sign-in,
  and social sign-in passed `firstName + lastName`. Both now use `SESSION_USER.firstName`.

---

### v0.9.87.6 — Documentation reorganization + Screen ID audit

- **New file**: `docs/reference/SCREEN-IDS.md` — comprehensive Screen ID reference listing
  every debug badge (41+ IDs across 18 components), organized by page/context with a quick
  reference table.
- **Docs reorganization**: Moved scattered documentation into a structured `docs/` tree:
  - `docs/reference/` — BUSINESS-RULES.md, GLOSSARY.md, IMAGE-TRACKER.md, SCREEN-IDS.md
  - `docs/features/nla-xbo-inventory/` — UAT.md, UAT.pdf, REQUIREMENTS.md (renamed from
    long `UAT-nla-xbo-inventory-resolution` prefixed names)
  - `docs/tools/` — generate-pdf.py
- Root directory now keeps only the 4 core docs: CLAUDE.md, CHANGELOG.md, USER-GUIDE.md,
  DEV-GUIDE.md.
- Updated all cross-references in CLAUDE.md, README.md, GLOSSARY.md, and generate-pdf.py.
- Deleted unused `docs/uat/UAT-example-edit-cart-in-checkout.pdf`.

---

### v0.9.87.5 — Current Design mode: hide delivery group icons and accent borders

- **Fix**: In Current Design mode, delivery group headers (e.g., "Ship to Home") were still
  showing Lucide icons (truck, hand, store, etc.) and/or colored left-border accents.
  These are Patina/Trendy embellishments that should be hidden in Current Design's flat style.
- **DeliveryGroup.jsx** (cart): Icon was always rendered — now gated on `!DS?.isCurrentDesign`.
  The border was already gated correctly.
- **ConfirmationPage.jsx** (3 fixes): "Shipping Order Details" header, delivery group
  headers, and "Payment & Billing Information" header all had unconditional `borderLeft`
  inline styles and unfiltered icons. All now gated on `DS.isCurrentDesign`.
- **CheckoutPage.jsx**: Already correct — both icon and border were gated. No change needed.

---

### v0.9.87.4 — Cart page: gate rewards promo tile on sign-in state

- **Fix**: The cart page order summary was showing tier-aware rewards badges (e.g.,
  "Thank you for being a Gold Member") even when the user wasn't signed in — a logical
  contradiction since we can't know their loyalty tier before authentication.
- **New behavior**: On the cart page, only signed-in Gold members see their Gold Member
  badge with 5% earning. Everyone else (not signed in, Silver, non-member) sees the
  "Earn 10% back / Apply Today" credit card acquisition promo.
- The checkout page (where the user is implicitly authenticated) continues to show the
  full tier-aware promo tile as before.
- Added `isSignedIn` prop to `CartOrderSummary` (threaded from `App → CartPage → CartOrderSummary`).

---

### v0.9.87.3 — Glossary of checkout terms and acronyms

- **New file**: `GLOSSARY.md` — comprehensive glossary of ~80 checkout terms, acronyms, and
  abbreviations organized into 10 sections: Inventory & Availability, Delivery & Fulfillment,
  Pricing & Promotions, Payment & Loyalty, Product & Cart, Flyout System, WSI Brands,
  Design & Technical, and Compliance & Operations. All sections alphabetized.

---

### v0.9.87.2 — Current Design mode: plain Allstate label + Green Row ID fix

- **Current Design mode protection plan**: In Current Design mode, the Allstate protection plan checkbox
  now shows the plain, functional label "Add:" instead of brand-specific taglines like
  "Worth Protecting" (PB) or "Kid-Proof It" (PBK). The fun brand personality taglines
  remain in Trendy and Patina modes.
- **Fix**: Green Row brand ID mismatch in `PROTECTION_COPY` — key was `'greenrow'` but the
  brand ID is `'green-row'`. Green Row items now correctly show "Sustain Your Investment"
  instead of the generic fallback.

---

### v0.9.87.1 — Key Rewards tier fixes + non-member enrollment flow

- **Fix**: `\u2022` in PaymentMethodModal tier chips now renders as a bullet (`•`) instead
  of the literal string `\u2022`. Was JSX text content, not a JS string — wrapped in `{}`.
- **Fix**: Silver Member badge now uses the KeyHouse icon (house + keyhole) matching Gold,
  instead of the generic Lucide Award icon.
- **Non-member CTA rewrite**: Replaced the "10% new card signup" pitch with a free Silver
  enrollment flow. Checkout payment section shows "Earn 2% ($X) on today's purchase by
  joining Key Rewards" with the billing address phone number + edit button + "Join Key
  Rewards" CTA. Cart sidebar shows a simpler pitch directing to checkout for enrollment.
- **Enrollment model**: Silver tier enrolls via phone number (shown from billing address),
  Gold tier via email. Non-member promo tiles now reflect this distinction.
- **Fix**: Reticulating Splines easter egg voice — made speech synthesis voice loading more
  robust by pre-caching voices via a `voiceschanged` listener at mount time, preventing
  empty voice list race condition in Chrome.

---

### v0.9.87.0 — Key Rewards tier-aware loyalty UI

- **Feature**: Checkout and cart now reflect the shopper's Key Rewards loyalty tier (Gold,
  Silver, or non-member), randomized per session persona.
- **Gold members** (3 of 8 personas): Default to Key Rewards Visa. Payment section shows
  gold gradient "GOLD MEMBER" badge with custom KeyHouse icon (house silhouette + keyhole).
  Sidebar shows thank-you message with 5% earning. Switching to a non-Visa card shows a
  nudge to switch back ("currently earning 2%").
- **Silver members** (3 of 8): Default to Mastercard. Silver gradient badge with Award icon.
  Sidebar shows upgrade pitch to get Key Rewards Visa for 5% (currently earning 2%).
- **Non-members** (2 of 8): No badge, shows "Join Key Rewards" CTA. Sidebar shows existing
  10% new card signup promo (first-time cardholder bonus: 5% regular + 5% bonus = 10% total).
- **Centralized card data**: Created `src/data/paymentCards.js` as single source of truth,
  eliminating 3× duplicate card definitions (was in CheckoutPage, PaymentMethodModal,
  ConfirmationPage). Exports `getCard()`, `isKeyRewardsCard()`, and `getEarnRate()`.
- **PaymentMethodModal**: Key Rewards Visa card row now shows Gold/Silver tier chip.
- **ConfirmationPage**: Shows "You earned $X in Key Rewards" summary for members.
- **KeyHouse icon**: Custom SVG replacing the Lucide Crown — a house silhouette with a
  keyhole cutout, matching the Key Rewards brand mark.
- **BUSINESS-RULES.md**: Updated §16 with earning rate matrix, first-time bonus clarification
  (additional 5%, 10% total), and prototype implementation details.

---

### v0.9.86.6 — Randomize session user persona

- **Enhancement**: `SESSION_USER` in addresses.js is now randomly selected from a pool of
  8 diverse personas each session, instead of always being "Sarah Mitchell."
- **Consistency**: The same random persona is used everywhere — default shipping address,
  social sign-in (Google/Apple), checkout gate sign-in, and order email fallback.
- **Pool**: Sarah Mitchell, James Hartwell, Elena Vasquez, David Thornton, Priya Kapoor,
  Michael Brennan, Olivia Chen, Marcus Reid.

---

### v0.9.86.5 — Ship to Multiple Addresses always visible in Current Design mode

- **Enhancement**: "Ship to Multiple Addresses" link on the Checkout page is now always visible
  in Current Design mode (below "Add Gift Options"), regardless of Holiday Mode. In V2/Patina mode
  it remains Holiday-only. Hidden when already shipping to multiple addresses.
- **Condition change**: `holidayMode && !DS.isCurrentDesign && !isMultiShip` →
  `(DS.isCurrentDesign || holidayMode) && !isMultiShip`

---

### v0.9.86.4 — Legal text above every Place Order button

- **Business rule**: The "By placing an order, you are agreeing to our Privacy Policy and
  Terms of Use" text must always appear directly above any PLACE YOUR ORDER button.
- **Added**: Legal text above the bottom Place Order button in the left column (was previously
  only above the sidebar button).
- **Styling**: On the wide bottom button, the text is center-aligned and `whitespace-nowrap`
  so it stays on a single line. The narrower sidebar version centers but allows natural wrapping.
- **Business rule**: Added to BUSINESS-RULES.md Legal section.

---

### v0.9.86.3 — Remove payment trust signal from checkout

- **Cleanup**: Removed the lock icon and "Your payment information is encrypted and secure" text
  from the Payment section on the Checkout page.

---

### v0.9.86.2 — Business rule: $0 items display as "Free"

- **Enhancement**: Added `formatPrice()` / `formatItemPrice()` helper to 6 components that
  display item-level prices. When an item's price is $0, it now shows "Free" instead of "$0".
- **Scope**: Applies to item prices, sale prices, and line totals — NOT to summary totals,
  shipping, tax, or discount amounts (those keep the $0.00 format).
- **Files updated**: CartItemRow, CartPage, CheckoutPage, ConfirmationPage, ProductCarousel,
  ProductCard (flyout). Each file got a local `formatPrice` helper (or `formatItemPrice` in
  CheckoutPage to avoid collision with the imported pricing.js `formatPrice`).
- **Business rule**: Added to BUSINESS-RULES.md Price Display Formatting table.

---

### v0.9.86.1 — Fix price formatting: strip .00 on Confirmation + MultiShip pages

- **Bug fix**: `formatCurrency()` in ConfirmationPage.jsx and MultiShipPanel.jsx was using
  `toLocaleString` with `minimumFractionDigits: 2`, always showing `.00` on round-dollar prices.
  Now uses the same pattern as all other components: strip `.00`, keep `.99`/`.97`.
- **Root cause**: Two files had a different implementation of `formatCurrency` than the rest
  of the codebase (6 other files already used the correct strip-zeros pattern).
- Also removed a hardcoded `.00` suffix on the personalization price display in ConfirmationPage.

---

### v0.9.86.0 — Allstate "What's Covered" protection plan popup

- **New feature**: Clicking "What's covered" on the Allstate protection plan checkbox now opens a
  detailed coverage modal with realistic Allstate content. Shows plan summary, "What's Covered"
  checklist, "What's Not Covered" exclusions, "How to File a Claim" steps, and fine print.
- **Category-specific coverage**: Content varies by item type — upholstered furniture, hard-surface
  furniture, lighting, area rugs, and electrics each get appropriate covered/excluded items.
- **Popup + flyout modes**: Respects the `modalDisplay` setting. Popup mode renders a centered
  modal with brand accent strip; flyout mode renders inside the FlyoutContainer shell.
- **Footer CTAs**: "Add Protection Plan" primary button + "No Thanks" secondary. Primary button
  toggles the protection plan checkbox and closes the modal.
- **New data file**: `src/data/protectionPlanData.js` with `getCoverageDetails(itemTypeId)` for
  coverage data organized by 5 item categories.
- **New component**: `src/components/cart-page/ProtectionPlanModal.jsx` exports both the popup
  modal wrapper and the shared `ProtectionPlanBody` (reused in flyout mode).
- **Bug fix**: Scenario items' `itemTypeId` was being dropped by `normalizeItem()` in CartPage.jsx,
  preventing protection plan checkboxes from showing on scenario items. Added `itemTypeId` to the
  normalized output.
- **Wiring**: Callback threaded through CartItemRow → CartPage → App.jsx (popup) and Flyout.jsx
  (flyout). MasterCardList gets a no-op prop. ScreenID updated for flyout-protection-plan.

---

### v0.9.85.0 — Rename repo: checkout-prototype → patina

- **GitHub repo renamed**: `shiva-harris/checkout-prototype` → `shiva-harris/patina`.
- **Vite base path**: `/checkout-prototype/` → `/patina/` in `vite.config.js`.
- **package.json name**: `checkout-prototype` → `patina`.
- **All docs updated**: CLAUDE.md, README.md, USER-GUIDE.md, DEV-GUIDE.md — GitHub URLs,
  Pages URLs, base path references, and project structure tree all updated.
- **Live URL**: https://shiva-harris.github.io/patina/

---

### v0.9.84.0 — Code cleanup: execMode → demoMode, warmWelcome → patina, pricing rules

- **Rename `execMode` → `demoMode`**: All 85 occurrences across 22 source files renamed. The
  `ExecModePanel` component is now `DemoModePanel`. All comments, labels, and prop names updated.
  No functional change — just clearer naming ("demo mode" vs the ambiguous "exec mode").
- **Rename `warmWelcome` → `patina`**: All 37 occurrences across 13 source files renamed. The
  DS mode value, object keys (`DS.patina.divider`, etc.), and config options all use `patina` now.
  Comments in `ds.js` updated. No functional change.
- **Control Panel title**: Renamed from "A Patina for Checkout" to "Patina Checkout Control Panel".
- **BUSINESS-RULES.md**: Added §13 "Price Endings Convention" (regular = round dollar, sale = .99,
  clearance = .97) and "Price Display Formatting" (strip .00, always show .99/.97 cents).
- **Docs updated**: CLAUDE.md, USER-GUIDE.md, README.md, DEV-GUIDE.md all reflect the renames.
  CHANGELOG.md historical entries left untouched.

---

### v0.9.83.1 — WsiCity popup: 20% size bump + auto-dismiss

- **20% larger popup**: Bumped all dimensions — modal width (572→686px), padding (40/48→48/58px),
  title font (55→66px), subtitle (14→17px), "3000" label (17→20px), typewriter text (18→22px),
  progress bar height (22→26px), dismiss hint (11→13px), and all associated margins/spacing.
- **Auto-dismiss**: Easter egg now closes on its own 5 seconds after the title animation settles
  (~7.8s from mount), so it doesn't require manual dismissal. Click-to-dismiss still works.

---

### v0.9.83.0 — WsiCity easter egg: animated "SimCity" → "WsiCity" transformation

- **Animated title**: The Ctrl+Shift+L "Reticulating Splines" easter egg now features a 5-phase
  letter animation. Title starts as "SimCity", then: (1) letters shake with CRT-glitch effect,
  (2) green bulldozer beam sweeps across, (3) "Sim" letters scatter outward with dust particles,
  (4) letters rearrange — `m` does a full spin and becomes `W`, `S` shrinks into `s`, `i` slides
  to the end — forming "WsiCity" with a spring-eased landing and glow pulse.
- **Subtitle crossfade**: "Maxis Software Inc." fades to "Williams-Sonoma Inc." during the
  rearrangement phase.
- **Delayed content**: Typewriter text and progress bar now wait until the title animation
  settles (~2.9s) before starting, so the animation gets full stage presence.
- **New CSS keyframes**: `wsicity-beam`, `wsicity-shake`, `wsicity-dust`, `wsicity-glow` in
  index.css for the bulldozer sweep, letter vibration, scatter particles, and settle glow.
- **Pixel-accurate positioning**: Uses `useLayoutEffect` to measure letter positions after first
  paint, then calculates exact translateX deltas for the rearrangement so the animation works
  regardless of font metrics or OS rendering differences.

---

### v0.9.82.5 — Fix sticky Order Summary (actual root cause)

- **App.jsx root wrapper**: Changed `overflow-x-hidden` → `overflow-x-clip`. This was the real
  culprit — `overflow-x: hidden` implicitly sets `overflow-y: auto`, creating a scroll container
  that intercepts `position: sticky` on all descendants. `overflow-x: clip` clips horizontal
  overflow without creating a scroll context.
- **CartOrderSummary**: Reverted inline `style={{ position: 'sticky' }}` back to Tailwind
  `md:sticky md:top-8` class.
- **CheckoutPage**: Reverted inline style back to `md:sticky md:top-20`, gated by `isMobilePreview`.
- **URL auto-load**: Added `?scenario=nla&page=cart` URL parameter support for faster debugging.
  Reads `scenario` and `page` query params on mount to auto-load carts without manual clicks.
- **Root cause**: Previous fixes (v0.9.82.3–.4) targeted SiteChrome and CartPage overflow, but
  the actual scroll context was created by the App.jsx root `<div>` which still had
  `overflow-x-hidden`. The `self-start` approach from v0.9.82.4 was also wrong — it shrinks the
  sidebar column height, eliminating sticky travel room.

---

### v0.9.82.4 — Fix sticky Order Summary (incorrect — see v0.9.82.5)

- Attempted `self-start` and inline sticky styles — neither fixed the real issue.
- See v0.9.82.5 for the actual root cause and fix.

---

### v0.9.82.3 — Fix sticky Order Summary (overflow-clip)

- **SiteChrome**: Changed `overflow-x-hidden` → `overflow-x-clip`. Clips horizontal overflow
  without creating a scroll context (keeps `overflow-y: visible`).
- **CartPage**: Changed `overflow-hidden` → `overflow-x-clip` on the 1440px content container.
  Same fix — clip horizontal only, leave vertical visible for sticky.
- **Root cause**: `overflow: hidden` and `overflow-x: hidden` both break `position: sticky` on
  descendant elements. `overflow: clip` is the modern CSS replacement that clips without creating
  a new scroll context.

---

### v0.9.82.2 — Confirmation page: delivery date grouping

- **Date-grouped items on confirmation page**: Items within each delivery group that share the
  same delivery date are now clustered under a single shared date header instead of each item
  repeating its own date. Reduces visual clutter on orders with multiple same-day items.
- **`hideDeliveryDate` prop on `ConfirmationItemCard`**: When items are date-grouped, the
  per-card delivery date block is suppressed — the shared header above already shows it.

---

### v0.9.82.1 — "Your Savings" in Order Summary

- **Renamed**: "You saved" / "You Saved" → "Your Savings" on both Cart and Checkout Order
  Summaries. The order hasn't been placed yet, so present tense is more accurate.
- **Checkout savings now includes free shipping promo**: When a free-shipping promo code is
  applied, the shipping cost saved is added to the "Your Savings" total (sale discounts +
  promo discounts + free shipping savings).

---

### v0.9.82.0 — Current Design mode purity + DS mode identifiers

- **DS mode identifiers**: Added `DS.mode`, `DS.isCurrentDesign`, `DS.isV2`, `DS.isPatina` to `createDS()`
  for clean conditional rendering gated by styling mode — no more fragile string checks.
- **Confirmation page delivery header**: Fixed "Estimated [long sublabel text]" → "Estimated
  Delivery". The sublabel (e.g., "Delivered to the room of your choice...") was leaking into the
  date header on the order confirmation page.
- **Current Design breadcrumbs removed**: The Cart→Checkout→Confirm progress indicator is now hidden
  in Current Design mode — it's a Patina/Trendy embellishment, not a wireframe element.
- **Current Design shipping row hidden**: Cart Order Summary no longer shows the "Shipping: Calculated
  at Checkout" row in Current Design mode. Current Design doesn't display shipping info on the cart page.
- **Current Design credit card promo hidden**: The tilted credit card SVG promo tile in the Cart Order
  Summary is hidden in Current Design — decorative gradient + rotation is Patina/Trendy only.
- **Current Design delivery group borders removed**: The 3px brand-colored left border on delivery
  group headers is suppressed in Current Design — flat wireframe has no decorative accent borders.
- **Current Design Sale/Holiday banners hidden**: Sale Mode and Holiday Mode banners (with thick left
  borders, gradients, rounded icons, amber urgency text) are suppressed in Current Design mode.
- **Current Design checkout SVGs hidden**: Credit card art (rotated), promo ticket SVG (perforated
  coupon) replaced with plain text in Current Design. Holiday multi-ship link also gated.

---

### v0.9.81.6 — Mobile FAB: Apple Sheet-style bottom panel

- **Mobile bottom sheet**: On viewports < 768px, the Control Panel now renders as a full-width
  bottom sheet instead of a floating card — slides up from the bottom with Apple's spring-like
  easing (`cubic-bezier(0.32, 0.72, 0, 1)`), rounded top corners, max-height 85vh.
- **Swipe to dismiss**: Grab handle pill at the top of the sheet; swipe down > 100px or flick
  fast to dismiss. Includes rubber-band resistance and snap-back for partial swipes.
- **Dismiss triggers**: FAB re-click, swipe down, backdrop click, Escape key — all work.
- **Desktop unchanged**: Floating 432px card with opacity+scale animation remains identical.
- **CSS**: Added `@keyframes sheetUp` + `.sheet-slide-up` class to `index.css`.

---

### v0.9.81.5 — Session user persona: Ship To ↔ email alignment

- **Session user persona**: Introduced `SESSION_USER` constant (`{ firstName: 'Sarah', lastName:
  'Mitchell' }`) in `addresses.js`. The default shipping address (addr1) now always has this name,
  so "Ship To" matches the order confirmation email — like a real shopper shipping to themselves.
- **Fallback email**: `handlePlaceOrder` now derives the fallback email from `SESSION_USER`
  (`sarah.mitchell@gmail.com`) instead of the selected address's first name. Email and Ship To
  name are consistent when no sign-in or guest email is present.
- **Social sign-in**: Google/Apple sign-in paths in SignInModal and CheckoutSignInGate now use
  `SESSION_USER` name and email (`sarah.mitchell@google.example.com`) instead of hardcoded "John".
- **Registry/Gift unchanged**: When shipping to a registrant, the address is the recipient's — the
  buyer's email intentionally differs. No change needed.
- **White Glove sublabel**: Updated from "In-Home Assembly & Placement" to "Delivered to the room
  of your choice. Boxes and waste packaging hauled away and recycled."

---

### v0.9.81.4 — Checkout delivery headers use brand color, not delivery-type violet

- **Bug fix**: Checkout page delivery group headers (White Glove, Ship to Home, etc.) were using
  each delivery type's legacy `accentColor` from `deliveryTypes.js` — violet-600 for White Glove,
  blue-500 for Ship to Home, etc. Now uses `brand.uiColor` (PB near-black, WS red, etc.) to match
  the cart page, which already passes `brandColor={uiColor}` to its DeliveryGroup components.
- **Root cause**: `deliveryTypes.js` defines per-type accent colors as legacy fallbacks (commented
  "unused — overridden by brandColor at render"), but CheckoutPage's inline delivery header was
  reading `meta.accentColor` directly instead of the brand color.

---

### v0.9.81.3 — Fix Patina-only detection (warmWelcome.divider → summaryAccent)

- **Bug fix**: `DS.warmWelcome.divider` is always a truthy string in all modes (`'border-gray-200'`
  in Current Design, `'border-gray-100'` in Patina) — it's designed for conditional class *values*, not
  boolean gating. Switched Patina-only conditionals to `DS.warmWelcome.summaryAccent` which is a
  true boolean (`isPatina`). Fixes trust badges showing in Current Design/Trendy mode, and cart item action
  spacing using `mt-5` in all modes instead of only Patina.
- **Root cause**: `warmWelcome.divider` returns a non-empty class string for every mode; only
  `warmWelcome.summaryAccent` returns an actual boolean `true`/`false`.

---

### v0.9.81.2 — Trust badges Patina-only

- **Trust micro-badges** ("Secure / Protected / Privacy") below the Place Your Order button
  on the checkout page now only render in Patina mode. Hidden in Current Design and Trendy — these
  modes are cleaner without the extra visual noise. Conditioned on `DS.warmWelcome.divider`.

---

### v0.9.81.1 — Cart item action spacing

- **More breathing room** between qty stepper, "This is a gift" checkbox, and "Remove | Save
  for Later" links in CartItemRow. Bumped vertical spacing from `mt-3` (12px) to `mt-4` (16px)
  in Current Design/Trendy modes, and `mt-5` (20px) in Patina mode for generous warm spacing.
- DS-aware: uses `DS.warmWelcome.divider` presence to detect Patina mode.

---

### v0.9.81.0 — Wire DS (Design System) tokens to all components

- **Full DS adoption**: The Styling Mode toggle (Current Design / Trendy / Patina) now produces
  visible changes across every page, modal, and panel — not just checkout. Previously only
  ~23% of components consumed DS tokens; now 100% of visual components respond to the toggle.
- **App.jsx**: Added `DS={DS}` prop to 6 component renders that previously lacked it:
  CartPage, PersonalizationModal, GiftCardModal, LegalModal, StorePickerFlyout, OnboardingModal.
- **Cart page** (CartPage, CartOrderSummary, DeliveryGroup, CartItemRow): Summary panel uses
  `DS.card.summaryInner` + `DS.warmWelcome.summarySpacing`, headings respond to warm mode
  weight/tracking, buttons use `DS.button.primary()` / `DS.button.outlined()`, dividers use
  `DS.warmWelcome.divider`. Empty cart state also responds (body text, CTA buttons, borders).
- **Modals** (PersonalizationModal, GiftCardModal, LegalModal): Now use `DS.modal.overlay`,
  `DS.modal.container`, `DS.modal.header` for V2 rounded corners + shadows. Buttons use
  `DS.button.primary()` / `DS.button.secondary()`. Footer dividers use `DS.warmWelcome.divider`.
- **Flyout panels** (StorePickerFlyout, MultiShipPanel, SMSSettingsPanel): Conditional
  `md:rounded-l-xl` in V2 mode via `DS.modal.flyoutContainer`. Buttons get V2 rounding.
  Card borders + footer dividers use `DS.warmWelcome.divider`.
- **OnboardingModal**: Light touch — V2 mode adds `rounded-xl` to the card and `rounded-lg`
  to the Next button.
- **No visual regressions in Current Design mode**: All DS references use optional chaining with
  fallbacks to the original hardcoded values (`DS?.token || 'fallback'`), so Current Design mode
  looks exactly the same as before.

---

### v0.9.80.0 — Full-screen hamburger menu + draggable FAB with floating Control Panel

- **Full-screen hamburger menu**: Replaced the dropdown overlay with a `fixed inset-0 z-[250]`
  full-screen takeover on mobile. Includes a header bar (X close button + centered brand logo),
  scrollable body with utility icon row + vertical category list, and a subtle slide-in entrance
  animation. ESC key closes the menu. Hamburger button in the masthead now always shows ☰
  (the X lives in the full-screen menu header).
- **Draggable FAB**: The settings gear FAB can now be dragged anywhere on screen. Uses a
  5px threshold to distinguish click (toggle panel) from drag (reposition). Touch-friendly
  with `touchAction: 'none'` and passive-false touch listeners. Always shows the gear icon.
  Cursor changes to `cursor-grab` / `cursor-grabbing`.
- **Floating Control Panel**: Replaced the pinned left sidebar with a floating card (`fixed
  left-4 top-4 bottom-4 w-[432px] rounded-xl shadow-2xl`). Animates via opacity + scale
  instead of translateX. Semi-transparent backdrop (`bg-black/20`) provides click-outside-to-close.
  X close button in the header. ESC key closes the panel. Panel starts closed on page load.
- **New z-index layer**: Full-screen menu at z-250, backdrop at z-299 — slots between flyouts
  (z-200) and Control Panel (z-300).

---

### v0.9.79.5 — Hamburger drawer overlays page content

- **Drawer overlay instead of push-down**: Changed the mobile hamburger drawer from in-flow
  (pushing page content down) to absolute-positioned overlay (`absolute left-0 right-0
  top-full z-40`). The drawer now drops over the page content like a real mobile nav, keeping
  the underlying page layout stable. Added `relative` to the Masthead wrapper so the drawer
  positions relative to the masthead bar.

---

### v0.9.79.4 — Masthead hamburger: match real PB mobile pattern

- **Masthead rewrite to match real PB mobile**: Redesigned the hamburger menu drawer and
  masthead bar based on the actual Pottery Barn mobile site. Masthead bar now shows:
  hamburger/X | search icon | logo | account icon | cart icon. Drawer now shows a utility
  icon row (Favorites, Recently Viewed, Track Order, Stores) above a vertical category list
  with ChevronRight arrows — matching the real PB pattern exactly.
- **Search icon on mobile**: Added a mobile-only Search magnifying glass icon next to the
  hamburger toggle, matching the real PB mobile masthead layout.
- **Account icon always visible**: Account icon now shows on all viewports (label hidden on
  mobile via `mobileHideBlock`), matching the real PB pattern where the user icon is always
  accessible.
- **Tighter mobile spacing**: Reduced right-section gap from `gap-5` to `gap-3 md:gap-5` and
  added `mr-1.5 md:mr-0` to the Cart button to prevent the badge from crowding the viewport
  edge.
- **Responsive helper aliases**: Introduced `mobileShow`, `mobileHide`, `mobileHideBlock`
  shorthand variables for the dual-mode responsive pattern, improving readability across the
  component.

---

### v0.9.79.3 — Mobile hamburger nav + CategoryNav in drawer

- **Hamburger menu**: Added a hamburger (☰ / ✕) toggle to the Masthead, visible below the `md:`
  breakpoint and in Device Preview mode. Opens a slide-down drawer containing: search bar, all 8
  lifestyle nav links (from PrimaryNav, which is `hidden md:block`), brand-specific product
  categories (from CategoryNav), and utility icon links (Sign In/My Account, Gift Cards, Track
  Order, Recents, Favorites). Sign In taps open the sign-in modal; drawer auto-closes on resize
  past `md:` breakpoint.
- **CategoryNav hidden on mobile**: Added `hidden md:block` and `isMobilePreview` support to
  CategoryNav so categories appear only in the hamburger drawer at narrow viewports — no more
  redundant horizontal scroll strip competing with the drawer.
- **SiteChrome width containment**: Added `w-full max-w-[100vw]` to the SiteChrome flex-col
  wrapper. Previously, CategoryNav's `min-w-max` inner div expanded the entire flex container
  beyond the viewport (e.g. 1424px at 375px viewport), pushing the Masthead cart icon and all
  page content off-screen. The viewport constraint forces the wrapper to match the actual browser
  width. Root cause: `overflow-x-hidden` clips visual overflow but doesn't constrain a flex
  container's computed width.

---

### v0.9.79.2 — Responsive fixes: cart overflow + ConfirmationPage breakpoints

- **Cart page overflow fix**: Added `overflow-hidden` to CartPage main container and
  `overflow-x-hidden` to SiteChrome wrapper to prevent horizontal scroll at narrow viewports.
- **CartItemRow responsive image height**: Replaced `isMobilePreview`-only height ternary with
  Tailwind breakpoint classes (`h-[120px] sm:h-[180px] md:h-[250px]`), matching the existing
  responsive width pattern. Images now scale proportionally on real narrow viewports.
- **ConfirmationPage responsive breakpoints**: Replaced all 17 `isMobilePreview`-only layout
  ternaries with Tailwind `md:` breakpoints following CheckoutPage's dual-mode pattern. Now
  responds to real browser resizing (stacks at <768px), while Device Preview still forces mobile
  layout. Covers: container padding, two-column layout, shipping/payment grids, sidebar width,
  success header, Create Account 3-column form, item card images, and recommendations section.

---

### v0.9.79.1 — White Glove icon: Crown → HandHelping

- **Icon swap**: Replaced the `Crown` Lucide icon on White Glove Delivery group headers with
  `HandHelping` — an outstretched helping hand that better evokes premium in-home service.
  Updated across DeliveryGroup, CheckoutPage, ConfirmationPage, deliveryTypes, and eligibility.
  The `Crown` icon remains in CheckoutPage for its separate loyalty-tier badge usage.

---

### v0.9.79.0 — Brand-colored delivery group headers

- **Delivery group accents → brand color**: Replaced the rainbow of off-brand accent colors
  (blue, violet, orange, cyan, teal, sky, amber) on delivery group headers with the active
  brand's `uiColor`. Left border bars and Lucide icons now match the brand (PB = near-black,
  WS = red, WE = dark gray, etc.). Applies to both CartPage and ConfirmationPage.
- **Badge color neutralization**: All delivery type badge colors in `deliveryTypes.js` set to
  neutral gray-100/gray-700, matching `shipToHome`'s existing scheme. Badge fields aren't
  consumed yet but this prevents future off-brand usage.

---

### v0.9.78.4 — Rebrand to "A Patina for Checkout" + styling mode dots & taglines

- **App rename**: "A Warm Welcome to Check Out" → "A Patina for Checkout" across all files
  (index.html title, ControlPanel header, App.jsx comment, onboarding welcome step, CLAUDE.md,
  CHANGELOG.md). Elevates "Patina" from a styling mode name to the prototype's brand identity.
- **Styling mode identity dots**: Each button in the Styling Mode toggle now shows a colored
  identity dot — slate for Current Design, indigo for Trendy, amber for Patina. Dots persist in both
  active (brand bg) and inactive (white bg) states for consistent visual identity.
- **Active mode taglines**: A descriptive tagline appears below the toggle for the active mode:
  "Clean · Flat · Functional" (Current Design), "Rounded · Shadowed · Bold" (Trendy), or
  "Warm · Spacious · Refined" (Patina). Reinforces each mode's design philosophy at a glance.
- **Styling Mode promoted to top**: Styling Mode is now the first control in Global Settings
  (above Modal Display and Flyout Width), reflecting its role as the headline design decision.

---

### v0.9.78.3 — Rename Warm Welcome → Patina

- **Rename: Warm Welcome → Patina**: The third Styling Mode option is now labeled "Patina"
  — the warm, lived-in quality of aged materials (copper, leather, wood). Evokes the WSI
  brand DNA. Internal value remains `'warmWelcome'` for compatibility. Updated tooltip,
  CONFIG_META, and USER-GUIDE.

---

### v0.9.78.2 — Slider contrast + control renames

- **Slider contrast fix**: SliderRow now renders a dual-tone track (filled portion in brand
  color, unfilled in gray-300) with a visible white thumb (16px, brand-colored border, shadow).
  Previously the native `appearance:none` track was nearly invisible against the bg-gray-50
  container.
- **Rename: Express Checkout → 3rd-Party Payments**: The "Express Checkout" label in the
  control panel and docs is now "3rd-Party Payments" since it toggles Apple Pay and PayPal
  buttons — which are third-party payment providers, not an express checkout flow.
- **Rename: V2 → Trendy**: The "V2" button in the Styling Mode toggle is now labeled
  "Trendy" — more descriptive of the rounded-corners-and-shadows visual treatment.
  Internal value remains `'v2'` for backward compatibility.

---

### v0.9.78.1 — Move Flyout Width to Global Settings

- **Flyout Width → Global Settings**: Moved the Flyout Width slider (25–50% viewport) from
  the checkout-only General Layout section into Global Settings, alongside Modal Display
  and Styling Mode. Flyout width affects all flyout panels across every page (sign-in,
  checkout gate, address book, payment, gift options, NLA/XBO inventory).

---

### v0.9.78.0 — Global Controls + Flyout Popup Mode + Address Variety

- **Global Settings section**: Extracted Modal Display (Popup/Flyout) and Styling Mode
  (Current Design/V2/Warm Welcome) from the checkout-only General Layout accordion into a new
  "Global Settings" section that renders on all pages (cart, checkout, confirmation).
  These controls affect modals, flyouts, and DS tokens across every page.
- **NLA/XBO flyout popup mode**: FlyoutContainer now accepts a `modalDisplay` prop. When
  set to `'popup'`, inventory flyouts render as centered modal dialogs (max-width 720px,
  90vh, rounded corners) instead of slide-in side panels. Same header/body/footer internals —
  only the outer container changes. Threaded through Flyout.jsx → FlyoutContainer.jsx from
  App.jsx `settings.modalDisplay`.
- **Checkout Sign-In Gate flyout mode**: Already built in v0.9.77.0 — now accessible from
  all pages because the Modal Display control is global.
- **Address variety**: Expanded LAST_NAMES from 40 → 100 diverse US surnames. After
  generating the 100-address array, the entire array is shuffled before re-assigning
  sequential IDs (`addr1`, `addr2`, ...). This means the default checkout address (`addr1`)
  gets a random name each session instead of always "Ava [X]".
- **Bug fix: `isMobilePreview` scope**: The `isMobilePreview` variable was defined inside
  an IIFE in App.jsx's JSX but referenced by `<Flyout>` outside that scope, causing a
  `ReferenceError` whenever the flyout was triggered. Hoisted the definition to the App
  component body so all child renders can access it. Pre-existing bug from device preview
  addition, surfaced now that flyout testing exercises the code path.
- **Files touched**: ControlPanel.jsx, FlyoutContainer.jsx, Flyout.jsx, App.jsx,
  addresses.js, index.html, package.json, CHANGELOG.md, DEV-GUIDE.md, USER-GUIDE.md.

---

### v0.9.77.0 — Checkout Sign-In Gate

- **New component: CheckoutSignInGate.jsx** — When a signed-out user clicks CHECKOUT, a modal
  gate intercepts the transition, requiring identification before proceeding. Three-screen state
  machine: initial (email entry + social sign-in) → accountFound (password + guest option) or
  guestConfirm (no account found, editable email, guest checkout). Email is always required —
  there is no way to skip straight to checkout without entering an email or using social sign-in.
- **Social sign-in**: Google and Apple buttons with inline SVG logos (same as SignInModal).
  Simulated 1-second delay, then signed in and navigated to checkout.
- **Email lookup**: Emails containing "new" or "unknown" → guestConfirm screen. All others →
  accountFound screen. Password "wrong" → error; anything else → success.
- **Guest checkout with email**: Guest email captured at the gate flows through `guestEmail`
  state in App.jsx → `handlePlaceOrder` → `orderData.email` → ConfirmationPage receipt line
  and Create Account email field.
- **Business rule: no saved-item restoration**: Signing in from the checkout gate sets auth
  state directly via `handleCheckoutGateComplete` — does NOT call `handleSignIn`, which would
  restore 2-3 saved-for-later items. Prevents surprise cart inflation at checkout.
- **App.jsx wiring**: New `showCheckoutGate` and `guestEmail` state. Modified
  `handleProceedToCheckoutWithCeiling` to check `!isSignedIn` and show gate. New
  `handleCheckoutGateComplete` callback. Modified `handlePlaceOrder` email priority:
  `guestEmail || signedInUser?.email || address-derived fallback`. Cleanup: `setGuestEmail(null)`
  in `handleSignIn` and `handleSignOut`.
- **Dual mode rendering**: Popup (centered modal) and flyout modes, matching SignInModal pattern.
  ScreenID badges: `MODAL-CHECKOUT-GATE`, `MODAL-CHECKOUT-GATE-PASSWORD`, `MODAL-CHECKOUT-GATE-GUEST`.
- **Files touched**: CheckoutSignInGate.jsx (NEW), App.jsx, index.html, package.json,
  ControlPanel.jsx, CHANGELOG.md, DEV-GUIDE.md, USER-GUIDE.md.

---

### v0.9.76.1 — Confirmation page Create Account polish

- **Layout redesign**: Create Account section reworked from bordered card to open 3-column
  layout (message | form fields + CTA | password rules) separated from success column by a
  vertical gray line. Removed card border for cleaner optic alongside the divider.
- **Button alignment**: Print Order Details and Create Account buttons sit at the same
  vertical level. Print button restyled as secondary (white background, gray border, dark
  text) and indented to align with the "Thank you" heading text.
- **Column proportions**: Success column widened to 370px so "Thank you! Your order is all
  set!" fits on one line. Order number and receipt email bumped to `text-base`. Password
  rules stretched to fill full column height with even spacing.
- **Account creation flow**: No longer auto-signs in the user. Success state shows "Your
  account has been created!" with confirmation email note and a "Sign in to your new account →"
  link. The Cols 2-4 area stays visible (Print button doesn't shift).
- **Icon variety**: Replaced gold checkmark with Package icon for order success, and brand
  checkmark with UserPlus icon for account creation — reduces checkmark overload at page top.
- **Copy**: Title changed from "Thanks! Your Order's all set!" to "Thank you! Your order is
  all set!" (proper sentence case, no contraction).
- **Files touched**: ConfirmationPage.jsx, App.jsx, index.html, package.json,
  ControlPanel.jsx, CHANGELOG.md, DEV-GUIDE.md.

---

### v0.9.76.0 — Create Account on Order Confirmation page

- **Create Account section on Confirmation page**: When the user is not signed in, a
  "Create an Account" card renders in a right column alongside the order success header.
  Features a pre-filled email (from the order), editable inline, and a password field with
  real-time validation (5 rules: length, upper+lower, number, special char, no sequences).
  Brand-colored CTA button enables only when all rules pass. Clicking triggers a 600ms
  creating spinner, then a compact "Welcome! Your account is ready" message with brand-colored
  checkmark displays for 2 seconds before propagating sign-in state to the parent (which
  removes the column). When signed in, the right column does not render at all.
- **Wired in App.jsx**: `onCreateAccount` callback sets `isSignedIn` and `signedInUser` in
  global state, so the entire app reflects the signed-in state after account creation.
- **Files touched**: ConfirmationPage.jsx, App.jsx, index.html, package.json, ControlPanel.jsx,
  CHANGELOG.md, CLAUDE.md, DEV-GUIDE.md.

---

### v0.9.75.0 — Business rule enforcement: GC payment restriction + order ceiling

- **Gift card payment restriction**: When a gift card product (eGift or physical) is in the cart,
  gift card cannot be used as payment. The Gift Card toggle button is disabled and grayed out, an
  amber info banner explains the restriction, and the entry auto-switches to Reward Certificate
  mode. Reward certificates remain fully available. Enforced both in UI (disabled button, visual
  indicators) and in logic (`handleApplyGiftCard` guard + `useEffect` auto-switch).
- **$99,999 order ceiling**: Orders exceeding $99,999 are blocked at the cart-to-checkout
  transition. A red error banner with `AlertTriangle` icon appears above the CHECKOUT button,
  displaying a "call customer service" message with phone number. Error auto-clears when cart
  items change (user removes items to get under the ceiling). Handles both item shapes (scenario
  and builder) for accurate subtotal computation.
- **Reference screenshot added**: WS production Order Confirmation page screenshot saved to
  `public/images/reference/ws-order-confirmation-create-account.png` for Create Account feature
  planning.
- **Files touched**: CheckoutPage.jsx, App.jsx, CartPage.jsx, CartOrderSummary.jsx, index.html,
  package.json, ControlPanel.jsx, CHANGELOG.md.

---

### v0.9.74.1 — BUSINESS-RULES.md polish + reward cert format fix

- **BUSINESS-RULES.md full reorganization**: Restructured from 33 flat sections into 8 logical
  parts following the customer journey. Moved Pricing & Promotions (Part IV) after The Shopping
  Cart (Part II) and Product Features (Part III) so readers encounter items and features before
  prices and promos. All section numbers, TOC entries, and internal cross-references updated.
- **Gift wrap pricing added to §13 Pricing & Discounts**: $9.50 per item was missing from the
  pricing table (monogramming $17 was listed but gift wrap wasn't).
- **Reward certificate format fix**: Updated checkout page to show correct placeholder text —
  reward certs are 12-digit numbers with no PIN, gift cards are 16-digit numbers with 8-digit
  PIN. Added format documentation to BUSINESS-RULES.md §6 Special Item Types and §15 Promo
  Codes sections.
- **Files touched**: BUSINESS-RULES.md, CheckoutPage.jsx, App.jsx, index.html, package.json,
  ControlPanel.jsx, CHANGELOG.md.

### v0.9.74.0 — Clearance $.97 pricing + Reward certificates

- **Clearance $.97 pricing**: Clearance items now display prices ending in $.97 per
  WSI business rules. New `toClearancePrice()` helper in pricing.js rounds the discounted
  price to the nearest dollar then subtracts $0.03 (e.g., $249 at 40% off → $149.97).
  Cart builder's clearance attribute auto-enables Final Sale (clearance = always non-returnable).
  CartItemRow shows "Clearance $X.97 each" label instead of generic "Sale".
- **Builder item discount display**: Cart page normalizeItem now computes `salePrice` from
  builder item attributes (onSale, clearance, outlet). Previously builder items showed
  `salePrice: null` so per-item discounts were invisible in the cart — only the totals
  reflected them. Now the red price label and strikethrough original price appear correctly.
- **Reward certificate entry**: Checkout page now supports multiple gift cards AND reward
  certificates (up to 10 combined per order, per WSI business rules). New UI features:
  - Toggle between "Gift Card" and "Reward Certificate" entry types
  - Gift cards require card number + 8-digit PIN; reward certs need just a certificate number
  - Applied cards/certs show in a stacked list with type icon, last four digits, and credit
  - Running count shows "X of 10 applied" with remaining slots
  - Order summary dynamically labels single vs multiple cards in the total
- **Files touched**: pricing.js, configSchema.js, CartPage.jsx, CartItemRow.jsx,
  AttributePanel.jsx, CheckoutPage.jsx, App.jsx, index.html, package.json, ControlPanel.jsx,
  CHANGELOG.md, USER-GUIDE.md, DEV-GUIDE.md.

### v0.9.73.4 — BUSINESS-RULES.md Round 2 expansion (28→33 sections)
- **Round 2 Q&A session**: 30 additional questions covering taxation, gift cards, order
  structure, accounts, fraud, product architecture, and site experience patterns.
- **5 new sections**: §29 Orders & Sub-Orders (structure, communication, post-placement
  modification, checkout performance), §30 Accounts & Authentication (guest checkout, saved
  addresses cross-brand/cross-market, saved payment methods, tokenization constraints),
  §31 Fraud & Security (login screening, order screening, signal correlation), §32 Product
  Architecture (PIPs, SKU structure, Product Configurator, reviews, cross-sell plans),
  §33 Site Experience (cart counter, RAC, mini-cart hover).
- **Expanded existing sections**: §2 Tax (Vertex engine, item-level calculation, Pricing
  Service integration), §8 Inventory (inventory visibility, cache force-refresh on velocity),
  §12 Special Item Types (gift card denominations, eGift $25–$500 range, cross-brand
  tender, can't-buy-with-GC rule, 10 GC+cert limit), §15 Checkout (Express vs Legacy
  flows, guest checkout, email capture A/B test, promo entry location, Trillium AVS +
  Bing Maps autocomplete), §16 Order Confirmation (post-purchase account creation, one
  email per order), §17 Brand (currency USD/CAD), §18 Promo (gift card redemption rules),
  §26 Returns (registry completion discount 15%), §28 Fulfillment (charge-on-ship, auth
  hold renewal, MTO vs backorder, delivery date 95% confidence, White Glove scheduling).
- **Document growth**: 1,138 → 1,457 lines, 28 → 33 sections.
- **TODOs identified**: Confirmation page account creation flow, email-first checkout step.
- **Files touched**: BUSINESS-RULES.md, CLAUDE.md, CHANGELOG.md, App.jsx, index.html,
  package.json, ControlPanel.jsx.

### v0.9.73.3 — Gift Options modal polish + price corrections
- **Gift checkbox sizing**: Increased checkbox size from 16×16 to 18×18px with rounded corners.
  Text bumped from `text-xs` (12px) to `text-[13px]` (13px). Gap between checkbox and label
  increased from `gap-2` to `gap-2.5`. SVG checkmark scaled up to match.
- **Gift checkbox spacing**: Gap between "This is a gift" and "Add gift wrap" increased from
  `mt-2` (8px) to `mt-3.5` (14px) so the two checkboxes don't feel cramped.
- **Gift wrap price correction**: Changed from $6.95 to **$9.50** in GiftOptionsModal to
  match the real WSI gift wrap price (confirmed in business rules Q&A).
- **Personalization price standardization**: All monogram/personalization pricing unified to
  **$17** across the codebase. Fixed inconsistencies where legacy monogram defaults were $12
  or $15 in CartItemRow (line total calc), CartPage (auto-generated data), and MasterCardList
  (demo combos). PersonalizationModal already used $17 — now everything matches.
- **Root cause**: Original gift checkbox styling was carried over from a compact flyout context.
  Personalization price inconsistency was from the legacy monogram system predating the
  PersonalizationModal, which established $17 as the canonical price.
- **Files touched**: GiftOptionsModal.jsx, CartItemRow.jsx, CartPage.jsx, MasterCardList.jsx,
  BUSINESS-RULES.md, App.jsx, index.html, package.json, ControlPanel.jsx.

### v0.9.73.2 — Comprehensive BUSINESS-RULES.md rewrite (60+ new rules)
- **Major BUSINESS-RULES.md expansion** from 23 sections (650 lines) to 28 sections (~850 lines)
  based on a 45-question deep-dive Q&A session covering real WSI business operations.
- **New sections added**: §24 Key Rewards Loyalty Program (Silver/Gold tiers, $10 increments,
  30-day vesting, 99% auto-enrollment), §25 Credit Cards & Financing (CBCC/PLCC, Affirm),
  §26 Returns & Exchanges (30-day standard, 60-day holiday, non-returnable categories),
  §27 Associate & Trade Ordering (40%/20% employee discounts, trade pro tiers),
  §28 Fulfillment & Distribution (shared DCs, 3 fulfillment paths, ship-from-store).
- **Major updates to existing sections**: §1 Pricing (clearance $.97 rule, discount stacking
  with award types, system-applied promos), §3 Shipping (next-day $26/4pm EST, no free
  threshold, heavy item surcharges, Christmas auto-upgrade), §4 Delivery (date calculation
  3-path model, White Glove post-purchase scheduling, holiday deadline rules), §7 Cart
  (99/99/$99,999 limits, 30-day rolling persistence, cart sharing as copy, sets vs eaches),
  §8 Inventory (NLA/BO/XBO definitions with PO criteria, 20-minute reservation timer,
  partial auto-adjustment, alternative selection criteria), §10 Gift (gift wrap $9.50,
  250-char messages, no emojis, no content moderation gap), §11 Personalization (all brands
  except GR, in-house at DCs, 3-5 day turnaround), §14 BOPIS (2-3hr ready SLA, 72hr pickup
  window, curbside retired), §15 Checkout (AVS validation, split payment 2 cards, Apple Pay
  skips checkout, PayPal pre-fills), §17 Brands (separate carts per brand, assortment-driven
  holiday participation, US/Canada separate sites).
- **🏢/🎭 annotations**: Every rule now marked as real WSI business logic (🏢) or
  prototype-only approximation (🎭) for clarity.
- **Files touched**: BUSINESS-RULES.md, App.jsx, index.html, package.json, ControlPanel.jsx.

### v0.9.73.1 — Easter Event preset fix + Reset Cart settings cleanup
- **Easter Event "0 items" fix**: `getPresetItemCountText()` in CartBuilder now handles
  `isHolidayEvent` presets — displays "4–7 items" (matching the runtime generation range)
  instead of falling through to `preset.items.reduce()` on the empty static array.
- **Reset Cart clears preset overrides**: `handleResetCart` in App.jsx now resets
  `holidayMode` and `saleMode` to `false` so they don't bleed into subsequent carts.
  Previously, loading Easter Event → Reset Cart → Quick Cart would keep the Easter
  banner and holiday delivery copy active because those settings were applied by
  `settingsOverride` but never reverted on reset.
- **Root cause**: Holiday Event preset uses `items: []` (resolved at runtime by
  `buildPresetCart`), but `getPresetItemCountText` had no branch for it. And
  `handleResetCart` cleared cart/flyout/modals but not settings applied by preset
  overrides.
- **Files touched**: CartBuilder.jsx, App.jsx, ControlPanel.jsx, index.html, package.json.

### v0.9.73.0 — Holiday polish, Easter images, personalization on checkout
- **Holiday banner redesign**: Tighter padding, warm stone-neutral colors (was sky-blue).
  Container uses `border-stone-300 bg-stone-50/60` instead of sky gradient. Icon circle
  shrunk from 48→36px. Title demoted from `text-[15px] font-bold` to `text-sm font-semibold`.
  Bottom margin increased to `mb-8` for clear separation from delivery group headers.
- **Rejuvenation holiday exclusion**: RJ brand is now excluded from all holiday content —
  the shipping deadline banner (CartPage), holiday delivery date overrides (CartItemRow),
  and holiday urgency prompts. RJ doesn't carry holiday merchandise.
- **Easter image pipeline**: 652 new Easter/Spring product images processed from
  `/Users/shiva/Downloads/easter.zip` (2,414 source → 791 unique catalog shots → 652 new
  after dedup against existing). Distributed across PB (506), PBK (70), MG (27), PBT (25),
  WS (19), WE (6). Total registered images: ~16,440 (up from ~15,788).
- **Personalization on checkout**: CheckoutPage now shows the full personalization details
  box (design name, text, thread color swatch, non-returnable warning) with "Edit Design"
  link that reopens the PersonalizationModal — mirroring CartItemRow treatment. Supports
  both 'current' and 'styled' detailsStyle modes. `normalizeItem()` extended to pass
  through `item.attributes` so personalization data reaches the render.
- **Files touched**: CartPage.jsx, CartItemRow.jsx, CheckoutPage.jsx, App.jsx,
  productImages.js (652 new entries), ControlPanel.jsx, index.html, package.json.

### v0.9.72.0 — Product image audit: 42 key fixes across 8 brand catalogs
- **Full audit and fix pass** of product image key assignments across all 9 brand catalogs.
  42 mismatched, missing, or broken image keys corrected. Green Row was clean (0 fixes).
- **Pottery Barn** (11 fixes): Reassigned stolen keys for beds (Raleigh, Tacoma), dining
  tables (Benchwright, Modern Farmhouse), accent chair (Harlow), lamps (Clift Glass),
  chandelier (Bella Crystal), rugs (Finn, Malika), pillows (Belgian Flax, Faye Textured).
- **Williams-Sonoma** (7 fixes): Fixed sofas (Addison, Barrelback), dining table (La Coupole
  bistro — exact key match found), dinnerware (Pantry Stoneware, Brasserie, Jars Cantine),
  candle (Spiced Chestnut). Jars Cantine was showing Easter Bunny plates.
- **Pottery Barn Teen** (2 fixes): Swapped rug keys — Solid Viscose Rug now shows actual
  solid viscose photo (`pt-rug-188`), Patterned Wool shows ornate pattern (`pt-rug-507`).
- **West Elm** (4 fixes): All office/study items — Branch Task Chair, Mid-Century Smart Desk,
  Nook Desk, Mid-Century File Cabinet remapped to correct office-prefixed keys.
- **Pottery Barn Kids** (7 fixes): 4 suffix issues on baby blankets (trailing `-1`/`-2` on
  keys that only exist without suffix), 1 suffix correction (thumbie set `-1` → `-2`),
  2 missing keys remapped (Mackenzie backpack, Jet Set duffle → closest available).
- **Rejuvenation** (1 fix): Schoolhouse Writing Desk key didn't exist — remapped to
  `office-channing-writing-desk-xx` (closest available writing desk).
- **Dormify** (5 fixes): Removed `image` property from all 5 physical gift card entries —
  Dormify doesn't offer physical gift cards, so no image should render.
- **Mark & Graham** (5 fixes): 2 pillow entries remapped to bespoke embroidered keys,
  3 candle entries remapped (Monogrammed candle → ruffle candle, Signature → celebration).
- **Root cause**: Original catalog products were assigned image keys during bulk creation
  that rightfully belong to newer products added later, or keys with suffix variants that
  don't exist in the registry.
- **Files touched**: pottery-barn.js, williams-sonoma.js, pottery-barn-teen.js, west-elm.js,
  pottery-barn-kids.js, rejuvenation.js, dormify.js, mark-and-graham.js.

### v0.9.71.0 — Checkout flow polish: celebration, progress, trust, totals, confirmation parity
- **Confirmation celebration**: Order confirmation now opens with an animated gold checkmark
  circle (warm gold gradient matching Gold Member badge) that scales in with bounce, followed
  by a staggered cascade of text elements fading up. Order number styled as an inline badge.
  Two new CSS keyframes: `confirmationCheck` (0.6s bounce-scale) and `fadeSlideUp` (0.4s).
- **Checkout progress indicator**: Three-step breadcrumb (Cart / Checkout / Confirm) appears
  below the checkout header and on the confirmation page. Circles use brand.uiColor, completed
  steps show white check icons, connecting lines switch from solid (done) to dashed (future).
- **Trust signals**: Payment section now shows "Your payment information is encrypted and
  secure" below the payment logos. Below the Place Order button: a centered trio of
  micro-badges (Secure / Protected / Privacy) with Lock, ShieldCheck, and Eye icons.
- **Order totals icons**: Subtotal, shipping, discounts, and savings lines now show small
  Lucide icons (Package, Truck, Tag) across CartOrderSummary, CheckoutPage, and
  ConfirmationPage. Creates visual rhythm matching the delivery group icon vocabulary.
- **Confirmation parity**: Confirmation page payment section now shows credit card art
  thumbnail (72px, tilted) matching checkout. Section headers ("Shipping Order Details",
  "Payment & Billing") get brand-colored left-border accents matching delivery group style.
- **Green removal**: Fixed green-700 "FREE" shipping text on both CartOrderSummary and
  ConfirmationPage — now uses gray-900 (no green on site per BUSINESS-RULES.md).
- **Files touched**: index.css, CheckoutPage.jsx, ConfirmationPage.jsx, CartOrderSummary.jsx,
  ControlPanel.jsx, App.jsx, index.html, package.json.

### v0.9.70.0 — Visual polish: tangible UI elements across checkout
- **Delivery group icons + accent bars**: All 9 delivery types (Ship to Home, White Glove,
  BOPIS, Perishable, etc.) now render their Lucide icon + colored left-border accent from
  DELIVERY_GROUP_TYPES metadata. Sublabel text (e.g., "In-Home Assembly & Placement") shows
  below the heading. Applied to DeliveryGroup.jsx (cart), CheckoutPage, and ConfirmationPage.
- **Gift card SVG art**: New `generateGiftCardSVG()` in productSvg.js creates branded gift
  card art for physical (ribbon motif, denomination) and eGift (envelope motif) cards. Replaces
  plain Lucide icon fallbacks in CartItemRow. GiftCardModal now shows a gift card preview at top.
- **Protection plan shield badge**: The Allstate protection plan section in CartItemRow now has
  a `ShieldCheck` icon that fills with brand color when checked, wrapped in a subtle card background.
- **Rewards tier badge + Join CTA**: "Gold Member" on co-branded Visa is now a warm gold gradient
  badge with Crown icon. Non-Key Rewards cards (MC, Amex) show a "Join Key Rewards" upsell nudge
  instead. Business rule: co-branded Visa = Gold Member; others don't earn rewards.
- **Promo code ticket**: New `generatePromoTicketSVG()` creates a perforated coupon/ticket shape
  with scalloped edge, brand-colored stripe, code in monospace, and discount label. Replaces
  the flat pill when a promo is applied on checkout.
- **Shipping address label (removed)**: The `generateShippingLabelSVG()` was initially added
  but removed because the miniature mailing label reads as a credit card or ID at small sizes,
  creating confusion rather than clarity. Address section remains plain text.
- **Files touched**: productSvg.js (2 new SVG generators), DeliveryGroup.jsx, CartItemRow.jsx,
  CheckoutPage.jsx, ConfirmationPage.jsx, GiftCardModal.jsx, ControlPanel.jsx.

### v0.9.69.0 — Credit card art on checkout + payment modal
- **Card art on checkout**: The "Paying With" heading in the payment section now shows a
  miniature credit card thumbnail (~88px, tilted -3deg) to the left of the text. The card
  art adapts per network: the Visa co-brand uses the active brand's primaryColor, Mastercard
  shows its classic overlapping circles in charcoal, and Amex renders a rich blue-to-navy
  gradient with "AMERICAN EXPRESS" wordmark.
- **Dynamic payment heading**: The heading, tier badge ("Gold Member"), and rewards copy
  now update when a different card is selected via the payment modal. Previously hardcoded
  to the Visa card.
- **Payment modal card art**: Each saved card row in PaymentMethodModal now includes a small
  (56px, tilted -2deg) card art thumbnail. Cards are visually distinct at a glance.
- **generateCreditCardSVG enhanced**: New signature supports `network` (visa/mastercard/amex),
  `last4`, and `expiry` params. Unique SVG gradient IDs via counter prevent conflicts when
  multiple cards render on the same page.
- **Files touched**: productSvg.js, CheckoutPage.jsx, PaymentMethodModal.jsx, App.jsx,
  ControlPanel.jsx.

### v0.9.68.1 — Allstate protection plan eligibility fix
- **Business rule update**: Protection plans are now offered for eligible item categories
  regardless of delivery type — both White Glove AND Ship to Home items qualify. Previously
  plans were restricted to White Glove items only.
- **Eligibility logic**: Replaced the `isWhiteGlove && !isSpecialItem` check with a proper
  category-based lookup: builder items use `attributes.warrantyEligible`; scenario items are
  checked against `WARRANTY_ELIGIBLE_TYPES` built from itemTypes.js.
- **Item type fixes**: `lamp` and `rug` now correctly marked `warrantyEligible: true` in
  itemTypes.js (were `false`).
- **MasterCardList**: Added "Ship to Home + Protection" combo for warranty-eligible non-WG
  items. Updated existing WG combos to include `warrantyEligible` attribute.
- **Files touched**: CartItemRow.jsx, itemTypes.js, MasterCardList.jsx, BUSINESS-RULES.md,
  CLAUDE.md.

### v0.9.68.0 — Delivery consolidation (2-week rule)
- **Business rule**: When Ship to Home or White Glove items have delivery windows starting
  within 2 weeks of each other, they are now consolidated into a single delivery group with
  the widest date range (earliest start, latest end). This reduces visual clutter by merging
  near-overlapping shipments into one group.
- **Implementation**: Added `parseDeliveryDates()`, `formatDeliveryWindow()`, and
  `consolidateDeliveryWindows()` to CartPage.jsx, CheckoutPage.jsx, and ConfirmationPage.jsx.
  Each applies consolidation after grouping by delivery type but before rendering.
- **Scope**: Only applies to `shipToHome` and `whiteGlove` delivery types. Perishable, BOPIS,
  gift card, and free swatch groups are left as-is.
- **Documentation**: Rule documented in BUSINESS-RULES.md §4.
- **Files touched**: CartPage.jsx, CheckoutPage.jsx, ConfirmationPage.jsx, BUSINESS-RULES.md.

### v0.9.67.0 — Item-aware Gift Options modal
- **GiftOptionsModal rewrite**: Completely rebuilt the Gift Options modal to be cart-aware.
  Previously a generic form with no item context; now shows every gift-eligible item with a
  60×60 product thumbnail, "This is a gift" checkbox (synced with cart state via onToggleGift),
  and a per-item gift wrap toggle ($6.95) that appears only when the item is marked as a gift.
- **Ineligible items note**: Items that can't be gifts (gift cards, swatches, donations, White
  Glove furniture) are filtered out and summarized in a subtle note: "X items not eligible for
  gift options (gift card, furniture delivery, etc.)".
- **Summary footer**: Live summary line shows count of gift-marked items and total gift wrap
  cost, updating as checkboxes are toggled.
- **Props wiring**: App.jsx now passes `cartItems`, `brand`, and `onToggleGift` to the modal,
  enabling real-time sync between the modal and cart state. The old `giftWrapStyle` setting prop
  was removed (replaced by per-item wrap toggles).
- **Files touched**: GiftOptionsModal.jsx (full rewrite), App.jsx (prop wiring).

### v0.9.66.0 — Mobile responsiveness
- **Responsive layouts**: The app no longer breaks on narrow viewports. While built desktop-first
  as a presentation tool, all key pages now degrade gracefully on phones and tablets.
- **CartItemRow**: Product images scale responsively (120px → 180px → 250px at sm/md breakpoints)
  instead of hardcoded 250px. Flex gap tightens on mobile (gap-3 → gap-5).
- **CartPage**: Heading scales (text-2xl → text-[32px]), gap tightens (gap-6 → gap-10).
- **CartOrderSummary**: Sidebar only sticks on desktop (`md:sticky md:top-8`), flows naturally
  on mobile single-column layout.
- **CheckoutPage**: Item images scale (100px → 180px → 250px), sidebar sticky only on desktop
  (`md:sticky md:top-20`), flex gap tightens on mobile.
- **Masthead**: Search bar shrinks on mobile (max-w-[140px] → max-w-xs), logo constrained to
  200px on narrow screens to prevent overflow.
- **SiteFooter**: Grid goes from 1-column on mobile → 2-col sm → 3-col md → 5-col lg.
- **ProductCarousel**: Card widths scale (160px → 200px → 240px) with matching image heights.
- **UtilityBar + PrimaryNav**: Hidden on real mobile viewports (`hidden md:block`) — these are
  desktop-only chrome. Category nav scrolls horizontally.
- **Global overflow fix**: Root App wrapper gets `overflow-x-hidden` to prevent any child from
  causing horizontal page scroll on narrow viewports.
- **Files touched**: App.jsx, CartItemRow.jsx, CartPage.jsx, CartOrderSummary.jsx,
  CheckoutPage.jsx, Masthead.jsx, SiteFooter.jsx, ProductCarousel.jsx, UtilityBar.jsx,
  PrimaryNav.jsx.

### v0.9.65.3 — Rename to "A Warm Welcome to Check Out" + monolith cleanup
- **Rename**: App identity changed from "Checkout Prototype" to "A Warm Welcome to Check Out"
  across the Control Panel header, browser tab title, onboarding modal, and App.jsx header.
- **Monolith removal**: Deleted `checkout-prototype-fixed.html` (the original ~5000-line
  single-file HTML) and the entire `archive/` folder (HANDOFF-GUIDE, DELIVERY-PLAN,
  MIGRATION-AUDIT — all migration-era docs that no longer serve a purpose).
- **Comment cleanup**: Removed ~50 "matches monolith" / "extracted from monolith" / monolith
  line-number references across 28 source files. Comments now describe what the code does,
  not where it came from. Files touched: CheckoutPage, all checkout modals, Flyout system,
  FlyoutContainer, ProductCard, brands.js, ds.js, useFlyoutState, useFlyoutLogic, onboarding
  components, ScreenID, easter eggs, CartItemRow, index.css, productImages, alternatives,
  emptyCartData, pineappleSvg, partyBlowerAudio, onboardingSteps.
- **Doc cleanup**: Removed monolith framing from CLAUDE.md (deleted "Two versions exist" and
  entire Legacy Context section), DEV-GUIDE.md, IMAGE-TRACKER.md. CHANGELOG historical
  entries left intact — that's history.

### v0.9.65.2 — Multi-ship checkout + nationwide addresses + AK/HI surcharge
- **Feature**: When items are assigned to 2+ different shipping addresses via the MultiShipPanel,
  the checkout page now visually differentiates them. The "Delivering to" card changes to
  "Shipping to Multiple Addresses" with a compact list of each destination (name + city/state +
  item count). Cart items re-grouped by address first ("SHIPMENT 1 OF N"), then by delivery type
  within each shipment. Brand-colored separators divide shipment sections. Reverts to normal
  single-address view when all items go to one address.
- **Hierarchy**: Multi-ship shipment headers use a 3-tier typographic system — recipient name +
  address on one compact line (semibold, text-sm), delivery type as an uppercase tracking label
  (text-sm bold, gray-700), and estimated delivery date as the dominant element (text-base bold,
  gray-900). Delivery dates are intentionally the largest/boldest text since that's what users
  scan for; the name is just verification context.
- **Feature**: Address book now covers all 50 US states + DC (previously only 5 CA cities).
  68 cities total — CA/TX/NY/FL get 3-5 cities, 10 medium states get 2, rest get 1. Phone
  numbers use real area codes per city. First 26 addresses still seeded A-Z by first name.
- **Feature**: Alaska and Hawaii addresses incur a $25 long-distance shipping surcharge,
  displayed as a separate line in the order summary ("Alaska Surcharge" / "Hawaii Surcharge").
  Applied on both checkout and confirmation pages. Documented as business rule §3.
- **Polish**: "Start Here" button text updated to "Start Here → Build Cart → Checkout" to
  clarify the full workflow path.
- **Architecture**: New `groupCartItemsByAddress()` utility, extracted `renderDeliveryGroup()`
  inner function with `nested` flag for style differentiation. App.jsx passes `itemAddressMap`
  and `addresses` props to CheckoutPage.
- **Rename**: "Elegance" styling mode renamed to "Warm Welcome" throughout. Code value changed
  from `'elegance'` to `'warmWelcome'`, DS sub-object changed from `DS.elegance` to
  `DS.warmWelcome`. UI label in Control Panel updated. All documentation references updated.
- **Files**: App.jsx, CheckoutPage.jsx, ConfirmationPage.jsx, ControlPanel.jsx, addresses.js,
  BUSINESS-RULES.md

### v0.9.65.1 — Friendlier signed-in welcome message
- **Copy**: Signed-in cart banner changed from "Welcome back, {name}! You're earning rewards
  and saving your information for faster checkout." to "Hi, {name}! Your rewards are ready
  and your saved info is on file for easy checkout." — shorter, warmer, less robotic.
- **Files**: SignInBanner.jsx

### v0.9.65.0 — Site-facing holiday/sale icons: emojis → SVG line icons
- **Redesign**: Replaced emojis with clean single-line SVG icons on all site-facing holiday and
  sale UI (banners on the cart page). Each of the 11 US retail holidays now has a distinct
  Lucide icon: New Year's (PartyPopper), Valentine's (Heart), Easter (custom hatching chick),
  Mother's Day (Flower2), Memorial Day (Flag), Father's Day (Gift), 4th of July (Sparkles),
  Labor Day (Hammer), Halloween (Ghost), Thanksgiving (Wheat), Christmas (TreePine).
  Sale banner uses Percent icon (unchanged). Holiday banner badge bumped to 48px (`w-12 h-12`)
  with 26px icon for better detail visibility; Sale badge matched at 48px with 24px icon.
- **Architecture**: `US_HOLIDAYS` array now has both `emoji` (for Cart Builder) and `icon`
  (for site-facing UI) fields. `HOLIDAY_ICONS` lookup map in CartPage.jsx resolves icon strings
  to Lucide React components. Easter uses a custom `HatchingChick` inline SVG (chick head with
  eye + beak peeking out of a zigzag-cracked eggshell). Cart Builder (dev tool) retains emojis
  — they look great in that context and are not site-facing.
- **Files**: roomPresets.js (added icon field alongside emoji), CartPage.jsx (HatchingChick SVG
  + HOLIDAY_ICONS map + larger badge sizes), CartBuilder.jsx (reverted to emoji rendering)

### v0.9.64.4 — Larger banner icon badges
- **Polish**: Increased Sale and Holiday banner icon badges from 32px (`w-8 h-8`) to 40px
  (`w-10 h-10`) for better visual presence. Sale badge Percent icon bumped from 16→20px,
  Holiday badge emoji from `text-lg` → `text-2xl`. Body text padding and gap adjusted to
  match the larger badges (`pl-[54px]`, `gap-3.5`). Added `shrink-0` to prevent flex squish.
- **Files**: CartPage.jsx (badge sizes, padding, gap)

### v0.9.64.3 — Dynamic holiday dates on delivery lines
- **Fix**: CartItemRow delivery lines in Holiday Mode were hardcoded to "Order by Dec. 18 for
  delivery by Christmas" regardless of which holiday was active. Now uses `getNextHoliday()`
  to dynamically compute the deadline date (holiday - 7 days) and show the actual holiday name
  (e.g., "Order by Mar 29 for delivery by Easter"). Matches the Holiday Mode banner above.
- **Files**: CartItemRow.jsx (import getNextHoliday, dynamic delivery headline)

### v0.9.64.2 — No-green rule: Holiday banner fix + BUSINESS-RULES documentation
- **Fix**: Holiday banner changed from emerald (green) to sky (blue). Green is not part of
  any WSI brand palette and reads as off-brand on any site-facing UI.
- **Rule**: Added "No Green on the Site" as BUSINESS-RULES.md §23 and CLAUDE.md coding rule.
  Green (`green-*`, `emerald-*`, `lime-*`, `teal-*`) must never appear in any customer-visible
  element. The only exception is the "Build a Cart" button in the Control Panel (dev tool).
  Alternatives: sky/blue for informational, amber for promotional, warm neutrals for success.
- **Note**: Pre-existing green usages remain in ConfirmationToasts, CheckoutPage (promo
  success, Secure Checkout lock), CartOrderSummary, CartItemRow (teal gift card icon),
  AttributePanel, and SignInModal — flagged for future cleanup.
- **Files**: CartPage.jsx (emerald→sky), BUSINESS-RULES.md (§23), CLAUDE.md (coding rule)

### v0.9.64.1 — Sale + Holiday banner redesign: defeat banner blindness
- **Redesign**: Sale Mode banner completely restyled to defeat banner blindness. Previous
  design (white bg, thin 3px top border, 14px icon) was indistinguishable from other cart
  cards. New design uses a warm amber-50 gradient background, 4px left accent border in
  amber-500, a circular icon badge with the Percent icon, bold 15px headline, and the
  promo code in a small amber pill badge. Instantly visible without being garish.
- **Redesign**: Holiday Mode banner restyled with the same accent treatment — emerald-50
  gradient background, 4px left emerald accent border, and the holiday emoji in a circular
  badge. Now dynamically themed per the next upcoming US holiday via getNextHoliday(): shows
  the actual holiday name (e.g., "Easter Shipping Deadlines"), emoji, and computed shipping
  deadline dates (standard = holiday - 7 days, express = holiday - 4 days). A small Clock
  icon + urgency line in emerald replaces the old brand-colored text.
- **Root cause**: Both banners were `bg-white` with only a thin brand-colored top border and
  14px icons — visually identical to regular cart cards. The tinted backgrounds, left accent
  borders, circular icon badges, and gradient fade create immediate visual separation.
- **Files**: CartPage.jsx (banner markup + getNextHoliday import)

### v0.9.64.0 — Quick Carts: Sale Event + Holiday Event presets with auto-settings
- **Feature**: Two new smart presets in the Cart Builder: **Sale Event** and **Holiday Event**.
  Sale Event populates the cart with a mix of sale and regular-price items (20–35% discounts)
  and automatically activates Sale Mode. Holiday Event detects the next upcoming US retail
  holiday (from an 11-holiday calendar), dynamically themes the cart with seasonal items,
  and auto-activates Holiday Mode. Both presets use a new `settingsOverride` mechanism that
  toggles app settings on selection and reverts them on deselection.
- **Feature**: US Retail Holiday Calendar built into roomPresets.js — 11 holidays from
  New Year's through Christmas, including variable-date holidays (Easter via Computus,
  Mother's/Father's Day, Memorial/Labor Day, Thanksgiving). `getNextHoliday()` returns
  the next upcoming holiday with name, emoji, and date. Holiday Event preset card dynamically
  shows the holiday name and emoji (e.g., "Easter Event 🐣" in March/April).
- **Reorganization**: Gift Card and eGift Card presets moved from Events to Quick Carts.
  Section renamed from "Quick Builds" to "Quick Carts" (7 presets). Events reduced from
  10 to 8 presets. Total preset count: 31 across 4 sections.
- **Fix**: "Start Here — Build a Cart" button reverted to green (#16a34a) for all brands.
  As a dev control panel element, brand-colored styling was unnecessary and less visible.
- **Wiring**: CartBuilder now accepts `onSettingChange` prop (passed from App.jsx) to
  apply/revert `settingsOverride` values when selecting/deselecting presets with mode toggles.
- **Files**: roomPresets.js (holiday calendar, 2 new presets, PRESET_SECTIONS reorg, sale
  pricing in buildPresetCart), CartBuilder.jsx (settingsOverride wiring, dynamic holiday
  label/emoji, getNextHoliday import), App.jsx (onSettingChange prop), ControlPanel.jsx
  (green button revert, version bump)

### v0.9.63.1 — Eliminate all legacy monolith images from product image registry
- **Migration**: Replaced all 63 legacy monolith/scenario image references in productImages.js
  with real brand product photos. This includes 13 primary scenario keys (rug1–rug3, table,
  chair, chairs, duvet, blanket, basket, planters, runner), 5 cart builder hero shots
  (diningTable, bedFrame, dresser, accentChair, lamp, chandelier, rug, throwBlanket,
  bathTowelSet, planter), and 40 flyout alternative keys (rug-alt1 through runner-alt4).
- **Fix**: `bathTowelSet` hero shot was pointing to `blanket.jpg` — now correctly uses
  WS solid ribbed towel. `Bedding` category tile was using a bed frame image — now uses
  WE chandler duvet. `Dorm` category tile was using a generic bed frame — now uses
  PBT scallop border duvet.
- **Cleanup**: Removed `BASE` (scenario/) and `CAT` (category/) path constants from
  productImages.js — no longer referenced. All ~15,788 registry entries now point to
  real brand product photos across WS, PB, WE, PT, PK, MG, RJ, GR, and office folders.
- **Files**: productImages.js (63 path redirects + constant removal), emptyCartData.js
  (CATEGORY_IMAGE_MAP Bedding + Dorm corrections)

### v0.9.63.0 — Registry address switching, flyout width slider, promo bar redesign
- **Feature**: Registry address switching on checkout. When registry items are in the cart,
  the registrant's address is pinned at the top of the address book (both modal and flyout)
  with a gift SVG icon. Users can switch between the registrant and any saved address; the
  privacy message and "Delivering to" header update accordingly. New `isShippingToRegistrant`
  state in App.jsx drives the toggle, with `addressesWithRegistrant` and `handleSelectAddress`
  wired to AddressBookModal, Flyout, and MultiShipPanel.
- **Feature**: Flyout Width control changed from 3 discrete buttons (28/35/50%) to a
  continuous slider (25–50%, default 28%). New `SliderRow` component in ControlPanel. Moved
  from "NLA / XBO Flyout" section to "General Layout" and renamed from "Desktop Width" to
  "Flyout Width". Now controls ALL flyout panels: NLA/XBO, MultiShip, SMS, address/payment
  flyouts, and SignInModal.
- **Redesign**: Promo code success bar completely reworked — all green removed. Standard
  modes use warm neutral (`bg-gray-50 / text-gray-800`). Warm Welcome mode uses stone tones
  with a 2px left accent line (`border-l-stone-400 bg-stone-50`) for an editorial, high-end
  feel. Order summary sidebar also purged of green: promo, free shipping, and gift card
  lines now use `text-gray-700` (or `text-stone-700` in Warm Welcome).
- **Redesign**: MultiShipPanel item cards rethought — 80×80 images (down from 120), product
  name + qty on one line, "Ship to:" label above the dropdown, white cards with subtle
  border. Fixed bug where all cart-builder items shared the same address (used `item.itemNum`
  which is undefined for builder items; now uses `item.itemNum || item.id`). Also fixed $NaN
  in shipping summary (builder items use `basePrice`/`quantity` not `price`/`qty`).
- **Polish**: Registry ribbon badge color changed from pink (#e8637e) to lilac (#9B7EB4)
  to match the PB Lilac link color palette. "Lilac" renamed to "Lilac" in Control Panel UI.
- **Polish**: "Build Cart" button renamed to "Start Here — Build a Cart", now uses brand
  color instead of hardcoded green. Cart-loaded indicator also neutralized from green to gray.
- **Polish**: Gift SVG icon appears before registrant name in checkout "Delivering to"
  heading, address book entries (rows + tiles + flyout), and MultiShip shipping summary.

### v0.9.62.0 — Warm Welcome Mode, SVG cleanup, credit card promo on checkout
- **Feature**: Added "Warm Welcome" as a 3rd option in General Layout > Styling Mode toggle
  (previously "V2 Styling" binary switch). Warm Welcome branches from Current Design's flat/sharp
  aesthetic and adds warmth: softer card borders (`border-gray-100`), warm summary panel
  (`bg-gray-50` + `shadow-sm`), lighter heading weights (`font-medium tracking-tight`),
  generous spacing (`space-y-8`, `gap-10`, `p-7`), white page background so the tinted
  summary panel has contrast. No rounded corners — designed, not "modern."
- **Warm Welcome polish**: Summary panel gets subtle shadow for depth, softer border, and
  roomier line-item spacing (`space-y-4`). Total row divider is slightly heavier
  (`border-gray-300`) for clear visual separation. Content cards use `border-gray-100`.
- **Architecture**: `createDS(v2)` → `createDS(mode)` where mode is `'currentDesign' | 'v2' | 'warmWelcome'`.
  Backward-compatible boolean shim preserved. New `DS.warmWelcome` sub-object provides warm
  polish tokens that are always present but only active in Warm Welcome mode. New `DS.page.bgColor`
  token controls page background color (white in Warm Welcome, `#f9fafb` otherwise).
- **Setting renamed**: `useV2Styling` (boolean) → `stylingMode` (string enum). Control Panel
  now shows a 3-button ToggleRow instead of a binary SwitchRow.
- **Feature**: Credit card promo banner ("Earn 10% back in rewards") added to checkout
  Order Summary sidebar, matching the cart page version. Both cart and checkout banners
  now show the dynamic dollar value (e.g., "10% ($76) back") based on cart subtotal.
- **Refactor**: `generateProductSVG` renamed to `getProductImageHtml` across all 11 files.
  The function now returns an `<img>` tag 100% of the time in practice — every product has
  real photos. The ~250 lines of keyword-matched SVG fallback shapes (rugs, chairs, tables,
  cookware, etc.) have been removed; only a minimal gray "No image" placeholder remains as
  a dev-time safety net. File went from 683 → 459 lines.
- **Fix**: Three image key leaks fixed — CheckoutPage `normalizeItem()` was missing
  `item.image` prefix, AlternativesPanel never passed `imageKey` to the image function,
  and ConfirmationPage recommendations used `itemTypeId` instead of `rec.image`.
- **Checkout**: Section headings use `DS.text.heading`, header padding / column gap /
  section spacing are all DS-aware. Confirmation page now uses DS tokens throughout.
- Files changed: `ds.js`, `productSvg.js`, `App.jsx`, `ControlPanel.jsx`, `CheckoutPage.jsx`,
  `ConfirmationPage.jsx`, `CartOrderSummary.jsx`, `CartItemRow.jsx`, `CartPage.jsx`,
  `AlternativesPanel.jsx`, `ProductCard.jsx`, `MultiShipPanel.jsx`, `StorePickerFlyout.jsx`,
  `ProductCarousel.jsx`, `productImages.js`

---

### v0.9.61.5 — Multi-ship gated by Holiday Mode, real images in MultiShipPanel
- **Feature**: "Ship to Multiple Addresses" link on the checkout page is now only visible
  when **Holiday Mode** is on (when customers are more likely to ship gifts to multiple
  people). When Holiday Mode is off, the same link lives inside the **Change Address**
  modal footer — always accessible but not cluttering the default checkout view.
- **Feature**: Holiday Mode toggle added to the checkout page's General Layout section
  in the Control Panel, so it can be toggled without navigating back to the cart page.
- **Fix**: MultiShipPanel product thumbnails were showing SVG placeholders instead of real
  product photos. Now falls back to `item.itemTypeId` for builder items that lack an
  explicit `image` field, matching how CartPage's `normalizeItem()` resolves image keys.
- **Polish**: Gift Options button and Ship to Multiple Addresses link now have proper
  spacing (`mt-3`) between them when both are visible.
- Files changed: `CheckoutPage.jsx`, `AddressBookModal.jsx`, `MultiShipPanel.jsx`,
  `ControlPanel.jsx`, `App.jsx`

---

### v0.9.61.4 — Registry privacy: plain text instead of styled banner
- **Polish**: Simplified the registry address privacy notice on checkout. Removed the
  ShieldCheck icon and gray banner styling — the privacy message now appears as plain
  `text-gray-700` text in place of the street address, matching the address line styling.
  No icon, no border, no background — just clean inline text.
- Files changed: `CheckoutPage.jsx`

---

### v0.9.61.3 — Registry address privacy: hide registrant address on checkout
- **Fix**: When registry items are in the cart, the checkout Delivery Address card was
  showing the registrant's full street address alongside a banner saying "Address hidden
  for privacy" — contradictory. Now the street address is **completely hidden** for registry
  orders. Heading shows "Delivering to [Registrant Name]" (e.g. "Emily & James") instead
  of the shipping address contact name.
- **Polish**: Fixed cramped spacing between the registry privacy banner and the Gift Options
  button below it (replaced `mt-4` with `mb-4` for proper breathing room).
- Updated BUSINESS-RULES.md with the registry address privacy rule.
- Files changed: `CheckoutPage.jsx`, `BUSINESS-RULES.md`

---

### v0.9.61.2 — Express Checkout toggle (default off), urgency badges always on
- **Fix**: The previous version (v0.9.61.1) mistakenly toggled urgency badges instead of the
  express checkout buttons. This version corrects that: urgency badges are always on (as
  originally shipped in v0.9.61.0), and the Apple Pay + PayPal express checkout buttons in
  the order summary sidebar are now gated by a new **Express Checkout** toggle in Control
  Panel → General Layout. Default is **off**.
- Removed `urgencyBadges` setting; reverted normalizeItem to always generate lowStock and
  socialProof badges. Added `expressCheckout` setting threaded through App → CheckoutPage.
- Files changed: `App.jsx`, `CartPage.jsx`, `CheckoutPage.jsx`, `ControlPanel.jsx`

---

### v0.9.61.0 — Exec demo features: promo codes, urgency badges, express checkout, error states

Four new features that make the prototype feel production-ready for exec presentations:

- **Feature: Working promo codes** — The checkout promo code section now accepts real codes
  and applies discounts to the order total. Six discount codes: `SAVE10` (10% off), `SAVE20`
  (20% off), `WELCOME15` (15% off), `SHIP4FREE` (free shipping), `TAKE25` ($25 off), `VIP50`
  ($50 off). Applied promo shows as a green success pill with the discount amount. Invalid
  codes show an error message. Gift card redemption also works (simulated balance $50–$500).
  Promo and gift card discounts appear as line items in the order summary.

- **Feature: "Only X left" urgency badges** — Auto-generated low stock warnings appear on
  cart items (every 4th item, excluding specials like donations/swatches/gift cards). Messages
  like "Only 2 left — order soon" and "Only 1 left!" render in red above the delivery bar,
  matching the existing `lowStock` attribute pattern. Applied to both scenario and builder items.

- **Feature: Express checkout on checkout page** — Apple Pay and PayPal buttons now appear
  in the checkout sidebar order summary, below the "Place Your Order" button. Matches the
  existing cart page express checkout layout (which already had Apple Pay + PayPal).

- **Feature: Checkout error states** — Place Order now runs through a 1.5s simulated processing
  delay with a spinner before completing. Error demo triggers via promo codes: `DECLINE` shows
  a red "Payment Failed" banner, `BADADDR` shows an amber "Address Verification Failed" banner.
  Errors are dismissible and auto-clear. Demonstrates realistic error handling UX.

- Files changed: `CheckoutPage.jsx`, `CartPage.jsx`

---

### v0.9.60.3 — BUSINESS-RULES.md — comprehensive business rules catalog
- **Docs**: Created `BUSINESS-RULES.md` enumerating every business rule, constraint, and
  data-driven behavior in the prototype. Organized into 19 categories: pricing, tax, shipping
  rate tables, delivery routing, item eligibility, protection plans, cart operations, NLA/XBO
  flyout, gift registry, personalization, special item types, CYODD, BOPIS, checkout, order
  confirmation, brand-specific rules, promo modes, and page transitions.
- Updated `CLAUDE.md` to reference `BUSINESS-RULES.md` in project structure and Files to Read First.
- Files changed: `BUSINESS-RULES.md` (new), `CLAUDE.md`

---

### v0.9.60.2 — Fix TDZ crash on deployed site (navigateToPage ordering)
- **Hotfix**: Production site crashed with `ReferenceError: can't access lexical declaration 'Qa'
  before initialization`. Root cause: `handleLoadCart` (defined early in the component) referenced
  `navigateToPage` in its `useCallback` dependency array, but `navigateToPage` was a `const`
  declared later — triggering a Temporal Dead Zone error at runtime.
- **Fix**: Moved the `navigateToPage` callback and its transition `useEffect` to BEFORE the Cart
  Builder handlers section, so all downstream handlers can safely reference it. Added a comment
  warning about the ordering requirement.
- Files changed: `src/App.jsx`

---

### v0.9.60.1 — Currency commas, registry banner, confirmation card hierarchy
- **Fix**: ConfirmationPage `formatCurrency` was missing comma grouping — `$1999.00` now
  displays as `$1,999.00`. All other pages already had commas; this was the only holdout.
- **Fix**: Registry privacy banner on CheckoutPage used jarring purple (`bg-purple-50`,
  `border-purple-200`, `text-purple-800`). Changed to neutral gray (`bg-gray-50`,
  `border-gray-200`, `text-gray-600`) with slightly more top margin.
- **Fix**: ConfirmationItemCard hierarchy was inverted — delivery dates (the most important
  info on a confirmation) were buried at the bottom below a divider. Moved the estimated
  delivery date to the TOP of each card as a bold `text-xl` header with its own bordered
  section, above the image + item details. Delivery method label stays with the item info.
- Files changed: `ConfirmationPage.jsx`, `CheckoutPage.jsx`

---

### v0.9.60.0 — Smooth page transitions (Cart ↔ Checkout ↔ Confirmation)
- **Feature**: Added two-phase fade transitions when navigating between pages. Old page fades
  out (150ms), new page fades in with subtle 8px upward slide (250ms). Total: 400ms. Makes the
  prototype feel like a production app instead of a wireframe.
- New `navigateToPage()` helper centralizes all user-initiated page changes with the transition
  state machine. Resets and auto-redirects (empty cart guard, cart reset) remain instant.
- Added `deviceFrameRef` to reset scroll position inside the mobile/tablet device preview frame
  on page transitions — fixes a pre-existing bug where `window.scrollTo(0,0)` didn't scroll the
  device preview container.
- Files changed: `src/App.jsx`, `src/styles/index.css`

---

### v0.9.59.5 — Larger product images on Order Confirmation page
- **Fix**: ConfirmationItemCard product images were 120×120px — far smaller than the 250×250
  (PB: 250×225) standard used on the Cart and Checkout pages. Increased to match: 250×250
  desktop (PB: 250×225), 100×100 mobile preview. Also widened card padding (p-4 → p-5) and
  image-to-details gap (gap-4 → gap-6) to match CheckoutPage item layout.

---

### v0.9.59.4 — Print Order Details button uses brand color
- **Fix**: The "Print Order Details" button on the Order Confirmation page was hardcoded to
  `#c41230` (red). Now uses `brand.primaryColor` to match CHECKOUT / PLACE YOUR ORDER buttons
  across the entire flow: Cart → Checkout → Confirmation.

---

### v0.9.59.3 — Show bottom Place Order button on desktop
- **Fix**: The "PLACE YOUR ORDER" button at the bottom of the checkout left column was hidden
  on desktop (`md:hidden`) — only visible on mobile. Removed the responsive hide so users who
  scroll past the sticky sidebar can place their order without scrolling back up.
- **Color confirmed**: Both Place Order buttons verified at `rgb(17,24,39)` = `#111827`,
  matching the cart CHECKOUT button exactly.

---

### v0.9.59.2 — Move OnboardingModal + LegalModal to static imports
- **Improvement**: Moved OnboardingModal (3KB) and LegalModal (9KB) from lazy to static
  imports. OnboardingModal auto-shows on first visit — a silent lazy-load failure means the
  user never sees onboarding. LegalModal is reachable from the cart page (Terms & Privacy
  links in the order summary), same stale-chunk risk as StorePickerFlyout. Combined ~12KB
  addition to the main bundle is negligible vs its 1.8MB size.
- Removed their `<Suspense>` wrappers since static imports resolve synchronously.

---

### v0.9.59.1 — Fix StorePickerFlyout MIME type error on GitHub Pages
- **Fix**: Moved StorePickerFlyout from lazy to static import. At 5KB minified it wasn't
  worth code-splitting, and lazy loading caused MIME type errors when GitHub Pages served
  a 404 HTML page for stale chunk hashes cached by the browser after a deploy.
- **Improved**: `lazyRetry()` now uses a timestamp-based reload flag (expires after 30s)
  instead of a permanent sessionStorage flag. Previously, once the flag was set it never
  cleared, so subsequent deploys in the same session couldn't trigger a fresh retry.
- **Root cause**: Every deploy produces new chunk hashes. If a user has the old main bundle
  cached, `import()` requests a chunk filename that no longer exists. GitHub Pages returns
  a 404 HTML page (not a 404 status for JS), which the browser blocks as "disallowed MIME
  type (text/html)".

---

### v0.9.59.0 — Gift cards now show real product images instead of SVG placeholders
- **Fix**: Added `image` field to all gift card product entries across all 9 brand catalogs
  (90 entries total: 45 eGift + 45 physical). Previously, gift card items had no `image`
  field, causing the image resolution chain to fall through to a generic SVG gift box.
  Real brand-specific eGift card faceplates and physical gift card photos were already on
  disk and registered in productImages.js — they just were never wired to the catalog entries.
- **Brands**: PB, WS, WE, PBK, PBT, MG, RJ, GR, DM (Dormify uses eGift faceplate for
  both types since no physical card image exists)

---

### v0.9.58.3 — Fix Place Order button color to match cart CHECKOUT
- **Fix**: Both Place Order buttons now use `brand.primaryColor` instead of `brand.uiColor`
  to exactly match the cart page's CHECKOUT button color source. Although `getBrand()` copies
  `primaryColor` → `uiColor` for most brands, using the identical property guarantees a
  pixel-perfect match across all brands.

---

### v0.9.58.2 — Save For Later: align MOVE TO CART buttons
- **Fix**: Save For Later card buttons now align perfectly across cards regardless of
  product name length. Made each card a flex column with `mt-auto` on the button group
  so MOVE TO CART and REMOVE are always pinned to the bottom. Previously, multi-line
  product names pushed buttons down, creating uneven rows.

---

### v0.9.58.1 — Checkout Place Order buttons match cart CHECKOUT style
- **Fix**: Both Place Order buttons in checkout (sidebar + mobile duplicate) now use the
  same styling as the cart page's CHECKOUT button: `py-3.5 text-sm text-white uppercase
  tracking-widest`. Previously used `DS.button.primary()` with dynamic `getTextColor()`
  which could produce dark text on lighter brands — now hardcoded white text with tight
  letter-spacing for visual consistency across all pages.

---

### v0.9.58.0 — Cart polish: social proof ordering, shipping toggle, pre-approved link
- **Social proof last**: Moved social proof message ("Over X people recently added…") to
  always render last in the CartItemRow warning stack — after made-to-order, low stock,
  final sale, holiday urgency, and monogram warnings. Policy/urgency messages take priority.
- **Cart Shipping toggle**: New Control Panel setting (`cartShippingDisplay`). Default
  "At Checkout" shows italic "Calculated at Checkout" in the Order Summary instead of the
  actual dollar amount. Toggle to "Calculated" to show real WSI shipping rates. Free
  shipping always shows as "FREE" regardless of toggle. ZIP/zone line hidden in "At Checkout"
  mode since it's not meaningful without the rate.
- **Pre-approved link**: Bumped "See if you're pre-approved →" from `text-[11px] font-medium`
  to `text-xs font-bold` with more top margin — makes the credit card CTA more scannable.

---

### v0.9.57.3 — Made-to-order warning above social proof
- **Fix**: Swapped render order of the made-to-order policy warning and social proof nudge
  in `CartItemRow`. The legal warning ("This made-to-order item cannot be canceled or
  returned") now always renders *above* the marketing message ("Over X people recently added
  this to their cart"), so the policy notice takes visual priority.

---

### v0.9.57.2 — Confirmation page: prominent delivery dates
- **Enhancement**: Made delivery dates on order confirmation item cards much more prominent.
  Replaced the subtle `text-xs` date with `text-base font-bold` to match the Checkout page
  treatment from v0.9.56.1. The "Estimated Delivery" label is now a small uppercase caption,
  and the date itself is the largest text in the delivery section — because on a confirmation
  page, the date is the answer customers are looking for.

---

### v0.9.57.1 — Confirmation page full site chrome
- **Enhancement**: Wrapped the Order Confirmation page in `SiteChrome`, giving it the full
  masthead (UtilityBar, Masthead, PrimaryNav, CategoryNav) and footer — matching the Cart
  page. Previously the confirmation page rendered standalone with no site context. Now after
  placing an order, customers stay in a browsable shell that encourages continued shopping.
  SiteChrome carousels are suppressed since the page has its own "You May Also Like" sidebar.

---

### v0.9.57.0 — Checkout page breathing room
- **Spacing overhaul**: Increased whitespace throughout CheckoutPage for a more spacious,
  premium checkout feel. Page padding (`py-8→py-10`, `px-4→px-6`), column gap (`gap-6→gap-8`),
  section stacking (`space-y-6→space-y-8`), card header margins (`mb-4→mb-6`), delivery group
  headers (`mb-6→mb-8`), delivery type separators (`mt-10 pt-8→mt-12 pt-10`), estimated delivery
  date (`mb-2→mb-4`), item rows (`py-4→py-6`, `gap-4→gap-6`), item detail margins (name, price,
  qty stepper all bumped), and order summary totals (`pt-4→pt-5`).

---

### v0.9.56.3 — PB catalog: all remaining missing images
- **Image fix**: Added `image` keys to all 12 remaining PB catalog entries that predated the
  image collection (dressers, planters, chandeliers, vases, glassware, candles, picture frames,
  bath towels). Every non-gift-card, non-swatch PB product now has a real product photo.

---

### v0.9.56.2 — PB Faux Fur Throw + Cozy Sherpa Throw missing images
- **Image fix**: Added `image` keys to PB catalog's "Faux Fur Throw" (`pb-faux-fur-mink-throw`)
  and "Cozy Sherpa Throw" (`pb-cozy-cloud-plush-throw`). These were the original two throwBlanket
  entries, added before the image collection — they had no `image` field, so they fell through
  to the SVG placeholder generator.

---

### v0.9.56.1 — Checkout delivery date emphasis
- **Delivery date styling**: Bumped "Estimated Delivery: ..." line on CheckoutPage from
  `text-sm font-semibold text-gray-700` to `text-base font-bold text-gray-900` — delivery
  dates are the most important info at checkout and should be at least as prominent as
  product names, not smaller than them.

---

### v0.9.56.0 — Full responsive Device Preview

**Device Preview mode now fully responsive across the entire prototype.** Previously,
only CartPage and CheckoutPage had basic two-column → single-column overrides. Now every
component adapts properly when viewing in mobile (375×812) or tablet (768×1024) device frames.

The root issue: CSS media queries (`md:`, `lg:`) check the browser viewport width (still
desktop-sized), not the device frame container width. So `md:grid-cols-4` stays at 4 columns
even when the footer is crammed into a 375px frame. The fix: thread the existing
`isMobilePreview` boolean prop to all components that need layout overrides.

**Changes by component:**
- **UtilityBar** — hidden entirely on mobile (real sites hide the utility bar)
- **PrimaryNav** — hidden entirely on mobile (would need a hamburger menu)
- **SiteFooter** — forces 2-column grid instead of relying on `md:grid-cols-3 lg:grid-cols-5`
- **CartItemRow** — compact layout: 100px image (down from 250px), 70px price column (down from 140px)
- **CategoryGrid** — forces 2-column grid instead of relying on `md:grid-cols-4`
- **ProductCarousel** — hides scroll arrows (touch scroll is standard on mobile)
- **ConfirmationPage** — single-column layout, stacked detail rows, horizontal recommendations
- **FlyoutContainer** — renders as full-width bottom-sheet instead of side-panel
- **SiteChrome** — threads `isMobilePreview` to UtilityBar, PrimaryNav, SiteFooter, ProductCarousel
- **CartPage** — threads `isMobilePreview` to CartItemRow, CategoryGrid, ProductCarousel
- **App.jsx** — threads `isMobilePreview` to Flyout component
- **Flyout.jsx** — passes `isMobilePreview` through to FlyoutContainer

**Files:** SiteChrome.jsx, UtilityBar.jsx, PrimaryNav.jsx, SiteFooter.jsx,
CartItemRow.jsx, CartPage.jsx, CategoryGrid.jsx, ProductCarousel.jsx,
ConfirmationPage.jsx, FlyoutContainer.jsx, Flyout.jsx, App.jsx, ControlPanel.jsx,
CLAUDE.md, CHANGELOG.md, DEV-GUIDE.md.

---

### v0.9.55.0 — Master Card List: comprehensive combo matrix

**Complete rewrite** of MasterCardList to show every product from the brand's catalog,
each with a unique attribute combination. Replaces the original 20 hand-crafted demo cards
with a data-driven system that generates 50–300 cards per brand.

**How it works:**
- Pulls all products from `getCatalog(brandId)` (50–291 products per brand)
- Defines 40 attribute combos covering every meaningful permutation:
  4 pricing states × 3 qty variants × 7 single flags × 10 two-flag combos ×
  3 three-flag combos × 7 delivery-type overrides × 6 WG-specific combos
- Cycles combos through products within each category, so every combo appears
  at least once and every product is shown with a unique configuration
- Groups cards by product category (Furniture, Kitchen, Lighting, Decor, etc.)
- Special Items section (gift cards, swatches, donations) remains manual
- Header shows total card count + unique combo count per brand
- Left nav sub-items now scrollable for large categories (max-h-48)

**Categories shown per brand depend on their catalog:** PB shows 6 categories,
WS shows 8 (including Kitchen and Perishable), MG shows 3, etc.

**Files:** `MasterCardList.jsx` (full rewrite), version files.

---

### v0.9.54.1 — Master Card List now shows real product images

**Bug fix:** MasterCardList's `makeItem()` set `image` but not `imageKey` on synthetic items.
CartItemRow resolves product photos via `item.imageKey`, so all cards showed SVG placeholders
instead of the 15,000+ real product photos in the registry.

**Fix:** Auto-derive `imageKey` from `image` in `makeItem()` — one line, all 20+ cards now
show real product photography.

**Root cause:** `image` and `imageKey` are separate fields with different consumers.
Scenario items use `image` (legacy), cart builder uses `imageKey` (current). MasterCardList
used the legacy field name.

**Files:** `MasterCardList.jsx` (makeItem bridge), version files.

---

### v0.9.54.0 — 100% image coverage across all 8 active brands

**1,415 new product images** across 4 brands, completing category coverage for every active brand:

- **PBK** (312 new, 2 gaps → 0): dresser (~123), pillow (~96), plus bonus. PBK directory: 335 → 632 files.
- **PBT** (242 new, 2 gaps → 0): sofa (~75), rug (~71), plus bonus. PBT directory: 185 → 541 files.
- **WE** (408 new, 2 gaps → 0): candle (~103), pictureFrame (~132), plus bonus. WE directory: 241 → 4,345 files.
- **WS** (453 new, 3 fallbacks → 0): vase (~109), pictureFrame (~84), planter (~69), plus bonus. WS directory: 570 → 3,608 files.

All 8 active brands now at 100% category coverage (132/132 [x] cells). Only Dormify (disabled) has gaps. Total on disk: ~15,295. Total registered: ~15,788.

**Files:** `productImages.js` (+1,415 new entries across 4 brands), `IMAGE-TRACKER.md` (9 grid cells + 3 fallbacks updated, all-green grid), ~1,415 new images across 4 brand folders, version files.

---

### v0.9.53.1 — PB, MG, RJ image coverage (12 gaps filled)

**857 new product images** across 3 brands, filling all remaining gaps for Pottery Barn, Mark and Graham, and Rejuvenation:

- **PB** (523 new, 3 gaps → 0): pictureFrame (~142), outdoorGrill (~135), planter (~158), plus bonus categories. PB directory: 205 → 4,663 files.
- **MG** (110 new entries, 4 gaps → 0): pillow (~11), throwBlanket (~14), candle (~10), bathTowelSet (~19), plus bonus. MG directory: 189 → 306 files.
- **RJ** (216 new entries, 5 gaps → 0): sofa (~64), diningTable (~28), bedFrame (~12), dresser (~15), candle (~49), plus bonus. RJ directory: 92 → 383 files.

Active image gaps reduced from 20 to 6 (PBK 2, PBT 2, WE 2) + 3 WS fallbacks. Total on disk: ~13,991 images. Total registered: ~14,031 keys.

**Files:** `productImages.js` (+849 new entries across 3 brands), `IMAGE-TRACKER.md` (12 grid cells updated, totals refreshed), ~857 new images in `pottery-barn/`, `mark-and-graham/`, `rejuvenation/`, version files.

---

### v0.9.53.0 — Green Row image coverage + Dormify disabled

**116 GR silo shots added**, filling all 6 remaining GR image gaps: dresser (12), bookcase (6), lamp (21 + 16 shades), chandelier/pendant (10), pictureFrame/mirror (13), bathTowelSet (20), plus beds (7) and other furniture/decor (11). 280 raw files deduplicated to 116 unique products (prioritized `-o-c` silo shots over `-c-c` closeups, dropped `imgXXb-c` thumbnails). 10 existing entries updated to silo shots. GR now has 100% category coverage (17/17).

**Dormify brand disabled** — filtered out of `BRAND_IDS` so it no longer appears in the Control Panel brand selector. Not yet live, no product images. Brand data stays in `BRANDS` for future re-enable.

**Files:** `productImages.js` (+105 new GR entries, 10 updated to silo shots), `brands.js` (Dormify filtered from BRAND_IDS), `IMAGE-TRACKER.md` (GR gaps filled, totals updated), 116 new images in `green-row/`, version files.

---

### v0.9.52.3 — Physical gift card images

**Physical gift cards now show real product photos** instead of reusing the eGift card faceplate images. 8 brand-specific physical gift card images added (PB, WS, WE, PBK, PBT, MG, RJ, GR). Dormify is excluded — no physical gift cards offered. Physical cards render with `object-cover` at the standard ~1:1 product aspect ratio, while eGift cards continue using `object-contain` for their 5:3 faceplates.

**Files:** `CartItemRow.jsx` (separate image lookup for physical vs eGift), `productImages.js` (+8 physical gift card entries), 8 new images in brand folders.

---

### v0.9.52.2 — Sign-in UX polish: skip success screen + cursor-pointer fix

**Removed success screen:** All four sign-in completion flows (password, social, create account, password reset) now close the modal directly via `completeSignIn()` instead of showing the intermediary "Welcome back" / "Account created" success screen. This removes an extra click and gets users back to the cart immediately. Dead success screen code cleaned up entirely.

**Cursor-pointer fix:** Empty cart hero buttons (Sign In, Start Shopping, Track My Order) now show the pointer cursor on hover. Tailwind v4 doesn't default `<button>` to `cursor: pointer`, so explicit `cursor-pointer` class was added to all 4 variants.

**Files:** `SignInModal.jsx` (completeSignIn refactor, success screen removed), `CartPage.jsx` (cursor-pointer on buttons).

---

### v0.9.52.1 — Sign-in polish: loading state fix + sign-in-aware empty cart

**Bug fix:** Social sign-in (Google/Apple) no longer triggers the email CONTINUE button's "Checking..." spinner. Social buttons now use their own `socialLoading` state with a "Signing in..." indicator, keeping form and social loading independent.

**Sign-in-aware empty cart:** After signing in on an empty cart, the hero buttons change from "Sign In / Start Shopping" to "Track My Order / Start Shopping" (both open Cart Builder for now). Subtitle text updates contextually — mentions saved items if present, or browsing/order tracking if empty. Signing in also simulates restoring 2–3 saved-for-later items from the current brand's catalog so the empty cart feels populated. The filled-cart "Save for Later" section copy changes to "synced across devices" when signed in, replacing the "please sign in" prompt.

**Files:** `SignInModal.jsx` (socialLoading state), `App.jsx` (handleSignIn restores saved items), `CartPage.jsx` (conditional hero buttons + copy).

---

### v0.9.52.0 — Sign-In modal/flyout system

Full simulated sign-in flow, accessible from the SignInBanner ("Sign-in or create an account"), the Masthead Account icon, the empty cart "Sign In" button, and the "Save for Later" sign-in link.

**Multi-screen flow** (all inside one modal/flyout):
1. **Email entry** — email input + "Continue" button + Google/Apple social sign-in
2. **Smart lookup** — 800ms simulated delay; emails containing "new" or "unknown" → account not found; everything else → password screen
3. **Password** — with show/hide toggle, error handling ("wrong" triggers error), "Forgot your password?" link
4. **Forgot Password** — choice screen: "Send me a reset code" (6-digit inline entry) or "Email me a sign-in link" (magic link confirmation)
5. **Code entry** — 6 individual digit inputs with auto-advance, paste support, and resend
6. **New password** — dual password fields with match validation
7. **Success** — animated checkmark, welcome message, "Continue Shopping"

**Dual display mode:** Respects the existing `modalDisplay` setting. When set to 'popup', renders as a centered dialog. When set to 'flyout', renders inside FlyoutContainer with brand-colored header, sliding in from the right.

**Signed-in state (minimal):** After sign-in, the Masthead Account icon gets a brand-colored dot indicator, and clicking it shows a dropdown with "Sign Out". The SignInBanner text changes to "Welcome back, [Name]!". Sign Out resets to the original state.

**Files:** New `src/components/layout/SignInModal.jsx` (~500 lines, lazy-loaded). Modified: `App.jsx` (state + handlers), `CartPage.jsx` (prop threading), `SiteChrome.jsx`, `Masthead.jsx` (Account click + dropdown), `SignInBanner.jsx` (conditional content), `index.css` (scaleIn keyframe).

---

### v0.9.51.0 — Inline ZIP code editor in cart order summary

The order summary sidebar now shows the active ZIP code below the shipping line with a "Change" link. Clicking it opens a compact inline form (input + Apply + Cancel) to update the ZIP code. Changing the ZIP recalculates shipping costs based on the delivery zone — SF Bay Area zips resolve to `local` (cheaper WG/doorstep rates), surrounding areas to `metro`, rest of CA to `regional`, and everything else to `national` (highest rates).

**New utility:** `getZoneForZip(zip)` in `shippingRates.js` — maps 3-digit ZIP prefixes to shipping zones using a CA-focused lookup table. Unknown prefixes fall back to `national`. Follows the same pattern as `deliveryRoutes.js`'s `ZIP_ROUTE_MAP`.

**UI:** Display mode shows "Ship to 94110 · Metro  Change" in 11px gray text. Edit mode shows a 72px input with brand-colored Apply button. Enter applies, Escape cancels. Only digits allowed, Apply disabled until 5 digits entered.

**Scope:** ZIP only affects shipping cost in the cart sidebar. Per-item delivery dates and checkout page totals are unaffected (checkout has its own address handling).

**Files:** `src/data/shippingRates.js`, `src/components/cart-page/CartOrderSummary.jsx`

---

### v0.9.50.2 — Realistic shipping rates from WSI rate tables

Replaced all inline shipping heuristics with a centralized `calculateShipping()` function powered by real WSI rate tables. Previously, shipping was either hardcoded as "FREE" or used a naive $149-per-item White Glove fallback. Now all 3 pages (cart, checkout, confirmation) show accurate shipping costs based on item delivery types and order totals.

**Shipping model (consistent across all WSI brands):**
- **Standard Parcel** (shipToHome, perishable, backorder): Tiered rate based on combined order total of all parcel items — $6 (up to $15) through $30 (up to $300), then 10% for $300+
- **White Glove**: One flat rate per ORDER (not per item!) — $199 / $299 for metro zone depending on ≤$999 or >$999 merchandise total
- **Doorstep**: One flat rate per ORDER — $69 / $99 / $199 for metro zone (3 tiers)
- **BOPIS / Ship-to-Store / Digital / Free Swatch**: $0 (genuinely free)
- **Item surcharges** (oversize, remote): Additive on top of type-based rates

**Key fix — "Free Shipping" badge:** CartItemRow was showing "Free Shipping" for ALL non-White-Glove items, including standard parcel items that actually incur rate-table shipping. Now only shows for genuinely free delivery types (BOPIS, ship-to-store, digital, free swatch).

**New files:**
- `src/data/shippingRates.js` — Pure data constants: parcel tiers, WG rates (4 zones), doorstep rates (4 zones), zone constants, delivery type classifiers

**Modified files:** `src/utils/pricing.js` (new `calculateShipping()` export), `src/components/cart-page/CartOrderSummary.jsx`, `src/components/checkout/CheckoutPage.jsx`, `src/components/checkout/ConfirmationPage.jsx`, `src/components/cart-page/CartItemRow.jsx`

---

### v0.9.50.1 — Fix hardcoded "Shipping: FREE" for White Glove items

Shipping was hardcoded as "FREE" in both CartOrderSummary and CheckoutPage order summary, regardless of whether the cart contained White Glove delivery items that carry a per-item delivery fee. Now calculates shipping dynamically.

**Root cause:** Both `CartOrderSummary.jsx` (line 65: `FREE`) and `CheckoutPage.jsx` (line 365: `const shipping = 'FREE'`) were hardcoded as a "demo simplification" and never accounted for White Glove delivery surcharges.

**Fix:**
- **CartOrderSummary:** Computes `shippingTotal` from items — White Glove items get $149 flat rate, items with explicit `deliverySurcharge` attribute use that value. Shows dollar amount when > 0, "✓ FREE" otherwise.
- **CheckoutPage:** Same calculation; `shippingCost` added to the order total so the displayed total is accurate.
- **ConfirmationPage:** Already handled explicit `deliverySurcharge` attributes but missed the implicit White Glove flat rate — now falls back to $149 for WG items without an explicit surcharge.

**Files:** `src/components/cart-page/CartOrderSummary.jsx`, `src/components/checkout/CheckoutPage.jsx`, `src/components/checkout/ConfirmationPage.jsx`

---

### v0.9.50.0 — Device Preview mode (mobile/tablet frame)

Added a "Device Preview" toggle in the Control Panel that wraps page content in a realistic device frame — a dark-bezeled, rounded-corner container at phone (375×812) or tablet (768×1024) dimensions. Key page layouts force single-column stacking inside the frame, simulating how the checkout would look on a phone or tablet during exec presentations.

**Changes:**
- **New setting:** `devicePreview` — `'desktop'` (default), `'mobile'`, or `'tablet'`
- **Device frame:** Dark bezel (10px `#1a1a1a` border), rounded corners (44px mobile, 24px tablet), gray background, device label above
- **CartPage:** Two-column layout → single-column when `isMobilePreview` is true; order summary stacks above cart items
- **CheckoutPage:** Same single-column override; mobile "Place Order" button stays visible in preview mode
- **Masthead:** Desktop account/wishlist icons hidden in mobile preview, matching real mobile behavior
- **ControlPanel:** New 3-button ToggleRow (Desktop / Mobile / Tablet) in General Layout section
- **App.jsx:** Device frame wrapper around `<main>` content; `isMobilePreview` prop threaded to page components

**Architecture:** Tailwind `md:` breakpoints respond to viewport width, not container width. Constraining a div to 375px doesn't trigger mobile layouts. The `isMobilePreview` prop explicitly removes `md:` responsive classes from layout elements, forcing single-column stacking regardless of actual viewport size.

**Scope:** This version provides the device frame and key layout overrides. Flyouts, modals, and cart builder remain full-viewport (they're position-fixed overlays). Future versions can incrementally improve responsive fidelity inside the frame.

**Files:** `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `src/components/cart-page/CartPage.jsx`, `src/components/checkout/CheckoutPage.jsx`, `src/components/layout/SiteChrome.jsx`, `src/components/layout/Masthead.jsx`

---

### v0.9.49.0 — Checkout page brand-aware theming

The checkout page now visually adapts to the active brand through color accents, tinted info banners, and branded interactive elements. Previously, the checkout looked identical across all 9 brands except for the logo and Place Order button. Now switching brands transforms the entire page feel.

**Changes:**
- **Header accent strip:** 3px brand-colored bar at the bottom of the checkout header
- **Delivery group separators:** Thick dividers between Parcel/White Glove/Perishable groups use brand color instead of gray
- **Info banners:** White Glove scheduling and Perishable CYODD banners use brand-tinted backgrounds (8% opacity) instead of hardcoded blue/sky
- **CYODD controls:** "Schedule Delivery" button and "Change Date" link use brand color instead of sky blue
- **Delete modal:** Header and confirm button use brand color (with text contrast detection) instead of hardcoded red gradient
- **Save-to-Cart banner:** Uses brand-tinted background instead of blue

**Design principle:** Semantic colors stay fixed — NLA/backorder/partial status badges, sale price red, and legal link blue are unchanged. Only decorative and interactive elements adapt to the brand.

**New utility:** `brandTint(hex, alpha)` — converts a hex color to rgba at low opacity for subtle background tints.

**Files:** `src/components/checkout/CheckoutPage.jsx`

---

### v0.9.48.0 — Brand-aware demo scenarios

All 4 flyout demo scenarios (NLA, Backorder, Partial, Worst Case) are now brand-aware. Previously hardcoded with Pottery Barn items and brand-locked, they now use template-based resolution — each scenario defines availability patterns (NLA/backorder/partial) with `itemTypeId` references, and `buildScenarioCart(template, brandId)` resolves them to real products from the active brand's catalog at runtime.

**Brand-aware alternatives:** The flyout now generates replacement options from the brand's catalog when no static alternatives exist. `getAlternatives()` accepts the full item object + brandId — tries static lookup first, then falls back to `generateBrandAlternatives()` which picks random products from the same category.

**Removed `scenarioLockBrand`:** Brand buttons are always enabled now. Switching brands mid-scenario regenerates the cart with the new brand's products. No more "Reset cart to switch brands" locking.

**Files:** `src/data/scenarios.js`, `src/data/alternatives.js`, `src/hooks/useFlyoutLogic.js`, `src/hooks/useFlyoutState.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`

---

### v0.9.47.0 — Brand-aware product switching on brand toggle

Switching brands now re-resolves all cart items to the new brand's product catalog. Builder cart items (Quick Cart, Room presets, Custom builds) use their `itemTypeId` to look up equivalent products via `getRandomProduct(newBrandId, itemTypeId)`. Items whose type doesn't exist in the new brand are silently dropped.

Static demo scenarios (NLA, Backorder, Partial, Worst Case) have hardcoded PB items that can't be re-resolved — when one is loaded, all brand buttons except the active brand are dimmed and disabled with a "Reset cart to switch brands" tooltip. BOPIS scenarios regenerate dynamically for the new brand on switch.

**Files:** `src/App.jsx`, `src/components/controls/ControlPanel.jsx`

---

### v0.9.46.0 — Brand-aware empty cart carousels

The "Trending Now" and "You Might Like" carousels on the empty cart page now pull products from the active brand's catalog instead of showing hardcoded Pottery Barn items for every brand. Switching brands immediately refreshes both carousels with brand-appropriate products.

**How it works:** New `getTrendingItems(brandId)` and `getRecommendationItems(brandId)` functions in emptyCartData.js use type pools (sofa, lamp, rug, candle, etc.) to sample from `getCatalog(brandId)`. CartPage.jsx calls these via `useMemo` keyed on `brand.id` so items only regenerate on brand switch, not on every render.

Also completed the CATEGORY_IMAGE_MAP — all 34 categories now map to real product images with zero SVG fallbacks. Added mappings for Windows (curtain panel), Playroom/Toys/Baby/Backpacks (PBK products), Bags & Totes/Travel/Tech/Jewelry (MG products), and Food (WS perishable).

**Files:** `src/data/emptyCartData.js`, `src/components/cart-page/CartPage.jsx`

---

### v0.9.45.3 — Eliminate SVG placeholders + 1,740 new PB product images

Two improvements to category tile imagery:

1. **CATEGORY_IMAGE_MAP overhaul** — Mapped ~20 categories that were showing SVG placeholder icons to real product photos from the existing registry. Pillows & Decor → pillow, Art & Mirrors → pictureFrame, Tabletop & Bar → glasswareSet, Storage → fileCabinet, Cookware → cookwareSet, Cutlery → knifeSet, Electrics → standMixer, Hardware → cabinetHardware, etc. Only truly unmapped categories (Windows, Food, Kids/Baby, MG-specific) still use SVG fallbacks.

2. **1,740 new Pottery Barn product images** — Processed 6,831 source files from `pb-more.zip`, deduplicating browser download dupes (2,679 skipped), lifestyle shots with silo equivalents (1,869 skipped), and already-existing files (543 skipped). New coverage includes pillows (444), vases/decor (260), storage (252), dinnerware (250), bedding (242), glassware/barware (227), candles (203), curtains (195), faux plants (178), frames/art (107), and more. PB is now at 4,138 images on disk, ~13,060 total registered entries across all brands.

**Files:** `src/data/emptyCartData.js`, `src/data/productImages.js`

---

### v0.9.45.2 — Promote delivery date to hero element

The "Get it by Mar. X - Mar. Y to: 15035" delivery estimate is now the first and most prominent thing in each item's delivery bar — larger (`text-sm`), bolder (`font-semibold`), and positioned above the status checkmarks instead of tucked into the right column at `text-xs`. The delivery date is the #1 piece of information a shopper looks for.

**Files:** `src/components/cart-page/CartItemRow.jsx`

---

### v0.9.45.1 — Remove fake grill from Pottery Barn catalog

Pottery Barn doesn't sell grills IRL. Emptied the `outdoorGrill` array in the PB catalog (was a single fake "Summit S-470 Gas Grill" entry). The cart builder already skips item types with empty arrays, so presets like New House and Outdoor Patio gracefully omit the grill for PB while still including planters and candles.

**Files:** `src/data/products/pottery-barn.js`

---

### v0.9.45.0 — Brand-aware Cart Builder presets

The Quick Start preset grid now filters by brand — only presets that are thematically relevant AND have catalog coverage for the selected brand are shown. Previously all 28 presets appeared for every brand, producing nonsensical results (e.g., Home Office for Pottery Barn Kids, Kitchen Appliances for Dormify).

**How it works:** Each preset now has an optional `brands` array listing the brand IDs it supports. If absent, the preset shows for all brands. CartBuilder pre-filters each section and hides empty sections entirely — no orphan headers, no disabled greyed-out tiles.

**Replaced:** The old `wsOnly` and `brandOnly` flags with a unified `brands` property. Also added `study` preset to the Rooms section (was defined but missing from PRESET_SECTIONS).

Preset visibility per brand: PB (24), WE (22), WS (21), RJ (19), PBT (19), GR (18), PBK (16), DM (16), MG (8).

**Files:** `src/data/roomPresets.js`, `src/components/cart-builder/CartBuilder.jsx`

---

### v0.9.44.2 — Two-tier delivery options panel

Replaced the vague "Eligible for White Glove or Doorstep Delivery" label with a side-by-side two-column panel that clearly explains both tiers. Left tile: **Doorstep** (Package icon) + "Brought to your front door". Right tile: **White Glove** (Star icon) + "Premium" tag + "Room placement + full setup". Customers now understand what they're choosing before reaching checkout.

**Files:** `src/components/cart-page/CartItemRow.jsx`

---

### v0.9.44.1 — Loosen delivery bar spacing

The grey delivery status block at the bottom of each cart item row felt cramped — the checkmarks and delivery info were too tightly packed. Increased vertical padding on the container (`py-3.5` → `py-5`) and widened the gap between rows in both the left checkmark column (`space-y-1` → `space-y-2`) and the right info column (`space-y-1.5` → `space-y-2.5`). Net result: more breathing room around all the delivery messaging without changing the layout or content.

**Files:** `src/components/cart-page/CartItemRow.jsx`

---

### v0.9.44.0 — Anonymous / new-user empty cart state

The empty cart carousels previously used personalized labels ("RECENTLY VIEWED", "RECOMMENDATIONS FOR YOU") that implied we knew something about the visitor. For a brand new anonymous user, neither is true — they have no browse history and we have no data on them.

Changed to generic, non-personalized labels:
- "RECENTLY VIEWED" → **"TRENDING NOW"**
- "RECOMMENDATIONS FOR YOU" → **"YOU MIGHT LIKE"**

Products are unchanged; only the framing changes. This is now the correct initial state of the prototype for a first-time anonymous visitor. Sign-in states (returning user with history, signed-in user with personalized recommendations) will layer on top of this as a future iteration.

**Files:** `src/components/cart-page/CartPage.jsx`

---

### v0.9.43.1 — Fix Place Order routing to confirmation page

**Bug:** Clicking "Place Order" showed the empty cart landing instead of the order confirmation page.

**Root cause:** The cart/checkout render ternary was `currentPage === 'cart' ? CartPage : CheckoutPage`, rendering CheckoutPage for *all* non-cart pages including `'confirmation'`. When `handlePlaceOrder` fired, it cleared the cart and set `cartLoaded=false` before navigating — so CheckoutPage rendered its empty state instead of ConfirmationPage.

**Fix:** Changed to `currentPage === 'checkout' ? CheckoutPage : null` so CheckoutPage only renders when on the checkout page.

**Files:** `src/App.jsx`

---

### v0.9.43.0 — Bug Fixes, Code Quality & Documentation

**Bug fixes:**

1. **Product image mismatch** — Cart Builder items showed generic category photos (e.g., a dining table image for a leather recliner) instead of matching the actual selected product. Root cause: `CartBuilder.jsx` `handleAddItem()` never captured `selectedProduct.image` in the newItem object, so `CartPage.jsx` `normalizeItem()` fell back to `item.itemTypeId` (a generic category key). Fixed by carrying the product-specific image key through from CartBuilder and preferring it in CartPage's normalization.

2. **"Collection" in product names** — 40 product names across 5 brand catalogs (PB, WS, PBK, RJ, GR) incorrectly included "Collection" in their names. In WSI naming convention, "Collection" refers to a group of related items in the same design line, not any single product. Removed "Collection" from all 40 names, with special-case handling for compound suffixes (e.g., "Collection Gift Box" → "Gift Box", "Collection Set of 4" → "Set of 4").

3. **PB lilac link color too dark** — The Pottery Barn lilac action link color (`#7B5E7B`, dark plum) looked like a visited browser link. Changed to `#9B7EB4` (soft lilac) with hover state updated from `#5E4660` to `#7B5E9E` (deeper lilac) in both CartItemRow.jsx and CheckoutPage.jsx.

4. **StorePickerFlyout MIME type error** — Diagnosed as a deployment/caching issue, not a code bug. The deployed chunk hash doesn't match the current build; browsers loading stale references get a 404 HTML page instead of JS, causing the MIME type error. Fix: hard-refresh or redeploy.

**Code quality:**

5. **Comprehensive code comments** — Added file-level header comment blocks and inline section comments to all major component and data files. Each header describes the component's purpose, key props/exports, architecture decisions, and navigation flow. Section comments explain logical groupings and business logic rationale. Files commented: App.jsx, CartBuilder.jsx, CartPage.jsx, CartItemRow.jsx, CheckoutPage.jsx, ControlPanel.jsx, itemTypes.js, deliveryTypes.js, deliveryRoutes.js, scenarios.js, stores.js, roomPresets.js, brands.js.

**Files changed:** App.jsx, CartBuilder.jsx, CartPage.jsx, CartItemRow.jsx, CheckoutPage.jsx, ControlPanel.jsx, itemTypes.js, deliveryTypes.js, deliveryRoutes.js, scenarios.js, stores.js, roomPresets.js, brands.js, pottery-barn.js, williams-sonoma.js, pottery-barn-kids.js, rejuvenation.js, green-row.js, index.html, package.json.

---

### v0.9.42.0 — Master Card List Page

**New dev reference page:** A visual catalog of every CartItemRow variation, organized into four browsable sections. Accessible via a "Master Card List" button in the Debug Tools section of the control panel (dev mode only).

**Page structure:** Sticky left-nav tree + scrolling card grid. Four sections:
- **Delivery Types** (8 cards) — Ship to Home, Front Door, White Glove, BOPIS, Ship to Store, Perishable/CYODD, Backorder, Free Swatch
- **Special Items** (4 cards) — eGift Card, Physical Gift Card, Donation, Free Swatch
- **Attribute Flags** (7 cards) — On Sale, Personalized, Gift Card Details, Made to Order, Low Stock, Registry Ribbon, Is a Gift
- **Protection Plans** (1 card) — White Glove item with Allstate protection plan

**Navigation:** Clicking a section in the left nav scrolls to that section. Active section highlights as the user scrolls. "Back to Cart" arrow button in the header returns to the cart page.

**Brand-aware:** BOPIS card only appears for brands with BOPIS stores. All cards use the current brand's styling (colors, fonts, product images).

**New component:** `src/components/dev/MasterCardList.jsx` — lazy-loaded, produces its own ~10KB chunk.

**App.jsx changes:** Added `'masterCardList'` as a new page type, lazy import for MasterCardList, `onOpenMasterCardList` callback prop to ControlPanel.

**ControlPanel changes:** Added "Master Card List" button in Debug Tools section (dev mode only), styled with brand color.

**Files:** MasterCardList.jsx (new), App.jsx, ControlPanel.jsx.

---

### v0.9.41.0 — BOPIS Order Scenario

**New scenario:** "BOPIS Order" — a brand-specific, last-minute in-store pickup scenario. Loads curated items (candles, throw blankets, gift cards, kitchenware, etc.) that are all BOPIS-eligible and pre-assigned to the nearest store for immediate pickup.

**Brand-specific carts** in `scenarios.js`:
- Pottery Barn: 5 items (throw, candles, pillow cover, gift card, vase)
- Williams-Sonoma: 5 items (candle, chef knife, stand mixer, cutting board, gift card)
- West Elm: 5 items (vase, pillow covers, lamp, candles, gift card)
- Pottery Barn Kids: 4 items (chair cover, towel set, blanket, gift card)
- Pottery Barn Teen: 3 items (sherpa throw, lava lamp, gift card)
- Rejuvenation: 3 items (flush mount, cabinet knobs, gift card)
- Non-BOPIS brands (MG, GR, DM) don't show the scenario button

**Key differences from flyout scenarios:**
- Dynamic cart via `getCart(brandId)` instead of static `cart` array
- Navigates to cart page (`targetPage: 'cart'`) instead of checkout
- Auto-assigns all BOPIS items to the brand's first available store via `itemStoreMap`
- Scenario button hidden for non-BOPIS brands (MG, GR, DM)

**App.jsx changes:**
- `handleLoadScenario` now supports dynamic carts via `scenario.getCart(brandId)`
- Respects `scenario.targetPage` (defaults to 'checkout' for backward compatibility)
- BOPIS scenario auto-populates `itemStoreMap` with first available store
- Added `getStoresForBrand` import from stores.js

**ControlPanel changes:**
- Added BOPIS scenario description for exec mode
- Scenario lists filter out BOPIS button for non-BOPIS brands

**Files:** scenarios.js, App.jsx, ControlPanel.jsx.

---

### v0.9.40.0 — CYODD: Choose Your Own Delivery Date

**New feature:** Perishable food items (Williams-Sonoma exclusive) now support Choose Your Own Delivery Date (CYODD). Delivery trucks make regular routes but don't visit every location every day — this feature simulates that constraint with route-filtered date selection.

**New data file:** `src/data/deliveryRoutes.js`
- Route schedules: MWF, TTSa, Mon/Thu, Wed/Sat, Daily (Mon–Sat)
- Zip code prefix → route mapping (SF Bay Area, NYC, LA, Chicago, Pittsburgh)
- `getRouteForZip(zip)` — returns route schedule for a zip code
- `getAvailableDeliveryDates(zip, windowDays)` — generates available dates filtered by route + 2-day lead time
- `formatDeliveryDate(date)` — "Mon, Mar 5" format

**New delivery type:** `perishable` added to `deliveryTypes.js`
- Snowflake icon, sky-600 accent color, `isCYODD: true` flag
- `showDeliveryWindow: false` — user picks the date, not system-generated
- Added to `DELIVERY_GROUP_ORDER` after `shipToHome`

**Cart page changes (`CartPage.jsx` + `CartItemRow.jsx`):**
- `resolveDeliveryGroupType()` routes perishableFood items to `'perishable'` delivery group
- New delivery bar branch: ❄ Snowflake "Perishable Item" + ✓ "Expedited Cold Packaging" on left, "Choose Your Delivery Date" on right

**New component:** `src/components/checkout/DeliveryDatePicker.jsx`
- Inline calendar picker adapted from GiftCardModal.jsx's calendar pattern
- Shows month view where only route-appropriate days are selectable
- Sky-600 accent color for selected dates, sky-300 today ring
- Route label display (e.g., "Route: Mon, Wed, Fri")
- Perishable delivery confirmation after date selection

**Checkout integration (`CheckoutPage.jsx`):**
- `normalizeItem()` detects perishable items, sets `isPerishable: true`, no delivery window
- `groupCartItems()` adds third bucket for perishable items (between parcel and white glove)
- Perishable group header with Snowflake icon and sky-tinted info banner
- Per-item "Schedule Delivery" button → inline DeliveryDatePicker → date confirmation + "Change Date"
- `scheduledDates` state tracks selected dates per perishable item

**Control panel:** "CYODD Picker" toggle in Shopping Cart Features section (on/off).

**Data change:** `perishableFood` in `itemTypes.js` gets `cyodd: true` flag.

**Files:** deliveryRoutes.js (new), deliveryTypes.js, itemTypes.js, CartPage.jsx, CartItemRow.jsx, DeliveryDatePicker.jsx (new), CheckoutPage.jsx, ControlPanel.jsx, App.jsx, configSchema (CONFIG_META).

---

### v0.9.39.0 — Office infrastructure + images + room presets

**3 new item types** in `itemTypes.js` (34 total, up from 31):
- `desk` — Office/study desk, doorstep delivery, furniture-class
- `deskChair` — Office/task chair, doorstep delivery
- `fileCabinet` — Filing cabinet, parcel delivery

All three are in the `furniture` category with `subcategory: 'office'`.

**807 new product images processed:**
- ~303 PT LoveShackFancy images (beds, bedding, decor, outdoor, bath) added to `pottery-barn-teen/`
- ~504 office/study images (desks, chairs, bookcases, cabinets, lamps) added to new `office-study/` directory
- All registered in `productImages.js` with `PT +` and `OFFICE +` prefixes
- Total registered images: ~11,325 (was ~10,518)

**Room preset fixes** in `roomPresets.js` (28 presets, up from 27):
- **Home Office** preset fixed: replaced `accentChair` with real `desk` + `deskChair` + `fileCabinet`
- **Study** preset added (new): desk, 2 bookcases, 2 lamps, rug, 2 picture frames, candle
- **Dorm Room** preset updated: added `desk`
- **New House** home office section updated: replaced `accentChair` with `desk` + `deskChair` + `fileCabinet`

**Brand catalogs updated** with desk/deskChair/fileCabinet products:
- Pottery Barn: 5 desks, 4 chairs, 3 cabinets
- West Elm: 4 desks, 2 chairs, 1 cabinet
- Pottery Barn Teen: 3 desks, 2 chairs, 1 cabinet
- Rejuvenation: 1 desk, 1 chair

**New image directory:** `public/images/products/office-study/` for cross-brand office/study product images.

**Files:** itemTypes.js, productImages.js, roomPresets.js, pottery-barn.js, west-elm.js, pottery-barn-teen.js, rejuvenation.js.

---

### v0.9.38.0 — Gift indicator, styled details boxes, PB lilac links
- **Gift indicator:** Per-item "This is a gift" checkbox on CartItemRow for gift-eligible items (non-special, non-White-Glove). Stores `isGift` on item attributes. Checkout "Add Gift Options" button shows gift count when items are marked (e.g., "Gift Options · 3 items").
- **Styled details boxes:** New `Details Style` toggle (Current | Styled) in Shopping Cart control panel. Styled mode adds a 3px left-border accent in brand color, subtle tinted background, logo-font header with icon (Paintbrush for personalization, Gift for gift cards), ring on color swatches, and indented quote treatment for gift messages.
- **PB lilac links:** New `PB Link Color` toggle (Current | Lilac) — only visible when Pottery Barn is selected. Lilac mode changes action links to plum-lilac (#7B5E7B) with semi-bold weight across Cart and Checkout. Legal links (Terms, Privacy) stay blue (#11618c). Uses `onMouseEnter/Leave` for hover since inline styles override Tailwind hover classes.
- **Files:** CartItemRow.jsx (gift checkbox + styled boxes + lilac links), CartPage.jsx (prop threading), CheckoutPage.jsx (gift count badge + lilac action links), App.jsx (new settings, handleToggleGift, computed linkColor/linkWeight), ControlPanel.jsx (2 new toggles).

---

### v0.9.37.0 — Order confirmation page

New page completing the checkout funnel: Cart → Checkout → **Confirmation**.

**ConfirmationPage component** (`src/components/checkout/ConfirmationPage.jsx`):
- Success header with random 12-digit order number, email, red "Print Order Details" button
- Shipping Order Details section: shipping address (masked phone) + delivery/gift options
- Items grouped by delivery type in bordered cards, each showing:
  - Product image (120×120), name, SKU, delivery method
  - Price / Quantity / Item Total row (with sale/LTO styling)
  - Protection plan line if applicable
  - Delivery estimate with date window
- Payment & Billing section: billing address + order totals table (subtotal, shipping, protection plans, tax, order total)
- Payment method display (card type, last 4, expiry)
- Disclaimer about gift cards / merchant cards
- "You May Also Like" sidebar with 4 random products from brand catalog
- "Continue Shopping" button returns to empty cart
- Lazy-loaded (12.55 kB code-split chunk), ScreenID badge (`PAGE-CONFIRMATION`)

**App.jsx wiring:**
- New `orderData` state — snapshots cart items, address, payment at order time
- `handlePlaceOrder()` — deep copies cart, generates order number/email, clears cart + flyout + saved items, navigates to confirmation
- `handleContinueShopping()` — clears order data, returns to cart
- Empty-cart redirect skips confirmation page (cart is intentionally cleared)
- Three-page navigation: `'cart'` | `'checkout'` | `'confirmation'`

**CheckoutPage.jsx:** Both "PLACE YOUR ORDER" buttons wired to `onPlaceOrder` prop

---

### v0.9.36.1 — Standardize product image sizes

Unified product image dimensions across cart, checkout, and Save For Later views. Previously, only Pottery Barn had large images (250×225); all other brands used small 150×150 thumbnails.

**New sizing:** PB = 250×225 (landscape), all other brands = 250×250 (square) — consistently applied everywhere.

**CartItemRow.jsx:** Regular products, donation items, gift card/swatch icons (bumped icon size 40→52), and registry name max-width all updated to 250px wide.

**CheckoutPage.jsx:** Order review item images updated from 150×140 to brand-aware 250×225/250×250.

**CartPage.jsx:** Three Save For Later sections updated:
- Filled cart carousel: 160×160 → 250×250 (arrows repositioned to match)
- Empty cart cards mode: 180×180 → 250×250
- Empty cart rows mode: 120×120 → 250×250

---

### v0.9.36.0 — Room presets overhaul + gift card presets

Overhaul of cart builder presets: two new gift card presets, coherence fixes, and personalized items in youth presets.

**New presets (27 total, up from 25):**
- **Gift Card + Gift** — Physical gift card with personalized items; brand-themed gift messages (youth: birthday/graduation, home: wedding/housewarming, occasion: thinking of you)
- **eGift Card + Gift** — Digital gift card with curated gifts and auto-generated delivery date; same brand-themed message system

**Preset fixes:**
- **Housewarming Party** — Removed throw blanket + pillows (not housewarming gifts); added cutting board + guest towels
- **Back to School** — Restricted to PBK + PBT only; replaced generic items with personalized school gear (backpacks, towels, blankets, luggage)

**Personalized items added to youth presets:**
- Dorm Room: + personalizedBackpack, personalizedTowel, monogrammed pillow + throw
- Teen Bedroom: + personalizedBackpack, monogrammed pillow + throw
- Tween Room: monogrammed pillow + throw
- Child Bedroom: + personalizedBlanket
- Nursery: + personalizedBlanket

**New features:**
- `brandOnly` preset field — restricts presets to specific brands (like `wsOnly` but for any brand list)
- `giftMessages` preset field — brand-themed gift message pools with random selection
- CartBuilder shows brand abbreviation badges for brand-restricted presets (e.g., "PBK / PBT only")
- `buildPresetCart()` applies gift card details from message pools, with auto-generated recipient email and delivery date for eGift cards

**Screen ID coverage:**
- Added ScreenID badges to 4 components missing them: GiftCardModal (`MODAL-GIFT-CARD`), PersonalizationModal (`MODAL-PERSONALIZATION`), LegalModal (`MODAL-LEGAL-TERMS` / `MODAL-LEGAL-PRIVACY`), StorePickerFlyout (`FLYOUT-STORE-PICKER`)
- Threaded `execMode` + `showScreenIds` props from App.jsx to all 4 components

---

### v0.9.35.0 — Gift card modal system

Gift card editing modal with two form modes for physical and eGift cards.

**Data layer:**
- New `physicalGiftCard` item type — physical, shippable, gift-wrap eligible, BOPIS eligible
- Renamed existing `giftCard` label from "E-Gift Card" to "eGift Card"
- Added `physicalGiftCard` product arrays (5 denominations: $25–$500) to all 9 brand catalogs

**GiftCardModal component** (`src/components/checkout/GiftCardModal.jsx`):
- Two form modes auto-detected from `item.itemTypeId`:
  - Physical: To, From, 2 lines × 50 chars for printed gift message (all optional)
  - eGift: To, From, Recipient Email (required), Gift Message 250 chars, Delivery Date (required)
- Custom inline calendar grid with month/year navigation, today highlight, brand-colored selection
- Calendar supports up to 12 months in the future, past dates disabled
- Required field validation with red borders + inline error messages
- Lazy-loaded (10.55 kB code-split chunk)

**Cart display updates:**
- `CartItemRow.jsx`: Gift card details box shows filled-in fields only (To/From/Email/Message/Date)
- eGift cards show "Edit" link next to "Delivered via Email" badge
- Physical gift cards render with rose Gift icon (vs teal CreditCard for eGift)
- Physical gift cards show standard delivery bar (eGift cards remain suppressed)
- `CartPage.jsx`: Auto-generates demo gift card details in `normalizeItem()`
- `App.jsx`: Full modal wiring (state, handlers, lazy import, prop threading)

**Attribute shape:** `attributes.giftCardDetails: { to, from, message, messageLine2, recipientEmail, deliveryDate, isEGift }`

---

### v0.9.34.0 — Personalization / monogramming system

Full personalization system matching real WSI 3-step flow (Select Design → Edit Text + Color → Summary).

**Data foundation:**
- New `src/data/personalizationDesigns.js` — 8 design templates with live Google Fonts (Great Vibes,
  Oswald, EB Garamond, Patrick Hand, Montserrat, Bungee Shade, Cinzel, Schoolbell), universal + brand-
  specific color palettes, brand design ordering
- 6 new Google Fonts added to `index.html`
- 5 new item types: `personalizedBlanket`, `personalizedBackpack`, `personalizedTowel`,
  `personalizedLuggage`, `personalizedGift` — all with `personalizationRequired: true`
- New `personalized` category in `itemTypes.js` + added to 6 brand `categories` arrays

**Product images + catalogs:**
- Processed `pk-pt-personalization.zip`: 1,218 JPGs → 950 silo shots → 338 unique → 265 PBK + 65 PBT new
- 330 new entries registered in `productImages.js`
- PBK catalog: 4 personalized arrays (blankets, backpacks, towels, gifts)
- PBT catalog: 3 personalized arrays (backpacks, luggage, towels)
- MG catalog: 3 personalized arrays (gifts, towels, blankets)

**Cart display:**
- `CartPage.jsx` `normalizeItem()` auto-generates rich personalization data for demo items
- `CartItemRow.jsx` shows personalization box with design/text/color swatch, "Edit Design" button,
  non-return disclaimer. New `attributes.personalization` object (separate from legacy `monogram`)
- Personalization surcharge ($17 new, $15 legacy) included in line totals

**PersonalizationModal (3-step flow):**
- Lazy-loaded modal at `src/components/checkout/PersonalizationModal.jsx` (12 KB gzipped)
- Step 1: 3×3 design tile grid with live web font rendering, brand-colored selection
- Step 2: Text input with char counter (3 for monograms, 9 for names), live preview in
  selected font + color, horizontal color swatch picker
- Step 3: Summary with design/text/color/fee, APPLY button saves back to cart item
- Brand-aware: uses brand font, uiColor, brand-ordered designs, brand-specific colors

**App wiring:**
- `App.jsx`: `showPersonalization` state, `handleEditPersonalization` + `handleSavePersonalization`
  handlers, prop threading through CartPage → CartItemRow
- `AttributePanel.jsx`: "Personalization included ✓" badge for personalizationRequired items
  (replaces monogram toggle in cart builder)

---

### v0.9.33.6 — WE silo shot batch 4 (510 new images)

- **we-lots4.zip**: Extracted 6,650 JPGs → 1,504 silo shots → 525 unique after dedup → 510 new, 1 replaced (larger)
- 14 skipped (equal or better version already existed on disk)
- 507 new registry entries added to `productImages.js`
- **WE on disk**: 3,953 (was 3,546) | **Total registry**: ~10,518 entries

---

### v0.9.33.5 — WE + WS silo shot image batches (5,754 new images)

- **we-lots2.zip**: Extracted 5,618 JPGs → 2,138 silo shots → 1,808 unique after dedup → 1,808 registered
- **we-lots3.zip**: Extracted 4,802 JPGs → 1,756 silo shots → 1,453 unique after dedup → 1,449 registered
- **ws-lots2.zip**: Extracted 6,736 JPGs → 2,684 silo shots → 2,516 unique after dedup → 2,497 registered
- **Deduplication**: 17,156 total JPGs → 6,578 silo shots (filtered thumbnails, sub-5KB, lifestyle) →
  5,777 unique products (stripped alternate angles) → 5,754 net new entries (23 already registered)
- **WE on disk**: 3,546 (was 289) | **WS on disk**: 3,222 (was 725)
- **Overall**: ~10,011 registered entries, ~9,890 on disk across all brands

---

### v0.9.33.4 — Fix catalog miscategorizations + remove duplicates

- **PBT**: Moved 2 desk lamps from `diningTable` → `lamp` (Amelia Linen Scallop Desk Lamp variants)
- **RJ**: Moved Ava Ceramic Planters from `vase` → new `planter` section
- **WE**: Moved 2 bath items from `rug` → `bathTowelSet` (Thistle Jacquard Bath Mat + Runner)
- **GR**: Removed 6 duplicate products from `dinnerwareSet` (GR-816xxxx duplicates of existing
  GR-715xxxx entries: napkin rings, dinnerware set, napkins, coupe glasses, platter, salad plates)
- **WS**: Removed 2 dangling image refs (`ws-knife-010`, `ws-knife-014`) — no files on disk

---

### v0.9.33.3 — Image registry: wire up 88 catalog refs + fix 14 dangling keys

- **Wired up 88 catalog image keys** that had matching files on disk but weren't registered
  in `productImages.js`: WS (47 candle/glassware), PBK (18 furniture/rugs), GR (9 bedding),
  PBT (8 pillows/lamps), MG (3 tabletop), RJ (3 furniture).
- **Fixed 14 dangling references** — catalog products pointing to image keys with no file:
  - Registered `ws-orrefors-city-double-old-fashioned-glasses-set-of-2` → set-of-4 file
  - Mapped 9 PBT rug keys (`pt-rug-001` through `pt-rug-761`) to available rug images
  - Mapped 2 PBK open-box keys to matching clearance images
  - Removed 2 WS knife image refs (`ws-knife-010`, `ws-knife-014`) — no files, clean SVG fallback
- **Zero dangling image references remain** across all 9 brand catalogs.
- **Registry total**: ~4,257 entries (up from ~4,158).

---

### v0.9.33.2 — PB silo shots + full image registry sweep (all brands)

- **Added 809 new PB product silo shots** from `pb-lots2.zip` — white-background product photos
  covering tabletop/dinnerware (419), glassware/stemware (146), barware/cocktail (110),
  napkins/placemats/table linens (52), servingware/platters (35), flatware (13), bath (13),
  kitchen (9), decor (6), furniture (4), vases (1), rugs (1).
- **Deduplication**: Extracted 2,708 silo shots (files with `-c-c` suffix), filtered out 312
  broken thumbnails and 1,356 sub-5KB files, then deduplicated 1,352 files down to 820 unique
  products by grouping on base product name and keeping the largest file per group. 11 files
  overlapped with existing images, yielding 809 net new entries.
- **Hero shot upgrades** — replaced generic fallback images for 5 cart builder item types:
  - `dinnerwareSet`: now uses Cambria Stoneware Dinner Plates silo shot
  - `glasswareSet`: now uses Antique Cut Glass Champagne Flutes silo shot
  - `candle`: now uses Alabaster Heart Scented Candle silo shot
  - `vase`: now uses Artisan Drip Vase silo shot
  - `pictureFrame`: now uses Stowe Modern Metal Frame Set silo shot
- **Full image registry sweep** — audited every brand for images on disk but not in
  `productImages.js`. Registered 664 previously unregistered files:
  - PB: 110 (clearance items + sectionals with non-standard naming)
  - WS: 367 (blenders, cookware, kitchen products)
  - MG: 108 (crossbody bags, pouches, accessories)
  - WE: 69 (sofas, clearance)
  - RJ: 8 (faucets, rugs, misc)
  - GR: 2 (clearance items)
- **100% registration coverage** — every product image on disk now has a registry entry.
  ~4,136 files on disk, ~4,158 registered entries (slight overage from hero shot aliases).

---

### v0.9.33.1 — Furniture Only preset + remove Average Cart

- **Removed "Average Cart"** Quick Build preset — it was functionally identical to Quick Cart
  (random items from a pool with `pickRange: [1, 4]`).
- **Added "Furniture Only"** Quick Build preset — loads all 6 furniture types (sofa, dining
  table, bed frame, dresser, accent chair, bookcase). All items are White Glove delivery.
- **Collection matching** (`preferCollection: true`) — picks the first item randomly, extracts
  a collection keyword from its name, then tries to find products in other categories from the
  same collection line. Falls back to random if no match exists.
- **New helpers** in `products/index.js`: `getProductByCollection()` for keyword-based product
  lookup and `extractCollectionKeyword()` for extracting the lead word from product names.

---

### v0.9.33.0 — Order summary redesign + header alignment

**Order summary sidebar improvements** to reduce visual noise and make the totals section
the clear focal point:

- **Removed free shipping banner** — the tall gradient tile with truck icon and accent strip
  was competing with the order totals for attention.
- **Inline "Shipping: FREE" line** — free shipping is now a line item inside the totals panel
  with a green checkmark, keeping cost info in one place.
- **Bolder totals panel** — subtotal, shipping, and savings now live in a light `bg-gray-50`
  panel with `border-gray-200` border and slightly larger `text-[15px]` type.
- **Disclaimer updated** — removed "shipping" from the disclaimer text since shipping is now
  shown explicitly as a line item.

**Header alignment fixes:**

- **Top-aligned headers** — removed extra `pt-5` from the Shopping Cart heading wrapper so it
  aligns with the Order Summary heading on initial page load.
- **Order Summary downsized** — changed from `text-[32px]` (same as Shopping Cart) to
  `text-2xl` (24px), establishing a clear H1/H2 visual hierarchy.

---

### v0.9.32.1 — Allstate protection plan spacing fix

- Increased top margin on the Allstate protection plan checkbox module from `mt-3` (12px)
  to `mt-5` (20px) for better visual separation from the Remove / Save For Later links above.

---

### v0.9.32.0 — BOPIS Store Picker Flyout

**New feature**: "Switch to In-Store Pickup" store selector flyout, matching the real PB cart.

- **StorePickerFlyout** (`src/components/cart-page/StorePickerFlyout.jsx`) — right-sliding panel
  with ZIP code search, miles filter, and store results. Each store shows brand name, "Current
  Brand" badge, distance, and a "Free Store Pickup" CTA button (brand-colored).
- **Store data** (`src/data/stores.js`) — real store locations for all 6 BOPIS-enabled brands
  (PB, WS, WE, PBK, PBT, RJ) in the SF Bay Area and Sacramento. Includes helper functions for
  distance calculation, sorting, and radius filtering.
- **"Switch to In-Store Pickup" link** added to Ship-to-Home items in the delivery status block
  (only for BOPIS-eligible brands; excluded for special items and White Glove delivery).
- **Dynamic BOPIS rendering** in CartItemRow — selecting a store updates the delivery status
  block with real store name, address, and "Change Store" / "Switch to Shipping" action links.
- **Dynamic delivery group headers** — BOPIS group label now reads "In-Store Pickup - [Brand] |
  [Store Location]" from the selected store instead of hardcoded text.
- **App.jsx state**: `showStorePicker` + `itemStoreMap` manage store selection per item.
  Cleared on brand change and cart reset.
- Online-only brands (Mark and Graham, GreenRow, Dormify) never show the pickup link.

---

### v0.9.31.1 — Made-to-order red text fix + Final Sale messaging

- **Made-to-order warning** now renders in `text-red-600` (was `text-gray-700`), matching
  the monolith screenshots and the monogram/low-stock warning style
- **Final Sale messaging** added to CartItemRow — items with the `finalSale` attribute now
  display "Final-sale items cannot be returned or canceled." in red, matching made-to-order style
- The `finalSale` attribute already existed in the Cart Builder but had no cart-level rendering

---

### v0.9.31.0 — Delivery Status Block Redesign + Green Purge

**Delivery status block redesigned** to match the real PB cart screenshots:
- Replaced thin `border-t` separator with a **grey background block** (`bg-[#f5f5f5]`)
- Multiple checkmark status lines (In Stock, Made to Order, Free Shipping) stacked vertically
- Delivery date moved to its own line below status lines (was inline right-aligned)
- Added social proof text ("Over X people recently added this to their cart")
- Added "Made to Order" status line + cancellation note for White Glove items
- BOPIS items now show full store address (name, street, city/state/zip) with
  "Change Store | Switch to Shipping" action links
- Ship to Store items show store name + pickup date
- Added "Eligible for White Glove or Doorstep Delivery" bordered info box

**All green purged** from cart page — green was explicitly declared off-limits:
- `shipToHome` accent/badge colors changed from green (#16a34a) to neutral gray (#6b7280)
- All checkmark icons changed from `text-green-600` → `text-gray-800`
- Protection plan checkbox changed from green to brand color (`brand.uiColor`)
- Free swatch "Free" text changed from `text-green-600` → `text-gray-900`
- Removed colored accent bar (`h-[2px]`) between items entirely — grey delivery block
  and parent `divide-y` provide adequate separation
- Removed `Store` icon import (BOPIS store info now inside delivery block)

**New item attributes** auto-generated in `normalizeItem()`:
- `madeToOrder: true` for White Glove items
- `socialProof` text for every 3rd item

---

### v0.9.30.2 — All-Brand Image Registry Cleanup (113 more entries trimmed)

Completed the registry cleanup across all remaining brands (PT, RJ, PK, GR, MG, WS).

- Removed 110 opaque `imgNNx` entries: PT dorm (48), PT teen (7), PT rugs (12), RJ hardware catalog (24), PK (12), GR dinnerware (4), GR fabric (1)
- Removed 3 PK open-box clearance entries
- Fixed duplicate keys: `mg-celebration-vase` (MG), `rj-bayocean-outdoor-bar-stool-cover` (RJ)
- Fixed miscategorizations: `rj-regis-dome-sconce` moved Furniture→Chandeliers, `rj-traditional-gallery-rail` moved Furniture→Hardware
- Fixed inaccurate section headers: WS grills (9→19), WS products (64→22), and all affected sections
- Total: 113 entries + images removed
- Grand total registered: ~2,685 (was ~2,798)

---

### v0.9.30.1 — PB Image Registry Cleanup (1,421 images trimmed)

**Problem:** The v0.9.30.0 image import registered 2,645 PB images without sub-type caps,
resulting in bloated categories (549 pillows, 506 home decor, 491 "additional") and 371
opaque `imgNNx` batch imports with no descriptive names.

**Cleanup:**
- Removed all 371 opaque `imgNNx` batch imports (unnamed, unmappable to item types)
- Capped 11 oversized subcategories to ~40–80 each (kept alphabetic + material diversity)
- Fixed miscategorizations: 5 "frame border" bedding items moved from Frames → Bedding,
  2 throws moved from Home Decor → Throws, 30 open-box clearance items removed
- Merged 52 scent collection entries from "Additional" into Candles & Holders
- Removed 10 lifestyle shots, admin placeholders, and non-product entries
- **Net: 1,421 entries and images removed** (registry + disk)
- PB on disk: 1,589 (was 3,010) | Total registered: ~2,798 (was ~4,219)
- Bundle size: index chunk dropped 94KB (657KB → 563KB)

---

### v0.9.30.0 — Free Shipping Banner Redesign + 2,645 PB Product Images

**Free Shipping Banner:**
- Replaced generic green banner with brand-colored premium tile matching the credit card promo style
- Uses same warm neutral gradient (#f8f6f3 → #eee9e2), brand-colored Truck icon in tinted circle,
  "You've unlocked **free shipping**" copy hierarchy, and brand accent strip at bottom
- Both sidebar banners now form a cohesive visual pair

**Product Images — Pottery Barn (3 new ZIPs processed):**
- **pb-lots.zip** (3,255 raw): home decor, pillows, candles, botanicals, throws, lighting → 1,954 after dedup
- **pb-frames.zip** (377 raw): gallery frames, picture frames, hanging rails → 230 after dedup
- **pb-sheets.zip** (1,097 raw): sheets, bedding, quilts, comforters, duvets, shams → 693 after dedup
- 4,729 total images → 2,877 after dedup → 2,675 after cross-set dedup → **2,645 new images** (30 already existed)
- All registered in productImages.js with category section comments
- PB images on disk: ~3,010 total | Registered entries in productImages.js: ~4,100 total

---

### v0.9.29.0 — Cart Page Visual Redesign: Pixel-Perfect Styling Overhaul

- **CartItemRow completely restructured** to match the real PB/GreenRow cart screenshots. New layout: 3-column flex (image + details + price) PLUS a full-width delivery status bar at the bottom, separated by a border. Delivery info no longer lives inline in the middle column — it spans the entire item width with a green checkmark, "In Stock & Ready to Ship", delivery date, and ZIP code link.
- **Right price column redesigned** — shows line total, per-each pricing (with "each" suffix), Limited Time Offer/Sale text in red, strikethrough original price, and delivery surcharge. Previously price was duplicated in both middle and right columns.
- **Personalization section** added — when an item has the `monogram` attribute, renders a bordered section showing personalization price, design name, text, "Edit Design" link, and disclaimer. Monogram data auto-generated in `normalizeItem()`.
- **Colored accent bar** at the bottom of each cart item row, using the delivery group's accent color at 25% opacity. Ties items visually to their group.
- **Delivery group headers simplified** — replaced the rich icon-circle + badge + sublabel headers with clean text headings: group label, optional delivery window, and optional right-aligned action link (e.g., "Order Swatches Only" for Free Swatches).
- **Free Swatches own delivery group** — new `freeSwatch` group type in `deliveryTypes.js` with violet accent color and "Order Swatches Only" action link. Swatches no longer routed to Ship to Home.
- **Donation items get qty stepper** — removed `skipQuantity: true` from the donation item type. Donations now show a standard qty stepper instead of being locked to qty 1.
- **Charity logo SVGs** added to `charities.js` — each brand's charity has a styled SVG wordmark that renders in the donation item's image area, replacing the generic Heart icon.
- **Donation delivery bar** shows "Thanks for your contribution!" + "Switch to In-Store Pickup" link.
- **Swatch quantity display** changed from stepper to static "Quantity: X" text.
- **"Shopping Cart" heading** now has a "SHARE" icon + link right-aligned on the same line.
- **Save For Later redesigned** as a horizontal card carousel — product cards with image, heart overlay, name, price, "QTY: 1", "Free Shipping", dark "MOVE TO CART" button, and "REMOVE" link. Left/right arrow navigation for scrolling.
- **Green free shipping banner** added to CartOrderSummary — "Congrats! You get free shipping." with "Terms and exclusions may apply" link, positioned between heading and totals.
- **Credit Card promo banner untouched** — preserved exactly as designed in the Order Summary sidebar.

### v0.9.28.0 — Cart Page Redesign Phase 2: Special Item Types (Gift Cards, Swatches, Donations)

- **3 new item types** in `itemTypes.js`: `giftCard` (E-Gift Card), `freeSwatch` (Free Swatches), and `donation` (Donation). Each has behavioral flags (`isPhysical`, `isFree`, `isDonation`, `skipQuantity`, `skipProtection`) that CartItemRow reads for conditional rendering.
- **New `special` category** added to `itemTypes.js` and to all 9 brands' category arrays in `brands.js`. Gift cards and swatches are available for every brand; donations are added via the widget (not the Cart Builder picker).
- **New `digital` delivery group type** in `deliveryTypes.js` — teal-colored group for email-delivered items (gift cards, donations). Badge: "Instant". Added to `DELIVERY_GROUP_ORDER` after `shipToStore`.
- **Product catalogs** — All 9 brands now include gift card denominations ($25/$50/$100/$250/$500) and 2–4 brand-appropriate fabric swatch packs (e.g., Performance, Linen, Velvet, Leather for furniture brands; Table Linen for WS; Bedding Fabric for Dormify).
- **Donation widget conversion** — Donation changed from local `useState` in CartPage to a real cart line item created via `useCart.addItem()`. New `handleAddDonation()` in App.jsx creates the cart item; CartPage derives donation state from `items.find(i => i.itemTypeId === 'donation')`. Removing the donation uses the standard cart removal flow with undo notification.
- **CartItemRow special rendering** — Special items show a colored icon (CreditCard/Heart/Palette) instead of a product photo; gift cards and donations hide the qty stepper; all special items skip delivery status dots, attribute badges, and protection plans. Free swatches show "FREE" badge in green. Donations show charity name and "Tax Deductible" note. Actions show "Remove" only (no "Save for Later").
- **CartOrderSummary donation line** — Donations appear as a separate "Charitable Donation" line below savings, excluded from the product subtotal item count.
- **Pricing update** — `calculateCartTotals()` in `pricing.js` separates donations from product items: no discounts/surcharges applied to donations, not counted in product item count, included in grand total but not taxed. Returns new `donationTotal` field.
- **ItemTypePicker** — Filters out `donation` from the category picker grid (donations are added via the widget only).
- **`resolveDeliveryGroupType()`** — Routes `giftCard`/`donation` → `digital`, `freeSwatch` → `shipToHome` before any attribute checks.

**Modified:** `src/data/itemTypes.js`, `src/data/deliveryTypes.js`, `src/data/brands.js`, `src/data/products/*.js` (all 9), `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/CartItemRow.jsx`, `src/components/cart-page/CartOrderSummary.jsx`, `src/App.jsx`, `src/components/cart-builder/ItemTypePicker.jsx`, `src/utils/pricing.js`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.27.0 — Cart Page Redesign Phase 1: Attribute-Driven Delivery Groups

- **6 delivery group types** with distinct visual treatments: Ship to Home (green), Front Door Delivery (blue), White Glove Delivery (violet), Pick Up In Store (orange), Ship to Store (cyan), Backordered (amber). Each group has its own accent-colored icon, stock badge pill, sublabel, and delivery window parameters.
- **New `deliveryTypes.js` data registry** — Central source of truth for all delivery group visual metadata (colors, icons, badges, surcharge labels, date generation ranges).
- **Attribute-driven grouping** — Delivery group is now resolved from item attributes set in the Cart Builder (`bopis`, `shipToStore`, `whiteGlove`, `doorstep`), not hardcoded from item type. New `resolveDeliveryGroupType()` function reads attributes first, then falls back to scenario fields and item type defaults.
- **2 new cart item attributes**: `limitedTimeOffer` (urgency badge with 4 options: "Ends Today", "Ends Tomorrow", etc.) and `lowStock` (scarcity messaging with 4 options: "Only a few left", "Only 2 left", etc.). Both are always eligible and configurable in the Cart Builder's Attribute Panel.
- **DeliveryGroup.jsx visual overhaul** (~20 → ~65 lines) — Accent-colored circular icon, stock badge pill, sublabel context, item count, and colored bottom border per group type.
- **CartItemRow.jsx badges** — New attribute-driven badges: amber scarcity warning (lowStock), red urgency badge (limitedTimeOffer), delivery surcharge line with amount, and store name for BOPIS/Ship to Store items.
- **`groupByDelivery()` rewrite** — From 2-group filter (parcel/white glove) to Map-based 6-group system using `DELIVERY_GROUP_ORDER` for consistent display ordering.
- **`generateDeliveryWindow()` expansion** — Per-group-type date ranges (e.g., BOPIS = "Ready Today", White Glove = 14–28 days out, Backorder = 30–60 days out).
- **Save For Later setting rename** — `savedForLaterDisplay` values renamed from `'standard'/'carousel'` to `'rows'/'cards'` for clarity. ControlPanel labels updated to "Row List" / "Card Carousel".

**Modified:** `src/data/deliveryTypes.js` (NEW), `src/utils/eligibility.js`, `src/components/cart-builder/AttributePanel.jsx`, `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/DeliveryGroup.jsx`, `src/components/cart-page/CartItemRow.jsx`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.26.8 — PBT Image Wiring Pass (2 products)

- **Wired 2 PBT catalog products** to already-registered `pt-dorm-*` images:
  - `Hampton Classic Desk` → `pt-dorm-hampton-desk`
  - `Beadboard Canopy Bed` → `pt-dorm-beadboard-bed`
- **Full 6-brand audit**: Verified all remaining brands (WE, PBK, PBT, MG, RJ, GR) for unwired products with matching registered images. Only these 2 PBT products had viable matches — all other unimaged products genuinely lack registered photos.

**Modified:** `src/data/products/pottery-barn-teen.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.26.7 — PB Beds, WS Grills, WE Sofas & Lamps, MG Pillows & Candles (52 images, 48 catalog products)

- **52 new product images** across 5 brands/6 categories: PB beds (10), WS grills/accessories (10), WE sofas (12), WE lamps (9 + 1 chandelier), MG pillows (5), MG candles (5).
- **PB bedFrame** grows from 5 to 14 products — 12 now have images. New beds include Winslet, Summerville Four-Poster, Marina Cane, Estelle Canopy, and more.
- **WS outdoorGrill** grows from 3 to 13 products — all with images. Covers Hestan, Traeger, Weber, Cuisinart, plus grilling accessories (tool sets, mitts, prep trays).
- **WE sofa** grows from 5 to 15 products — all with images. Existing 4 unimaged products wired to previously-registered images. Added Laurent, Dominick, Brannon, Marin, and sectional variants.
- **WE lamp** grows from 3 to 12 products — 10 now have images. Carmen, Asymmetry, Form Studies, Quinn, and Overarching Floor Lamp among the additions.
- **MG pillow** grows from 2 to 7 products — all with images. Fills the 0% gap.
- **MG candle** grows from 2 to 7 products — all with images. Fills the 0% gap.
- **Catalog totals**: PB 187→196, WS 281→291, WE 100→119, MG 45→55.
- **productImages.js** updated with 39 new entries (some new images mapped to existing keys). Total registered: ~1,566.
- On-disk image count: ~2,136 → ~2,188.
- **Image wiring pass**: Connected 47 existing catalog products to already-registered images that were sitting unused (no new images, just adding `image:` fields). WS: 252→283 covered. PB: 155→177 covered. Wired WS food, sofas, dining, bed, dresser, chairs, bookcase, lamps, candles, glassware, dinnerware, rugs, pillows, towels. Wired PB sofas, dining tables, beds, bookcases, chairs, lamps, rugs, pillows.

**Modified:** `src/data/productImages.js`, `src/data/products/pottery-barn.js`, `src/data/products/williams-sonoma.js`, `src/data/products/west-elm.js`, `src/data/products/mark-and-graham.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.26.6 — WS Knives & Cutting Boards (22 images, 21 catalog products)

- **22 new WS product images**: 12 knife sets (Wusthof, Miyabi, Shun, Zwilling, Global) + 10 cutting boards (walnut, teak, acacia, olivewood). From 1,088 raw files deduped to 179 product families → 22 selected.
- **WS knifeSet** grows from 3 to 14 products — all with images. Fills the last major WS kitchen gap.
- **WS cuttingBoard** grows from 3 to 13 products — all with images.
- **WS catalog** total: 260 → 281 products.
- **productImages.js** updated with 22 new entries. Total registered: ~1,527.
- On-disk image count: ~2,114 → ~2,136.

**Modified:** `src/data/productImages.js`, `src/data/products/williams-sonoma.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.26.5 — PBT Rugs, WE Cabinet Hardware, WS Appliances (85 images, 47 catalog products)

- **85 new product images** across 3 sets: PBT rugs (15), WE cabinet/drawer hardware (27), WS kitchen appliances (43). From 2,525 raw files deduped and selected.
- **PBT catalog** grows from 80 to 89 products (+9 rugs). Fills the 0% rug gap — PBT now has 12 rug products, all with images.
- **WE catalog** grows from 79 to 100 products (+21 cabinet hw). Fills the 0/9 cabinetHardware gap — all 30 hardware products now have images (existing 9 wired to WEHW images + 21 new).
- **WS catalog** grows from 243 to 260 products (+17 appliances). Fills 4 of 6 zero-coverage appliance categories: espressoMachine (3→10), blender (3→7), standMixer (3→8), foodProcessor (all 3 wired). Also wired existing knifeSet and cuttingBoard products to their already-registered images.
- **productImages.js** updated with 85 new entries. Total registered: ~1,420 → ~1,505.
- On-disk image count: ~2,029 → ~2,114.

**Modified:** `src/data/productImages.js`, `src/data/products/williams-sonoma.js`, `src/data/products/west-elm.js`, `src/data/products/pottery-barn-teen.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.26.4 — PB Furniture + GR Dinnerware Images (180 images, 102 catalog products)

- **180 new product images** across 5 sets: PB lamps (40), PB tables (40), PB chairs (35), PB sofas (35), GR dinnerware (30). From 2,352 raw files deduped to ~990 unique → 180 selected.
- **PB catalog** grows from 109 to 187 products (+78): 26 sofas, 17 tables, 18 chairs, 17 lamps. PB was the weakest brand at 39% coverage — now significantly improved.
- **GR catalog** grows from 93 to 117 products (+24 dinnerware). Fills the critical gap: GR had 0/11 dinnerware images despite tabletop being GR's artisan signature.
- **productImages.js** updated with 180 new entries. Total registered: ~1,240 → ~1,420.
- On-disk image count: ~1,849 → ~2,029.

**Modified:** `src/data/productImages.js`, `src/data/products/pottery-barn.js`, `src/data/products/green-row.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.26.3 — Rejuvenation Chandeliers + Pendants (45 images)

- **45 new RJ chandelier/pendant images** from 1,058 raw files (deduped to 138 unique → 89 lighting → 45 selected). Fills the biggest gap: RJ had 0/7 chandelier images despite being the lighting brand.
- **RJ catalog** grows from 119 to 164 products. Chandelier array: 7 → 52 products.
- **productImages.js** updated with 45 new `rj-*` entries. Total registered: ~1,195 → ~1,240.
- On-disk image count: ~1,804 → ~1,849.

**Modified:** `src/data/productImages.js`, `src/data/products/rejuvenation.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.26.2 — PB Cart Image Thumbnails (250×225)

- **Pottery Barn cart thumbnails** now render at 250×225 (landscape), matching PB's real
  cart layout. Other brands remain at 150×150 (square).
- Brand-aware sizing in `CartItemRow.jsx` — container width/height keyed off `brand.id`.

**Modified:** `src/components/cart-page/CartItemRow.jsx`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.26.1 — Multi-Brand Product Image Expansion (310 images, 7 brands)

- **310 new product images** across 7 brand/category sets, expanding from ~1,523 to ~1,804 files on disk and ~885 to ~1,195 registered entries.
- **Green Row** (+50 images, +49 catalog products): Lamps, pillows, throws, tables, sconces, bath towels, dining. GR jumps from 31 to 81 registered.
- **Mark & Graham** (+60 images, +16 catalog products): Vases, wine chillers, throws, decanters, gift sets, entertaining. MG jumps from 12 to 72 registered. 44 gift/travel/accessory items registered as images but correctly excluded from home item catalogs.
- **Pottery Barn Kids** (+45 images, +41 catalog products): Beds, cribs, dressers, rugs, quilts, chairs, bookcases. PBK jumps from 53 to 98 registered.
- **Rejuvenation** (+50 images, +47 catalog products): Sofas, dining tables, beds, sideboards, ottomans, counter stools, outdoor furniture. RJ jumps from 44 to 94 registered.
- **Pottery Barn Teen** (+25 images, +22 catalog products): Lamps, pillows, quilts, beds, shelves, bean bags. PBT jumps from 150 to 175 registered.
- **Williams-Sonoma Barware** (+50 images, +48 catalog products): Cocktail glasses, wine glasses, tumblers, flatware, placemats. 40 glasswareSet entries alone.
- **Williams-Sonoma Candles** (+30 images, +29 catalog products): Scented candles, taper candles, holders, diffusers, hand soaps, essential oils.
- **Deduplication pipeline**: 5,983 raw files → 1,844 unique products → 310 selected. Removed browser download dupes, thumbnails, generic numbered files, and variant angles. Capped per-brand to avoid oversaturation.
- **Saturation awareness**: Brands with 100+ existing images (PBT) got smaller additions. WS (already 570) got targeted barware/candle additions only.

**Modified:** `src/data/productImages.js`, `src/data/products/green-row.js`, `src/data/products/mark-and-graham.js`, `src/data/products/pottery-barn-kids.js`, `src/data/products/rejuvenation.js`, `src/data/products/pottery-barn-teen.js`, `src/data/products/williams-sonoma.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`, `CLAUDE.md`, `DEV-GUIDE.md`

---

### v0.9.26.0 — Cart Builder Preset Reorganization + Brand-Aware Styling

- **25 presets organized into 4 sections**: Quick Builds (3), Rooms (10), Unique Rooms (5), Events (7). Section headers with brand-tinted horizontal rules visually group presets in both Quick Start and Custom Mode seed grids.
- **New "Quick Cart" preset** (first button): Builds a completely random cart of 3–8 items from any available item type with random quantities 1–3. Uses `isQuickCart` flag with dynamic item generation from `ITEM_TYPES`.
- **Renamed "Quick Purchase" → "Average Cart"**: Now picks a random 1–4 items (was fixed at 1). Uses new `pickRange: [1, 4]` field for range-based random sampling in `buildPresetCart`.
- **4 new presets**: Studio Apartment (🏢, Unique Rooms), Housewarming Party (🎉, Events), Holiday Entertaining (🎄, Events). New House moved from standalone to Events section.
- **New data exports**: `PRESET_SECTIONS` (section grouping), `PRESET_MAP` (O(1) preset lookup by ID). CartBuilder iterates sections for grouped rendering.
- **Brand-aware styling throughout Cart Builder**: Choice screen buttons, loaded preset tiles, "Add to Cart" button, "Load Shopping Cart" button, and section headers all use `brand.uiColor` instead of hardcoded indigo/amber/green/gray-900. Matches the Control Panel's brand-aware approach from v0.9.23.0.
- **CartPreview accepts `brandColor` prop** for the Load Shopping Cart button.
- **Shared `renderPresetTile` and `renderSectionGrid` helpers** in CartBuilder eliminate duplicate tile rendering logic between Room Mode and Custom Mode.

**Modified:** `src/data/roomPresets.js`, `src/components/cart-builder/CartBuilder.jsx`, `src/components/cart-builder/CartPreview.jsx`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`, `CLAUDE.md`, `DEV-GUIDE.md`, `USER-GUIDE.md`

---

### v0.9.25.11 — Documentation Overhaul

- **Comprehensive doc audit and fix** across all 5 documentation files to eliminate accumulated staleness from v0.9.22.0 through v0.9.25.10.
- **CLAUDE.md**: Version header updated from v0.9.22.0 → v0.9.25.11. Project structure tree updated with correct image counts (was ~250 total, now ~1,523), added 5 missing brand directories (PBK, PBT, MG, GR + WS filled in), added missing `charities.js`. "Completed" section updated with 5 features added since v0.9.22.0 (Save for Later, donation widget, sale/holiday banners, registry display, brand-aware Control Panel). Item type count 22→28, preset count 20→21, settings count 30+→36.
- **IMAGE-TRACKER.md**: Coverage summary table completely rebuilt — 6 of 9 brand rows had wrong numbers (PB, WS, WE, PBT, MG, DM were all incorrect). Totals corrected from 76 [x] / 4 [~] / 51 [ ] to 105 [x] / 3 [~] / 38 [ ]. Header counts updated (~1,357→~1,523 on disk, ~778→~885 registered). PBT inventory updated (69→150 files), WE inventory updated (212→241, added hardware sub-section). Tier 2+3+Top 10 priority sections completely rewritten — old text described needs that were already fulfilled.
- **DEV-GUIDE.md**: Component Registry versions updated for App.jsx (v0.9.23.1→v0.9.25.11), ControlPanel.jsx (v0.9.25.0→v0.9.25.11). Data layer table: item types 21→28, presets 20→21, productImages ~778→~885, settings 30+→36.
- **USER-GUIDE.md**: Fixed NLA Controls setting count (8→7).
- **productImages.js**: Header comments updated with accurate per-brand counts (WE 143→176, PB 98→95, PT restructured).

**Modified:** `CLAUDE.md`, `IMAGE-TRACKER.md`, `DEV-GUIDE.md`, `USER-GUIDE.md`, `src/data/productImages.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.10 — WS Candles & Home Fragrance (23 New Products)

- **23 new WS candle & home fragrance images**: French Lavender, Pink Grapefruit, Bordeaux Fig, Iced Evergreen, Sunny Orange Citrus, Winter Berry Figural, and Winter Forest Ornament candles. Plus accessories (Warmer Lamp, Glass Cloche, Taper Holder, Snuffer & Trimmer, Hurricane Holders), taper candles (Tiny Tapers, Taper Set, Gold/Silver Holders), and home fragrance (Bordeaux Fig/Meyer Lemon/Winter Forest Oils, Lavender/Winter Forest Diffusers, Potpourri, Citrus Sage). WS candle category jumps from 2 to 25 products.
- **WS candle flips from `[~]` fallback to `[x]` real**. WS now has only 3 fallback categories remaining (vase, pictureFrame, planter).
- **Faster pipeline**: Descriptive filenames enabled zero visual inspection — all 23 products categorized entirely from filenames. 358 raw → 23 unique (93.6% reduction).
- **WS directory**: 547 → 570 files on disk, 180 → 203 registered.

**Modified:** `src/data/productImages.js`, `src/data/products/williams-sonoma.js`, `IMAGE-TRACKER.md`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.9 — WS Glassware & Dinnerware (21 New Products)

- **19 new WS glassware images**: Ribbed cocktail/highball/café glasses, champagne coupes, bee collection, hobnail tumblers (2 colorways), espresso cups, Mexican hand-blown confetti, faceted wine goblets, smoke tinted stemware, Tritan outdoor set, double-wall coffee glasses (2 styles), recycled glass margarita set, faceted entertaining set, working glass tumblers with lids. WS glassware jumps from 3 to 22 products.
- **2 new WS dinnerware images**: Easter Bunny collection and Morris & Co. Blue collection. Found in the glassware ZIP as bonus items.
- **WS glasswareSet and dinnerwareSet both flip from `[~]` fallback to `[x]` real**. WS now has only 4 fallback categories remaining (vase, candle, pictureFrame, planter).
- **Deduplication**: 96 raw → 21 unique (78.1% reduction). Skipped 48 macOS resource forks, 24 browser download dupes, 1 espresso machine (wrong category), named 2 dinnerware items.
- **WS directory**: 526 → 547 files on disk, 159 → 180 registered.

**Modified:** `src/data/productImages.js`, `src/data/products/williams-sonoma.js`, `IMAGE-TRACKER.md`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.8 — PBK Category Cleanup

- **Removed 4 inappropriate categories from Pottery Barn Kids**: sofa, diningTable, chandelier, glasswareSet. PBK is a baby/kids brand — these adult home categories don't belong.
- **Dropped 7 products**: Anywhere Sofa Lounger, My First Anywhere Chair (sofa), Carolina Activity Table, My First Play Table (diningTable), Capiz Pendant Light, Dahlia Chandelier (chandelier), Acrylic Tumbler Set (glasswareSet).
- **IMAGE-TRACKER updated**: PBK goes from 16 active categories → 12. Remaining gaps: dresser, pillow only.
- **No image changes** — none of the dropped products had registered image keys.

**Modified:** `src/data/products/pottery-barn-kids.js`, `IMAGE-TRACKER.md`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.7 — WS Sofas & Lamps (23 New Products)

- **12 new WS sofa images**: Bedford, Camile (with Samuel & Sons fringe), Capri, Cypress Modular, Ghent Slope Arm, Inez, Laguna, Matson, Olsen, Presidio, Soho, Valencia. WS sofa category jumps from 2 to 14 products. Completes the last `[~]` fallback in WS furniture.
- **11 new WS lamp images**: Barlowe, Cadmus Adjustable, Lyons (Josh Young collab), Linear Adjustable, Louise, Merlin, Morgana, Morris Task, Otto, Parkington Articulating, Reagan Gesso — all floor lamps. WS lamp category jumps from 2 to 13.
- **WS now fully covered**: All 27 active WS categories now have real brand-specific product photos (`[x]`). Zero fallbacks remaining.
- **Deduplication**: 450 raw (303 sofas + 147 lamps) → 23 unique (94.9% reduction). Skipped sleeper variants, slipcovered/upholstered duplicates, collab recolors, mystery numbered files, non-category items (rugs, coffee tables, ottomans, accent tables).
- **WS directory**: 503 → 526 files on disk.

**Modified:** `src/data/productImages.js`, `src/data/products/williams-sonoma.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.6 — WS Furniture & Home Images (19 New Products)

- **19 new WS furniture and home images**: Fills 10 of WS's 11 generic-fallback categories with real brand-specific product photos. Only sofa and lamp remain as fallbacks.
- **Rugs (4)**: Adelaide, Elise, Fleur, and Mystic Medallion hand-knotted rugs — premium WS Home pieces.
- **Dining tables (3)**: Montauk Round, Radius Extendable Oval, Tamo Ash Round — mid-century and contemporary styles.
- **Bedding/throws (3)**: Jacquard Coverlet, Jacquard Duvet, Morris & Co Blue Bell Duvet Cover.
- **Dressers (2)**: Cane 6-Drawer Dresser and Lewis Bar Cabinet — storage furniture.
- **Accent chairs (2)**: Baldwin Dining Chair and Saratoga Upholstered Dining Chair.
- **Other (5)**: Radius Bed (bedFrame), Amelia Linear Pendant (chandelier), Paisley Jacquard Pillow Cover (pillow), Solid Ribbed 6-Piece Towel Set (bathTowelSet), Wells Open Shelving (bookcase).
- **WS catalog expanded**: `williams-sonoma.js` grows with 19 new products wired to real images across 10 categories.
- **Deduplication**: 306 raw → 19 unique (93.8% reduction). Skipped 58 mystery/numbered files, coffee tables, fireplace screen, desk (no matching categories), 230+ alternate angles/thumbnails/finishes.
- **WS directory**: 484 → 503 files on disk.

**Modified:** `src/data/productImages.js`, `src/data/products/williams-sonoma.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.5 — WS + WE + MG + PB Clearance Images (107 New Products)

- **22 new WS clearance images**: Le Creuset (9 — french oven, braiser, soup pot, heritage dishes, stoneware baker, cocotte, 18-pc set), Staub (4 — french oven, petite, dutch oven, baking dishes), All-Clad D5 (5 — 10-pc set, essential pan, fry pans, saucepan, NS Pro), GreenPan Stanley Tucci (2), Galaxy Desserts (2 — sticky buns, morning buns). Massive cookwareSet expansion.
- **3 new WE pillow images**: Silk Arrow, Dash Silk, and Channeled Weave pillow covers from batch 1 that weren't previously registered. Batch 2 ZIP was ~95% duplicate of batch 1.
- **12 new MG clearance images**: First-ever MG product photos. Celebration collection (vase, serving bowls, wine bucket, tray), Sanderson ceramics (frame, catchall), barware (wine chiller, outdoor wine glasses), tabletop (raffia placemat, block-print napkins, marble coasters), dipped ceramic pitcher vase.
- **70 new PB clearance images**: Massive expansion across 15 categories. Sofas (4 — Josie, Pacifica, Comfort, Pearce), dining (3 — Toscana collection), beds (2), dressers/cabinets (5 — Aubrey collection, Bodhi, Laguna), accent chairs (3), bookcases (2 — Livingston), lamps (1), chandeliers (2), rugs (4), pillows (6), bedding (9), dinnerware (10 — Cambria, Puebla, Capitola, + more), glassware (2), bath (1), candles (6), vases/decor (7).
- **WS catalog expanded**: `williams-sonoma.js` cookwareSet grew from 3 to 21 entries with real product names and images from Le Creuset, Staub, All-Clad, and GreenPan.
- **WE catalog expanded**: `west-elm.js` added 3 new pillow covers, 2 quilts, 2 ornaments. Now 74 products.
- **MG catalog expanded**: `mark-and-graham.js` grew from 17 to 28 products with real clearance product names across vase (4), pictureFrame (4), dinnerwareSet (7), glasswareSet (6).
- **PB catalog expanded**: `pottery-barn.js` grew from 41 to 87 products. Image coverage jumps from 2 categories to 15.
- **MG directory created**: `public/images/products/mark-and-graham/` (brand-new, 120 files on disk, 12 registered).
- **Image totals**: WS 408→484, WE 155→212, PB 103→205, MG 0→120 files on disk. Registry grows from ~585 to ~692 entries.

**Modified:** `src/data/productImages.js`, `src/data/products/williams-sonoma.js`, `src/data/products/west-elm.js`, `src/data/products/mark-and-graham.js`, `src/data/products/pottery-barn.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.4 — GreenRow + Rejuvenation Clearance Images (75 New Products)

- **31 new GreenRow product images**: Deduplicated from 105 originals (68.6% reduction). First-ever GR product photos — reveals a strong artisan tabletop line (ceramics, linens, woven goods).
- **44 new Rejuvenation product images**: Deduplicated from 301 originals (83.1% reduction). Expands RJ well beyond cabinet hardware into lighting, bedding, rugs, and decor.
- **GR catalog expanded**: `green-row.js` grew from 22 to 38 products. Added `dinnerwareSet` (9 items!) and `glasswareSet` (1 item) — categories GR's clearance proves they carry. Real product names replace all previous placeholders in 11 categories.
- **RJ catalog expanded**: `rejuvenation.js` grew from 30 to 56 products. Added `bathTowelSet` category (2 hydrocotton towels), 14 new hardware pieces (Lyle, Tumalo, Fenton, Brookside, faucets, house numbers), 3 sconces, 2 lamps, 7 duvets/quilts, and assorted furniture/decor.
- **GR directory created**: `public/images/products/green-row/` (brand-new). RJ directory grew from 41 → 92 files.

**Modified:** `src/data/productImages.js`, `src/data/products/green-row.js`, `src/data/products/rejuvenation.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.3 — PB Kids Clearance Images (53 New Products)

- **53 new PB Kids product images**: Deduplicated from 165 originals (68% reduction). Sourced from PBK clearance section — the first real images for this brand.
- **Created `pottery-barn-kids/` image directory**: Brand had zero product photos before this.
- **10 categories now covered**: bedFrame (3), accentChair (8 — Anywhere Chairs + Dream Gliders), bathTowelSet (9 hooded towels), rug (3), vase/seasonal decor (3), bookcase (1), lamp (1), throwBlanket (1), pictureFrame (1), dinnerwareSet (1).
- **Catalog expanded**: `pottery-barn-kids.js` now has image keys wired across all covered categories. 31 of 38 products have real photos.
- **Deduplication**: Collapsed thumbnail variants (`-t-c`, `-m-c`), browser download duplicates `(1)`/`(2)`, alternate angles, and tiny placeholder images. Kept the best/largest shot per unique product.

**Modified:** `src/data/productImages.js`, `src/data/products/pottery-barn-kids.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.2 — West Elm Clearance Images (42 New Products)

- **42 new West Elm product images**: Deduplicated from 588 originals (90.5% reduction). Sourced from WE clearance section for broad category coverage.
- **Filled 12 sparse categories**: diningTable (3), bedFrame (2), dresser (4), accentChair (2), bookcase (1), lamp (1), chandelier (1), rug (3), throwBlanket/bedding (9), dinnerwareSet (4), glasswareSet (2), bathTowelSet (4), planter (1), vase/decor (2), pillow (2 new sets), sofa (1 new — bacall).
- **Catalog expanded**: `west-elm.js` grew from 47 to 66 products with `image` keys pointing to real photos.
- **Smart dedup**: Skipped 5 pillow images and 3 sofa images that already had coverage in the existing WE pillow/sofa collections. Eliminated 85 tiny 60×34px thumbnail stubs, browser download duplicates `(1)`/`(2)`, `-q-c` quality variants, and alternate angle shots.

**Modified:** `src/data/productImages.js`, `src/data/products/west-elm.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.25.1 — PB Teen Decor Images (69 Products)

- **69 new PB Teen product images**: Deduplicated from 206 originals (67% reduction). Covers teen/tween decor across shelves, lighting, mirrors, storage, bedding, and accessories.
- **Product categories**: Neon wall lights (4), table lamps (4), floating shelves (5), mirrors/pinboards (7), storage organizers (9), hampers (3), bedding (3), sports decor (4), LoveShackFancy collection (15), Hello Kitty collection (5), Lilly Pulitzer pieces (2), Harry Potter mirror, Wicked vanity items (2), dressers/nightstands (3), and more.
- **Catalog wired**: `pottery-barn-teen.js` expanded from 26 to 56 products with `image` keys pointing to real photos. All 14 catalog categories now have real imagery.
- **Deduplication**: Collapsed thumbnail variants (`-t-c`), medium variants (`-m-c`), alternate angles, dimension-only duplicates, jewellery/jewelry spelling variants, and open-box duplicates. Skipped 15 tiny `img*` files under 10KB (broken/placeholder images).

**Modified:** `src/data/productImages.js`, `src/data/products/pottery-barn-teen.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---


### v0.9.25.0 — Registry Gift-Wrap Redesign + Cart Sort Order

- **Registry "Ribbon" mode redesigned**: Product image gets a subtle brand-colored border (gift wrapping) with a cheerful rose-pink gift bow icon on the top-right corner. "Gift for Emily & James" shown below the image in readable 12px text. No diagonal banners, no extra rows — the treatment lives entirely on the product image.
- **Registry default → Off**: Registry Display now defaults to "Off" (no indicator). Four modes: Off, Ribbon, Grouped, Card.
- **Cart Sort Order toggle**: New "Added / Delivery" toggle in Shopping Cart section. "Added" preserves insertion order; "Delivery" sorts items within each delivery group by soonest delivery date first. Parses `"Mon. DD - Mon. DD"` date strings for comparison.
- **Worst-case registry name**: Added long name with apostrophes and hyphens to the pool for stress testing. Text constrained to `max-w-[150px]` to wrap gracefully.
- **Carousel divider removed** (v0.9.24.1): Full-width grey `border-t` stripped from ProductCarousel sections.

**Modified:** `src/components/cart-page/CartItemRow.jsx`, `src/components/cart-page/CartPage.jsx`, `src/components/controls/ControlPanel.jsx`, `src/App.jsx`, `src/data/roomPresets.js`, `src/components/layout/ProductCarousel.jsx`, `index.html`, `package.json`

---

### v0.9.24.1 — Remove Cart/Carousel Divider Line

- **Fix**: Removed the full-width grey `border-t` from ProductCarousel sections that created a harsh divider line between the cart content and the "You May Also Like" / "Recently Viewed" carousels. The carousels now flow naturally below the cart with padding-only spacing — no visible rule.

**Root cause:** `ProductCarousel.jsx`'s `<section>` element had `border-t border-gray-200`, which drew a thin grey line spanning the full viewport width at the boundary between `<main>` and the carousel sections.

**Modified:** `src/components/layout/ProductCarousel.jsx`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.24.0 — West Elm Hardware + Pottery Barn Teen Dorm Images

- **West Elm hardware images**: 29 deduplicated product photos (from 62 originals) across 15 hardware collections — Abbington, Asa Drawer, Cast Bath, Elyse (bath + cabinet), Knurled, Mid-Century (bath, contour, cabinet), Modern Overhang, Modernist (standard + wood), Pure Modernist (bath + bathroom), and Theon. Multiple finish variants kept (antique brass, brushed nickel, chrome, dark bronze, matte black).
- **West Elm `cabinetHardware` catalog**: 9 products added so the Bathroom Remodel preset now works with West Elm (previously only Rejuvenation carried hardware).
- **Pottery Barn Teen dorm images**: 81 deduplicated product photos (from 134 originals) — beds, desks, seating, bedding, quilts, rugs, throws, lamps, bath accessories, and decor. PT Dorm is distinct from Dormify: sophisticated, clean, bright vs. casual warmer tones.
- **New image path constants**: `WEHW` (WE hardware), `PT` (PB Teen) added to productImages.js.

**Modified:** `src/data/productImages.js`, `src/data/products/west-elm.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`
**Added:** 29 images to `public/images/products/west-elm/hardware/`, 81 images to `public/images/products/pottery-barn-teen/`

---

### v0.9.23.2 — New House Mega Preset

- **"New House, New Everything" preset**: A massive 43-line-item cart (62 total pieces) that furnishes an entire house — living room, dining room, main bedroom, guest bedroom, kid's room, home office, 2 bathrooms, kitchen, and outdoor patio. Works across all 9 brands (items the brand doesn't carry are skipped).

**Modified:** `src/data/roomPresets.js`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.23.1 — Reset Button + Width Fix

- **Full state reset**: The "Clear Cart" button in the Control Panel is now a "Reset" button that performs a total state reset — clears the cart, saved-for-later items, active scenario, flyout state, open modals, address assignments, and returns to the cart page.
- **Button width parity**: The "Cart loaded" indicator and Reset button now match the Build Cart button width (`w-4/5`) instead of being narrower.

**Modified:** `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `index.html`, `package.json`

---

### v0.9.23.0 — Registry Display Redesign, Brand-Aware Control Panel, White Glove Rename

- **Registry Ribbon mode** (was Badge): Replaced the purple pill badge with a diagonal corner ribbon in the top-right of the item row. Ribbon uses `brand.uiColor` as background with luminance-based text contrast. Registrant name shows as small gray text below the ribbon. No row tint — clean and on-brand.
- **Registry Grouped mode**: Replaced the purple card with the same pattern as delivery groups — simple `text-sm font-bold` heading with `border-b border-gray-300` divider, matching Ship to Home and White Glove Delivery groups exactly.
- **Registry Card mode**: Replaced the purple `border-l-4` + `bg-purple-50/30` wrapper with subtle `bg-gray-50/60` shading, no borders. Privacy note in neutral `text-gray-400`.
- **Brand-aware Control Panel**: Accordion section headers now use `brand.uiColor` when open (with luminance-based text contrast) instead of arbitrary dark purple (#3C153B). Accordion content area switched from gold (#F0C987) to clean white. Active toggle buttons, switch tracks, and delivery group pills all use brand color instead of dark slate (#1e293b). Sidebar header and Debug Tools dividers use brand-colored accent borders.
- **White Glove rename**: "In-Home White Glove Delivery" → "White Glove Delivery" across all 5 files (scenarios, cart page, checkout page, cart item row, config schema).

**Modified:** `src/components/controls/ControlPanel.jsx`, `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/CartItemRow.jsx`, `src/components/checkout/CheckoutPage.jsx`, `src/data/scenarios.js`, `src/utils/configSchema.js`, `src/App.jsx`, `index.html`, `package.json`

---

### v0.9.22.0 — Saved Items on Empty Cart, Brand Donation Widget, On-Brand Banners

- **Saved for Later on empty cart**: When items are saved for later and the cart is empty, saved items now appear on the empty cart page instead of vanishing. Two display modes: Standard (full item listing with image, name, price, actions) and Carousel (horizontal scrolling card strip). Toggled via "Saved Items Display" in the Shopping Cart control panel section.
- **Brand-specific donation widget**: Each of the 9 WSI brands now has a unique charity partner (e.g., PB → Habitat for Humanity, WS → No Kid Hungry, WE → One Tree Planted). The donation widget uses brand accent colors instead of generic yellow/orange.
- **Donation placement toggle**: 3 modes — Center (main cart body below items), Sidebar (below order summary), In Checkout (subtle "round up" nudge near totals). Controlled via "Donation Placement" toggle in Shopping Cart section.
- **On-brand sale/holiday banners**: Restyled from generic red/amber backgrounds to refined white banners with brand-colored top accent strip. Sale banner uses a Tag icon, Holiday banner uses a Snowflake icon. Both adapt to the active brand color.
- **New charity data file**: `src/data/charities.js` with `BRAND_CHARITIES` map and `getCharity()` helper.

**Modified:** `src/App.jsx`, `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/CartOrderSummary.jsx`, `src/components/checkout/CheckoutPage.jsx`, `src/components/controls/ControlPanel.jsx`, `src/data/charities.js` (new), `index.html`, `package.json`

---

### v0.9.21.0 — Gift Registry Experience in Cart & Checkout

- **Registry item metadata**: Gift Registry preset now stamps every item with `isRegistry: true` and a random registrant name (e.g., "Emily & James's Registry") drawn from a pool of 15 realistic couple/individual names.
- **3 switchable registry display modes** (control panel → Shopping Cart):
  - **Badge**: Purple pill badge + light row tint on each registry item — items stay in normal delivery groups
  - **Grouped**: Registry items pulled into a dedicated section with a header banner and privacy note
  - **Card**: Accent-bordered wrapper with purple left border, registry name, and bottom privacy note
- **Checkout address privacy**: When registry items are in the cart, the checkout shipping section shows an info notice with a shield icon: "Registry items ship directly to the registrant. Address hidden for privacy."
- **Shopping Cart accordion**: Registry Display toggle (Badge / Grouped / Card) added to the Shopping Cart control panel section
- **West Elm pillow images**: 57 deduplicated pillow product images added

**Modified:** `src/data/roomPresets.js`, `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/CartItemRow.jsx`, `src/components/checkout/CheckoutPage.jsx`, `src/App.jsx`, `src/components/controls/ControlPanel.jsx`, `src/data/productImages.js`, `index.html`, `package.json`

---

### v0.9.20.0 — Donation Widget
- **Charity donation banner** on the shopping cart (St. Jude Children's Research Hospital). Two states: active selection and thank-you.
- **Active state**: Left panel with gradient imagery and charity branding, right panel with description and 5 donation amount buttons ($1, $5, $10, $25, $100).
- **Thank-you state**: Blue confirmation banner showing the selected amount with a "Change or remove donation" link to go back.
- Only one amount selectable at a time. Clicking a different amount swaps it.
- Toggled via the "Donation Widget" switch in the Shopping Cart Features control panel section.

**Modified:** `src/App.jsx`, `src/components/cart-page/CartPage.jsx`

---

### v0.9.19.0 — Sale Mode + Holiday Mode
- **Sale Mode banner**: Red promotional banner at top of cart — "Up to 40% Off — Annual Warehouse Sale" with free shipping callout and promo code. Per-item delivery block shows "Free Shipping — Sale Event" instead of just "Free Shipping".
- **Holiday Mode banner**: Amber urgency banner with Christmas tree emoji — shipping deadline (Dec. 18 for standard, Dec. 21 for express) and order-by time. Per-item delivery block replaces the standard delivery window with "Order by Dec. 18 for delivery by Christmas" and adds an amber "Order before 9 PM ET" urgency bullet.
- **Both modes are distinct**: Sale Mode has no hard deadline, Holiday Mode has a holiday date as a deadline with cutoff times. Both can be active simultaneously.
- Toggled via the "Shopping Cart Features" control panel section (added in v0.9.15.0).

**Modified:** `src/App.jsx`, `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/CartItemRow.jsx`

---

### v0.9.18.0 — Save For Later
- **Save For Later secondary cart** below the main cart items. Shows saved items with product image, name, SKU, price, and two actions: "Move to Cart" (returns item to main cart) and "× Remove" (discards).
- **"↓ Save for Later" button wired** on each CartItemRow — clicking it moves the item directly from the main cart to the saved list.
- **Notification "Save for Later" button wired** — when an item is removed and the notification shows, clicking "Save for Later" restores the item then moves it to the saved list.
- **State management**: `savedItems` array in App.jsx, with `handleSaveForLater`, `handleMoveToCart`, and `handleRemoveSavedItem` callbacks. Works with both scenario and builder cart items.
- **"Saved for Later (N Items)" heading** with item count, matching PB cart visual patterns.

**Modified:** `src/App.jsx`, `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/CartItemRow.jsx`

---

### v0.9.17.0 — Cart item removal notification with undo
- **Removal notification bar** appears on the cart page when an item is removed: shows the item name, an **Undo** button to restore it, a **Save for Later** button (placeholder — will become functional with the Save for Later feature), and a dismiss (×) button.
- **Undo restores the item** to whichever cart system it came from (scenario cart or builder cart). Uses a new `handleRestoreCartItem` callback in App.jsx that re-adds the item via `flyout.setCartItems` or `cart.addItem`.
- **Auto-dismisses after 8 seconds** so the notification doesn't linger.
- Removal still goes through the existing confirmation dialog in CartItemRow; the notification appears after confirmation.

**Modified:** `src/App.jsx`, `src/components/cart-page/CartPage.jsx`

---

### v0.9.16.0 — Empty cart redirect
- **Auto-redirect to empty cart page** when the cart becomes empty. Covers all three scenarios: last item removed from the shopping cart, last item removed from checkout, and all NLA items removed without replacement via the flyout. An effect in App.jsx watches `activeCartItems.length` and navigates to `'cart'` when it hits zero while `cartLoaded` is true.

**Modified:** `src/App.jsx`

---

### v0.9.15.0 — Shopping Cart control panel group
- **New "Shopping Cart Features" accordion section** in the control panel, only visible when viewing a cart with items. First cart-page-specific control panel group.
- **Three toggle switches** wired: Holiday Mode, Sale Mode, and Donation Widget — each as an on/off SwitchRow. These are infrastructure toggles for upcoming features; the actual cart UI for each will be implemented in subsequent versions.
- **Three new settings** added to `DEFAULT_SETTINGS` in App.jsx: `holidayMode`, `saleMode`, `donationWidget` (all default `false`).
- **CONFIG_META** updated with all three new settings for export compatibility.

**Modified:** `src/App.jsx`, `src/components/controls/ControlPanel.jsx`

---

### v0.9.14.1 — Cart delivery info block background
- **`#f9f8f7` background** added to the delivery status block (In Stock, Free Shipping, Switch to In-Store Pickup) on cart item rows. Matches the live PB cart's light warm-gray treatment that visually separates delivery info from the rest of the item row.

**Modified:** `src/components/cart-page/CartItemRow.jsx`

---

### v0.9.14.0 — Product Images: WE Sofas, PB Bookcases, RJ Hardware Expansion
- **40 West Elm sofa images**: Brand-new WE brand coverage — Leroy, Eddy, Tilda, Oliver, Haven, Harmony, Harris, Laurent, Axel Leather, and 31 more models. Deduplicated from 507 raw files (removed thumbnails, download dupes, and alternate angles).
- **18 PB bookcase images**: New product category — Dillon, Aubrey, Livingston, Benchwright, Everson, Pacific, Scout, and Chris Loves Julia lines. Deduplicated from 34 raw files.
- **24 new RJ hardware catalog images**: Expanded from 17 → 41 total. Unnamed catalog pieces filtered to keep only full-size `c-c` variants (excluded `b-c` thumbnails, `i-c` icons, `m-c` mediums).
- **`bookcase` itemTypeId wired**: Cart builder bookcase items now show a real Dillon Open Bookcase photo instead of the basket placeholder.
- **`WE` path constant added**: `productImages.js` now supports West Elm brand image paths.

**Totals:** 82 new images across 3 brands. Registry now has ~250 real product photos.

**Modified:** `src/data/productImages.js`, `public/images/products/west-elm/` (new), `public/images/products/pottery-barn/`, `public/images/products/rejuvenation/`

---

### v0.9.13.1 — Redesign Brand Selector: Wide Pills + Color Picker Tile
- **2-column pill layout**: Brand selector redesigned from a cramped 3×3 grid of tiny squares to wide rectangular pills in a 2-column layout. Each pill shows the brand favicon + full brand name — more descriptive, easier to scan.
- **"Choose a Brand" title**: Renamed from generic "Brand" label.
- **Color picker as 10th tile**: Custom Primary Color picker is now a matching pill-shaped tile in the grid (was an awkwardly floating input to the side). Clicking opens the native color picker via a hidden `<input type="color">` inside a `<label>`.

**Modified:** `ControlPanel.jsx`

---

### v0.9.13.0 — Start Shopping Button + Page-Aware Control Panel
- **"Start Shopping" wired**: The empty cart's "Start Shopping" button now opens the Cart Builder and hides the control panel sidebar, giving users a clean full-screen builder experience.
- **Page-aware accordion sections**: All expandable/collapsible control panel sections (General Layout, NLA Scenarios, Change Address, Gift Options, Multi-ship, Payment, SMS, Debug Tools) now only render when the checkout page is active. On the cart page, the sidebar shows only the brand picker and "Create a Cart" section — a cleaner, less cluttered experience.
- **Exec mode panel gated**: The simplified exec mode panel (scenario cards + settings) also only appears on the checkout page.

**Modified:** `App.jsx`, `CartPage.jsx`, `ControlPanel.jsx`

---

### v0.9.12.2 — Live Photo Hover Effect on Product Carousels
- **iPhone-style "Live Photo" animation**: Hovering over any product card in a carousel triggers a subtle handheld-camera drift — organic translate/rotate/scale transforms that mimic an unsteady hand holding a phone. Creates a "still photo comes alive" feel.
- **Breathing zoom**: Scale gently oscillates between 1.02× and 1.05× during the 5-second animation cycle, adding depth without being distracting.
- **Vividity boost on hover**: Filter shifts to slightly brighter, higher-contrast, more saturated image — mimics the visual jump between a still photo and live video.
- **GPU-accelerated**: Uses `will-change: transform` and `backface-visibility: hidden` for smooth 60fps animation with no jank.
- **Applied site-wide**: All product carousels (Recently Viewed, Recommendations, SiteChrome-level carousels) use `ProductCarousel.jsx`, so the effect works everywhere automatically.

**Modified:** `ProductCarousel.jsx`, `index.css`

---

### v0.9.12.1 — Fix Masthead Logo Center Alignment
- **Logo now truly centered**: Switched the Masthead logo container from `flex-1 flex justify-center` (which depends on symmetric sibling widths) to `absolute left-1/2 -translate-x-1/2` (true center regardless of siblings). Root cause: the left column (search bar) had `max-w-xs` capping it at 320px, while the right column (6 icons) was uncapped — making the center column asymmetric and shifting the logo left. The empty cart buttons below were already truly centered, creating a visible misalignment.

**Modified:** `Masthead.jsx`

---

### v0.9.12.0 — Cart Item Redesign: Status Dots, Protection Plan, Brand Copy
- **Non-interactive status indicators**: Replaced green checkmark icons (In Stock, Free Shipping) with small green dots (`w-2 h-2 rounded-full`). The old checkmarks looked interactive but weren't — a usability violation. Dots are wrapped in `w-4` containers to align with the protection plan checkbox.
- **Protection plan checkbox**: Square checkbox with green fill + white check when toggled on. Unchecked state shows a clear empty bordered box with hover feedback, making the interactive affordance obvious.
- **Brand-specific protection copy**: Each of the 9 brands gets its own headline (e.g., PB → "Worth Protecting", WS → "Safeguard Your Investment", PBK → "Kid-Proof It"). Falls back to "Protect Your Purchase" if brand not found.
- **Dynamic protection pricing**: Allstate plan cost is ~11% of the item's effective unit price (sale price if on sale), rounded to the nearest dollar. Previously used a hardcoded placeholder.
- **Alignment consistency**: Green dots and protection checkbox all sit in `w-4` containers so text starts at the same horizontal position throughout the delivery/protection section.
- **Business rules documented**: Added Allstate eligibility rules to CLAUDE.md — plans available for Furniture, Lighting, Rugs, Mattresses, and Electrics (WS-only).

**Modified:** `CartItemRow.jsx`, `CLAUDE.md`

---

### v0.9.11.3 — Move Delivery Info into Product Details Column
- **Better alignment**: Delivery info (checkmarks, shipping, pickup link) and Allstate protection plan now live inside the middle product details column instead of using a fixed `ml-[170px]` offset below the row. Everything — name, SKU, price, qty, actions, delivery, protection plan — flows as one cohesive block, naturally aligned with the product image boundary.

**Modified:** `CartItemRow.jsx`

---

### v0.9.11.2 — Fix Qty Stepper for Cart Builder Items
- **Qty stepper now works for cart builder items**: Clicking +/- buttons correctly updates quantity and pricing. Root cause: `handleUpdateItemQty` passed `productSku` to `cart.setQuantity()`, but the cart reducer matches by internal `id` (e.g., `cart-1`). Fixed by looking up the cart item by `productSku` first, then using its `id`. Same fix applied to `handleRemoveCartItem`.
- **Stable delivery dates**: Delivery windows for cart builder items no longer regenerate on every render. `generateDeliveryWindow()` was called inside `normalizeItem()` which re-runs whenever `cartItems` changes. Added a module-level cache (`deliveryWindowCache`) keyed by the item's stable internal id so each item gets its delivery date generated once and reused.

**Modified:** `App.jsx`, `CartPage.jsx`

---

### v0.9.11.1 — Scroll to Top on Page Change
- **Always scroll to top**: Page now scrolls to `(0, 0)` on every page transition (cart → checkout, checkout → cart) and on initial load/refresh. Ensures the viewport always starts at the top regardless of previous scroll position.
- Single `useEffect` watching `currentPage` handles all cases: scenario load, cart builder load, navigation, and browser refresh.

**Modified:** `App.jsx`

---

### v0.9.11.0 — Rejuvenation Cabinet Hardware + New Item Type
- **New `cabinetHardware` item type**: Cabinet knobs, pulls, and hardware sets — small items that ship parcel. Rejuvenation's signature product category alongside lighting. Icon: Wrench. Price range: $15–$299.
- **9 RJ hardware products**: Claybourne, Ellis, Hanson, Holt, Keller, Massey, Maverick, Vernon, and West Slope cabinet collections added to `rejuvenation.js`. Prices $89–$179.
- **17 real product images**: Deduplicated from 76 uploaded photos (removed thumbnails, duplicate angles, individual shots where collection shots existed). Includes 9 named collection context shots, 5 accent pieces, gallery rail, and 2 door hardware sets.
- **Bathroom Remodel preset updated**: Now includes `cabinetHardware` (qty 1) — the first item in the list. Description updated to mention hardware.
- **New "Hardware" category** in item type picker for cart builder custom mode.

**New images:** `public/images/products/rejuvenation/hardware-*.jpg` (17 files)
**Modified:** `itemTypes.js`, `rejuvenation.js`, `productImages.js`, `roomPresets.js`

---

### v0.9.10.0 — Expanded Cart Builder Presets + Quick Start Rename
- **5 new presets**: Added Tween Room ✨, Bathroom Remodel 🚿, Quick Purchase ⚡, Gift Registry 🎁, and Back to School 🎒 to the preset grid (now 20 total).
- **Quick Start rename**: "Furnish a Room" choice screen button renamed to **"Quick Start"** with updated description. Room mode header renamed from "Room Scenarios" to "Preset Scenarios" to reflect the broader scope.
- **`pickCount` feature**: New preset field. When set, `buildPresetCart` filters the pool to items the brand actually carries, then randomly samples N via Fisher-Yates shuffle. Powers the Quick Purchase preset (picks 1 random parcel item). The availability filter ensures brands with smaller catalogs always get a valid item.
- **`brandItems` / `brandMap` feature**: New preset fields for per-brand item lists. Gift Registry loads baby gear for PBK, kitchen items for WS, dorm essentials for PBT/Dormify, and homeowner picks for all other brands — each curated under ~$1,000.
- **Smart item count badges**: Preset tiles now show `pickCount` (when set) instead of the full pool size, so Quick Purchase correctly displays "1 item".
- **Main Bedroom rename**: "Master Bedroom" renamed to "Main Bedroom" (id + label) — updated terminology.
- **Preset reorder**: Grid reorganized with Quick Purchase and Gift Registry at top, brand-specific WS-only presets always at the bottom. Logical grouping: quick scenarios → rooms by use → specialty → brand-specific.
- **Text contrast bump**: All preset tile descriptions and item counts changed from `text-gray-400` to `text-gray-500` for better readability.
- **Quick Purchase description**: Updated to "One random item — fast & simple. If you're in a hurry 😉".
- **`maxTotal` price cap**: New preset field. Gift Registry uses `maxTotal: 1000` — `buildPresetCart` trims items from the end until the displayed total (subtotal + 8.75% est. tax) stays under the cap. Guarantees the "$1,000" promise in the tile description.

**Modified:** `roomPresets.js`, `CartBuilder.jsx`

---

### v0.9.9.0 — Multi-Room Cart Builder + Choice Screen Redesign
- **Multi-room selection**: In "Furnish a Room" mode, clicking rooms now **accumulates** items instead of replacing. Select multiple rooms (e.g., Master Bedroom + Living Room + Dining Room) to build a realistic multi-room cart. Click a loaded room again to remove its items — true toggle behavior.
- **Portrait choice screen**: The initial "How would you like to build your cart?" modal is now narrower (`max-w-lg` instead of `max-w-7xl`), creating a focused portrait-oriented entry point. Modal smoothly expands to full width when a mode is selected.
- **Multi-room state**: `loadedPresetId` (singular) replaced with `loadedPresetIds` (Set). Room items are tagged with `presetId` for targeted removal on deselect.
- **Updated instruction text**: Room mode now reads "Select one or more rooms to build your cart. Click a room again to remove it."
- **Custom mode badge**: Room seed section shows "N rooms loaded" count instead of a single room name.

**Modified:** `CartBuilder.jsx`

---

### v0.9.8.0 — Legal Modals + Terms & Privacy Links
- **New LegalModal component**: Scrollable popup with realistic Terms & Conditions and Privacy Policy content, brand-color accent strip, and Close button. Lazy-loaded for performance.
- **All legal links now open the modal**: Updated 5 locations across CartOrderSummary, CheckoutPage (order summary, footer, security modal), and SiteFooter.
- **Blue + bold link styling**: All "Terms & Conditions" and "Privacy Policy" links are now `font-semibold` in `#11618c` (WSI link blue) with underline, making them visually distinct and clickable.
- **Prop threading**: `onShowLegal` callback threaded through App → CartPage → CartOrderSummary / SiteChrome → SiteFooter, and App → CheckoutPage.

**New:** `LegalModal.jsx`
**Modified:** `App.jsx`, `CartPage.jsx`, `CartOrderSummary.jsx`, `SiteChrome.jsx`, `SiteFooter.jsx`, `CheckoutPage.jsx`

---

### v0.9.7.2 — Credit Card Promo Tile Redesign
- **Visual credit card**: Added `generateCreditCardSVG()` to productSvg.js — renders a realistic co-branded Visa card with EMV chip, contactless icon, masked card number, "VISA" wordmark, and the brand name/color.
- **Eye-catching promo tile**: Redesigned the credit card promo in CartOrderSummary from a plain bordered text box to a warm-gradient tile featuring the card image, bold "10% back" rewards callout, and "See if you're pre-approved →" CTA link.
- **Brand-aware**: Card color and promo text adapt to the active brand (PB dark, WS red, WE gray, etc.).
- **Hover interaction**: Card image scales up and rotates slightly on hover, with CTA text darkening for an inviting clickable feel.

**Modified:** `CartOrderSummary.jsx`, `productSvg.js`

---

### v0.9.7.1 — Global Navigation Styling Fix
- **PrimaryNav**: Updated to match real PB — 14px font-light (300) with 0.2px letter-spacing, 42px height, 28px gaps between items. Removed bottom border (visual boundary comes from CategoryNav below).
- **CategoryNav**: Updated to match real PB — 14px font-medium (500) with 0.2px letter-spacing, 40px height. Changed layout from centered cluster (`justify-center` + gap) to full-width spread (`justify-between`). Border color changed to warm gray (`rgb(195, 191, 186)`) matching real PB.
- **Masthead**: Removed `border-b` — real PB has no visible line between the masthead and lifestyle nav. The only border in the entire header is at the bottom of CategoryNav.
- **Root cause**: Both navs were using 12px/font-medium with centered clustering and cool gray borders, giving them an identical look with insufficient visual hierarchy. Real PB uses different weights (300 vs 500) and different layouts (centered vs spread). Masthead border was adding an extra separator not present on the real site.

**Modified:** `PrimaryNav.jsx`, `CategoryNav.jsx`, `Masthead.jsx`

---

### v0.9.7.0 — Empty Cart Page (Default Landing State)
- **New default landing page**: Prototype now loads to a rich empty cart page instead of an empty checkout page. Matches the real Pottery Barn empty cart experience.
- **Empty cart hero section**: Centered "Your cart is empty." heading with "Sign In" (filled) and "Start Shopping" (outlined) buttons, both styled with brand uiColor.
- **Recently Viewed carousel**: 8 curated products with price range support ($X - $Y format), sale labels ("Sale", "Limited Time Offer"), and Bestseller badges.
- **Shop by Category grid**: Brand-aware 4-column category tile grid. Uses BRAND_CATEGORIES data — switches categories when you switch brands (PB shows Furniture/Bedding; WS shows Cookware/Cutlery).
- **Category SVG placeholders**: 30+ keyword-matched warm-toned SVG illustrations for categories without real photos. 6 categories use real product photos on disk.
- **Recommendations carousel**: 8 additional products with the same enhanced card format.
- **ProductCarousel enhancements** (backward-compatible): Added price range rendering, sale label text, and explicit isBestseller override. Existing single-price items from ALTERNATIVE_ITEMS render unchanged.
- **SiteChrome suppressCarousels prop**: New boolean prop lets pages control their own carousel ordering (empty cart renders carousels inline with category grid between them).
- **App.jsx default page**: Changed from `'checkout'` to `'cart'`.

**New files:** `src/data/emptyCartData.js`, `src/components/cart-page/CategoryGrid.jsx`
**Modified:** `CartPage.jsx`, `ProductCarousel.jsx`, `SiteChrome.jsx`, `App.jsx`, `productSvg.js`

---

### v0.9.5.0 — All 9 Brands Wired Up with Product Catalogs + Category Images
- **Add 7 brand product catalogs**: west-elm.js, pottery-barn-kids.js, pottery-barn-teen.js, mark-and-graham.js, rejuvenation.js, green-row.js, dormify.js. Each has brand-accurate products with proper SKU format (XX-#CCNNNN), realistic pricing, and only categories the brand actually carries.
- **Wire all brands into product registry**: products/index.js now imports all 9 brand catalogs (was 2 + 7 nulls). getCatalog() returns real catalogs for every brand.
- **Download 6 category product images**: Real product photos from West Elm CDN (sofa, diningTable, bedFrame, dresser, lamp, chandelier) saved to public/images/products/category/.
- **Map all 18 itemTypeIds to real photos**: productImages.js now covers every cart builder category — 6 new CDN photos + 12 remapped from existing scenario images. No more SVG fallbacks for core categories.
- **Verified cart builder across all brands**: PB, WS, WE, PBK, PBT, MG, RJ, GR, DM all show correct products/SKUs. Brands that don't carry a category (e.g., MG → sofa) correctly show "No products".

---

### v0.9.4.0 — Control Panel Polish, Cart Builder Delivery Dates, UX Improvements
- **Standardize item numbers**: All PB scenario/alternative items reformatted to `PB-1XXXXXX`. PB catalog SKUs use `PB-1CCNNNN` (category+sequence). WS catalog uses `WS-0CCNNNN`. Brand digit assignment: WS=0, PB=1, PT=2, PK=3, WE=4, MG=5, RJ=6, GR=7, DM=8.
- **Fix ScreenID overlap**: Added `style` prop to ScreenID component. Moved CART-DEFAULT badge to left side so both badges are visible when flyout is open.
- **Add coding rules**: "Ask Before Assuming" and "Simple is usually best. Usually." added to CLAUDE.md.
- **Wire scenario images to cart builder**: Added 5 image aliases in productImages.js so cart builder PB categories show real photos.
- **Fix exec mode Card Style toggle**: Reorder Original first (default-first rule), fix `'bg'` → `'background'` value mismatch that caused Bg Fill to silently render as Original.
- **Reorganize control panel sections**: Move CVN Field + Delivery Groups from Checkout Page into General Layout. Remove empty Checkout Page section. Rename SMS Settings → Click "Manage Text Notifications".
- **Bump control panel font sizes +2px**: 9→11px, 10→12px, xs→sm for readability with older audiences.
- **Fix Delivery Groups layout**: Label was inline with buttons; now stacks above with mb-1 spacing to match ToggleRow pattern.
- **Generate delivery dates for cart builder items**: Cart builder items now get plausible delivery windows (white glove: 2–4 weeks, parcel: 3–7 days) so checkout page shows "Estimated Delivery" headers.
- **Auto-open control panel sections**: Clicking Change Address, Change Payment, Gift Options, SMS, or Multi-Ship on checkout automatically opens the corresponding control panel accordion section.
- **Update page title**: Changed from "Checkout Prototype — NLA/BO Demo" to "WSI Checkout Prototype".

---

### v0.9.3.1 — Fix: Duplicate Flyout Buttons on Group Summary
- **Fix 4-button duplicate CTA bug**: Group summary screens (NLA + Backorder) were rendering action buttons in BOTH the scrollable body (from GroupSummaryScreen.jsx) AND the sticky footer (from FlyoutFooter.jsx), creating 4 buttons instead of 2. Removed action buttons from GroupSummaryScreen — FlyoutFooter is the canonical location for all flyout CTAs. Root cause: GroupSummaryScreen was ported with its own buttons, but FlyoutFooter independently handles the same group summary states.

---

### v0.9.3.0 — Post-Phase 6: Bug Fixes + Polish
- **Fix OUT OF STOCK badge cutoff**: Compact ProductCard badge width changed from `w-16` (64px) to `w-auto` — "OUT OF STOCK" text was clipping to "OUT OF S" on GroupSummaryScreen. Root cause: fixed width too narrow for text content at text-xs with letter-spacing.
- **Fix flyout default width**: Reduced `desktopWidth` default from 35vw to 28vw to match the monolith's narrower flyout panel. ControlPanel Desktop Width options updated to 28%/35%/50%.
- **Add flyout header subtitle (3rd line)**: Added `getHeaderSubtitle()` function to FlyoutContainer.jsx — renders contextual guidance text below the title, matching the monolith's 3-line header. Subtitle varies by group (NLA/backorder/partial), mode (summary/detail), copy tone, and backorder tone. Hidden when Onboarding+ is active (coach marks replace it).
- **Update payment logos**: Replaced colored text-box placeholders for PayPal, Apple Pay, and Affirm with real SVG logo `<img>` tags in both PaymentMethodModal.jsx and Flyout.jsx. Added Affirm option to PaymentMethodModal (was missing). SVG files already existed in `public/images/`.
- **DEV mode panel restructuring**: Moved Scenarios grid, Trigger Flyout, and Reset buttons from the top level of the sidebar into the NLA / XBO Flyout accordion section. Removed "Start Here" button from DEV mode (onboarding is a demo-mode feature). Custom Cart remains at top level. EXEC mode layout unchanged.
- **Config export**: Added `CONFIG_META` array (25 settings) and "Export Config (TSV)" button in DEV mode footer. Copies tab-separated spreadsheet data to clipboard for one-time default review.

---

### v0.9.2.0 — Phase 6: Cart Builder Preset Seeding
- **Start from Scenario presets**: 4 scenario preset buttons at the top of Cart Builder (NLA, Backorder, Partial, Worst Case) that pre-populate the builder cart with scenario items. Items are transformed from scenario format (name/itemNum/image) to builder format (productName/productSku/itemTypeId) via `scenarioToBuilderItems()`.
- **Image→itemType mapping**: Scenario image keys (chair, table, rug1, vase, etc.) are mapped to the closest cart builder item type for proper display in CartPreview.
- **Design note**: Preset items loaded through CartBuilder do NOT carry availability badges into checkout — they go through normalizeItem as builder items. Users wanting the full NLA/BO flow should use the sidebar scenario loader instead. This is by design — the cart builder presets give a starting point for customization.
- Preset buttons show emoji, label, and item count in a 2×2 grid. Clicking a preset replaces the current builder cart and resets the item picker.

---

### v0.9.1.0 — Phase 6: Confirmation Popovers + Delivery Grouping
- **Leave Checkout popover**: Click brand name in header → white bubble popover with centered arrow asking "Are you sure you want to leave checkout?" with Stay/Leave buttons. Matches monolith's popover styling (1.5px gray border, CSS triangle arrow, 11px uppercase buttons).
- **Back to Cart popover**: Click cart icon in header → similar popover with right-aligned arrow asking to go back to cart. Mutual exclusivity — opening one closes the other.
- **ConfirmationPopover component**: New reusable popover (`src/components/checkout/ConfirmationPopover.jsx`) with props for message, button labels, arrow position, and callbacks. Transparent backdrop at z-[199], popover at z-[200].
- **Delivery grouping styles**: New multi-select `deliveryGroupStyle` setting with 3 independent toggles (Spacing / Border / Indent) in the Checkout Page control panel section. Controls visual separation between delivery date sub-groups: extra vertical spacing, horizontal border line, or left indent on items within each group. Default: spacing only.
- New control panel UI pattern: multi-select pills where each button toggles independently (unlike existing radio-style ToggleRow).

---

### v0.9.0.0 — Phase 6: Code Splitting + Easter Eggs
- **Code splitting**: Converted 10 components to React.lazy() + Suspense for faster initial load. Only CheckoutPage remains eagerly loaded (always visible). Vite automatically splits into separate chunks.
- **Pineapple explosion** (Ctrl+Shift+P): Three-phase SVG animation — grow, shake, explode into 108 rainbow pineapples with particle physics (gravity, drift, rotation, opacity fade). Party blower sound via Web Audio API.
- **Reticulating splines** (Ctrl+Shift+L): Retro terminal modal styled as "Maxis Software Inc. — WsiCity 3000" with typewriter text and variable-speed progress bar. Web Speech API audio. Click to dismiss.
- New data files: pineappleSvg.js (SVG + runtime rainbow generation), partyBlowerAudio.js (base64 MP3)
- Keyboard shortcuts extended: Ctrl+Shift+P and Ctrl+Shift+L added alongside existing D and E shortcuts.

---

### v0.8.11.0 — Phase 5b: Dev Tools (Screen IDs, Keyboard Shortcuts, NLA Controls Panel)
**What:** Three developer experience features migrated from the monolith:
1. **Screen ID debug badges** — Small amber-on-dark labels showing screen IDs (e.g., `FLYOUT-GRP-NLA-SUMMARY`, `CART-DEFAULT`, `MODAL-ADDR-LIST`) on every major screen. Toggled via General Layout → Screen IDs. Hidden in demo mode. **Improvement over monolith:** text is selectable/copyable (monolith used pointerEvents:none).
2. **Keyboard shortcuts** — Ctrl+Shift+D toggles Dev↔Demo mode, Ctrl+Shift+E reveals/hides the hidden NLA Controls panel in demo mode.
3. **NLA Controls hidden panel** — In demo mode, Ctrl+Shift+E reveals a blue-tinted panel with 7 curated NLA/flyout settings (Copy Tone, Flow Mode, Alert Style, Swap CTA, Onboarding+, Onboarding Style, Card Style) for quick A/B testing during presentations.

**Why:** Phase 5b completes the developer experience tooling. Screen IDs help developers reference specific screens in bug reports and design reviews. Keyboard shortcuts match monolith muscle memory. NLA Controls give presenters access to settings without leaving demo mode.

**Files:** New `src/components/dev/ScreenID.jsx` (badge component + getScreenId helper). Updated App.jsx (setting, state, shortcuts, prop threading), ControlPanel.jsx (toggle + NLA Controls), Flyout.jsx, CheckoutPage.jsx, AddressBookModal.jsx, PaymentMethodModal.jsx, GiftOptionsModal.jsx, SMSSettingsPanel.jsx, MultiShipPanel.jsx.

---

## v0.8.10.0 — Phase 5c: Remaining Settings
**Date:** Feb 27, 2026

### What changed
1. **carouselOverflow** (`arrows` | `smart` | `wrap`) — Controls carousel arrow visibility.
   Smart mode auto-hides arrows when all items fit. Wrap mode overrides carousel → CSS grid.
2. **swapCTAMode** (`single` | `per-state`) — Swap button label variation. Single always shows
   "Replace with This". Per State uses context-specific labels: "Swap to This Item" (partial),
   "Ship This Instead" (backorder).
3. **removeAction** (`remove` | `save`) — Remove vs save-for-later framing. Save mode changes
   "Remove Item & Continue" to "Save Item for Later" and group remove to "Save All Items for Later".
4. **partialReserveInstead** — Appends " instead" to reserve button text (e.g., "Reserve 2 Items
   for $198 instead").
5. **selectionMode checkmark UI** — Checkmark mode now fully implemented: clicking alternative
   cards toggles a checkmark selection (brand-colored circle), and an "Update My Order" confirm
   button appears in the footer. Replace mode unchanged (CTA button on each card).

### Why
Phase 5c completion — these 5 settings were in the monolith's control panel but never migrated
to the Vite prototype. selectionMode was partially wired (toggle + prop threading) but had no
visual implementation.

---

## v0.8.9.4 — Pre-Scenario Onboarding (Start Here works without a loaded scenario)
**Date:** Feb 27, 2026

### What changed
1. **Default onboarding steps** — Added a `'default'` case to `getOnboardingSteps()` with
   3 welcome/guidance steps that appear when no scenario is loaded yet. Welcomes the user,
   explains what the prototype does, and tells them to pick a scenario.
2. **Start Here always works** — Clicking "▶ Start Here" before loading a scenario now shows
   the default walkthrough instead of silently doing nothing. After completing it, the finger
   pointer cycles through the 4 scenario buttons as usual.

### Why
The "Start Here" button flashes for attention but was a no-op until a scenario was loaded,
which is the exact thing the onboarding should help the user discover. Now the button always
produces guidance regardless of app state.

### Root cause
`onboardingSteps` memo returned `[]` when `activeScenarioId === null`, and the modal render
condition required `onboardingSteps.length > 0`. One-line fix: return default steps instead
of empty array.

---

## v0.8.9.3 — Backdrop Opacity Fix + Modal Display Toggle (Popup | Flyout)
**Date:** Feb 27, 2026

### What changed
1. **Fixed modal backdrop opacity** — `DS.modal.overlay` used Tailwind v3 syntax
   (`bg-black bg-opacity-50`) which is silently ignored in Tailwind v4, rendering
   backdrops as solid black. Changed to v4-compatible `bg-black/50`.
2. **Added `modalDisplay` setting** — New "Modal Display: Popup | Flyout" toggle in
   General Layout section of the control panel. Matches monolith (L6618-6624).
3. **Flyout-mode modals** — When set to "Flyout", clicking "Change Address",
   "Change Payment", or "Add Gift Options" renders the modal content inside the
   right-sliding flyout panel (brand-colored header, scrollable body, "Continue"
   footer) instead of a centered popup dialog.
4. **FlyoutContainer extended** — Accepts `isModalFlyout` and `modalTitle` props.
   Shows custom title for modal types, hides progress indicator.

### Why
User reported the background going fully black when modals open (Tailwind v4
compatibility issue). Also discovered the monolith's Modal Display toggle was
never migrated — it lets execs demo both popup and flyout modal styles.

### Root cause (backdrop)
`bg-opacity-*` was removed in Tailwind CSS v4 in favor of slash notation (`bg-black/50`).
The DS token was written during the v3 era and never updated.

### Files changed
- `src/utils/ds.js` — `bg-black bg-opacity-50` → `bg-black/50`
- `src/App.jsx` — `modalDisplay` setting, branched modal handlers, modal props to Flyout
- `src/components/controls/ControlPanel.jsx` — "Modal Display" ToggleRow
- `src/components/flyout/Flyout.jsx` — Modal flyout body/footer for 3 types
- `src/components/flyout/FlyoutContainer.jsx` — `isModalFlyout`/`modalTitle` support

---

## v0.8.9.2 — Brand Color Parity + Wider Control Panel
**Date:** Feb 27, 2026

### What changed
1. **Brand colors matched to monolith** — All 8 original brand colors were wrong in the prototype.
   Fixed every one to match the monolith's exact hex values (L6602-6609):
   - PB: `#7C3A2E` / `#2D2926` → `#111827` (near-black, Tailwind gray-900)
   - WS: `#6B8F23` (sage green) → `#E81818` (bright red)
   - PBK: `#E85D75` (rose pink) → `#7B9EB8` (soft slate blue)
   - PBT: `#5B7FA5` (slate blue) → `#2d4a2d` (dark forest green)
   - WE: `#1A1A1A` → `#212121` (dark gray)
   - MG: `#2C5F7C` (teal blue) → `#2C1654` (deep purple)
   - RJ: `#2D4A3E` (forest green) → `#5C6B73` (slate gray)
   - GR: `#4A7C59` (leaf green) → `#454545` (medium gray)
   - Removed PB's separate `uiColor` field (monolith uses single color)
2. **Brand fonts matched to monolith** — Fixed 5 font mismatches:
   - PBK: Inter → Nunito Sans (≈TT Norms Pro)
   - PBT: Inter → Nunito Sans (≈TT Norms Pro)
   - MG: Josefin Sans → Jost (≈Futura PT)
   - GR: Playfair Display → Libre Franklin (≈Blacker Sans Pro)
3. **Google Fonts updated** — Replaced Inter/Josefin Sans/Playfair Display with Jost/Libre Franklin/Raleway
4. **Control panel widened** — `w-72` (288px) → `w-[432px]` with `max-w-[90vw]`,
   matching monolith's sidebar width. FAB position adjusted accordingly.

### Why
User reported that monolith brand colors were never carried over to the prototype — every
brand had made-up colors that didn't match. Also requested wider control panel now that
the show/hide toggle makes it non-intrusive.

### Root cause
Brand colors and some fonts were invented during initial scaffold rather than copied from
the monolith's actual `setBrandColor()` values and `BRAND_FONTS` map.

### Files changed
- `src/data/brands.js` — All 8 brand primaryColors + 5 font families corrected
- `src/components/controls/ControlPanel.jsx` — Sidebar width 288→432px, FAB repositioned
- `src/components/onboarding/OnboardingModal.jsx` — Default brandColor updated to #111827
- `index.html` — Google Fonts updated + version bump
- `package.json` — Version bump

---

## v0.8.9.1 — Typography Parity + Control Panel Toggle
**Date:** Feb 27, 2026

### What changed
1. **Typography parity with monolith** — Fixed 9 font-size/weight/casing discrepancies:
   - "Delivering to" header: `text-base` → `text-xl` (16px → 20px)
   - Address text: `text-sm text-gray-600` → `text-gray-700` (14px → 16px)
   - "Shipping To Home" header: was `text-sm uppercase tracking-wider text-gray-500` (14px grey caps),
     now `text-lg font-bold text-gray-900` (18px black, normal case) — matching monolith exactly
   - "Estimated Delivery" date: `font-medium mb-3` → `font-semibold mb-1`
   - Item name: `text-sm mb-0.5` → base size `mb-1` (14px → 16px)
   - Item number: `mb-1.5` → `mb-2`
   - Price spacing: `mb-0.5` → `mb-1`
   - Type group separator: `mt-2` → `mt-10 pt-8 border-t-2 border-gray-300`
2. **Cart items in single card** — Merged all delivery type groups into ONE card
   (was separate cards per group). Matches monolith structure with internal separators.
3. **Control panel show/hide toggle** — Added circular 48×48 FAB button matching monolith:
   - Gear icon when sidebar is hidden, left-arrow when open
   - Brand-colored background with contrast text
   - Sidebar slides in/out with `translateX` transition
   - Sidebar now overlays content (removed `ml-72` margin) instead of pushing it

### Why
User reported that the prototype was taking liberties with font sizes (16px vs 20px),
font weights, and text casing that diverged from the monolith. Also the monolith's
gear-icon panel toggle was missing, making the sidebar permanently visible.

### Root cause
Typography was chosen for visual appeal during early development but didn't reference
the monolith line-by-line. The control panel was built as always-visible during initial
scaffold and the monolith's toggle mechanism was never ported.

### Files changed
- `src/components/checkout/CheckoutPage.jsx` — 9 typography fixes + single-card structure
- `src/components/controls/ControlPanel.jsx` — FAB button, slide transform, new props
- `src/App.jsx` — `showControlPanel` state, pass toggle props, remove `ml-72`
- `index.html`, `package.json` — Version bump to v0.8.9.1

---

## v0.8.9.0 — Phase 4d: Secondary Flyouts (SMS Settings + Multi-Ship)
**Date:** Feb 27, 2026

### What changed
1. **SMS Settings Panel** — New sliding panel triggered by "Manage Text Notifications"
   in the checkout SMS card. Shows 3 brand-colored toggle switches: Order Notifications
   (default ON), Hot Deals, and Reward Certificate Notifications. Matches monolith layout.
2. **Multi-Ship Panel** — New sliding panel triggered by "Ship to Multiple Addresses"
   link in the delivery address card. Per-item address dropdowns (first 10 addresses),
   shipping summary when 2+ addresses differ with grouped subtotals and delivery estimates.
3. **Trigger buttons wired** — "Manage Text Notifications" now opens SMS panel (was no-op).
   Added "Ship to Multiple Addresses" link in delivery card below gift options.
4. **Control panel** — Checkout Page section gains quick-open buttons for both panels.

### Why
Phase 4d: Both secondary flyouts existed in the monolith but were missing from the Vite
migration. Implemented as standalone sliding panels (matching flyout visual pattern) to
avoid polluting the NLA/BO reducer with unrelated state.

### Files changed
- `src/components/checkout/SMSSettingsPanel.jsx` — NEW
- `src/components/checkout/MultiShipPanel.jsx` — NEW
- `src/App.jsx` — SMS/multi-ship state, panel rendering, new props to CheckoutPage/ControlPanel
- `src/components/checkout/CheckoutPage.jsx` — Wire trigger buttons, accept new props
- `src/components/controls/ControlPanel.jsx` — Quick-open buttons in Checkout Page section
- Version bump in all 4 locations

---

## v0.8.8.0 — Visual Parity: Product Images, Payment, SMS, Delivery Radios
**Date:** Feb 27, 2026

### What changed
1. **Real product images** — Extracted 53 base64-encoded JPEGs from the monolith
   (`REAL_PRODUCT_IMAGES` object) and saved as individual files in
   `public/images/products/scenario/`. Created `src/data/productImages.js` registry.
   Updated `generateProductSVG()` to check for real images first, falling back to SVG.
   Both checkout page and flyout cards now show real product photos.
2. **Payment section simplified** — Rewrote to match monolith: single heading
   ("Paying With Key Rewards Visa ***6839"), Gold Member text, dark filled SVG badges
   (Apple Pay, PayPal, Affirm) next to Change Payment link. Added conditional CVN field
   (`showCVN` setting) and expandable promo/gift card section. Removed over-built
   Visa badge, expiry, billing address, "Also Accepted" label, and Key Rewards banner.
3. **SMS notifications section** — Added "Get text order notifications" card after cart
   items with checkbox, phone number, and legal disclaimer text.
4. **White Glove delivery radio buttons** — Added per-item delivery option radio buttons
   for White Glove items (In-Home White Glove + Doorstep Delivery alternatives). Added
   blue scheduling info banner at the top of White Glove groups.
5. **New control panel section** — "Checkout Page" accordion with CVN Show/Hide toggle.

### Why
Closes the 4 biggest visual gaps identified in a side-by-side comparison of the Vite
prototype vs the monolith. Product images were the single largest gap — SVG placeholders
vs real product photos. Payment section was over-built compared to the monolith source
of truth. SMS and delivery radios were entirely missing.

### Files changed
- `public/images/products/scenario/*.jpg` — 53 new product images
- `src/data/productImages.js` — NEW: Image registry (key → URL mapping)
- `src/utils/productSvg.js` — Real image check before SVG fallback
- `src/components/checkout/CheckoutPage.jsx` — Payment rewrite, SMS card, delivery radios
- `src/App.jsx` — New `showCVN` setting, prop to CheckoutPage
- `src/components/controls/ControlPanel.jsx` — CVN toggle, Checkout Page section
- Version bump in all 4 locations

---

## v0.8.7.0 — Phase 3b: Onboarding Walkthrough + Coach Marks
**Date:** Feb 27, 2026

### What changed
1. **Onboarding modal** — Multi-step walkthrough modal (`OnboardingModal.jsx`) that explains
   the prototype scenario before users interact with the flyout. Scenario-specific step counts:
   NLA (4 steps), Backorder (3), Partial (3), Worst Case (5 with live item counts).
   Two visual styles: Classic (white card) and Sticky (yellow post-it with tilt).
2. **Coach marks (Onboarding+)** — Contextual hint overlays (`CoachMark.jsx`) shown inside the
   flyout when the Onboarding+ toggle is on. 9 context-specific hints explain what the customer
   is being asked to decide at each flyout screen. Dismissible per-context.
3. **"Start Here" button** — Dashed-border button in both dev and exec mode that opens the
   onboarding modal. Flashes with `nla-flash` animation on first appearance.
4. **Finger pointer** — After onboarding completes, a 👈 emoji cycles through 4 scenario
   buttons (1.4s each) with `emojiPulse` animation to guide users.
5. **Onboarding data module** — `src/data/onboardingSteps.js` exports `getOnboardingSteps()`
   and `getCoachMarkHint()` for scenario steps and flyout hints respectively.
6. **New control panel settings** — Onboarding+ (on/off) and Onboarding Style (classic/sticky)
   toggles added to the NLA/XBO Flyout accordion section.
7. **pokeFinger CSS** — New keyframe animation for the 👈 emoji in the onboarding tag line.

### Why
Makes the Vite prototype fully demo-ready for exec presentations. The onboarding walkthrough
explains each scenario before the user sees the flyout, and coach marks provide contextual
guidance during the flyout flow — matching the monolith's onboarding system.

### Files changed
- `src/data/onboardingSteps.js` — NEW: Step arrays + coach mark hints
- `src/components/onboarding/OnboardingModal.jsx` — NEW: Multi-step modal
- `src/components/onboarding/CoachMark.jsx` — NEW: Flyout coach mark overlay
- `src/App.jsx` — Onboarding state, handlers, effects, new props to ControlPanel + Flyout
- `src/components/controls/ControlPanel.jsx` — Start Here button, finger pointer, toggles
- `src/components/flyout/Flyout.jsx` — Coach mark rendering with getCoachMarkHint()
- `src/styles/index.css` — pokeFinger keyframes
- Version bump in all 4 locations

---

## v0.8.6.0 — Styling Parity: Delivery Grouping, Qty Stepper, Header, Line Totals
**Date:** Feb 27, 2026

### What changed
1. **Delivery date grouping** — Cart items now grouped by delivery type (Shipping To Home /
   White Glove) then by estimated delivery date, matching the monolith structure. Added
   `groupCartItems()` helper that splits items into type groups with date sub-groups.
2. **Header improvements** — Added Cart icon with item count on the right side (was empty
   spacer). Brand name uses `text-2xl font-serif tracking-wider`. Secure Checkout lock icon
   bumped to size 16 with `text-sm`. Header padding increased to `py-4`.
3. **Line totals** — Each cart item now shows its line total (price x qty) right-aligned in
   a third column, matching monolith layout.
4. **Quantity stepper** — Replaced "x N" text with a pill-shaped stepper widget (- / qty / +).
   Visual only (no click handlers). CSS in index.css (`.qty-stepper` rules).
5. **Payment method icons** — Added Apple Pay, PayPal, and Affirm mini badges below the
   card details in the payment section.
6. **Item number color** — `text-gray-400` → `text-gray-500` for better readability.

### Why
Closes the biggest structural gap between the Vite prototype and the monolith: the flat
item list vs grouped-by-delivery layout. Combined with line totals and qty steppers, the
checkout page now looks substantially closer to the monolith during demos.

### Files changed
- `src/components/checkout/CheckoutPage.jsx` — All 6 changes (grouping, header, totals, stepper, icons, color)
- `src/styles/index.css` — Qty stepper CSS rules
- `src/App.jsx` — Version bump
- `index.html` — Version meta tag
- `package.json` — Version field
- `src/components/controls/ControlPanel.jsx` — Version display

---

## v0.8.5.0 — Phase 5a Complete: DS Tokens in Modals + FlyoutFooter
**Date:** Feb 27, 2026

### What changed
1. **AddressBookModal uses DS tokens** — Modal backdrop, container, header, heading, buttons
   (Add New Address, Use Selected Address), text styles, and search input all use DS tokens.
   V2 toggle now adds rounded corners and shadows to the address book modal.
2. **PaymentMethodModal uses DS tokens** — Same DS adoption: overlay, container, header,
   heading, button styles, body text. V2 toggle works across the payment modal.
3. **GiftOptionsModal uses DS tokens** — Overlay, container, header, heading, textarea input,
   email input, Cancel button (DS.button.secondary), Save button (DS.button.dark), body text.
4. **FlyoutFooter uses DS tokens** — Replaced hardcoded `primaryClass`/`secondaryClass`
   constants with `DS.button.flyout()` and `DS.button.secondary()`. V2 adds rounded-lg to
   all flyout action buttons.
5. **DS threaded to all consumers** — App.jsx now passes DS prop to all 3 modals. Flyout.jsx
   passes DS to FlyoutFooter. Every component that renders user-facing chrome now participates
   in the V2 styling toggle.
6. **SuccessScreen.jsx deleted** — Removed dead code (file existed on disk but was not imported
   anywhere since v0.8.3.0 removed it).

### Why
Completes Phase 5a from the delivery plan. The DS object existed since v0.8.0.0 but only
CheckoutPage and FlyoutContainer used it. The 3 modals and FlyoutFooter had hardcoded Tailwind
classes that didn't respond to the V2 styling toggle. Now toggling "Current Design / V2" in the control
panel updates every modal, button, and flyout element consistently.

### Files changed
- `src/App.jsx` — Version bump, DS prop passed to 3 modals
- `src/components/checkout/AddressBookModal.jsx` — DS tokens throughout
- `src/components/checkout/PaymentMethodModal.jsx` — DS tokens throughout
- `src/components/checkout/GiftOptionsModal.jsx` — DS tokens throughout
- `src/components/flyout/Flyout.jsx` — DS prop passed to FlyoutFooter
- `src/components/flyout/FlyoutFooter.jsx` — DS.button.flyout/secondary replace hardcoded constants
- `src/components/checkout/SuccessScreen.jsx` — DELETED (dead code)
- `src/components/controls/ControlPanel.jsx` — Version display
- `index.html` — Version meta tag
- `package.json` — Version field

---

## v0.8.4.0 — Visual Bug Fixes: PB Color, Badge Clip, Payment Section, Typography
**Date:** Feb 27, 2026

### What changed

**Bug 1: PB brand color was wrong for headers/buttons**
- Added `uiColor` field to brand registry. PB's `primaryColor` (#7C3A2E, clay red) stays
  as an accent color; the new `uiColor` (#2D2926, dark charcoal) is now used for headers,
  buttons, and the flyout header bar — matching the real PB website.
- `getBrand()` now resolves `uiColor` automatically: returns `brand.uiColor` if set,
  otherwise falls back to `brand.primaryColor`. All consumers get a ready-to-use value.
- Updated App.jsx to pass `brand.uiColor` to Flyout instead of `brand.primaryColor`.
- Updated CheckoutPage Place Order buttons (both sidebar and mobile) to use `brand.uiColor`.
- Updated ControlPanel toggle switch and ExecModePanel to use resolved `uiColor`.

**Bug 2: OUT OF STOCK badge was clipped**
- Removed `overflow-hidden` from the outer card wrapper in ProductCard.jsx. The badge is
  a flex sibling below the image, not overlapping, so overflow-hidden was unnecessary and
  was clipping the badge when the card was narrow or text was long.

**Bug 3: Payment section was nearly empty**
- Fleshed out the Payment card in CheckoutPage.jsx with: larger card icon with rounded
  corners, card name + last 4 digits, expiry date, billing address section, CVN input
  field (visual only, readonly), and a Key Rewards loyalty badge with star icon and
  "Earning 5% back" text.

**Bug 4: Spacing and typography off vs monolith**
- Header: reduced padding (py-4 → py-3), smaller lock icon (16 → 14), smaller secure
  checkout text (text-sm → text-xs), brand name uses font-semibold + tracking-widest
  instead of font-serif + tracking-wider.
- Delivery Address: heading text-xl → text-base, address text uses text-sm text-gray-600,
  tighter margins (mb-4 → mb-3, mb-2 → mb-1).
- Cart Items: section header now uses text-sm uppercase tracking-wider style (like
  monolith's category labels), items use `divide-y divide-gray-100` for clean dividers
  instead of space-y-6, item name uses text-sm leading-snug, item number uses text-gray-400.
- Order Summary: legal text slightly smaller (text-[11px]), tighter button margin (mb-6 → mb-5).

### Root cause
- **Bug 1:** The brand registry only had `primaryColor`, which for PB is the clay red accent.
  The monolith used dark charcoal for all UI chrome but the Vite migration inherited the
  single-color model. Needed a two-color system (ui vs accent).
- **Bug 2:** `overflow-hidden` was added during initial ProductCard extraction as a safety
  measure but wasn't needed since the badge is in normal flow, not absolutely positioned.
- **Bug 3:** The payment section was a minimal placeholder from the initial CheckoutPage
  build (v0.7.7.0) and was never fleshed out to match the monolith.
- **Bug 4:** Font sizes and spacing were approximated during the v0.7.7.0 rewrite rather
  than measured against the monolith's actual pixel values.

### Files changed
- `src/data/brands.js` — Added `uiColor` to PB, updated `getBrand()` with fallback
- `src/App.jsx` — Version bump, `brand.uiColor` passed to Flyout
- `src/components/checkout/CheckoutPage.jsx` — Payment section fleshed out, uiColor for
  buttons, header/address/cart/summary typography tightened
- `src/components/flyout/ProductCard.jsx` — Removed overflow-hidden from card wrapper
- `src/components/controls/ControlPanel.jsx` — Version display, uiColor for toggle/exec
- `index.html` — Version meta tag
- `package.json` — Version field

---

## v0.8.3.0 — Remove Place Order / Success Screen
**Date:** Feb 27, 2026

### What changed
**Removed entirely:**
- `SuccessScreen.jsx` — deleted
- `handlePlaceOrder` — removed (triggered flyout or showed success)
- `handleCloseSuccess` — removed
- `handleStartOver` — removed
- `showSuccess` state — removed
- `prevShowFlyout` ref + useEffect (auto-showed success when flyout closed) — removed
- `activeCartItemsRef` — removed (was only used by handlePlaceOrder)
- `onPlaceOrder` prop removed from CheckoutPage
- "Place Your Order" buttons are now static (visual only, no click handler)
- Unused imports cleaned up: `useEffect`, `useRef`

### Why
The success screen (confetti, order confirmation, "Start Over" flow) was never part of
the monolith. It was scope creep from an earlier session. The monolith has a simple 3-line
toast, not a full-page confirmation. The checkout page exists to show the cart and trigger
the NLA/XBO flyout — that's it.

### Files changed
- `src/components/checkout/SuccessScreen.jsx` — DELETED
- `src/App.jsx` — All success/placeOrder logic removed, imports cleaned
- `src/components/checkout/CheckoutPage.jsx` — onPlaceOrder prop + onClick removed

---

## v0.8.2.0 — Flyout UX Fixes: Trigger Guard, Reset Button, Diagnostic Fallback
**Date:** Feb 27, 2026

### What changed
1. **Trigger button disabled when no cart loaded** — Both dev mode and exec mode "Trigger
   Flyout" buttons are now disabled (grayed out) when `cartLoaded` is false. Prevents the
   main bug: triggering a flyout on an empty cart, which showed an empty flyout body.
2. **Reset button unicode fix** — `\u21A9 Reset & Try Again` was rendering as raw text
   instead of the ↩ arrow character. Fixed by wrapping in JSX expression braces.
   Same fix applied to both exec mode and dev mode panels.
3. **Flyout empty state fallback** — If the flyout body has no content to render (shouldn't
   happen in normal use), it now shows a diagnostic message with group counts and state info
   instead of a blank white area. Helps debug if this happens again.
4. **cartLoaded prop threaded to ExecModePanel** — Was missing, now passed.

### Root cause
The empty flyout was caused by the user being able to click "Trigger Flyout" before (or
without) loading a scenario. With no scenario items in the cart, `unavailableItems` was
empty, so the flyout snapshot was empty, so GroupSummaryScreen had zero items to render.
The reset button unicode was a JSX rendering issue — raw `\u21A9` in JSX text nodes is
treated as the literal characters `\`, `u`, `2`, `1`, `A`, `9`, not as a unicode escape.

### Files changed
- `src/components/controls/ControlPanel.jsx` — Trigger guard, reset unicode, cartLoaded prop
- `src/components/flyout/Flyout.jsx` — Empty state fallback with diagnostics

---

## v0.8.1.0 — Flyout Content Fix: Product Images in Cards
**Date:** Feb 27, 2026

### What changed
1. **ProductCard image fix** — `imageKey` prop was not being passed to
   `ProductImagePlaceholder`, so all product SVG images in the flyout rendered as
   generic placeholders instead of product-specific illustrations (rugs, chairs, etc.).
   Now passes `imageKey={item.image}` correctly.

### Root cause
When ProductCard was extracted from the monolith, the `<ProductImagePlaceholder>` call
was simplified to only pass `name` and `size`, dropping the `imageKey` prop that tells
`generateProductSVG()` which illustration to use.

### Files changed
- `src/components/flyout/ProductCard.jsx` — Pass imageKey to ProductImagePlaceholder

---

## v0.8.0.0 — Phase 5: Design System (DS) Object + V2 Styling Toggle
**Date:** Feb 27, 2026

### What changed
1. **DS utility created** (`src/utils/ds.js`) — Function-based design system that returns
   different Tailwind class strings based on V2 mode. Covers buttons (primary, flyout,
   secondary, dark, outlined), cards (base, summary), modals (overlay, container, header,
   flyoutHeader, flyoutContainer), forms, typography, spacing, and page-level tokens.
   Extracted from monolith lines 1634-1740.
2. **V2 Styling toggle** — New "Current Design / V2" toggle in the General Layout section of the
   control panel. Default is Current Design (flat, no rounded corners). V2 adds rounded-lg/xl,
   shadow-sm/md/lg, hover:shadow effects, scale-105 on primary buttons, gradient backgrounds.
3. **CheckoutPage uses DS tokens** — Header, body, all 3 card sections, summary card,
   Place Order buttons (×2), and Gift Options button all use `DS.*` instead of hardcoded classes.
   Toggling V2 in the control panel instantly updates the checkout page appearance.
4. **FlyoutContainer uses DS tokens** — Flyout panel and header bar use `DS.modal.flyoutContainer`
   and `DS.modal.flyoutHeader`. V2 adds rounded corners to the flyout; Current Design is flat.
5. **DS threaded through component chain** — App.jsx → CheckoutPage (direct), App.jsx →
   Flyout → FlyoutContainer (prop drilling). DS is memoized via `useMemo`.

### Why
The monolith had a DS object that was heavily used throughout for conditional styling.
Without it, the Vite version had no way to toggle between flat (production-like) and
enhanced (presentation-friendly) visual modes. This was Phase 5 on the delivery plan.

### Files changed
- `src/utils/ds.js` — NEW: Design system token factory
- `src/App.jsx` — useV2Styling setting, DS creation, prop passing, version bump
- `src/components/checkout/CheckoutPage.jsx` — DS tokens for all cards/buttons/layout
- `src/components/flyout/Flyout.jsx` — DS prop threading
- `src/components/flyout/FlyoutContainer.jsx` — DS tokens for container + header
- `src/components/controls/ControlPanel.jsx` — V2 Styling toggle, version display
- `index.html` — Version meta tag
- `package.json` — Version field

---

## v0.7.9.0 — Google Fonts for Brand Typography
**Date:** Feb 27, 2026

### What changed
1. **Google Fonts loaded** — Added `<link>` in index.html preloading 7 font families:
   Montserrat, Roboto, Inter, DM Sans, Josefin Sans, Nunito Sans, Playfair Display.
   Weights 400/500/600/700 for each.
2. **Brand font stacks updated** — Every brand now has a full CSS `font-family` string
   with proper fallbacks instead of a bare proprietary font name:
   - PB/Dormify: Montserrat (was already web-safe)
   - WS: Roboto (was already web-safe)
   - PBK/PBT: Inter (replaces TT-Norms-Pro — similar geometric sans)
   - WE: DM Sans (replaces GT Eesti Text — similar humanist sans)
   - MG: Josefin Sans (replaces Futura-PT — similar geometric)
   - GR: Playfair Display (replaces Blacker Sans Pro — similar serif character)
3. **Control panel font display** — Shows just the primary font name instead of the
   full CSS fallback stack.

### Why
rendered as browser defaults on machines without them installed — which is every machine
viewing the GitHub Pages deploy. The page looked broken.

### Root cause
brands.js specified bare proprietary font names with no fallback chain and no web font
loading. The monolith had the same issue but was only viewed on machines with the fonts
installed locally.

### Files changed
- `index.html` — Google Fonts `<link>` tag, version meta
- `src/data/brands.js` — Full font-family stacks with Google Fonts replacements
- `src/components/controls/ControlPanel.jsx` — Font name display fix, version
- `src/App.jsx` — Version bump
- `package.json` — Version field

---

## v0.7.8.0 — Phase 4: Checkout Page Modals (Address, Payment, Gift)
**Date:** Feb 27, 2026

### What changed
1. **AddressBookModal** — Full modal with 100 random addresses, search filter, A-Z quick-nav,
   radio select, Edit links, Add New button, scroll fade indicator, "Use Selected Address" footer.
   Matches monolith lines 3150-3530.
2. **PaymentMethodModal** — 3 saved credit cards (Visa, Mastercard, Amex) + PayPal + Apple Pay.
   Radio select with active border styling, Add New button. Matches monolith lines 3530-3630.
3. **GiftOptionsModal** — Gift message textarea (250 char limit), email notification toggle
   with validation, gift wrap placeholder. Cancel/Save footer. Matches monolith lines 3636-3900.
4. **Address data generator** — `generateRandomAddresses(100)` creates addresses with A-Z
   seeded first names, Bay Area cities/zips, random phone numbers. Generated once via
   `useMemo` in App.jsx. Extracted from monolith lines 378-430.
5. **Dynamic address on checkout** — "Delivering to [name]" now reflects the selected address
   from the address book. Clicking "Change Address" opens the modal.
6. **All buttons wired** — "Change Address" → AddressBookModal, "Change Payment" →
   PaymentMethodModal, "Add Gift Options" → GiftOptionsModal. All functional.

### Why
Phase 4a/4b/4c from the delivery plan. These modals make the checkout page interactive —
clicking the "Change" links now opens real modals instead of doing nothing.

### Files changed
- `src/data/addresses.js` — NEW: random address generator
- `src/components/checkout/AddressBookModal.jsx` — NEW: 100-address modal
- `src/components/checkout/PaymentMethodModal.jsx` — NEW: payment selection modal
- `src/components/checkout/GiftOptionsModal.jsx` — NEW: gift options modal
- `src/App.jsx` — Version bump, modal state, address data, modal rendering
- `src/components/checkout/CheckoutPage.jsx` — Dynamic address, modal opener props
- `index.html` — Version meta tag
- `package.json` — Version field
- `src/components/controls/ControlPanel.jsx` — Version display

---

## v0.7.7.0 — Styling Parity with Monolith Baseline
**Date:** Feb 27, 2026

### What changed
1. **CheckoutPage rewritten** — Complete rewrite to match the monolith's default (non-V2) look:
   - White header with brand logo centered, lock icon on left (was: brand-colored bar)
   - Flat cards with no rounded corners or shadows (was: rounded-xl everywhere)
   - 1440px max-width layout with proper margins (was: max-w-6xl)
   - 380px sticky order summary sidebar (was: 320px)
   - Place Order button at TOP of order summary with legal text above (was: after totals)
   - 150x140px product SVG images (was: 80x80 icon placeholders)
   - Product SVGs rendered via `generateProductSVG()` (was: Package icon)
   - Quantity display with × symbol (was: "Qty:" label)
   - #11618c link color throughout (was: brand color)
   - Availability badges (NLA/Backorder/Partial) on cart items
   - Gift Options button in address section
   - Footer with copyright and legal links (was: none)
   - Monolith-style "Delivering to [name]" heading (was: "Shipping Address" with icon)
   - Proper item count, discount, and "You Saved" lines in order summary
2. **Normalizer for dual item shapes** — `normalizeItem()` function handles both scenario
   items (`name/itemNum/image/price/qty`) and cart builder items
   (`productName/productSku/basePrice/quantity/attributes`) transparently.
3. **Flyout container: flat by default** — Removed `md:rounded-l-xl rounded-t-xl` from
   FlyoutContainer. These are V2-only styles; the baseline monolith has no rounding.
4. **Flyout header: flat by default** — Removed `md:rounded-tl-xl rounded-t-xl` from
   the flyout header bar. Same rationale.

### Why
The Vite prototype looked nothing like the monolith. The checkout page used a different
header style, card treatment, layout proportions, and typography. Product images were tiny
placeholder icons instead of the 150x140 SVGs. The order summary was too narrow with the
Place Order button buried at the bottom. These weren't polish issues — they were
fundamental visual mismatches that made the Vite version unusable for demos.

### Root cause
Phase 1 created a "functional but placeholder" checkout page and never revisited it.
The flyout components copy-pasted the V2 styling (rounded corners) instead of the baseline.

### Files changed
- `src/components/checkout/CheckoutPage.jsx` — Complete rewrite
- `src/components/flyout/FlyoutContainer.jsx` — Removed V2 rounded corners from container + header
- `src/App.jsx` — Version bump
- `index.html` — Version meta tag
- `package.json` — Version field
- `src/components/controls/ControlPanel.jsx` — Version display

---

## v0.7.6.0 — Phase 3d: Demo Fork System (execMode)
**Date:** Feb 27, 2026

### What changed
1. **execMode toggle** — A Dev Mode / Demo Mode switch at the top of the sidebar. When
   toggled to Demo Mode, the control panel shows a simplified interface suitable for exec
   presentations: scenarios with descriptions, trigger/reset, and 4 key settings (backorder
   tone, CTA priority, selection mode, back button). The full accordion with all 13+ settings
   is hidden.
2. **execMode in DEFAULT_SETTINGS** — Added `execMode: false` to the settings object. In the
   monolith, this was the single difference between the main and demo fork files
   (`useState(false)` vs `useState(true)`). In the Vite version, it's a runtime toggle —
   no separate fork files needed.
3. **Scenario descriptions** — In exec mode, each scenario button shows a plain-English
   explanation of what the scenario demonstrates, helping executives understand the context
   before triggering the demo.

### Why
The monolith required maintaining separate fork files (main vs demo) where the only difference
was `execMode`. The Vite version uses a runtime toggle instead, eliminating fork maintenance.
Executives get a clean, focused panel; developers get full control.

### Files changed
- `src/App.jsx` — Version bump, `execMode` in DEFAULT_SETTINGS
- `src/components/controls/ControlPanel.jsx` — Complete rewrite with execMode support
- `index.html` — Version meta tag
- `package.json` — Version field

---

## v0.7.5.0 — Phase 3c: Success Screen
**Date:** Feb 27, 2026

### What changed
1. **SuccessScreen component** — Full-page order confirmation overlay with:
   - CSS-only confetti burst animation (60 particles, randomized colors/trajectories)
   - Brand-colored header with checkmark icon
   - Generated order number (WSI-XXXXXXXX format)
   - Item count + estimated delivery + order total
   - Prototype disclaimer callout
   - "Start a New Demo" (resets everything) and "Back to Checkout" buttons
   - Smooth scale+fade entrance animation
2. **Two-path Place Order flow** in App.jsx:
   - If cart has unavailable items → flyout opens → resolves → success screen on flyout close
   - If cart has NO unavailable items → success screen shows immediately
   - Uses `useRef` + `useEffect` to detect flyout close transition
3. **Reset wiring** — "Start a New Demo" clears cart, flyout state, and success screen.
   "Reset & Try Again" in sidebar also dismisses success screen.

### Why
Completes the end-to-end demo flow. Previously, after resolving all flyout items (or
clicking Place Order with no issues), nothing happened — the prototype just sat there.
Now there's a satisfying conclusion with celebration animation, making demos feel complete.

### Files changed
- `src/components/checkout/SuccessScreen.jsx` — NEW: success screen component
- `src/App.jsx` — Version bump, showSuccess state, two-path Place Order, flyout-close detection
- `index.html` — Version meta tag
- `package.json` — Version field
- `src/components/controls/ControlPanel.jsx` — Version display

---

## v0.7.4.0 — Phase 3a: Flyout Animation + Settings Wiring
**Date:** Feb 27, 2026

### What changed
1. **CSS keyframe animations** — Added `slideInRight`, `slideInUp`, `expandDown`, `spin`,
   `nlaFlash`, and `emojiPulse` keyframes to `index.css`. The `.flyout-slide-in` class
   now animates the flyout panel entrance (right-to-left on desktop, bottom-up on mobile).
2. **`backorderTone` wired end-to-end** — Setting existed in control panel since v0.7.3.0
   but was never consumed by the flyout components. Now threads through:
   - `FlyoutContainer` → header title (e.g., "Revised Delivery Estimates" vs "Backordered Items")
   - `GroupSummaryScreen` → intro copy + badge text ("REVISED ESTIMATE" vs "BACKORDERED")
   - `ItemDetailScreen` → subtitle copy, section heading, delivery callout styling
   - `FlyoutFooter` → CTA labels ("Keep Item — Revised Estimate Accepted" vs "Keep This Item")
   - `ProductCard` → new `badgeTextOverride` prop for dynamic badge text
3. **`ctaPriority` wired end-to-end** — Setting existed but was unused. Now controls button
   order in `FlyoutFooter`. When `ctaPriority='reversed'`, the fastest-exit action (e.g.,
   "Remove All") becomes the primary (brand-colored) button, and the exploratory action
   (e.g., "See Alternatives") becomes secondary.
4. **`partialAlertStyle` + `selectionMode` threaded** — Props now flow from App → Flyout →
   ItemDetailScreen/FlyoutFooter for future consumption in Phase 5.
5. **Brand font applied to page** — `brand.font` now sets `fontFamily` on the root `<div>`,
   so the entire page renders in the selected brand's typeface.
6. **Carousel scrollbar hidden** — Added `.hide-scrollbar` utility class; applied to the
   alternatives carousel for a cleaner look.

### Why
Phase 3a is about closing the biggest visual and behavioral gaps between the Vite migration
and the monolith. The flyout lacked its signature slide-in animation, two key settings were
"dead switches" in the control panel, and the page didn't reflect the selected brand's font.

### Files changed
- `src/styles/index.css` — All CSS keyframes and utility classes
- `src/App.jsx` — Version bump, brand font, new props to Flyout
- `src/components/flyout/Flyout.jsx` — Threads 4 new props to children
- `src/components/flyout/FlyoutContainer.jsx` — `flyout-slide-in` class, backorderTone in header
- `src/components/flyout/FlyoutFooter.jsx` — ctaPriority reversal, backorderTone CTA labels
- `src/components/flyout/GroupSummaryScreen.jsx` — backorderTone copy/badge
- `src/components/flyout/ItemDetailScreen.jsx` — backorderTone/partialAlertStyle support
- `src/components/flyout/ProductCard.jsx` — `badgeTextOverride` prop on StatusBadge
- `src/components/flyout/AlternativesPanel.jsx` — `hide-scrollbar` on carousel
- `index.html` — Version meta tag
- `package.json` — Version field
- `src/components/controls/ControlPanel.jsx` — Version display + footer label

---

## v0.7.3.0 — Phase 2d: Full Control Panel
**Date:** Feb 2026

### What changed
- Full accordion control panel with collapsible sections
- Tooltip system for every setting (hover `ℹ` icons)
- Unified `DEFAULT_SETTINGS` object in App.jsx (13 settings)
- Clean `onSettingChange(key, value)` API pattern
- All flyout settings migrated: isGroupedMode, copyTone, cardStyle, suggestionLayout,
  desktopWidth, carouselExpand, showBackButton, backButtonShape, alertStyle, ctaPriority,
  backorderTone, partialAlertStyle, selectionMode

### Why
Needed a real control panel for demos. The monolith had ~30 settings across individual
useState hooks; the Vite version uses a single settings object for cleaner state management.

---

## v0.7.2.0 — Phase 2b: Visual Polish
**Date:** Feb 2026

### What changed
- Product SVG generator (9 product types: rug, chair, vase, table, lamp, pillow, basket, bowl, candle)
- Confirmation toasts (green success banners after flyout decisions)

---

## v0.7.1.0 — Phase 2a: Flyout Data Layer
**Date:** Feb 2026

### What changed
- Scenario carts (4 presets: NLA, Backorder, Partial, Worst Case)
- Alternative items data (full lookup table)
- Flyout state hook (28 keys, useReducer pattern)
- Flyout business logic hook (trigger, navigate, decide, close)
- Flyout container + all NLA/BO/Partial screens
- Footer buttons for all state combinations
- Scenario selector in control panel

---

## v0.7.0.0 — Phase 1: Foundation
**Date:** Feb 2026

### What changed
- Vite + React project scaffold (Tailwind v4, Lucide icons)
- Cart Builder with item type picker + attribute panel + eligibility engine
- Brand registry (8 WSI brands with colors, fonts, catalogs)
- Checkout page shell (address, payment, items, order summary)
- GitHub repo + Actions auto-deploy to GitHub Pages

### Why
Fresh start with proper component architecture. The 3MB monolith had become unwieldy
for iteration. Vite provides instant HMR, proper module system, and easy deployment.
