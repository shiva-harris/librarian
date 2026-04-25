# Requirements: Furniture Checkout

**Epic:** Furniture & White Glove
**Status:** Implemented
> Created: 2026-03-29 | Last updated: 2026-04-01 | v1.0.8.29

---

## Overview

Standard checkout is optimized for speed. That works for a $40 candle, but a $3,200
sofa needs a different emotional register. The Furniture Checkout is a confidence-first
flow that gives buyers more information, more control, and more breathing room for
high-consideration, high-price orders — without adding steps or slowing them down.

This is an inline checkout variant within the same SPA. It shares all modals, state
management, and pricing logic with the standard checkout but reorganizes the page
around the furniture-buying mindset: deliberate review over rushed completion.

---

## Ticket Summary

| Ticket | User Story | Priority |
|--------|-----------|----------|
| FUR-001 | Auto-route to furniture checkout when White Glove items detected | P0 |
| FUR-002 | FurnitureCheckoutPage core layout and structure | P0 |
| FUR-003 | FurnitureConfirmationPage order confirmation | P0 |
| FUR-004 | DeliveryDetailCard with delivery window visualization | P0 |
| FUR-005 | DeliveryDetailCard "What's Included" checklist | P1 |
| FUR-006 | Delivery method selector: White Glove vs Front Door for eligible items | P1 |
| FUR-007 | "Most Popular" badge and value-framing copy on White Glove option | P1 |
| FUR-008 | ProtectionPlanCard inline display with coverage details and price | P0 |
| FUR-009 | ProtectionPlanCard add/remove toggle with brand-tinted confirmation | P1 |
| FUR-010 | "What's Covered" detail view (inline expansion and modal modes) | P1 |
| FUR-011 | OrderReviewSection: item recap with delivery, window, and protection status | P0 |
| FUR-012 | OrderReviewSection: shipping address and payment confirmation display | P1 |
| FUR-013 | SupportBanner inline between payment and items sections | P1 |
| FUR-014 | Promo code, gift card, and rewards certificate redemption panel | P1 |
| FUR-015 | Signed-in user address selection (inline address cards with radio) | P0 |
| FUR-016 | Guest checkout: InlineAddressForm integration | P0 |
| FUR-017 | Guest checkout: InlinePaymentForm integration | P0 |
| FUR-018 | Shared modal support: AddressBook, Payment, Gift Options, SMS, Legal | P1 |
| FUR-019 | Split payment (2 cards) support | P1 |
| FUR-020 | Financing choice card display for orders $750+ | P1 |
| FUR-021 | Key Rewards phone enrollment widget in payment section | P2 |
| FUR-022 | B2B account support: tier discounts and tax exemption | P1 |
| FUR-023 | Associate account support: employee discount rates | P1 |
| FUR-024 | Mobile-first layout: hidden sidebar, natural scroll to Place Order | P0 |
| FUR-025 | Compact "Order Total" line above Place Order on mobile | P1 |
| FUR-026 | Routing guard: Today mode always uses standard checkout | P1 |
| FUR-027 | Chat widget integration via per-page toggle (chatFurnitureCheckout) | P2 |
| FUR-028 | Remove confirmation dialog for item removal | P2 |

---

## Detailed Requirements

---

### FUR-001 — Auto-Route to Furniture Checkout

**User Story:** As a customer with furniture in my cart, I want to be routed to a checkout
flow designed for high-value purchases, so I feel confident about every detail before
committing.

**Requirements:**

1. When the cart contains any White Glove delivery item (`attributes.whiteGlove === true`
   or `attributes.delivery === 'whiteGlove'`), clicking "Proceed to Checkout" navigates
   to `furnitureCheckout` instead of `checkout`. No toggle required — routing is automatic.
2. Routing applies in **any mode except Today**. The following modes always use standard
   checkout regardless of cart contents:
   - **Today** (`currentDesign`)
   - **Trendy** (`trendy`)
3. The routing guard is evaluated at three entry points in App.jsx:
   - Signed-in "Proceed to Checkout" button
   - Guest "Proceed to Checkout" button
   - Sign-in gate "Continue as Guest" path
