# Patina — User Guide


> Created: 2026-02-28 | Last updated: 2026-04-04 | v1.0.8.52

How to get around, what every setting does, and how to get the most out of it.

---

## What Patina Is

A full WSI checkout experience — cart, checkout, confirmation — across all 9 brands with real product catalogs, ~16,000 real product photos, and realistic inventory scenarios. No orders are placed, no payments processed. This is a design and demonstration tool.

**What you can do:**
- Walk through a complete checkout for any WSI brand
- Build carts from 42 presets or item by item from 40 product types
- Demo the NLA/backorder/partial inventory flyout
- Explore layout and UX variations with 92 control panel settings
- Show edge cases: BOPIS, personalization, gift cards, CYODD, split payment, and more

---

## Patina Furniture Checkout

When you're in **Patina**, **design mode**, or any **design exploration** mode and your cart has White Glove items, checkout auto-routes to the furniture-specific flow. Today always use the standard checkout.

This is inline — same app, same state, same modals. No separate URL.

### What makes it different

Someone spending $4,000 on a sofa needs more reassurance than someone buying a candle. The furniture checkout is built for that:

- **Wider spacing and larger images** — items breathe on the page, matching the price point.
- **DeliveryDetailCards** — rich delivery cards with visual window bars, "What's Included" checklists (room placement, assembly, packaging removal), and scheduling info. Replaces the compact rows in standard checkout.
- **Inline ProtectionPlanCards** — Allstate plans as full visual cards, not small checkboxes. Coverage highlights and pricing laid out so the decision feels considered.
- **OrderReviewSection** — one final confirmation before Place Order.
- **SupportBanner** — persistent phone number and chat link. Furniture buyers have questions.
- **Design Specialist Chat** — simulated chat (50+ topics) covering checkout questions and Patina itself.
- **Warm copy** — reassuring tone throughout. "We'll take care of everything" speaks directly to the anxiety of a major delivery.

### Shared with standard checkout

- **AddressBookModal** — full 100-address book with search + "ADD NEW ADDRESS" button that opens an inline address form with autocomplete
- **PaymentMethodModal** — card selection, Key Rewards tier display
- **GiftOptionsModal** — per-item gift marking and gift wrap
- **SMSSettingsPanel** — text notification opt-in with inline phone collection
- **LegalModal** — Privacy Policy and Terms of Use popups
- **Split Tender** — pay with two cards via "+ Split across 2 cards"
- **Financing Choice** — Earn 5% vs 0% APR for 12 months on orders $750+
- **Promo codes, gift cards, and reward certificates** — same entry and validation
- **Security trust modal** — popup or flyout based on the modalDisplay setting
- **Dark mode** (Ctrl+Shift+M) — full dark palette with WCAG contrast compliance

### Rush Shipping and White Glove

Rush shipping (next-day) appears in the furniture checkout but is always blocked for White Glove items. The rush radio is grayed out with a "These items ship on their own schedule" message and per-item blocker callouts listing each White Glove item that prevents next-day delivery.

### B2B and Associate accounts

B2B (trade) and associate (employee) accounts now work in the Furniture Checkout with the same discount and tax rules as the standard checkout. B2B accounts see a company banner at the top of the page, tier-based discounts in the order summary, and tax exemption alerts. Associate accounts see an employee banner with their 40%/20% tiered discount applied. Both account types suppress protection plan eligibility per existing business rules.

### Key Rewards enrollment

Non-members see a "Join free with your phone number" prompt in the payment section. Clicking it expands an inline enrollment form where the customer can enter their phone number and join Key Rewards without leaving the checkout flow.

---

## Quick Start

