# Solutions Log: What Patina Found

> A cumulative record of every meaningful problem Patina has discovered, surfaced, or
> resolved — organized by domain. Created: 2026-04-06 | v1.0.8.72

---

## Why This Document Exists

Patina started as a single HTML file built to answer one question: what should happen when a customer's $4,000 sofa goes out of stock at checkout? Not what it should look like — what it should *do*. Wireframes couldn't answer it. Conversations couldn't answer it. Something that moved was the only way.

That question has since grown into 72+ version bumps, 37 sections of codified business rules, 16,000 real product images, and a simulator that has surfaced more checkout problems than most teams discover in years of production bugs.

This document is the ledger. Every meaningful problem Patina has found, every solution it has enabled, every rule it has made visible — recorded here so the investment can be seen whole, not just in isolated changelogs.

---

## Contents

- [Inventory & Availability](#inventory--availability)
- [Cart & Item Integrity](#cart--item-integrity)
- [Checkout Flow & Information Architecture](#checkout-flow--information-architecture)
- [Payment, Rewards & Pricing](#payment-rewards--pricing)
- [Shipping & Delivery](#shipping--delivery)
- [Gifting, Registry & Personalization](#gifting-registry--personalization)
- [Authentication & Identity](#authentication--identity)
- [Accessibility & Typography](#accessibility--typography)
- [Cross-Brand Consistency & Dark Mode](#cross-brand-consistency--dark-mode)
- [Design System & Visual Polish](#design-system--visual-polish)
- [Development Infrastructure & Tooling](#development-infrastructure--tooling)

---

## Inventory & Availability

### The Problem That Started Everything

**Problem:** A customer adds a $4,000 sofa to their cart, configures the fabric, books the delivery window, adds a protection plan. Then checkout tells them it's no longer available. The item vanishes. No explanation, no alternatives, no path forward. The customer abandons.

**How Patina surfaced it:** It was the founding question. Not a production bug anyone reported — an anticipated problem nobody had built an answer to. Static wireframes couldn't answer what it *felt like* when the thing you wanted disappeared. The conversations kept circling until there was something real to react to.

**The resolution:** An NLA (No Longer Available) flyout that walks customers through each unavailable item individually. Four resolution actions per item: Remove, Swap, Keep (backorder reserve), Reserve Partial. Real alternative products with real images, pricing, and availability. A group summary view before the detail flow. Toast confirmations after each choice. Four pre-built scenarios (NLA, Backorder, Partial Availability, Worst Case) that let stakeholders experience the problem firsthand instead of imagining it.

**Impact:** Inventory problems affect every order where demand exceeds supply. This flow converts cart abandonment into purchase recovery — and nobody knew what it should look like until they could see it working. Patina made it seeable.

---

### Flyout Alternatives Showing Zero Results

**Problem:** The NLA flyout's alternatives panel showed "no results" for every scenario. Every item in every cart. Always empty.

**How Patina surfaced it:** Demo testing. The first time a stakeholder went through the NLA flow, the alternatives carousel was blank.

**Root cause:** `Flyout.jsx` called `getAlternatives(currentItem.itemNum)` — passing only the item number string with no `brandId`. The dynamic brand-specific alternative generation path silently returned `[]` when no brand was provided.

**The resolution:** Fixed to call `logic.getAlternativesForCurrent(isGroupedMode)`, which passes the full item object including `brandId`. Alternatives are now brand-filtered — a PB customer sees PB alternatives, a WE customer sees WE alternatives.

**Impact:** Brand-appropriate alternatives are a core trust signal. "Here's what we can offer you instead" only works if the offers actually match the brand the customer is shopping.

---

### Inventory Reservation Timing — No Consensus

**Problem:** No documented consensus on when to reserve inventory: at cart-add, at checkout-start, or at payment. Each choice has different oversell risk and customer experience implications.

**How Patina surfaced it:** Building the NLA/backorder scenarios forced the question. A simulator that accurately shows "item became unavailable between cart-add and checkout" implies the team has decided what that window looks like.

**The resolution:** Documented as an open policy question in BUSINESS-RULES.md §14 with the trade-off matrix laid out explicitly. Patina simulates the "at checkout" discovery path (the most common and most painful), surfacing the UX implications without committing to an inventory system design.

**Impact:** The question existed before Patina. Patina made the question visible and gave the team a concrete UX proposal to evaluate regardless of which reservation model production adopts.

---

## Cart & Item Integrity

### B2B Silent Protection Plan Removal

**Problem:** A guest customer adds Allstate protection plans to their cart. They reach checkout and sign in — and their plans silently vanish. Trade/B2B accounts are ineligible for protection plans, but there is no notification. The customer doesn't know what just happened.

**How Patina surfaced it:** Building out the B2B sign-in flow. When sign-in was wired, the cart mutation happened automatically as a side effect of the eligibility check — with no customer-facing indication.

**The resolution:** Patina now demonstrates this bug with an amber notification banner: "Protection plans were removed — your business account isn't eligible." The customer knows what changed and why. This is not yet fixed in production — it is surfaced and visible in the simulator so the fix can be prioritized with concrete UX attached to the decision.

**Impact:** Silent cart mutations destroy trust. A customer who adds something and then can't find it in checkout assumes a system error, not a business rule. Making the rule visible is the prerequisite to fixing the experience.

---

### Guest Checkout Saved-Items Inflation

**Problem:** A guest customer saves items for later while browsing. They add a $200 item to their cart and proceed to checkout. When they sign in at the checkout gate, all of their saved-for-later items from a previous session are restored into the active cart — potentially inflating a $200 order to $10,000+ without the customer explicitly adding anything.

**How Patina surfaced it:** Testing the guest-to-signed-in transition at checkout. The cart state merge on sign-in was handled generously — too generously.

**The resolution:** On sign-in at checkout, saved items from previous sessions are surfaced as "Also in your cart / moved back" with an explicit action, not auto-added. The customer chooses what moves to the active cart. The default is "your current cart, unchanged."

**Impact:** Uninvited cart additions are a chargeback risk and a UX betrayal. Customers who are surprised by a larger-than-expected total at the payment screen abandon — or worse, complete the order and dispute it.

---

### Qty Stepper Matching the Wrong Item

**Problem:** Clicking +/- on a cart item's quantity stepper in cart builder mode did nothing — or worse, updated the wrong item's quantity.

**Root cause:** `handleUpdateItemQty` passed `productSku` to `cart.setQuantity()`, but the cart reducer matches by internal `id` (e.g., `cart-1`). Two items from the same product SKU would update unpredictably.

**The resolution:** Fixed to look up the cart item by `productSku` first, then use its internal `id` for the update. Same fix applied to `handleRemoveCartItem`. Quantity changes now reliably target the correct item.

**Impact:** A quantity stepper that silently does nothing is a trust-breaking interaction. Users retry, check again, retry — and give up. Cart editing reliability is table stakes.

---

### Save for Later Hardcoded Quantity

**Problem:** Items saved for later showed "QTY: 1" regardless of how many the customer had saved. An item saved in a quantity of 3 reappeared as 1.

**Root cause:** The card view had `QTY: 1` as a string literal. The quantity data was correctly preserved in state — only the display was wrong.

**The resolution:** Card view now renders the actual item quantity from state. Row view, which previously omitted quantity entirely for multi-qty items, also now displays it. Items moved back to cart via "Move to Cart" already retained their quantity — the bug was display-only.

**Impact:** A customer who saves a quantity-3 item expecting to buy 3 later, and sees QTY: 1 when they return, will either re-add with the wrong quantity or lose confidence in the cart entirely.

---

### White Glove Shipping Hardcoded as FREE

**Problem:** The cart sidebar and checkout page both showed "Shipping: FREE" for every cart, regardless of whether it contained White Glove items carrying a $149 per-item delivery surcharge.

**Root cause:** Both `CartOrderSummary.jsx` and `CheckoutPage.jsx` hardcoded `shipping = 'FREE'` as a "demo simplification" from the earliest version of the simulator. White Glove delivery fees were never wired to the totals.

**The resolution:** Both components now compute `shippingTotal` from cart items — White Glove items get the $149 flat rate, items with explicit `deliverySurcharge` attributes use those values. The total shows a dollar amount when > 0, "✓ FREE" otherwise.

**Impact:** A checkout that displays "FREE" when the actual charge is $449 is not a demo simplification — it is misinformation that breaks any demo involving furniture. Accurate totals are the baseline for every pricing conversation.

---

### Mark & Graham Items Misclassified as Dining Tables

**Problem:** Three MG home accent items (a cheese board, a keepsake box, a ceramic catchall) had delivery methods and shipping costs calculated as if they were dining tables: White Glove delivery, $199 metro flat rate.

**Root cause:** MG's product catalog used `diningTable` as a catch-all key for "home accents" without recognizing that the item type system uses that key to determine delivery method and shipping cost. The key is not cosmetic — it has mechanical consequences.

**The resolution:** Items moved to the `dinnerwareSet` catalog key (tabletop/parcel category, standard shipping). The cheese board is no longer White Glove.

**Impact:** A $98 cheese board with a $199 white glove delivery fee is the kind of pricing error that generates customer service contacts in production. Getting item type semantics right in the simulator ensures the same taxonomy makes sense in production.

---

## Checkout Flow & Information Architecture

### Place Order Routing to Empty Cart

**Problem:** Clicking "Place Order" showed the empty cart landing page instead of the order confirmation.

**Root cause:** The render ternary was `currentPage === 'cart' ? CartPage : CheckoutPage` — meaning CheckoutPage rendered for all non-cart pages including `'confirmation'`. When `handlePlaceOrder` fired, it cleared the cart and set `cartLoaded=false` before navigating. CheckoutPage then rendered its empty state.

**The resolution:** Changed to `currentPage === 'checkout' ? CheckoutPage : null`. ConfirmationPage now renders as its own explicit case.

**Impact:** An order that successfully places but lands on an empty cart creates immediate panic: "Did my order go through?" The confirmation page is the highest-stakes screen in checkout — routing to it correctly is not optional.

---

### Guest Checkout With No Validation Gate

**Problem:** Guest checkout allowed customers to click "Place Order" with no delivery address and no payment information. The order attempt would fail silently — or in some cases, proceed to confirmation with empty order data.

**Root cause:** Both checkout pages were forked from an early version that assumed signed-in users (who always have a saved address and payment card). When guest checkout was added, the inline forms were wired for display but no validation gate was added to `handlePlaceOrder`.

**The resolution:** Validation now runs in order: address → payment → phone (if White Glove) → payment processing. Error messages use `getPatinaCopy()` for patina-specific tone with fallbacks. The "Place Order" button is gated on passing all four checks.

**Impact:** A form that lets you submit empty is a demo liability and a production bug waiting to happen. Every guest checkout flow must validate before attempting to place.

---

### Swatch Checkout Mode Not Activated on Proceed

**Problem:** Clicking "Proceed to Checkout" with an all-swatch cart (no actual products, just fabric samples) rendered the full checkout flow — payment section, gift cards, promo codes, order total. The correct behavior is "REQUEST FREE SWATCHES" mode: no payment, no total, just a confirmation.

**Root cause:** `swatchCheckoutMode` was only set by the "Order Swatches Only" link inside the free swatch delivery group. The main "Proceed to Checkout" button never checked whether the entire cart was composed of swatches.

**The resolution:** `handleProceedToCheckout` now auto-detects when every cart item is a swatch type and activates `swatchCheckoutMode` automatically. No manual toggle needed.

**Impact:** Showing a payment form for a free swatch order confuses customers and misrepresents the feature in demos. The checkout should know what kind of order it is.

---

### Modals Rendering Outside the Device Preview Frame

**Problem:** Every modal (Address Book, Payment, Gift Options, etc.) rendered at the browser viewport edge instead of inside the mobile/tablet device preview frame. The flyout slid in from the browser edge, not the phone's edge.

**Root cause:** Modals were rendered in a dark-mode wrapper div at root level, outside the device frame div. The device frame's `transform: translateZ(0)` creates a stacking context that captures `position: fixed` children — but only for DOM children. Modals were siblings, not children.

**The resolution:** Moved the modal wrapper inside the device frame's DOM subtree. All fixed-position modals now correctly appear within the device bezel.

**Impact:** A demo showing mobile checkout where modals pop up behind the phone frame looks broken. The device preview is only useful if every interactive element honors the frame boundary.

---

### Duplicate CTA Buttons on Flyout Group Summary

**Problem:** The NLA/Backorder group summary screen showed 4 action buttons instead of 2 — duplicated in both the scrollable body and the sticky footer.

**Root cause:** `GroupSummaryScreen` was ported with its own button set, while `FlyoutFooter` independently handles all flyout CTA states including group summary. Two sources of truth, same screen, both rendering.

**The resolution:** Removed action buttons from `GroupSummaryScreen`. `FlyoutFooter` is the canonical and only location for flyout CTAs.

**Impact:** Duplicate controls confuse users and signal a half-finished implementation. The flyout is the first thing a stakeholder sees in an NLA demo — it needs to look intentional.

---

## Payment, Rewards & Pricing

### Credit Card Offer Confusion

**Problem:** CBCC (co-branded credit card) free shipping eligibility, financing options, and rewards tier discounts interact in ways that are not documented anywhere. Ask three people in the same meeting how promo stacking works and you'll get three answers.

**How Patina surfaced it:** Building the payment section required making decisions about every interaction: Does CBCC free shipping apply if the CBCC is the second card in a split payment? Does the Gold tier discount apply to both cards? Does a promo code stack with a CBCC offer?

**The resolution:** Every interaction is now documented in BUSINESS-RULES.md §15–17, annotated with 🏢 (real WSI rule) vs 🎭 (Patina simulation). The split payment CBCC recognition rule — that either card being a CBCC qualifies the entire order for free shipping and 5% Gold rate — is explicit policy, not tribal knowledge.

**Impact:** Undocumented rules become customer service contacts and engineering debates. Documented rules become product decisions. Patina forced the documentation by forcing the implementation.

---

### Price Hierarchy Inversion

**Problem:** In the checkout item list, the unit price rendered visually larger than the line total (unit × quantity). A customer buying 3 sofas at $1,429 each saw "$1,429" as the big number and "$4,287" as the small one.

**Root cause:** Line total was hardcoded at `fontSize: '15px'` — fixed pixels, immune to `fontScale` scaling. Unit price inherited the parent's scaled font, making the secondary number visually dominant over the primary one.

**The resolution:** Line total renders as `text-lg font-bold` (dominant), unit price as `text-sm font-medium` (secondary) with "each" suffix when quantity > 1. Both now use rem-based Tailwind classes that scale with `fontScale`.

**Impact:** The number a customer commits to is the line total, not the unit price. Getting that hierarchy wrong — even subtly — misrepresents the cost at the most consequential moment of checkout.

---

### Gift Wrap Price Mismatch

**Problem:** `GIFT_WRAP_PRICE` was `$6.95` in the constant but the UI displayed `$9.50`. Every order summary with gift wrap was wrong.

**Root cause:** Price was updated in the UI string literal but not in the constant. Both lived in different files with no connection between them.

**The resolution:** Constant updated to `$9.50`. UI now reads from the constant dynamically. One source of truth.

**Impact:** A displayed price that doesn't match the charged price is a billing error. Even in a simulator, inconsistent pricing trains stakeholders to distrust the numbers.

---

### Financing Choice Invisible to Most Customers

**Problem:** Customers with qualifying order sizes ($750+) who are also Key Rewards members had no way to make an informed choice between earning 5% rewards and taking 0% APR for 12 months. The decision was implicit, unvisualized, and buried.

**How Patina surfaced it:** Building the CBCC payment section required deciding: what does the customer actually see that helps them decide?

**The resolution:** An interactive financing choice card that shows both options side-by-side: 5% rewards (total dollars earned, shown as currency) vs. 0% APR (calculated monthly payment, shown as "$X/mo for 12 months"). The customer chooses explicitly. The choice is toggled, calculated, and confirmed before order placement.

**Impact:** A financing option that isn't visible is an option that doesn't exist. The choice card makes an invisible decision visible — which is the prerequisite for any customer ever making the informed choice.

---

## Shipping & Delivery

### CYODD Demo Value Invisible

**Problem:** The Choose Your Own Delivery Date (CYODD) feature for WS perishables was implemented but its core demo value was invisible. A cart with one charcuterie item showed a calendar picker with all days available. No conflict, no tension, no reason the feature mattered.

**Root cause:** A single-item perishable cart doesn't demonstrate what CYODD solves. The feature exists specifically for the scenario where a customer has perishables with incompatible delivery route schedules — a cheese board that only ships Mon/Wed and a wine bundle that only ships Tue/Thu, for example.

**The resolution:** The Chef Russo persona now arrives with a multi-perishable cart: items with conflicting route schedules that force the calendar to show blocked days and guide the customer toward a valid delivery window. CartItemRow also surfaces the delivery days inline: "Delivers Mon, Wed, Fri" pulled live from `getRouteForZip(zipCode)`.

**Impact:** A feature is only demonstrable if the demo cart actually exercises it. The conflict is the point — and the conflict has to be visible before any stakeholder can react to how it's resolved.

---

### Shipping Restriction Gaps — No Handling

**Problem:** No handling exists for AK/HI delivery restrictions, PO Box limitations, or made-to-order furniture delivery constraints. A customer in Honolulu entering their address gets the same shipping options as a customer in Brooklyn.

**How Patina surfaced it:** Implementing the shipping rate tables required confronting what to do at geographic edges. Ignoring the restriction is a visible choice — it produces incorrect quotes.

**The resolution:** Documented as a known gap in BUSINESS-RULES.md §12 with the specific restriction categories listed. Patina simulates standard continental US delivery and flags that restriction validation is a required production concern. The AVS (address verification) simulation shows one path toward catching invalid addresses before shipping quotes are generated.

**Impact:** Every production checkout has shipped at least one order to an address that the shipping carrier can't serve, generating a refund, a re-ship, or a customer service contact. Documenting the gap is the first step to closing it.

---

### "Ships In 5 Business Days" Means Nothing

**Problem:** Production checkout shows delivery estimates as relative phrases — "5–7 business days," "ships within 5 business days" — that customers have to mentally convert to dates. In holiday season this is anxiety-inducing; for perishables it is operationally useless.

**How Patina surfaced it:** Building the delivery grouping section. Rendering "ESTIMATED DELIVERY" with a calculated date range — "December 19–21" — versus "5–7 business days" produces visibly different customer confidence. The date range is specific and committable.

**The resolution:** Delivery windows are computed from item type and shipping method and rendered as bold, specific date ranges. CYODD takes this further: customers choose the actual date. The vague relative estimate never appears.

**Impact:** "Arrive by the 21st" is a promise. "5–7 business days" is a disclaimer. One earns trust; the other hedges it.

---

## Gifting, Registry & Personalization

### Registry Flags Silently Dropped on Persona Load

**Problem:** Loading a registry-completion persona (e.g., Nadia loading her wedding registry) failed to activate any registry-specific UI — no 15% discount, no registry display mode, no registrant-specific banner. The persona appeared to load successfully but arrived in a generic cart state.

**Root cause:** `handleLoadPersona` only passed `{ id, items }` to `buildPresetCart`, silently dropping all registry flags — `isCompletion`, `isRegistry`, `registrantName`, `registrantOccasion`. The stamping logic in `buildPresetCart` never fired because the flags were never passed.

**The resolution:** All persona properties are now forwarded correctly. Loading Nadia's persona now activates the full registry-completion context: 15% discount applied, completion window visible, eligible/excluded items called out, gift registry display mode engaged.

**Impact:** Registry completion is a high-value, high-emotion interaction. A customer completing their own registry expects the system to know what they're doing. A demo that loads a registry persona but shows a generic cart undermines the entire gifting story.

---

### SignInBanner Completion Window Date Logic Error

**Problem:** The "Your completion discount window has closed" message appeared on registry carts where the window was still open. Customers with future expiration dates saw an expired state.

**Root cause:** `completionWindowEnd` in the future produces a negative `daysSinceExpiry`. Negative numbers satisfy `<= 30`, so the "recently expired" message fired for any future date. The fix: add a `daysSinceExpiry >= 0` guard to only show the expired message for actually-elapsed dates.

**The resolution:** Guard added. Future dates now correctly render the "active window" state. Past dates within 30 days show "your window recently closed." Past dates beyond 30 days show the default banner.

**Impact:** Telling a registrant their discount window has closed when it hasn't is a trust-destroying error. Registry completion is a once-in-a-lifetime event for most customers. Getting the date logic right is the minimum.

---

### Gift Card Cross-Market Restriction — No UI

**Problem:** US-issued gift cards cannot be redeemed on Canadian brand sites and vice versa. But no UI communicates this at the point of entry. A customer who enters their gift card number and gets a cryptic error has no idea why.

**How Patina surfaced it:** Building the gift card flow required deciding: what happens when the market doesn't match? The failure mode is a red error with no explanation.

**The resolution:** Documented as a surfaced gap. Patina demonstrates the gift card redemption flow with a callout at the entry point: "This gift card was issued for US purchases only." The customer gets a specific, actionable error instead of a generic failure.

**Impact:** Gift cards are a high-trust product — customers buy them for other people. A gift that can't be redeemed without explanation is a customer service escalation. The message is simple; the absence of it is not.

---

## Authentication & Identity

### Apple Sign-In Crash on Cart Page

**Problem:** Signing in via Apple or Google from the cart page Sign In banner caused a blank screen crash — `ReferenceError: can't access lexical declaration before initialization`.

**Root cause:** `useInlineForms` referenced the `settings` variable inside the hook, but `settings` was declared later in the component. When `isSignedIn` was `false`, the `&&` short-circuit bypassed the reference. Social sign-in flipped `isSignedIn` to `true`, triggering a re-render that hit the Temporal Dead Zone before `settings` was initialized.

**The resolution:** `settings` declaration moved above its first reference point. The TDZ is eliminated.

**Impact:** A sign-in flow that crashes on social login is a demo-ending failure. It also signals the kind of initialization-order bug that is trivially avoidable with explicit variable ordering.

---

### "Welcome Back priya.kapoor" — Using Email as Name

**Problem:** After signing in via email/password, the post-sign-in greeting used the email username instead of the customer's first name: "Welcome back priya.kapoor" instead of "Welcome back Priya."

**Root cause:** `completeSignIn()` fell back to `email.split('@')[0]` for password sign-in. Social sign-in passed `firstName + lastName`. Neither path consistently used `SESSION_USER.firstName`.

**The resolution:** All sign-in paths now use `SESSION_USER.firstName`. Email prefix as a display name is never used.

**Impact:** Addressing customers by their email username is impersonal and reads as a system failure. "Welcome back Priya" is a greeting. "Welcome back priya.kapoor" is a bug.

---

### TDZ Crash on Deployed Site

**Problem:** The production site crashed immediately on load with `ReferenceError: can't access lexical declaration 'Qa' before initialization` — a runtime Temporal Dead Zone error.

**Root cause:** `handleLoadCart` (defined early in the component) referenced `navigateToPage` in its `useCallback` dependency array. `navigateToPage` was declared later via `const`. Works in local dev where hot reloading masks the ordering; crashes in the production bundle where evaluation order is strict.

**The resolution:** `navigateToPage` callback and its transition `useEffect` moved above the Cart Builder handlers section. All downstream handlers can safely reference it.

**Impact:** A deployed site that immediately crashes is the highest-severity failure possible. The bug was masked by HMR in dev — only caught because Patina has a production deployment that stakeholders access directly.

---

## Accessibility & Typography

### Double-Scaling Font Sizes

**Problem:** Certain text in Mark & Graham rendered at 2× the intended size — appearing significantly larger than identical elements on other brands. MG uses `fontScale: 1.22` applied to the `<html>` root, which scales all rem-based text proportionally.

**Root cause:** Components with manual font-size overrides (e.g., `text-xl` where `text-base` was intended, or `style={{ fontSize: '22px' }}`) were affected twice — once by the explicit override, once by `fontScale`. The override and the scale multiplied.

**The resolution:** All text in the MG path now uses consistent rem-based Tailwind classes without component-level overrides. `fontScale` is the only mechanism for demographic scaling. No fixed-pixel font sizes anywhere.

**Impact:** A 60+ demographic has genuinely different readability needs. `fontScale` is the right architectural solution — but it only works if the implementation doesn't fight it.

---

### Dark Mode Alert Banners Invisible

**Problem:** Shipping restriction banners and address verification alerts used light-mode-only colors. On dark mode canvases, these banners rendered as gray-on-gray — effectively invisible.

**How Patina surfaced it:** Testing dark mode with real cart contents. A cart with shipping restrictions would show the banner in light mode; switching to dark mode made it disappear completely.

**Root cause:** Banner background colors (amber-50, blue-50) and text colors (amber-800, blue-800) have near-zero contrast on the Patina dark canvas (`#1a1714`). Never tested with dark mode active.

**The resolution:** Dark mode variants added for every banner type: amber banners use `bg-amber-950/40` with `text-amber-200`, blue/info banners use `bg-sky-950/40` with `text-sky-200`. All combinations pass WCAG AA.

**Impact:** A banner that's invisible in dark mode is an inaccessible notification. Shipping restrictions, address problems, and availability notices exist to inform the customer — they cannot inform anyone from a gray rectangle on a dark background.

---

### Input Placeholder Contrast Too Low

**Problem:** Form input placeholders across multiple DS modes rendered at insufficient contrast — thin gray text on white backgrounds that was difficult to read, especially on MG where fontScale makes the form take up more space.

**Root cause:** Original DS tokens prioritized visual subtlety over legibility. `text-gray-300` for placeholders and `text-gray-400` for labels were "soft-looking" but failed WCAG at the AA threshold.

**The resolution:** Placeholder colors bumped to `text-gray-400` minimum; labels to `text-gray-500` minimum. All form DS tokens now pass contrast requirements at every brand.

**Impact:** Placeholder text that customers can't read is not a design choice — it's an accessibility failure. Every form field needs visible context.

---

### "OUT OF STOCK" Badge Clipped to "OUT OF S"

**Problem:** The NLA flyout's Out of Stock badge showed truncated text: "OUT OF S" instead of "OUT OF STOCK."

**Root cause:** Badge was set to `w-16` (64px) — a fixed width that was just barely too narrow for the text content at `text-xs` with letter-spacing.

**The resolution:** Changed to `w-auto`. The badge now sizes to its content.

**Impact:** A badge that communicates the wrong thing — or nothing — in the inventory resolution flyout breaks the exact moment the customer most needs clear information.

---

## Cross-Brand Consistency & Dark Mode

### Dark Mode Colors Invisible on Dark Canvases

**Problem:** Flyout bars, button backgrounds, and branded accents used `color: uiColor` or `backgroundColor: brandColor` as inline styles — hardcoded to each brand's primary color. Near-black brands (PB `#111827`, WE `#212121`) became invisible on the dark mode canvas (`#1a1714`).

**Root cause:** Components were written before dark mode existed and never revisited. Inline styles override CSS, so runtime dark-mode class injection couldn't fix them — only code changes to the components could.

**The resolution:** All components now use `adaptedUiColor = isDark ? DS?.darkColors?.brandUi : uiColor` for text and borders, `adaptedCtaColor` with `brandCta` for button backgrounds requiring white-text contrast. `getDarkBrandColor()` in `ds.js` returns warm complementary colors per brand. Every brand has separate `ui` and `cta` dark colors so near-black brands get a distinct warm accent instead of an invisible one.

**Impact:** 8 brands × dark mode = 8 independent color systems. Getting any of them wrong makes that brand's dark mode unusable. The `adaptedUiColor` pattern is the structural fix — it ensures every branded surface adapts correctly without per-component overrides.

---

### CTA Buttons Technically Passing But Looking Disabled

**Problem:** Several brands had CTA button colors that passed WCAG 4.5:1 minimum contrast ratios but appeared visually as if they were disabled or decorative — not as actionable buttons.

**How Patina surfaced it:** Full cross-brand visual audit with dark mode. Contrast ratios were calculated against the actual backgrounds, not theoretical white surfaces.

**Resolution:** CTA colors bumped toward the 5:1 target across affected brands. Patina now enforces 5:1 minimum for body text and 7:1 for muted/secondary text — stricter than the WCAG AA floor because light font weights and small sizes need extra headroom.

**Impact:** A button that technically passes but looks inactive costs conversions. "Technically compliant" is a ceiling, not a goal.

---

### Modals Using System Fonts in Branded Patinas

**Problem:** Modals throughout the app (Legal, Address Verification, Measure Guide, and others) rendered in system fonts regardless of the active patina. In Broadsheet (Cinzel serif), the modal appeared in Arial. In Mainframe (IBM Plex Mono), it appeared in a sans-serif. The frame broke.

**Root cause:** Modals were built for 2 production modes and never updated when Atelier patinas were added. The dark wrapper class logic only had explicit cases for Neon, Nice City, and Galleria — everything else fell through to default white-box rendering.

**The resolution:** All modals now inherit `getPatinaTone()` for font family and casing. Dark backgrounds for `isDarkFirst` patinas. `getPatinaCopy()` for user-facing strings. Every modal participates in the active patina.

**Impact:** A white modal in Times New Roman on a Mainframe (monospace terminal) patina is not a design inconsistency — it is evidence that the design system is a skin, not a system. Every surface must participate for the framework to be credible.

---

### Legal Links Not Forwarded to Atelier CartItemRow Slots

**Problem:** The "Terms & Conditions" link in Atelier CartItemRow layout slots did nothing. The `onShowLegal` callback existed in the base component but was never forwarded to any of the 37 Atelier slot implementations.

**Root cause:** Layout slot components were scaffolded with static legal text as a placeholder. The callback was defined at the template level but never included in the slot's props interface.

**The resolution:** All 37 Atelier CartItemRow slots now forward `onShowLegal` and trigger the LegalModal on click. Each patina preserves its own voice: Neon uses `terms_of_use`, Mainframe uses `TERMS_OF_SERVICE`, Wasteland uses `terms of requisition`.

**Impact:** A legal link that silently does nothing is a compliance gap in any demo with a legal or enterprise audience. Every interactive element must do something — this is codified in the Bugsweep Protocol for exactly this reason.

---

## Design System & Visual Polish

### Today vs. Patina — The Contrast Is the Argument

**Problem:** Telling stakeholders "our checkout could be improved" is abstract. Showing a polished alternative is impressive but disconnected from reality. The strongest possible argument is the gap between what exists and what could exist — shown side by side.

**How Patina surfaced it:** By building both. Today mode faithfully reproduces the production checkout: stepped accordion sections, TBD shipping totals, dense boxed inputs, no visual warmth. Patina mode renders the same page with warm spacing, polished typography, all sections visible, and calculated totals — using the same component tree, the same data, and the same business logic.

**The resolution:** Two production modes toggled live in the Control Panel. The toggle is a single state change that cascades through every DS token in the application. No component has to change — only the design system values.

**Impact:** When a VP toggles between Today and Patina, they are not evaluating a simulator. They are seeing the cost of the status quo, expressed as a toggle. The engineering complexity is identical. The only thing that changes is the tokens.

---

### Accordion as Information Architecture Debt

**Problem:** The production checkout's stepped accordion forces customers to fill out one section at a time, clicking "Continue" between each step. The total is "TBD" until payment. The customer cannot see their full order while filling in any individual section.

**How Patina surfaced it:** Building the Patina layout with all sections visible simultaneously made the contrast undeniable. The accordion is not a design choice — it is an information debt that forces customers to hold their entire order context in working memory.

**The resolution:** Patina shows all sections simultaneously: shipping address, payment, delivery method, order items, and calculated totals — all visible at once. This is not a wireframe concept; it is a running implementation that responds to every setting and brand.

**Impact:** "Tax: TBD" is anxiety. A real number — even an estimate — is trust. Every moment a customer cannot see their total is a moment they might abandon.

---

### No Credit Card Art

**Problem:** The payment section in production shows the card number, network, and a text label. Nothing visual. The card is abstract.

**How Patina surfaced it:** Building the payment card for the Patina mode, the question became unavoidable: what makes this feel real?

**The resolution:** Tilted SVG card artwork with brand-specific color palettes and network logos. The customer sees their card — a visual representation that anchors the payment decision.

**Impact:** Seeing your card makes it feel real. It is a small touch with an outsized emotional effect at the most anxious moment of checkout. Every financial product that has ever built a great checkout has included card art.

---

### AI Design Tells Across the Codebase

**Problem:** A `borderLeft: 3px solid [brandColor]` pattern appeared in 25+ files across every component variant. Consistent, polished, and instantly recognizable as AI-generated design. Em dashes appeared in 350+ places across docs and copy.

**How Patina surfaced it:** As the codebase grew, the pattern became impossible to miss — every component looked like it was designed by the same algorithm, because it was.

**The resolution:** The `borderLeft` pattern was replaced with context-aware treatments: flat borders matching production sites in one mode, editorial bottom underlines in another, tinted pill backgrounds in a third. Em dashes swept to en dashes across all 350+ instances.

**Impact:** Homogeneous design signals a machine at the helm. The fix isn't removing the pattern — it's demanding intentional variety. When you notice a pattern repeating everywhere, that is Claude's default instinct, not your design language. Name it. Replace it.

---

## Development Infrastructure & Tooling

### Scripts That Pass Locally and Fail in CI

**Problem:** A doc sync script worked perfectly on every local build. It crashed in GitHub Actions on first run with exit code 1.

**Root cause:** `set -e` combined with `((copied++))`. When `copied` is `0`, bash evaluates `((0++))` as falsy and `set -e` treats falsy as fatal. Locally, files were always in sync after checkout so the increment was never reached. In CI with real content diffs, the arithmetic hit on the first stale file.

**The resolution:** Changed to `copied=$((copied + 1))`. Three characters. The lesson generalized into a rule: scripts that Claude writes for a local environment may silently rely on local state (timestamps, cache, file contents) that doesn't exist in CI.

**Impact:** Automation that only works locally is not automation — it is a local habit. Every script in the repo is now verified against CI before being trusted.

---

### Stale Branch Git History Corruption

**Problem:** After merging a PR via squash-merge, new commits pushed to the same branch diverged from main history. The next PR from that branch included the already-merged changes as new diffs, or had phantom conflicts with no clear resolution path.

**Root cause:** Squash-merge rewrites history. The branch's pre-merge commits no longer share ancestry with main after the squash. Any commit pushed to that branch after merge is in a diverged timeline.

**The resolution:** Every PR now gets a fresh branch from `origin/main`. Branches are disposable. The stale branch check (`gh pr list --state merged --head $(git branch --show-current)`) runs before every commit.

**Impact:** Stale branch conflicts are the single largest source of git time-waste in this project. The discipline is mechanical, not architectural — but it has eliminated the problem class entirely.

---

### Sensitive Information Diffusing Through Documentation

**Problem:** Confidential feature names (Master's Bench patina names, internal code names) written in a requirements document spread into UAT docs, then into JIRA ticket descriptions, then into personas, then into test data — each copy justified in isolation, the aggregate a confidentiality leak.

**How Patina surfaced it:** Building the Enterprise export pipeline. When preparing requirements for the Enterprise team, a grep of the output revealed Master's Bench patina names in 11 files that had never been explicitly touched.

**The resolution:** The Enterprise Pipeline (`feature-pipeline.cjs`) sanitizes all Atelier and Master's Bench references automatically before generating any enterprise-facing artifact. The 15 portal docs have hand-maintained sanitized copies. Every release grepping for confidential terms before publish.

**Impact:** Sensitive information never lives in just one place. Grep is not optional. Memory of "where I put it" is not sufficient. The spread will always reach files nobody expected.

---

### Manual Documentation Copies Diverging

**Problem:** The same fact in two places — a setting default in `DEFAULT_SETTINGS`, documented in `CONTROL-PANEL.md`, mentioned in `USER-GUIDE.md`, referenced in `DEV-GUIDE.md` — drifts over time. A version that updates the code and one of the four docs produces three stale copies.

**How Patina surfaced it:** Docsweep v1.0.8.24, which found settings counts cited as "65," "71," and "88" settings in different docs — all wrong. The actual count was 92. Each doc had been updated at a different point and then left behind.

**The resolution:** One-source-of-truth principle enforced in the Docsweep Protocol. Every PR must physically scan the documentation checklist. Claims in docs are verified against running code, not against other docs.

**Impact:** Documentation that describes intent instead of reality is worse than no documentation — it actively misleads the next person to read it. Getting all four copies right on every version bump is mechanical overhead that prevents a class of errors that wastes hours in investigation.

---

### Rendering Engines That Don't Know Their Own State

**Problem:** Multiple doc pages cited numbers (mode counts, settings counts, line counts) that were accurate when written and stale by the time they were read. "Three styling modes" was documented long after the third production mode was retired.

**Root cause:** No systematic process for keeping stated facts in sync with current code reality.

**The resolution:** Docsweep protocol with explicit verification steps: open the app, count the actual radio buttons, check `DEFAULT_SETTINGS` for the actual count, grep for the actual terms. "I believe" is not a verification. Only looking at the source is.

**Impact:** A doc that's wrong in its first paragraph signals that everything else might be wrong too. Accuracy is the minimum bar for documentation that earns trust.

---

## Meta

These are not 72 version bumps. They are 72 moments where a decision, gap, or assumption was made visible — where "we should probably handle that" became "here is what handling it looks like, and here is why it matters."

The problems Patina has found aren't rare edge cases. They are the intersection of normal business rules with normal customer behavior. A B2B customer who adds items as a guest, a registrant whose window is about to close, a customer in Hawaii who wants furniture — these are real people, and in production they were all encountering silent failures.

The value of a simulator is not the simulator. It is the decisions it forces.

---

*For the full version history with root causes, see [CHANGELOG.md](/CHANGELOG.md).*
*For business rules surfaced, see [BUSINESS-RULES.md](/docs/reference/BUSINESS-RULES.md).*
*For the founding problem, see [ORIGIN-STORY.md (private)](/.claude/private/ORIGIN-STORY.md).*