4. Mixed carts (White Glove + non-WG items) route to furniture checkout. The page handles
   both delivery groups: White Glove items get rich DeliveryDetailCards, and non-WG items
   render in a standard parcel group.

**Acceptance Criteria:**
- Cart with WG items in Patina or any Atelier mode navigates to furniture checkout automatically.
- Same cart in Today mode navigates to standard checkout.
- Cart with no WG items always navigates to standard checkout regardless of mode.

---

### FUR-002 — FurnitureCheckoutPage Layout and Structure

**User Story:** As a furniture buyer, I want a checkout page with wider spacing and a
deliberate pace, so the experience matches the weight of my purchase decision.

**Requirements:**

1. The page layout uses a two-column structure on desktop: main content (left) and
   order summary sidebar (right, sticky).
2. Visual treatment uses wider spacing (`space-y-8`, `gap-12`) than standard checkout
   to create breathing room between sections.
3. Product images render at 300px (vs 250px in standard checkout) to give furniture items
   the visual prominence they deserve.
4. Section order from top to bottom:
   - Progress indicator (Cart > Checkout > Confirmation)
   - Security badge ("Secure Checkout" with Lock icon)
   - Shipping address section
   - White Glove phone number field (required for WG delivery scheduling)
   - Payment section (card selection, split payment, financing choice)
   - Promo / gift card / reward certificate collapsible panel
   - Support banner ("Questions about your order?")
   - Delivery groups with items, DeliveryDetailCards, and ProtectionPlanCards
   - Order Review section
   - Place Order button
5. The page shares modals with the main app: AddressBookModal, PaymentMethodModal,
   GiftOptionsModal, SMSSettingsPanel, LegalModal, AllstateModal, ExternalLinkModal,
   AddressVerificationModal.
6. Copy tone throughout is "let's make sure everything is perfect" — confident and
   unhurried, never "you're almost done."

**Acceptance Criteria:**
- Page renders with wider spacing than standard checkout.
- All sections appear in the specified order.
- Shared modals open correctly from the furniture checkout context.

---

### FUR-003 — FurnitureConfirmationPage

**User Story:** As a buyer who just committed to a major furniture purchase, I want a
detailed confirmation that reassures me everything was captured correctly.

**Requirements:**

1. Displays order number, timestamp, and email confirmation line.
2. Items are grouped by delivery method: White Glove, Doorstep, and Parcel.
3. Each item shows: product image, name, quantity, price, delivery method, delivery window,
   and protection plan status.
4. Shipping address and payment method are displayed in their own sections.
5. Full price breakdown: subtotal, discounts (promo/B2B/associate), protection plan total,
   shipping, tax, gift card/reward cert credits, and order total.
6. A "What's Next" section provides reassuring copy about delivery scheduling and next steps.
7. SupportBanner is included for post-purchase questions.
8. A "Start a New Order" CTA resets the cart and navigates back to the cart page.
9. Intentionally omits a "You May Also Like" carousel — an immediate upsell after a
   major furniture purchase is tone-deaf.
10. Print button triggers `window.print()`.
11. Email preview modal shows a branded order confirmation email.

**Acceptance Criteria:**
- All order details from the checkout flow are correctly displayed.
- Items are grouped by delivery method with appropriate icons.
- "Start a New Order" resets state and returns to cart.

---

### FUR-004 — DeliveryDetailCard: Delivery Window Visualization

**User Story:** As a buyer, I want to visually see when my furniture will arrive relative
to today, so I can plan my schedule around the delivery.

**Requirements:**

1. Each White Glove item gets a full-width DeliveryDetailCard replacing the compact radio
   buttons used in standard checkout.
2. The card includes a **MiniCalendarStrip** — a horizontal strip of day cells from today
   through the end of the delivery window:
   - Today is highlighted with a solid brand-accent cell.
   - Days within the delivery window are highlighted with a lighter brand tint.
   - Start and end of the window are marked with accent-colored left/right borders.
   - Month labels appear on the first day of each new month.
   - Weekday abbreviations (S, M, T, W, T, F, S) appear above day numbers.
   - A legend distinguishes "Today" from "Delivery window."
3. Delivery windows are generated dynamically:
   - White Glove: 14-28 day start offset, 10-15 day window size.
   - Front Door: 3-8 day start offset, 3-6 day window size.