**Online:** [shiva-harris.github.io/patina](https://shiva-harris.github.io/patina/)

**Locally:**
```
npm install && npm run dev
```
Then open `http://localhost:5173/patina/`.

**Get something on screen in 30 seconds:**
1. Pick a brand from the top of the left sidebar
2. Click **Build Cart → Quick Start → Quick Cart**
3. Click **Load Shopping Cart**
4. Click **CHECKOUT** in the order summary
5. Click **PLACE YOUR ORDER** → see the confirmation page

---

## Getting Around

**Left sidebar (Control Panel)** — Brand picker, cart builder, and all settings. Sections are page-aware: cart settings only appear on the cart page, checkout settings on checkout, and so on.

**Main content area** — Cart, checkout, or confirmation wrapped in full site chrome. Everything adapts to the active brand.

**Pages:** Cart → Checkout → Confirmation (Place Order) → Cart (Continue Shopping)

**Browser back/forward work.** Each navigation pushes a history entry. The URL updates to reflect the current page, so the address bar always shows where you are.

![Control Panel in dev mode showing brand picker, cart builder, and settings accordion](docs/screenshots/control-panel-dev.png)

---

## Switching Brands

Pick any brand from the grid at the top of the sidebar. Logo, colors, typography, navigation, and product catalog all switch with a brief crossfade.

![Pottery Barn checkout showing brand-specific theming, colors, and typography](docs/screenshots/brand-checkout-pottery-barn.png)

![Animated walkthrough showing brand switching from PB to WS to WE to PBK](docs/screenshots/animated/flow-brand-switch.gif)

*Brand switching in action — logo, colors, typography, navigation, and product catalog all update with a smooth crossfade.*

| Brand | Color |
|-------|-------|
| Pottery Barn | Dark charcoal |
| Williams Sonoma | Near-black |
| Pottery Barn Kids | Soft blue |
| Pottery Barn Teen | Forest green |
| West Elm | Black |
| Mark & Graham | Deep purple |
| Rejuvenation | Slate gray |
| GreenRow | Dark gray |
| Dormify | Coral |

**Custom Color** — The last tile in the brand grid opens the native color picker for a custom primary color.

### Brand-Specific Behavior

- **Mark & Graham font scaling** — MG scales all text 22% larger (its 60+ demographic). Automatic when MG is active, no setting needed.

---

## Building a Cart

Click **Build Cart** in the sidebar. Two modes:

### Quick Start
42 preset carts organized into four sections. Click a preset to load it; click again to remove it. Multi-select to combine (e.g., Living Room + Main Bedroom + Dining Room).

![Quick Start preset grid showing room, event, and quick build options](docs/screenshots/cart-builder-quickstart.png)

**Quick Builds:**
- **Quick Cart** — 3–8 random items. Different every time.
- **Gift Registry** — Brand-appropriate items under ~$1,000 with a random registrant name.
- **Furniture Only** — All 6 furniture types, all White Glove.
- **Under $500** — Budget-friendly essentials: pillows, candles, frames, throws.
- **Gift Basket** — Curated gifting mix for any occasion.
- **Gift Card + Gift** — Physical gift card bundled with a wrapped gift item.
- **eGift Card + Gift** — Digital gift card bundled with a wrapped gift item.
- **Sale Event** — Mix of on-sale and clearance items across categories.
- **Holiday Event** — Holiday-ready cart with seasonal items and urgency flags.
- **Perishable Order (CYODD)** — WS food items with the choose-your-own delivery date picker.
- **BOPIS Order** — Brand-specific pickup items pre-assigned to a nearby store.
- **Free Swatches** — Fabric and material samples, free shipping, own delivery group.

**Rooms:** Living Room, Main Bedroom, Dining Room, Cozy Kitchen, Bathroom, Home Office, Guest Bedroom, Study, Den / Media Room, Semi-Pro Kitchen (WS only), Kitchen Appliances (WS only).

**Unique Rooms:** Nursery, Child Bedroom, Tween Room, Teen Bedroom, Studio Apartment.

**Events:** New House (63 items, furnishes an entire house), Dorm Room, Bathroom Remodel, Back to School, Outdoor Patio, Garden Party, Housewarming Party, Holiday Entertaining, Housewarming, Weekend Host, Outdoor Living, Wedding Registry Haul, New Homeowner Essentials, Cabin Weekend.

Brand-restricted presets show a badge (e.g., "WS only"). Presets that don't apply to the current brand are grayed out.

### Custom Cart
1. Pick a product category from the 40 item types across 11 categories
2. Browse products — each brand has its own catalog
3. Configure attributes: delivery method, sale/clearance, gift wrap, monogram, etc.
4. Add to cart, then click **Load Shopping Cart**

![Custom cart builder with category picker, product browser, and attribute toggles](docs/screenshots/cart-builder-custom.png)

**Item categories:** Furniture (sofa, dining table, bed frame, dresser, accent chair, bookcase), Lighting, Rugs, Bedding, Bath, Kitchen, Decor, Personalized, Special (eGift Card, Physical Gift Card, Free Swatches).

**Clearance pricing**: Toggling "Clearance" in the cart builder auto-enables "Final Sale" and sets the discounted price to end in $.97 (e.g., $249 sofa at 40% off → $149.97). Clearance items show "Clearance $X.97 each" in the cart and are non-returnable.

**Eligibility rules** are enforced automatically: heavy furniture gets White Glove only; BOPIS requires a brand with stores; only one delivery method at a time; only one sale type at a time.

**Catalog pricing** — All product catalog prices have been audited for realism across all 9 brands. Prices reflect real-world market values for each product category (e.g., PB sofas in the $1,500-$4,000 range, WS stand mixers around $350-$500, WE accent chairs $400-$1,200). Sale and clearance discounts are applied on top of these base prices.

---

## Shopping Cart Page

The default landing page. Two states: empty cart and filled cart. Transitions between
states are animated — when the last item is removed, the filled cart fades out and the
empty state fades in smoothly (and vice versa when items are added). Product images
throughout the cart fade in over a shimmer placeholder to prevent layout shift.

### Empty Cart

**Rotating Headlines** — Patina modes show warm, brand-specific rotating headlines
that cycle every 5 seconds with a crossfade. 100 unique headlines per brand (PB, WS, WE,
PBK, PBT, MG, RJ, GR) plus 100 shared headlines = 918 total in the production pool. Every
design mode also has its own 100-headline pool with patina-appropriate tone. Headlines
respect `prefers-reduced-motion` (no cycling). Today shows a static "Your cart is
empty." heading matching production.

- **Signed out** — "Start Shopping" (primary, filled) and "Sign In" (secondary, outlined). Start Shopping opens the cart builder. Today: full-width black buttons matching production. Patina: branded colored buttons.
- **Signed in** — "Start Shopping" (primary) and "Track My Order" (secondary). Today shows "My Account" instead of "Track My Order" to match production. Signing in also restores 2–3 saved-for-later items from the brand catalog.
- **Saved for Later** — Previously saved items (or items restored at sign-in) shown as a horizontal card carousel or full-width list.
- **Recently Viewed, Shop by Category, Recommendations** — Brand-aware carousels and category tiles.
- **Live Photo hover** — Product card images subtly drift and zoom on hover.

![Empty shopping cart page with sign-in prompt, category tiles, and product carousels](docs/screenshots/cart-empty-pottery-barn.png)

### Filled Cart

**Delivery Groups** — Items are automatically grouped by delivery method, each with a distinct color. Empty groups are skipped.

![Filled shopping cart with items organized into delivery groups](docs/screenshots/cart-filled-pottery-barn.png)

| Group | Color | When It Appears |
|-------|-------|-----------------|
| Ship to Home | Gray | Default parcel items |
| Front Door Delivery | Blue | `doorstep` attribute |
| White Glove Delivery | Violet | Furniture and large items |
| Pick Up In Store | Orange | `bopis` attribute |
| Ship to Store | Cyan | `shipToStore` attribute |
| Digital Delivery | Teal | eGift Cards and Donations |
| Backordered | Amber | Scenario items with `availability: 'backorder'` |

**Delivery consolidation** — Items whose delivery windows start within 2 weeks of each other merge into a single group. Reduces visual clutter without hiding information.

**Item row layout** — Each item shows a product image, details column, price column, and a full-width grey delivery status block at the bottom with stock status, delivery date, and social proof text. NLA items show a red ✕ status; backorder items show an amber ◷ with the expected restock date. Both states appear in the delivery bar of the item row, in addition to the RegistryCompletionBanner summary above the cart.

![Annotated CartItemRow anatomy showing image, details, price, and delivery status zones](docs/screenshots/annotated/annotated-cartitemrow-anatomy.png)

*Anatomy of a cart item row — image, product details, pricing column, and delivery status bar.*

**Special item types:**
- **eGift Card** — Delivered via email; no delivery bar; denomination shown; To/From/message details + Edit button (opens Gift Card Modal).
- **Physical Gift Card** — Ships like a regular product; gift-wrap and BOPIS eligible; To/From/message details.
- **Free Swatches** — Static quantity display (no stepper); "Free"; own delivery group with "Order Swatches Only" header.
- **Donation** — Charity logo, "Tax Deductible" note, quantity stepper for amount; delivery bar shows "Thanks for your contribution!".

**Sign-In** — Click "Sign-in or create an account" in the banner above the cart, or the Account icon in the Masthead. Opens a multi-screen sign-in flow (popup or flyout, controlled by the Modal Display setting). For the full list of test personas with emails, account types, and backstories, see [PERSONAS.md](docs/ux/PERSONAS.md).
- **Email entry** → pre-populated with the session persona's email. Click Continue to proceed (simulated 800ms "smart lookup" check). You can change the email if needed.
- **Password** → any non-empty password works (type "wrong" to see the error state). Show/hide toggle on the password field.
- **Magic link** → shown directly on the password screen as "Email me a sign-in link" button. Sends a passwordless sign-in link (simulated) — no need to go through Forgot Password.
- **Account not found** → use emails containing "new" or "unknown" (e.g., `new@test.com`) to trigger this screen. Offers Create Account or Continue as Guest.
- **Social sign-in** → "Continue with Google" or "Continue with Apple" buttons simulate a 1-second sign-in.
- **Forgot Password** → still accessible as a smaller link below the magic link button. Choose between a 6-digit verification code (enter any 6 digits) or a magic email link.
- All sign-in flows close the modal directly upon success — no intermediary confirmation screen.
- **Signed-in state** → Masthead Account icon gets a brand-colored dot indicator; click it to see "Sign Out". The SignInBanner changes to "Welcome back, [Name]!".
- **Signing in from the banner/masthead** restores 2–3 saved-for-later items to the cart (simulates account sync).

**Checkout Sign-In Gate** — Clicking CHECKOUT while signed out opens a gate modal. Unlike the banner sign-in, this one offers a **CONTINUE AS GUEST** option. Email pre-populates from the session persona. Same flows as above (password, magic link, social, forgot password). Key difference: signing in from the checkout gate does NOT restore saved-for-later items — no surprise cart changes at the point of purchase.

![Full checkout page showing shipping, payment, and order summary sections](docs/screenshots/checkout-full-pottery-barn.png)

**Associate Account** — Sign in with `jamie@wsi.com` or `casey@wsi.com`. Tiered discount: 40% off standard, 20% off electrics, 20% off sale items. Promo code field locked to "Associate Discount." Discount shows as its own line in Order Summary.

**Guest Checkout Inline Forms** — Guests (or signed-in users with "Inline for Signed-In" enabled) get inline address and payment fields instead of selecting from saved entries:

- **Inline Address Form** — Full address entry. Phone is collected contextually (White Glove delivery or SMS opt-in), not in the address form. Two modes via the "Address Entry" setting: **Inline Form** (all fields visible) or **Autocomplete** (search bar that expands to full form). Street address supports Bing Maps-style autocomplete suggestions with keyboard navigation.
- **Inline Payment Form** — Card number (auto-formatted), expiry, CVV, cardholder name. Card type auto-detected from the number prefix. "Billing same as shipping" checkbox (with full-row tappable target) expands a separate billing form when unchecked. A **"Change Payment"** link in the heading opens PaymentMethodModal, letting guests switch to Apple Pay, PayPal, or Affirm instead of re-entering a card. Guests also get **gift card / reward certificate** entry and **split tender** ("+ Split across 2 cards") with the same behavior as signed-in checkout.
- **Confirmation** — Guest orders show a "GUEST" badge and the entered card info (type + last 4) instead of a saved card reference.

**Other cart features:**
- **Share Cart** — Click the SHARE link (top-right of cart heading) to open a two-tab modal. The **Copy Link** tab generates a realistic URL (simple carts get SKU params, complex carts with personalization/gifts/BOPIS get a unique cart ID) and copies it to clipboard on click. The **Email** tab lets you enter a recipient email and optional message, then simulates sending with a success confirmation. Respects the **Modal Display** setting (popup or flyout mode).
- **Allstate Protection Plan** — Warranty-eligible items (furniture, lighting, rugs, electrics) get an opt-in checkbox with brand-specific copy. Priced at ~11% of the item's effective unit price. Click **"What's covered"** to open a detailed coverage popup showing covered incidents, exclusions, claim process, and plan terms — content is category-specific (e.g., upholstered furniture shows fabric/cushion items, rugs show fiber/weave items). Respects the **Modal Display** setting (popup or flyout mode).
- **Personalization details** — Monogrammed items show design name, monogram text, thread color swatch, and $17 fee, with an **Edit Design** button. This same details box now appears on the **Checkout** page as well, so users can review and edit their personalization choices before placing the order.
- **BOPIS / Store Picker** — BOPIS-eligible brands show "Switch to In-Store Pickup" on ship-to-home items. Opens a flyout with real stores searchable by ZIP and distance. BOPIS items then show store address with **Change Store** / **Switch to Shipping**.
- **Perishable items (CYODD)** — WS food items show a Snowflake icon + "Expedited Cold Packaging" delivery bar (when CYODD is enabled).
- **Measure Guide** — Furniture, rug, and chandelier items display a "Measure Guide" link in Patina mode. Opens a flyout with interactive measurement checklist, parsed product dimensions, and pro tips for 10 supported categories. Toggle on/off via the **Measure Guides** setting in Shopping Cart.
- **Gift indicator** — Eligible items show a "This is a gift" checkbox. Checked items increment the Gift Options badge on the checkout page.
- **Save for Later** — Moves an item to a Saved section below the delivery groups (horizontal card carousel).
- **Removal undo** — Dismissible bar with Undo and Save for Later options. Auto-dismisses after ~8 seconds.
- **Scarcity / Low Stock** — Amber badge (e.g., "Only 2 left", "Selling fast") when `lowStock` attribute is set.
- **Limited Time Offer** — Red urgency badge (e.g., "Ends Today") when `limitedTimeOffer` is set.

**Order Summary sidebar** — Subtotal, shipping, savings, promo code input, credit card promo tile, and checkout buttons (CHECKOUT, Apple Pay, PayPal).

![Order summary sidebar with subtotal, shipping, promo code, and checkout buttons](docs/screenshots/cart-order-summary.png)

Below the shipping line, a **ZIP code indicator** shows the active ZIP and resolved shipping zone (e.g., "Ship to 94110 · Metro"). Click **Change** to open an inline editor — enter any 5-digit US ZIP and click **Apply** to recalculate shipping costs for the new zone. Zones: Local (SF Bay Area), Metro (surrounding), Regional (rest of CA), National (all other).

**Promo Codes (Cart Page)** — In Patina mode, click "Have a promo code?" below the totals panel to expand the promo input. Enter a demo code and click Apply. Applied promos show a discount line in the summary panel and a branded pill with the code, label, and discount amount. Promos applied on the cart page carry through to checkout. Demo codes: `SAVE10`, `SAVE20`, `WELCOME15`, `SHIP4FREE`, `TAKE25`, `VIP50`. Note: Today hides this section on the cart page to match production PB (promo codes are entered at checkout instead).

**Donation Widget** — When enabled, a branded charity panel lets you add a donation. Each brand is paired with a curated charity. Placement is configurable: Center (main body), Sidebar (order summary), or In Checkout (round-up nudge).

| Brand | Charity |
|-------|---------|
| Pottery Barn | Habitat for Humanity |
| Williams Sonoma | No Kid Hungry |
| West Elm | One Tree Planted |
| PB Kids | St. Jude Children's Research Hospital |
| PB Teen | DoSomething.org |
| Mark & Graham | Dress for Success |
| Rejuvenation | Rebuilding Together |
| GreenRow | World Wildlife Fund |
| Dormify | Thrive Scholars |

**Shipment Consolidation** — When enabled, delivery groups with dates within 7 days of each other show a radio strip: **"Ship all together"** (holds for single delivery) or **"Ship as they're ready"** (default). Digital and Free Swatch groups excluded. Choice carries through to checkout and confirmation.

**B2B Selective Checkout** — When a B2B account is active and the setting is enabled, each cart item gets a checkbox. Uncheck items to exclude them from checkout. The Checkout button updates to show the count ("CHECKOUT (4 of 7 items)"). Unchecked items remain in the cart after the order for the next cycle.

**Promotional banners** (control panel toggles):
- **Sale Mode** — Brand-colored strip with Tag icon and sale copy.
- **Holiday Mode** — Holiday shipping countdown banner with live timer, holiday-aware colors, and CTA. Two styles: **Countdown** (default) with a ticking timer and seasonal palette, or **Classic** with the original static stone-toned banner. Auto-detects next holiday from 11 US holidays. Excluded for Rejuvenation brand (no holiday merchandise). **Bonus:** Loading a holiday event preset in Cart Builder (e.g., Easter Event) automatically switches to the matching seasonal patina (e.g., seasonal design mode) for full immersion.

---

## Checkout Page

Two-column layout: main content (address, payment, items) + sticky order summary sidebar.

![Annotated checkout page zones showing address, payment, items, and order summary sections](docs/screenshots/annotated/annotated-checkoutpage-zones.png)

*Checkout page layout — shipping address, payment method, delivery groups, and sticky order summary sidebar.*

**Brand-aware theming:** The checkout adapts visually to the active brand. A colored accent strip runs below the header, delivery group separators use the brand color, info banners (White Glove scheduling, CYODD) are brand-tinted, and the remove-item confirmation modal matches the brand. Semantic indicators (NLA/backorder badges, sale prices, legal links) stay fixed regardless of brand.

- **Shipping Address** — Click **Change Address** to open the address book (100 addresses, search, optional A-Z quick-nav).
- **Payment Method** — Click **Change Payment** to switch cards, PayPal, or Apple Pay. The Key Rewards Visa shows a Gold/Silver tier chip in the modal when applicable.
- **Gift Options** — Click **Add Gift Options** to open the item-aware gift modal. Shows every gift-eligible item with a product thumbnail, "This is a gift" checkbox, and a per-item gift wrap toggle ($6.95). Ineligible items (gift cards, swatches, donations, White Glove furniture) are noted separately. Includes a shared gift message textarea and email notification option. Footer shows a live summary of gift-marked items and wrap total. The gift options surface can be toggled via Control Panel → General Layout → **Gift Options**: `Button` (inline outlined button in the shipping address section, default) or `Card` (dedicated gifting card between delivery groups and payment with brand-colored accent, warm copy, and confirmation state after gifts are added).
- **SMS Notifications** — Click **Manage Text Notifications** to open the SMS panel. The panel now collects a phone number directly (instead of showing a fake masked number). If a White Glove delivery phone has been entered, the panel offers a one-tap "Use delivery phone" link to reuse it.
- **Contextual Phone Collection** — Phone is no longer part of the address form. It is collected only where there is a genuine reason:
 - **White Glove delivery**: A phone input appears in the White Glove delivery group section. The carrier needs it to call and schedule the in-home delivery.
 - **SMS opt-in**: A phone input appears at the top of the SMS notifications panel. You provide a number because you want to receive texts.
 - For signed-in users, both fields pre-fill from the selected saved address (but only if empty, so user edits are preserved).
- **Ship to Multiple Addresses** — Assign different delivery addresses per item. This link is visible on the checkout page only when **Holiday Mode** is on (Control Panel → General Layout). When Holiday Mode is off, the same link is available inside the **Change Address** modal footer.
- **Schedule Delivery (CYODD)** — WS perishable items show a **Schedule Delivery** button when enabled. Opens an inline calendar picker restricted to route days for the delivery ZIP.
- **Promo Codes** — Expand "Add Gift Cards, Reward Certificates, or Promo Code" to enter a code. Demo codes: `SAVE10` (10% off), `SAVE20` (20% off), `WELCOME15` (15%), `SHIP4FREE` (free shipping), `TAKE25` ($25 off), `VIP50` ($50 off). Applied codes show as a pill with discount amount. Invalid codes show an error. Remove an applied code with the X button. Promo state is shared with the cart page — applying a code on either page carries through to the other.
- **Gift Cards & Reward Certificates** — Toggle between "Gift Card" and "Reward Certificate" entry types. Gift cards need a card number + 8-digit PIN; reward certificates need just a certificate number. Enter any 4+ digit number to simulate — a random $50–$500 balance is applied. Add up to 10 combined gift cards and reward certificates per order. Each applied card/cert shows in a list with its type, last four digits, and credit amount. The order summary shows the combined credit.
- **Error Demo** — Use promo code `DECLINE` to simulate a payment declined error, or `BADADDR` for an address verification failure. Place Order will show a spinner, then the error banner. For a full 500 crash recovery screen, enable **Simulate Server Error** in the Control Panel (under Checkout Page → General Layout). When toggled on, Place Order triggers a branded "Something went wrong" full-page takeover with error details, recovery actions (Try Again, Return to Cart), and a support phone number.
- **3rd-Party Payments** — Apple Pay and PayPal buttons in the order summary sidebar. Toggled via Control Panel → General Layout → **3rd-Party Payments** (default: off).
- **Rewards Promo Tile** — Tier-aware messaging in the sidebar. Gold+Visa: 5% earning confirmation. Gold+other card: nudge to switch. Silver: upgrade pitch. Non-member: enrollment pitch. Dollar amounts update based on subtotal.
- **CBCC Free Shipping** — Key Rewards Visa + Williams-Sonoma = free standard shipping. Banner shows the savings, order summary shows "FREE" with a strikethrough. White Glove and doorstep charges unaffected.
- **$750+ Financing Choice** — Key Rewards Visa orders over $750 see a "Choose Your Benefit" card: **Earn 5% Back** (default) or **0% for 12 Months**. Choosing financing forfeits rewards. Hidden when split payment is active.
- **Split Tender (2 Cards)** — Click "+ Split across 2 cards" to pay with two cards. Set a dollar amount for Card 2 and Card 1 auto-adjusts. Live validation ensures amounts sum to the order total. Hides the financing choice card (mutual exclusion). **CBCC recognition**: if either card is a Key Rewards Visa, the order earns at 5% Gold rate and qualifies for CBCC free shipping (WS).
- **Rush Shipping (Next-Day)** — "Shipping Speed" card with Standard (5-10 days) and Next-Day Rush (+$27.50). Eligibility is all-or-nothing: any ineligible delivery type (White Glove, Doorstep, perishable, BOPIS, etc.) blocks rush for the entire order. When blocked, the rush radio grays out with callouts showing which items prevent it. $27.50 flat surcharge added on top of standard shipping.
- **Place Order** — Shows a 1.5s processing spinner, then snapshots the order and navigates to the confirmation page.

### Key Rewards Loyalty Tier

Each session randomly assigns the demo shopper a Key Rewards tier:

| Tier | Badge | Default Card | Earn Rate |
|------|-------|-------------|-----------|
| **Gold** (3 of 8 personas) | Gold gradient + KeyHouse icon | Key Rewards Visa | 5% (with Visa), 2% (other card) |
| **Silver** (3 of 8 personas) | Silver gradient + KeyHouse icon | Mastercard | 2% |
| **Non-member** (2 of 8 personas) | Phone enrollment CTA | Mastercard | 0% (2% if enrolled) |

The payment section badge, earn copy, sidebar promo tile, and confirmation page rewards summary all adapt to the active tier and selected payment card. Non-members see a phone enrollment form (billing address phone number + edit + join button) in the checkout payment section, and a simpler enrollment pitch on the cart sidebar. Reload to get a different persona and tier.

### Key Rewards Phone Enrollment

The enrollment section lives inside the payment card and has three states:

- **New customer (not enrolled):** Pre-checked checkbox ("Earn 2% back on this order") with the billing phone pre-populated. The customer barely has to think about it — enrollment happens when the order is placed. Unchecking declines enrollment: the phone field hides and a low-pressure "You can enroll anytime at checkout" message appears.
- **Already enrolled:** Status line showing the tier and earning rate, with the enrolled phone shown read-only. A "Use a different number for this order" link expands an input for an alternate phone (which creates a new rewards account — phone is the primary key).
- **CBCC / Key Rewards Visa:** Enrollment is hidden entirely. CBCC holders are Gold members by definition; there is nothing to enroll in.

Toggle the feature via Control Panel → Checkout Page → **Key Rewards Enrollment** (default: on). When off, no enrollment UI appears. The confirmation page reflects the enrollment outcome: enrolled customers see a welcome message with their rewards phone; declined customers see no mention of rewards.

---

## Order Confirmation Page

Appears after clicking **Place Order**. The cart is cleared.

- Order number, email confirmation address
- Full shipping details and delivery estimates
- Items grouped by delivery type (same grouping as the cart)
- Payment method and order total breakdown
- "You May Also Like" cross-sell sidebar
- **Create Account** — When not signed in, a "Create an Account" card appears to the right
 of the success header. Enter a password that meets all 5 requirements (real-time validation),
 then click Create Account. A brief spinner plays, followed by a "Welcome!" message. After
 2 seconds the card collapses and the app reflects the signed-in state. When already signed in,
 this section does not appear.
- **Preview Email** — Brand-colored button next to "Print Order Details" opens a styled email
 mockup in a modal, framed as "what landed in your inbox." Shows email client chrome (From/To/Subject),
 brand-colored header with logo font, order summary grouped by delivery type, shipping address,
 payment method, and branded footer. Available on both the main confirmation and furniture
 confirmation pages. No real email is sent.
- **Print Order Details** — Triggers `window.print()` with print-optimized output. All
 interactive chrome (Control Panel, site navigation, footer, modals, device preview frame)
 is automatically hidden. Order details, delivery groups, item cards, and payment summary
 print cleanly on standard letter paper. Product images are constrained to a reasonable
 size and item cards avoid splitting across pages. Works on both the main confirmation
 page and the furniture confirmation page.
- **Continue Shopping** — Returns to the empty cart page.

![Order confirmation page with delivery groups, payment summary, and cross-sell sidebar](docs/screenshots/confirmation-page.png)

---

## Registry Completion

The registry completion flow lets you demo the post-event experience where a registrant buys their own remaining unfulfilled items at 15% off.

### How to demo it

1. In the Cart Builder, click **Quick Start** → **Complete the Registry** preset.
2. The cart loads and **signs in automatically** as Nadia Graham (`nadia.graham@example.com`) — no manual sign-in needed. This simulates the registrant completing their own registry.
3. The **RegistryCompletionBanner** appears above the cart items (Patina mode only). It shows:
 - Occasion-aware header (e.g., "YOUR WEDDING REGISTRY")
 - 15% registry discount callout + the completion window end date
 - Per-item rows for any NLA items ("No longer available — this item won't ship with your order")
 - Per-item rows for backordered items ("Ships around [Month Year] when restocked. Your 15% discount applies when it ships.")
 - An excluded items section listing items that don't qualify for the discount (with an ⓘ popover explaining the policy)
4. The **SignInBanner** greeting adapts to reflect the active discount: "Welcome back, Nadia — your 15% registry discount is applied and ready to go."

### Item availability states

Items in a completion cart can show availability status in their delivery bar:

- **NLA (red ✕)** — "Not available — this item won't be included in your order." Item is gone and won't ship.
- **Backorder (amber ◷)** — "Ships around [Month Year] when restocked." For completion items, also shows "Your 15% discount applies when it ships." The backorder status only appears if the restock date is 60+ days out (the 60-day gate) — items restocking sooner render as available.

### Auto sign-in behavior

Any preset with a `registrant` field in its cart items signs in automatically when loaded, across all loading paths (Cart Builder, URL params, `window.__PATINA.loadPreset()`). This is only used by the registry completion preset today — it exists because completion checkout requires an authenticated account to apply the discount.

### Discount and exclusions

The 15% discount applies to full-price registry items only. The following categories are excluded:
- Lighting and lamps
- Kitchen electrics (stand mixers, espresso machines)
- Perishable foods
- Clearance items
- Gift cards

Excluded items appear in their own section in the banner with "Ships at full price." and an ⓘ popover explaining why.

### Completion window states

The banner shows one of two states depending on the window:
- **Eligible** — discount is active, window end date is shown
- **Expired** — "Your completion discount window has closed." message, items remain at regular price

The SignInBanner greeting follows the same states. Within 30 days of the window close date, it shows the soft expired message ("your completion discount window has closed, but your registry items are still here"). After 30 days, it falls back to the generic signed-in greeting.

---

## The Inventory Flyout (NLA / XBO)

The flyout shows how checkout handles inventory problems. Load a scenario, navigate to checkout, then click **Trigger Flyout**.

### Scenarios

| Scenario | What It Shows |
|----------|--------------|
| **Item NLA** | One item is out of stock — remove or swap for an alternative |
| **Item Backorder** | One item has a revised delivery date — keep, swap, or remove |
| **Partial Availability** | Only some of the ordered quantity is available — reserve partial, swap, or remove |
| **Worst Case** | 13 items: 4 NLA, 2 partial, 3 backorder, 4 available — all problem types at once |
| **BOPIS Order** | Brand-specific pickup items, pre-assigned to a store. Loads the cart page. Available for PB, WS, WE, PBK, PBT, RJ only. |

**To run a scenario:**
1. Click a scenario button in the sidebar (under **NLA / XBO Flyout → Scenarios**)
2. Cart loads; checkout page appears (BOPIS Order loads the cart page)
3. Click **Trigger Flyout**

### Flow

- **Grouped** (default) — NLA items shown together first, then partial, then backorder. Starts with a group summary screen.
- **Ungrouped** — One item at a time in cart order.

### Resolution Options

**NLA:** See Alternatives → pick a replacement, or Remove
**Backorder:** Keep with Revised Date, See Alternatives, or Remove
**Partial:** Reserve Available Quantity, See Alternatives, or Remove

**Alternatives** appear in Carousel, Stacked, or Grid layout (toggle in settings).

When all items are resolved, the flyout closes and a confirmation toast summarizes the changes.

### Random Order Difficulty

Even without loading a scenario, ~1 in 100 checkout transitions will randomly trigger an
order difficulty. The system picks 1–3 items from your cart and assigns NLA, backorder, or
partial availability, then opens the flyout automatically. This simulates the real-world
experience where inventory issues surface unexpectedly at checkout time. Single-type
difficulties are most common; combo scenarios (multiple problem types at once) are rare
but possible.

![NLA flyout group summary showing out-of-stock items with resolution options](docs/screenshots/flyout-nla-group.png)

![Annotated flyout anatomy showing header, item cards, alternatives, and action buttons](docs/screenshots/annotated/annotated-flyout-anatomy.png)

*Flyout anatomy — header bar, unavailable item cards, alternatives panel, and resolution action buttons.*

---

## Personalization

The Cart Builder includes a **Personalized** category with 5 item types (Blanket, Backpack, Towel, Luggage, Gift) with built-in monogramming. These use real PBK/PBT/MG product photos.

**PersonalizationModal — 3 steps:**
1. **Select Design** — 8 font/monogram styles in a 3×3 grid. Brand personality ordering: formal styles first for PB/MG, playful styles first for PBK/PBT/DM.
2. **Edit Design** — Enter monogram text, pick a thread color from a brand-specific palette.
3. **Summary** — Preview and apply.

In the cart, personalized items show the design name, monogram text, thread color swatch, $17 fee, and an **Edit Design** button.

---

## Dark Mode

Available in Patina, design mode, and all design exploration modes. Toggle via **Ctrl+Shift+M** or the Control Panel. Not available in Today. Some design exploration modes (experimental design mode, boutique design mode, design mode, design mode, design mode) are always dark -- the toggle has no effect.

The entire UI swaps to a warm dark palette — warm charcoal tones, not cold blue-grays:

| Surface | Color |
|---------|-------|
| Page canvas | `#1a1714` |
| Cards / panels | `#242120` |
| Primary text | `#f5f0eb` |
| Muted accents | `#b8a99a` |

**Brand color adaptation:** Near-black brands (PB, WE) get warm complementary colors so buttons and accents stay visible on dark canvas. Other brands adjust for WCAG contrast.

**Full inheritance:** All modals, flyouts, and overlays go dark. Even radio buttons and checkboxes render in warm taupe instead of browser-default blue.

---

## Control Panel Settings Reference

> Full reference with defaults and implementation keys: [CONTROL-PANEL.md](CONTROL-PANEL.md).

### Global Settings

These appear on every page because they affect modals, flyouts, and design tokens globally.

| Setting | Options | What It Does |
|---------|---------|-------------|
| Styling Mode | ●Today / ●Patina | Two production visual languages. **Today** mirrors production (stepped accordion, boxed inputs). **Patina** is warm and spacious with underline inputs and all sections visible. Applies everywhere. For experimental modes, see [design exploration](#the-lab--experimental-styling-modes) below. |
| Modal Display | Popup / Flyout | Affects all modals and flyouts site-wide: sign-in gate, address book, payment, gift options, and NLA/XBO inventory flyouts. Popup renders centered dialogs; Flyout slides panels in from the right. |
| Flyout Width | 25–50% (slider) | Width of all flyout panels as % of viewport on desktop. Affects sign-in, checkout gate, address book, payment, gift options, and NLA/XBO inventory flyouts. |
| Dark Mode | Off / On | Dark mode for Patina, design mode, and all design exploration styling modes. Only visible when a compatible mode is active (not Today). Swaps to dark backgrounds with light text. Brand colors adapt for WCAG contrast on dark surfaces. Nine design exploration modes are always dark regardless of this toggle: experimental design mode, boutique design mode, design mode, design mode, design mode, design mode, design mode, design mode, and experimental design mode. See [Dark Mode](#dark-mode) below. |

### General Layout (Checkout)

| Setting | Options | What It Does |
|---------|---------|-------------|
| CVN Field | Hide / Show | Card verification field in the payment section |
| Delivery Groups | Spacing / Border / Indent | Visual separation style for delivery date groups |
| Device Preview | Desktop / Mobile / Tablet | Wraps page content in a realistic device frame (375×812 phone or 768×1024 tablet) with single-column layout. The Control Panel stays full-size outside the frame. Flyouts and modals overlay the whole viewport. |
| Screen IDs | Hide / Show | Debug badges identifying each screen |
| Magic Link Sign-In | Off / On | Toggles the "Email me a sign-in link" option in the checkout sign-in gate and sign-in modal |

![Mobile viewport showing the shopping cart in a phone-sized device frame](docs/screenshots/mobile-cart.png)

### Flyout Settings

| Setting | Options | What It Does |
|---------|---------|-------------|
| Flow Mode | Grouped / Ungrouped | Group by problem type or show one item at a time |
| Carousel Expand | Off / On | Auto-widen flyout when showing alternatives |
| Card Style | Original / Border / Bg Fill / Minimal | Visual treatment for unavailable item cards |
| Alert Style | Regular / Styled | Plain text vs. pill badges with emoji |
| Partial Alert | Banner / Callout / Inline | How limited-quantity warnings appear |
| Suggestion Layout | Carousel / Stacked / Grid | Layout for replacement products |
| Carousel Overflow | Arrows / Smart / Wrap | Arrow visibility behavior |
| Copy Tone | *(derived from Styling Mode)* | Messaging tone — Today = Functional, Patina = Warm. Not a separate control. |
| Backorder Tone | Positive / Standard | "Revised delivery estimate" vs. "backordered" |
| Selection Mode | Replace / Checkmark | Click to replace immediately, or select then confirm |
| Back Button | Hide / Show | Back button for navigating flyout screens |
| Back Shape | Circle / Pill | Icon-only circle or wider pill with label |
| CTA Priority | Current / Reversed | Button order: default or promote fastest-exit action |
| Onboarding+ | Off / On | Contextual coach marks inside the flyout |
| Onboarding Style | Classic / Sticky | White cards or yellow post-it notes |

> **Cinematic Intro:** On first visit, a full-screen 9-slide welcome overlay introduces
> Patina's capabilities — brands, 16,000+ product images, checkout features, design system, and more.
> It auto-advances (~60s) or click/arrow to navigate. Skippable anytime. To replay:
> `window.__PATINA.replayIntro()` in the browser console.

### Shopping Cart

| Setting | Options | What It Does |
|---------|---------|-------------|
| Registry Display | Off / Ribbon / Grouped / Card | How gift registry items are visually distinguished |
| Cart Sort Order | Added / Delivery | Item order within each delivery group |
| Saved Items Display | Rows / Cards | How saved-for-later items appear |
| Donation Widget | Off / On | Brand-specific charity donation panel |
| Donation Placement | Center / Sidebar / Checkout | Where the donation widget appears |
| Sale Mode | Off / On | Sale promotion banner on the cart page |
| Holiday Mode | Off / On | Holiday shipping countdown banner with live timer and seasonal colors |
| Holiday Banner Style | Countdown / Classic | Countdown = live timer + holiday colors; Classic = original static banner |
| Details Style | Current / Styled | Styled adds brand-colored left borders + tinted backgrounds to detail boxes |
| Cart Shipping | At Checkout / Calculated | How shipping costs display in the cart Order Summary. Default shows "Calculated at Checkout"; toggle to show actual WSI rates |
| PB Link Color | Current / Lilac | Soft lilac (#9B7EB4) action links for Pottery Barn only |
| Promo Viz | Off / On | Inline per-item promo awareness: shows best available promo code on eligible items. Confirms when applied. |
| CYODD Picker | Off / On | Perishable delivery date picker for WS food items |
| Measure Guides | Off / On | "Measure Guide" link on furniture, rug, and chandelier cart items (Patina mode only). Opens a flyout with dimensions, measurement checklist, and pro tips. |
| Shipment Consolidation | Off / On | When items in a delivery group have delivery dates within 7 days of each other, show a radio strip offering "Ship all together" or "Ship as they're ready". |
| B2B Selective Checkout | Off / On | Per-item checkboxes for B2B users to select which cart items proceed to checkout. Requires an active B2B account. |
| Campus Pickup (PUNC) | Off / On | PBT-exclusive Pick Up Near Campus. Students ship dorm items to a WSI store near their college. Requires sign-in. Shows banner on cart, flyout with college search + store selection + date picker. |

**Registry Display modes:**
- **Off** — Registry items look like regular cart items.
- **Ribbon** — Brand-colored image border + rose gift bow icon. Registrant name below image.
- **Grouped** — Registry items pulled into a dedicated labeled section.
- **Card** — Subtle gray-shaded container with registry name and privacy note.

### Address & Payment Entry (Checkout)

| Setting | Options | What It Does |
|---------|---------|-------------|
| Address Entry | Inline Form / Autocomplete | How the guest checkout address form works. Inline Form shows all fields immediately; Autocomplete shows a search bar that expands to the full form. |
| Select All on Focus | Off / On | When on (default), clicking or tabbing into any text input in the address or payment form selects all existing content so it can be overwritten immediately. |
| Use Different Address / Card | Off / On | When on (default), a "Use a different address" link appears below the filled address form, and a "Use a different card" link appears below the card fields. Clicking either clears the section for fresh entry. |
| Name Field | Full Name / Split Name | Controls how the name field renders in inline address and payment forms. **Full Name** (default) shows a single combined field; **Split Name** shows separate First Name and Last Name fields. Applies to InlineAddressForm (shipping) and InlinePaymentForm (billing address). |
| Inline for Signed-In | Off / On | When on, signed-in users see the same inline address and payment forms as guest checkout instead of selecting from saved entries via modals. |
| A/B Address Book | Off / On | Today A/B test for signed-in address selection. When ON and signed in: replaces the inline address carousel with a single default-address card showing "Change >" and "Select Existing Address >" links that open the AddressBookModal (respects the global Modal Display setting). An "Other Shipping Options" section provides access to multi-ship. When OFF: existing carousel behavior. Only applies in Today mode. |

### Checkout Settings

| Setting | Options | What It Does |
|---------|---------|-------------|
| Address Layout | Rows / Tiles | Address book as list or card grid |
| A-Z Index | Hide / Show | Letter bar for quick-jumping in the address book |
| Last Used | Hide / Show | Recently-used addresses surfaced at the top |
| Gift Wrap Qty | Selector / Segmented / Dropdown | Multi-quantity gift wrap control style |
| Coverage Display | Inline / Modal | How "What's covered" works on ProtectionPlanCard in Furniture Checkout. **Inline** expands covered/not-covered lists and claim process directly inside the card. **Modal** opens the AllstateModal (respects Popup/Flyout setting). |
| Express Checkout | Off / On | Show Apple Pay and PayPal express payment buttons in the order summary sidebar. |
| Gift Options Display | Button / Card | How gift options surface on checkout. **Button** shows a compact "Add Gift Options" link. **Card** shows a dedicated gifting card with icon and description. |
| Split Tender | Off / On | Enable splitting payment across 2 credit cards. Default on. |
| Financing Choice | Off / On | Show earn-rewards vs interest-free financing option for orders $750+. Default on. |
| Rush Shipping | Off / On | Show rush/next-day shipping option when eligible. Default on. |
| Key Rewards Enrollment | Off / On | Key Rewards phone enrollment widget in payment section. Default on. |
| Magic Link | Off / On | Magic link (passwordless) sign-in option on the sign-in gate. Default on. |

### Chat Widget

| Setting | Options | What It Does |
|---------|---------|-------------|
| Chat on Cart | Off / On | Show the Design Specialist chat FAB on the cart page. Default on. |
| Chat on Checkout | Off / On | Show the chat FAB on the standard checkout page. Default off. |
| Chat on Furniture Checkout | Off / On | Show the chat FAB on the Patina furniture checkout page. Default on. |
| Chat on Confirmation | Off / On | Show the chat FAB on confirmation pages (standard and furniture). Default off. |

### Error Scenarios

| Setting | Options | What It Does |
|---------|---------|-------------|
| Simulate Server Error | Off / On | When on, clicking Place Order triggers a simulated 500 server error with a crash recovery screen instead of placing the order. |
| Simulate Card Decline | Off / On | When on, Place Order triggers a "card declined" payment error. |
| Simulate CVV Error | Off / On | When on, Place Order triggers a "CVV mismatch" payment error. |
| Simulate Insufficient Funds | Off / On | When on, Place Order triggers an "insufficient funds" error. |
| Simulate Session Timeout | Off / On | When on, shows a session timeout overlay on checkout. |
| Address Verification | Off / On | AVS simulation on address submit — shows close-match or not-found modals. Default on. |

### Dev Tools

| Setting | Options | What It Does |
|---------|---------|-------------|
| Screen IDs | Off / On | Show screen ID debug badges on page elements (dev mode only). |
| Analytics Panel | Off / On | Show the simulated Adobe `digitalData` object and event log panel. |

---

## Demo Mode

Stripped-down interface for stakeholder presentations. Hides everything except what a demo audience needs.

**Enter:** **Ctrl+Shift+D**, or the Demo Mode toggle in Dev Tools.

**What you see:**
- **Start Here** — Guided walkthrough modal explaining each scenario
- **4 Scenario Cards** — Large buttons with plain-English descriptions
- **Begin** — Triggers the flyout
- **Reset & Try Again** — Reloads the scenario
- **4 Key Settings** — Backorder Copy, CTA Priority, Selection Mode, Back Button

**Hidden NLA Controls** — Press **Ctrl+Shift+E** in Demo Mode for 7 additional flyout settings for A/B demos without leaving demo mode.

---

## Dev Tools

**Master Card List** — Visual catalog of every CartItemRow variation. Sticky left-nav + scrolling grid. Four sections: Delivery Types, Special Items, Attribute Flags, Protection Plans.

**Screen IDs** — Debug badges on each screen for cross-referencing with SCREEN-IDS.md.

**Export/Import Config** — Save and restore the full Patina state (brand, settings, cart) as JSON. Import handles older configs gracefully.

**Copy Link** — Shareable URL encoding all non-default state. Recipient sees exactly what you see.

---

## design exploration -- Experimental Styling Modes

A collapsed section at the bottom of the Control Panel. Open it to access 36 experimental styling modes (28 design exploration + 8 brand expressions) that each apply a completely different visual identity to the same checkout components. Select "Off" to return to whichever production mode (Today or Patina) is selected in the Patina View Modes section above.

| Mode | Vibe |
|------|------|
| **design mode** | Minimal luxury editorial |
| **terminal design mode** | Cyberpunk terminal, year 3000 |
| **boutique design mode** | Miami Vice, vaporwave, 1986 |
| **design mode** | Brutalist, industrial concrete |
| **design mode** | Pastoral, organic warmth |
| **design mode** | Contemplative, restrained minimal |
| **design mode** | Playful candy pop |
| **design mode** | Noir, dramatic darkness |
| **design mode** | Retro computing, COBOL green |
| **design mode** | Geometric, functional primary colors |
| **design mode** | Optimistic, sustainable future |
| **design mode** | Y2K digital era nostalgia |
| **editorial design mode** | Newspaper editorial typography |
| **design mode** | Navigational, journey-inspired |
| **design mode** | Post-apocalyptic, rugged survival |
| **design mode** | Dark noir cityscape |
| **design mode** | Rich design mode-bound luxury |
| **design mode** | Industrial precision metalwork |
| **design mode** | Heavy, dark foundry aesthetic |
| **design mode** | Moroccan marketplace with warm spice tones |
| **design mode** | design mode spaces aesthetic, empty and transitional |
| **design mode** | Inspired by the iconic cookware brand palette |
| **design mode** | LoveShackFancy-inspired romantic florals |
| **adventure design mode** | Adventure/exploration inspired |
| **design mode** | Aged, oxidized aesthetic |
| **experimental design mode** | Drum machine UI with transport controls and LED readouts |
| **design mode** | SVG illustration system with hand-drawn aesthetic |
| **seasonal design mode** | Spring/Easter seasonal theme |

**Brand Expression Patinas** — 8 per-brand styling overrides that amplify each brand's unique identity:

| Mode | Brand |
|------|-------|
| **PB Expression** | Pottery Barn brand styling override |
| **WS Expression** | Williams Sonoma brand styling override |
| **WE Expression** | West Elm brand styling override |
| **PBK Expression** | PB Kids brand styling override |
| **PBT Expression** | PB Teen brand styling override |
| **MG Expression** | Mark & Graham brand styling override |
| **RJ Expression** | Rejuvenation brand styling override |
| **GR Expression** | Green Row brand styling override |

**Always-dark modes:** experimental design mode, boutique design mode, design mode, design mode, design mode, design mode, design mode, design mode, and experimental design mode render in dark mode regardless of the dark mode toggle.

**Dark mode toggle (Ctrl+Shift+M)** works in all design exploration modes that are not always-dark.

### Patina Image Filter

When an design mode is active, a **Patina Image Filter** toggle appears below the mode list. When enabled, it applies CSS filters to product images that match the active patina's aesthetic -- for example, desaturating images in Zen mode or adding contrast in design mode mode. This is a single toggle that adapts to whichever patina is active; there are no per-patina filter controls.

### Checkout Gamification (seasonal design mode)

When the **seasonal design mode** patina is active, decorated Easter eggs are hidden across the checkout flow -- 4 on the cart page, 3 on checkout, and 1 on the confirmation page. Click an egg to crack it open with a wobble animation and emoji confetti burst. A persistent counter badge in the corner tracks your progress (e.g., "3/8 Found"). Find all 8 for a celebration overlay.

Toggle this on or off in **Control Panel > Shopping Cart** (the toggle only appears when seasonal design mode is active). The feature respects `prefers-reduced-motion` -- animations are suppressed for users who have requested reduced motion.

The underlying framework is reusable for other seasonal themes (Christmas gifts, Halloween treats, etc.) -- seasonal design mode is just the first implementation.

---

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| **Ctrl+Shift+D** | Toggle Dev Mode / Demo Mode |
| **Ctrl+Shift+E** | Toggle hidden NLA Controls (Demo Mode only) |
| **Ctrl+Shift+M** | Toggle dark mode / light mode (Patina, design mode, and all design exploration modes — not Today) |
| **Ctrl+Shift+P** | Pineapple explosion 🍍 |
| **Ctrl+Shift+L** | WsiCity 3000 — animated "SimCity" → "WsiCity" letter transformation + reticulating splines |

---

## Session Persistence

State saves to `localStorage` and restores on refresh. Change settings, switch brands, build a cart, sign in — refresh and pick up where you left off.

**Saved:** Cart, settings, brand, current page, sign-in status, checkout selections, SMS preferences, saved-for-later, BOPIS stores.

**Not saved:** Guest card data (security), modal visibility, confirmation page (resets to cart), easter egg states.

**URL params win.** Deep link params always override localStorage. Shared links produce the intended state regardless of what the recipient has saved.

**Reset:** Control Panel → Dev Tools → **Reset Session** clears everything and reloads with defaults.

---

## URL Deep Linking

The address bar updates live as you change settings. Copy-paste the URL to share your exact setup.

**Common params:**

| Param | Example | Effect |
|-------|---------|--------|
| `brand` | `?brand=west-elm` | Switch to West Elm |
| `mode` | `?mode=patina` | Set styling to Patina |
| `scenario` | `?scenario=nla` | Load the NLA scenario |
| `preset` | `?preset=livingRoom` | Load the Living Room preset |
| `demo` | `?demo=1` | Enable demo mode |
| `device` | `?device=mobile` | Mobile device preview |
| `page` | `?page=checkout` | Navigate to checkout |
| `signedIn` | `?signedIn=1&user=b2b` | Signed in as B2B |

**Any setting** can be set via the `s.` prefix: `?s.holidayMode=1&s.saleMode=1&s.donationWidget=1`

**Examples:**
- West Elm in Patina mode with NLA scenario: `?brand=west-elm&mode=patina&scenario=nla`
- Holiday sale presentation: `?demo=1&preset=livingRoom&s.holidayMode=1&s.saleMode=1`
- B2B Allstate bug demo: `?signedIn=1&user=b2b&scenario=nla`
- Mobile checkout preview: `?brand=west-elm&page=checkout&device=mobile`

**Console API:** `window.__PATINA.getShareUrl()` returns the current URL; `copyShareUrl()` copies it to clipboard.

---

## Accessibility (WCAG 2.1 AA)

Patina targets WCAG 2.1 AA. Full audit with criterion mapping: [ACCESSIBILITY.md](docs/engineering/ACCESSIBILITY.md). Design System contrast and typography enforcement: [DESIGN-SYSTEM.md](docs/ux/DESIGN-SYSTEM.md).

- **Skip link** — Tab on page load reveals a "Skip to main content" link that jumps past navigation to the `<main>` content area.
- **Focus indicators** — All interactive elements show a visible 2px blue outline on `:focus-visible` for keyboard navigation.
- **Reduced motion** — Respects the OS "reduce motion" preference. All animations and transitions are disabled when `prefers-reduced-motion: reduce` is active.
- **Modal accessibility** — All 9 modal/flyout components have `role="dialog"`, `aria-modal="true"`, and descriptive `aria-label`. All close with the Escape key.
- **Error announcements** — Checkout error banners, promo code errors, gift card errors, and the 500 error screen use `role="alert"` for screen reader announcements.
- **Toast announcements** — Flyout confirmation toasts use `role="status" aria-live="polite"`.
- **Icon button labels** — All icon-only buttons (close, cart, account) have `aria-label` for screen readers.