4. The window string format is `"Mon. DD - Mon. DD"` (e.g., "Apr. 7 - Apr. 19").
5. The calendar strip scrolls horizontally when dates exceed the card width.

**Acceptance Criteria:**
- Calendar strip renders with correct today highlight and delivery window range.
- Date parsing handles month abbreviations with and without periods.
- Dates that fall in the past (e.g., late December viewed in January) roll to next year.

---

### FUR-005 — DeliveryDetailCard: "What's Included" Checklist

**User Story:** As a buyer considering White Glove delivery, I want to know exactly what
services are included, so I understand the value I'm paying for.

**Requirements:**

1. White Glove delivery shows a checkmark list of included services:
   - Delivered to the room of your choice
   - Full assembly and placement
   - All packaging removed and recycled
   - Inspection before sign-off
2. Front Door (Doorstep) delivery shows included items with checkmarks:
   - Delivered to your front door or building entrance
   - Faster delivery window (1-2 weeks)
3. Front Door also shows excluded items with X marks:
   - No in-room placement
   - No assembly included
   - Self-disposal of packaging
4. A scheduling note appears below the checklist:
   - White Glove: "A delivery specialist will contact you to schedule a convenient window."
   - Front Door: "Item delivered to front door on scheduled date."

**Acceptance Criteria:**
- White Glove checklist shows 4 included services with check icons.
- Doorstep shows 2 included and 3 excluded services with appropriate icons.
- Scheduling copy matches the selected delivery method.

---

### FUR-006 — Delivery Method Selector

**User Story:** As a buyer, I want to choose between White Glove and Front Door delivery
for eligible items, so I can balance cost against convenience.

**Requirements:**

1. Items with `canDoorstep === true` (determined by `itemType.deliveryEligibility` including
   `'doorstep'`) show a delivery method selector within the DeliveryDetailCard.
2. The selector presents two radio-card options:
   - **White Glove Delivery** — with surcharge (default $149) and "Most Popular" badge.
   - **Front Door Delivery** — with lower surcharge (default $49) and lighter visual treatment.
3. Selection state is stored per-item in `deliverySelections` (keyed by `item.key`).
4. Changing delivery method updates the checklist, calendar strip dates, scheduling copy,
   and order totals in real time.
5. Items without doorstep eligibility (e.g., large sofas, beds) show only the White Glove
   card with no selector.

**Acceptance Criteria:**
- Radio cards toggle between White Glove and Front Door.
- Surcharge amounts update in the order summary.
- Non-eligible items show White Glove only (no selector).

---

### FUR-007 — "Most Popular" Badge and Value-Framing Copy

**User Story:** As a buyer comparing delivery options, I want honest signals about which
option most customers choose, so I can make a confident decision.

**Requirements:**

1. The White Glove radio card displays a "Most Popular" badge positioned at the top-right
   edge of the card.
2. Value-framing copy appears below the White Glove option: "Includes $200+ value in
   professional assembly & setup."
3. The badge and copy are informational — they influence but do not restrict the choice.
4. Visual treatment: White Glove has a bolder border and subtle brand-tinted background
   when selected. Doorstep has a lighter, recessive style.

**Acceptance Criteria:**
- "Most Popular" badge is visible on the White Glove option.
- Value-framing copy renders below the White Glove description.
- Both options are selectable without restriction.

---

### FUR-008 — ProtectionPlanCard: Inline Display

**User Story:** As a furniture buyer, I want protection plan information presented with
the weight it deserves, not buried as a checkbox, so I can make an informed decision
about a $300+ coverage plan.

**Requirements:**

1. Each warranty-eligible item (`WARRANTY_ELIGIBLE_TYPES`: sofa, diningTable, bedFrame,
   dresser, accentChair, bookcase, lamp, chandelier, rug) gets an inline ProtectionPlanCard.
2. The card displays:
   - Per-brand headline copy (e.g., PB: "Worth Protecting", WS: "Add Protection Plan").
   - Plan name: "3-Year Allstate Protection."
   - Price: ~11% of the item's effective unit price (sale price if on sale, regular otherwise),
     rounded to the nearest dollar.
   - Coverage summary: 4 bullet points (accidental stains/spills, structural defects/breakage,
     rips/tears/seam separation, delivery damage discovered after sign-off).
3. An add/remove toggle button switches the protection state per item.
4. When added, the card gets a subtle brand-tinted background as visual confirmation.

**Acceptance Criteria:**
- Protection plan card appears for eligible items only.
- Price calculation matches the ~11% formula.
- Toggle visually confirms the selection state with brand tint.

---

### FUR-009 — ProtectionPlanCard: Add/Remove Toggle

**User Story:** As a buyer, I want a clear, reversible way to add or remove a protection
plan, so I don't feel pressured into a decision I can't undo.

**Requirements:**

1. The toggle button shows "Add Plan" when unselected and a check icon with "Plan Added"
   (or patina-equivalent copy) when selected.
2. Clicking toggles the `protectionSelections` state for that item's key.
3. Protection total is recalculated immediately and reflected in the order summary sidebar.
4. The toggle state persists through the checkout session and is included in the order
   snapshot passed to the confirmation page.

**Acceptance Criteria:**
- Button text and icon change on toggle.
- Order total updates in real time.
- Protection selections carry through to confirmation.

---

### FUR-010 — "What's Covered" Detail View

**User Story:** As a buyer considering a protection plan, I want to see exactly what is
and isn't covered for my specific item category, so I can make an informed decision.

**Requirements:**

1. Two display modes controlled by the `coverageDisplay` setting:
   - **Inline** (`'inline'`): clicking "What's covered" expands category-specific coverage
     details directly below the action row. Shows "Covered" and "Not Covered" lists from
     `protectionPlanData.js`, keyed by `item.itemTypeId`.
   - **Modal** (`'modal'`): clicking opens the AllstateModal (popup or flyout per the
     global `modalDisplay` setting) with the item and its calculated protection cost.
2. The inline expansion includes a chevron toggle (down when collapsed, up when expanded).
3. ARIA attributes: `aria-expanded` on the trigger button, `aria-label` describing the action.

**Acceptance Criteria:**
- Inline mode expands/collapses category-specific coverage details.
- Modal mode opens AllstateModal with correct item data.
- `coverageDisplay` setting toggles between the two modes.

---

### FUR-011 — OrderReviewSection: Item Recap

**User Story:** As a buyer about to place a $5,000+ order, I want one last deliberate
review of every detail, so I feel confident clicking "Place Order."

**Requirements:**

1. A dedicated "Review Your Order" section sits between the item details and the Place
   Order button.
2. Each item is listed with:
   - Item name and quantity.
   - Delivery method (White Glove / Front Door / Standard) with appropriate icon.
   - Delivery window date range.
   - Protection plan status (added with check icon, or "None").
   - Line total (effective price x quantity).
3. The section header uses patina-aware copy: `getPatinaCopy(DS, 'furniture.reviewHeading')`
   with fallback "Review Your Order."
4. Subheading: `getPatinaCopy(DS, 'furniture.reviewSubheading')` with fallback
   "Let's make sure everything is perfect before you place your order."

**Acceptance Criteria:**
- Every item in the cart appears in the review section.
- Delivery method reflects any switches made via DeliveryDetailCard.
- Protection plan status matches the current selection state.

---

### FUR-012 — OrderReviewSection: Address and Payment Confirmation

**User Story:** As a buyer, I want to see my shipping address and payment method confirmed
in the review section, so I don't have to scroll back up to verify.

**Requirements:**

1. Below the item list, the OrderReviewSection shows:
   - Shipping address: name, street, city, state, ZIP (with MapPin icon).
   - Payment method: card type and last 4 digits (with CreditCard icon).
2. Condensed order totals appear at the bottom: subtotal, shipping (or "FREE"), tax, and
   grand total.

**Acceptance Criteria:**
- Address and payment display match the selections made in the checkout form.
- Totals match the sidebar order summary.

---

### FUR-013 — SupportBanner

**User Story:** As a furniture buyer with questions, I want easy access to support before
I commit, so uncertainty doesn't cause me to abandon the purchase.

**Requirements:**

1. An inline banner appears between the payment section and the items section.
2. Displays: phone number (877-812-4235) and a "Chat with a Design Specialist" link.
3. Visual treatment: subtle brand-tinted background (`brandTint(accent, 0.05)`) with
   left accent border (dark mode: elevated surface `#2e2a27`).
4. Chat link triggers `onOpenChat` callback (wired to the Chat widget).
5. Copy is patina-aware: `getPatinaCopy(DS, 'furniture.supportCopy')` for the main text,
   `getPatinaCopy(DS, 'furniture.supportChat')` for the chat link label.

**Acceptance Criteria:**
- Banner renders between payment and items sections.
- Phone number and chat link are both visible and functional.
- Copy adapts to the active patina.

---

### FUR-014 — Promo, Gift Card, and Rewards Redemption

**User Story:** As a furniture buyer who saved up gift cards and rewards for this purchase,
I want to apply stored value without leaving the checkout flow.

**Requirements:**

1. A collapsible panel in the payment section allows entry of:
   - Promo codes (delegated to App-level `onApplyPromo` / `onClearPromo`).
   - Gift card numbers with optional PIN.
   - Reward certificates.
2. Up to 10 gift cards / reward certificates can be stacked (`MAX_CARDS = 10`).
3. Gift card payment is blocked when the cart contains a gift card product (prevents
   buying gift cards with gift cards).
4. Applied promo discounts are calculated: percent (capped at subtotal), flat (capped at
   subtotal), or free shipping.
5. Gift card / reward cert credits are capped at the order total before gift card application.

**Acceptance Criteria:**
- Promo code applies and reflects in totals.
- Gift cards stack up to the 10-card limit.
- Gift card entry is disabled when cart contains gift card products.

---

### FUR-015 — Signed-In Address Selection

**User Story:** As a signed-in customer, I want to select from my saved addresses without
opening a modal, so checkout feels fast and familiar.

**Requirements:**

1. Signed-in users see inline address cards with radio selection.
2. The selected address is highlighted with a brand-accent border.
3. A "Change" link opens the AddressBookModal for editing or adding new addresses.
4. The selected address is passed to OrderReviewSection and the confirmation page.

**Acceptance Criteria:**
- Saved addresses render as selectable radio cards.
- Changing the selection updates the review section immediately.

---

### FUR-016 — Guest Checkout: InlineAddressForm

**User Story:** As a guest, I want to enter my shipping address inline without creating
an account.

**Requirements:**

1. When `useInlineForms === true` (guest checkout flow), the address section renders
   `InlineAddressForm` instead of saved address cards.
2. The form supports single full-name field or split first/last name fields (controlled
   by `splitName` setting).
3. Address verification (AVS) simulation triggers on form submission when
   `addressVerification === true`.
4. Guest address state is lifted to App.jsx via `guestAddress` / `onGuestAddressChange`.

**Acceptance Criteria:**
- Inline form renders for guest users.
- AVS simulation fires on submit.
- Name field format follows the `splitName` setting.

---

### FUR-017 — Guest Checkout: InlinePaymentForm

**User Story:** As a guest, I want to enter my payment details inline without creating
an account.

**Requirements:**

1. When `useInlineForms === true`, the payment section renders `InlinePaymentForm`.
2. Guest payment state is lifted to App.jsx via `guestPayment` / `onGuestPaymentChange`.
3. The form integrates with payment error simulations (decline, CVV, insufficient funds).

**Acceptance Criteria:**
- Inline payment form renders for guest users.
- Payment errors display correctly for simulated failure modes.

---

### FUR-018 — Shared Modal Support

**User Story:** As a buyer, I want all the same modal capabilities (address book, payment
selection, gift options, SMS, legal) available in furniture checkout as in standard checkout.

**Requirements:**

1. The following modals are wired via props from App.jsx:
   - AddressBookModal (`onOpenAddressModal`)
   - PaymentMethodModal (`onOpenPaymentModal`)
   - GiftOptionsModal (`onOpenGiftModal`)
   - SMSSettingsPanel (`onOpenSmsSettings`)
   - LegalModal (`onShowLegal`)
   - AllstateModal (`onShowProtectionDetails`, modal mode only)
   - ExternalLinkModal (local state, for credit card promo links)
2. All modals inherit the active patina's visual identity (dark mode, typography, copy).

**Acceptance Criteria:**
- Every modal opens and functions correctly from furniture checkout.
- Modal styling matches the active patina.

---

### FUR-019 — Split Payment Support

**User Story:** As a buyer with a large furniture order, I want to split payment across
two cards to manage my finances.

**Requirements:**

1. Split payment UI is available when `splitPayment.enabled === true`.
2. Follows the same split tender logic as standard checkout:
   - Primary card covers `total - secondCardAmount`.
   - Secondary card covers `secondCardAmount`.
   - If either card is a Key Rewards CBCC, the entire order earns at 5% Gold rate.
3. Second card selection opens via `onOpenSecondCardModal`.

**Acceptance Criteria:**
- Split payment toggle and amount allocation work correctly.
- CBCC recognition applies across the split.

---

### FUR-020 — Financing Choice Card

**User Story:** As a buyer with an order over $750, I want to choose between earning
rewards and interest-free financing.

**Requirements:**

1. When the order total exceeds $750 and `financingChoiceToggle === true`, a financing
   choice card appears in the payment section.
2. Two options: earn rewards (5% with Key Rewards card) or 0% APR for 12 months.
3. Selection is stored via `financingChoice` / `onFinancingChoiceChange`.
4. Monthly payment calculation uses `calculateMonthlyPayment()` from `paymentCards.js`.

**Acceptance Criteria:**
- Financing card appears for orders $750+.
- Both options are selectable and the selection persists.
- Card is hidden when `financingChoiceToggle === false`.

---

### FUR-021 — Key Rewards Phone Enrollment

**User Story:** As a non-enrolled customer, I want to join Key Rewards during checkout
to earn benefits on this purchase.

**Requirements:**

1. When `keyRewardsEnrollment === true`, the Key Rewards enrollment widget renders
   in the payment section (via `KeyRewardsEnrollment` component).
2. Captures opt-in preference and phone number for SMS enrollment.
3. Enrollment data is included in the order snapshot.

**Acceptance Criteria:**
- Enrollment widget renders when toggle is on.
- Phone number and opt-in state are captured.

---

### FUR-022 — B2B Account Support

**User Story:** As a business buyer, I want my B2B tier discount and tax exemption
applied automatically during furniture checkout.

**Requirements:**

1. When `b2bAccount` is provided, the B2B tier discount is applied after promo discounts.
2. Tax exemption is available for eligible states via `getTaxExemption()`. The buyer must
   explicitly click to apply tax exemption (`taxExemptApplied` state).
3. B2B discounts and promo codes stack (B2B is applied to the post-promo subtotal).
4. B2B and associate accounts are mutually exclusive personas.

**Acceptance Criteria:**
- B2B tier discount appears in the price breakdown.
- Tax exemption toggle works for eligible states.

---

### FUR-023 — Associate Account Support

**User Story:** As a WSI associate, I want my employee discount applied during furniture
checkout.

**Requirements:**

1. When `associateAccount` is provided (and no `b2bAccount`), associate discounts apply:
   - 40% standard rate.
   - 20% on electrics and sale items.
2. Associate discounts cannot stack with promo codes or B2B tier discounts.
3. Discount calculation uses `getAssociateDiscountRate()` per item.

**Acceptance Criteria:**
- Associate discount appears in the price breakdown.
- Discount does not stack with promo codes.

---

### FUR-024 — Mobile-First Layout

**User Story:** As a mobile buyer, I want to scroll through delivery details, payment,
and protection plans before seeing "Place Order," so I review everything first.

**Requirements:**

1. On mobile viewports (detected via `useMobileLayout()`), the order summary sidebar
   is hidden entirely.
2. The buyer scrolls through sections in natural information order: address, payment,
   support, delivery details, protection plans, order review, and finally Place Order.
3. The `isMobileLayout` flag controls responsive adjustments throughout the page:
   column stacking, image sizing, padding reduction, and section reflow.
4. No horizontal overflow at 375px viewport width.

**Acceptance Criteria:**
- Sidebar is hidden on mobile.
- All sections are readable and functional at 375px.
- Place Order button appears only after all review content.

---

### FUR-025 — Compact Order Total on Mobile

**User Story:** As a mobile buyer about to place my order, I want to see the total amount
at the moment of commitment without scrolling back up.

**Requirements:**

1. A compact "Order Total" line appears just above the Place Order button on mobile.
2. Shows the grand total only — no itemized breakdown (that's in the OrderReviewSection
   above).

**Acceptance Criteria:**
- Total line is visible immediately above "Place Order" on mobile.
- Amount matches the calculated grand total.

---

### FUR-026 — Routing Guard: Today Mode

**User Story:** As a product manager, I want Today mode to always use the standard
checkout, so the furniture checkout is isolated to Patina and Atelier modes.

**Requirements:**

1. When `settings.stylingMode === 'currentDesign'`, the routing logic always navigates
   to `'checkout'` regardless of cart contents.
2. When `settings.stylingMode === 'trendy'`, the same guard applies.
3. This is a hard routing boundary — no bypass.

**Acceptance Criteria:**
- Today mode + WG cart = standard checkout.
- Trendy mode + WG cart = standard checkout.
- Patina mode + WG cart = furniture checkout (automatic).

---

### FUR-027 — Chat Widget Integration

**User Story:** As a furniture buyer with questions, I want access to the Design Specialist
chat during checkout.

**Requirements:**

1. The chat FAB visibility is controlled by the `chatFurnitureCheckout` setting (default: `true`).
2. Chat widget is rendered at the App level and receives per-page toggle configuration.
3. SupportBanner also provides a "Chat with a Design Specialist" link as an inline
   alternative to the FAB.

**Acceptance Criteria:**
- Chat FAB appears when `chatFurnitureCheckout === true`.
- Chat FAB is hidden when the setting is `false`.
- SupportBanner chat link opens the same chat widget.

---

### FUR-028 — Remove Confirmation Dialog

**User Story:** As a buyer, I want a confirmation step before removing an item from my
furniture order, so I don't accidentally delete something from a high-value cart.

**Requirements:**

1. Clicking "Remove" on a cart item triggers a confirmation dialog before deletion.
2. The dialog shows the item name and asks the buyer to confirm.
3. Cancel returns to the checkout without changes. Confirm removes the item and
   recalculates totals.

**Acceptance Criteria:**
- Remove button triggers confirmation dialog.
- Cancel preserves the item.
- Confirm removes the item and updates totals.

---

## Cross-Cutting Concerns

### White Glove Phone Validation

A phone number is required for White Glove delivery scheduling. If the buyer attempts to
place an order without entering a valid phone number (10+ digits), a payment-error-style
banner appears with a type `'phone'` that renders an inline phone input. The banner copy
is patina-aware (`furniture.phoneErrorTitle`, `furniture.phoneErrorMessage`).

### Item Normalization

Cart items arrive in two shapes:
1. **Scenario items** (from `scenarios.js`): pre-structured with `name`, `itemNum`, `delivery`.
2. **Cart-builder items** (from `roomPresets.js` / product catalogs): use `productName`,
   `basePrice`, `productSku` and need delivery windows generated.

The `normalizeItem()` function produces a consistent shape for rendering, including
`deliveryGroupType` (critical for rush shipping eligibility).

### Delivery Grouping

Items are grouped into White Glove and Parcel buckets. White Glove groups render first
(most important items on top). Shipment consolidation (`consolidationChoices`) can override
delivery strings to a consolidated window when the buyer chose "ship together" on the cart
page.

### Dark Mode

All furniture checkout components support dark mode via `DS?.isDark`:
- Background: dark canvas (`#1a1714`), elevated surfaces (`#2e2a27`).
- Text: primary `#f5f0eb`, muted `#b8a99a`.
- Brand colors adapted via `getDarkBrandColor()` — near-black brand colors (PB, WE) swap
  to visible warm alternatives.
- Link color: `#7db8d4` (warm sky, WCAG AA on dark canvas).

### Atelier Layout Slots

DeliveryDetailCard, ProtectionPlanCard, OrderReviewSection, and SupportBanner all support
Atelier patina overrides via lazy-loaded layout components. Each patina can provide a
complete visual replacement for these components (Neon terminal style, Galleria minimal
style, etc.) through the standard layout slot architecture.

### Error Simulations

The following error states are supported via settings toggles:
- `simulateDecline`: card declined.
- `simulateCvvError`: CVV mismatch.
- `simulateInsufficientFunds`: insufficient funds.
- `simulateSessionTimeout`: 30-second inactivity timeout overlay.
- `simulateServerError`: server 500 error.
- Duplicate order prevention: double-click on Place Order shows a toast.

### Pricing

- **Subtotal**: sum of (effective price x quantity) for all items.
- **Protection total**: sum of (effective price x 0.11, rounded) for items with protection selected.
- **Promo discount**: percent (capped at subtotal), flat (capped at subtotal), or free shipping.
- **B2B discount**: applied to post-promo subtotal at tier rate.
- **Associate discount**: 40% standard / 20% electrics and sale items, mutually exclusive with promo/B2B.
- **Tax**: SF tax rate on (subtotal after discounts + protection total), waived if B2B tax-exempt.
- **Shipping**: calculated via `calculateShipping()`, free if eligible or free-shipping promo.
- **Gift card credit**: sum of applied card balances, capped at pre-GC total.
- **Grand total**: max(0, all charges - gift card credit).

---

## Settings Reference

| Setting Key | Default | Values | Purpose |
|-------------|---------|--------|---------|
| `coverageDisplay` | `'inline'` | `'inline'` / `'modal'` | How "What's Covered" surfaces |
| `chatFurnitureCheckout` | `true` | bool | Chat FAB on furniture checkout |
| `splitPaymentToggle` | `true` | bool | Enable split payment |
| `financingChoiceToggle` | `true` | bool | Show financing choice card ($750+) |
| `keyRewardsEnrollment` | `true` | bool | Key Rewards enrollment widget |
| `expressCheckout` | `false` | bool | Apple Pay / PayPal express buttons |
| `addressVerification` | `true` | bool | AVS simulation for inline forms |
| `simulateDecline` | `false` | bool | Card declined error |
| `simulateCvvError` | `false` | bool | CVV mismatch error |
| `simulateInsufficientFunds` | `false` | bool | Insufficient funds error |
| `simulateSessionTimeout` | `false` | bool | 30s inactivity timeout |
| `simulateServerError` | `false` | bool | Server 500 error |

---

## Patina Copy Keys

| Copy Key | Fallback | Used In |
|----------|----------|---------|
| `furniture.reviewHeading` | "Review Your Order" | OrderReviewSection |
| `furniture.reviewSubheading` | "Let's make sure everything is perfect before you place your order." | OrderReviewSection |
| `furniture.supportCopy` | "Questions about your order?" | SupportBanner |
| `furniture.supportChat` | "Chat with a Design Specialist" | SupportBanner |
| `furniture.phoneErrorTitle` | "Phone number required" | FurnitureCheckoutPage |
| `furniture.phoneErrorMessage` | "A phone number is required for White Glove delivery scheduling." | FurnitureCheckoutPage |
| `delivery.whiteGloveLabel` | "White Glove Delivery" | Delivery grouping |
| `delivery.shipToHomeLabel` | "Shipping To Home" | Delivery grouping |
| `checkout.errorDeclineTitle` | "This payment didn't go through" | Payment errors |
| `checkout.errorDeclineMessage` | "It happens — try a different card, or give your bank a quick call." | Payment errors |
| `checkout.errorCvvTitle` | "Security code didn't match" | Payment errors |
| `checkout.errorCvvMessage` | "Double-check the 3-digit number on the back of your card." | Payment errors |
| `checkout.errorServerTitle` | "Something went wrong" | Server errors |
| `checkout.errorServerMessage` | "We hit an unexpected error..." | Server errors |

---

## File Inventory

| File | Purpose |
|------|---------|
| `src/furniture/FurnitureCheckoutPage.jsx` | Main checkout page component |
| `src/furniture/FurnitureConfirmationPage.jsx` | Order confirmation page |
| `src/furniture/DeliveryDetailCard.jsx` | Rich delivery detail card with calendar strip |
| `src/furniture/ProtectionPlanCard.jsx` | Inline protection plan card |
| `src/furniture/OrderReviewSection.jsx` | Pre-commit order review summary |
| `src/furniture/SupportBanner.jsx` | Inline support contact banner |
