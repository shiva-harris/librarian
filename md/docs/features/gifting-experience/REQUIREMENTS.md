# Gifting Experience — Requirements

**Epic:** End-to-End Gift Flow (Mark, Wrap, Message, Confirm)
**Status:** Complete
> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.6

---

## Overview

The Gifting Experience covers the complete flow of buying an item as a gift: marking
items, selecting gift wrap, writing a personal message, optionally notifying a
recipient by email, and seeing all of it reflected in the order summary and confirmation
page. This is the mechanical plumbing that makes gifting work across every page.

**What this covers:** Gift Options Modal, per-item gift indicators, gift wrap pricing,
gift data state management, order summary line items, checkout page surfaces, and
confirmation page display.

**What this does NOT cover (documented elsewhere):**
- **Gift card products** (Quick Add widget, GiftCardModal editing) — see
  [gift-card-quick-add/REQUIREMENTS.md](../gift-card-quick-add/REQUIREMENTS.md)
- **Occasion-aware registry shopping** (persona banners, occasion copy, progress bars) — see
  [gift-giver-experience/REQUIREMENTS.md](../gift-giver-experience/REQUIREMENTS.md)
- **Gift card / reward cert payment** (checkout payment section) — see
  [promo-gift-card-redesign/REQUIREMENTS.md](../promo-gift-card-redesign/REQUIREMENTS.md)

---

## A. Gift Options Modal

### REQ-GIFT-001: Modal Launch
- Opened via "Gift Options" / "Add Gift Options" button on checkout page
- Also accessible from cart page via per-item gift checkbox (opens modal for editing)
- Modal renders centered with backdrop overlay at z-index 200+
- Focus trap active (Tab/Shift+Tab cycle within modal, WCAG 2.1 SS2.1.1)
- Escape key closes (WCAG 2.1 SS2.1.1)
- `aria-modal="true"`, `role="dialog"`, `aria-label="Gift options"`

### REQ-GIFT-002: Item Eligibility
- **Eligible:** All regular products (parcel, doorstep delivery)
- **Ineligible:** Gift cards (`giftCard`, `physicalGiftCard`), free swatches
  (`freeSwatch`), donations (`donation`), White Glove delivery items
  (`deliveryType === 'White Glove Delivery'` or `attributes.whiteGlove` or
  `deliveryGroupType === 'whiteGlove'`)
- Eligibility function: `isGiftEligible(item) = !isItemSpecial(item) && !isItemWhiteGlove(item)`
- Mirrors the logic in `CartItemRow.jsx` for consistency

### REQ-GIFT-003: Eligible Item Display
- Each eligible item shown with: 60x60 product thumbnail, product name (line-clamped
  to 2 lines), quantity badge
- Per-item "This is a gift" toggle checkbox (brand-colored when checked)
- Per-item "Add gift wrap" toggle (only visible when item is marked as gift)
- Gift wrap price shown inline: "$9.50 per item" next to wrap toggle

### REQ-GIFT-004: Ineligible Item Display
- Ineligible items partitioned separately from eligible items
- Shown in a muted footer note, not as interactive rows
- Reasons grouped and displayed: "Gift cards, swatches, and furniture delivery
  items are not eligible for gift options"

### REQ-GIFT-005: Per-Item Gift Toggle
- Checkbox per eligible item: "This is a gift"
- Checking sets `item.attributes.isGift = true` via `onToggleGift(itemKey, true)`
- Unchecking also clears that item's gift wrap selection (cascading uncheck)
- State persists across modal open/close via App.jsx `handleToggleGift`

### REQ-GIFT-006: Per-Item Gift Wrap Toggle
- Secondary checkbox: "Add gift wrap" — only visible when item's gift toggle is ON
- Per-item pricing: `GIFT_WRAP_PRICE = $9.50` (from `src/utils/constants.js`)
- State is local to the modal session, saved on confirm via `onSave` callback
- Keyed by item identifier: `itemNum` (scenario items) or `productSku`/`id` (builder items)

### REQ-GIFT-007: Gift Wrap Pricing
- `GIFT_WRAP_PRICE = 9.50` — centralized in `src/utils/constants.js`
- Per-item surcharge (not per-order)
- Total displayed in modal footer: count of wrapped items x $9.50
- Taxable in California (included in SF tax base on confirmation page)

### REQ-GIFT-008: Gift Message
- Single shared text field for all gift items (not per-item)
- Maximum 250 characters with character counter
- Optional — order can have gift wrap without a message
- Placeholder text appropriate to patina tone via `getPatinaCopy(DS, 'modal.gift.messageLabel')`

### REQ-GIFT-009: eGift Email Notification
- Toggle: "Send email notification to recipient"
- When enabled, shows email address input field
- Email validated on save: `^[^\s@]+@[^\s@]+\.[^\s@]+$`
- Two validation errors:
  - Toggle on + no email: "Email address is required"
  - Toggle on + invalid email: "Please enter a valid email address"
- Validation blocks save until corrected

### REQ-GIFT-010: Save Callback
- `onSave` receives: `{ giftMessage, sendEmail, emailAddress, giftWrap }`
- `giftWrap` is an object: `{ [itemKey]: boolean }` for each eligible item
- App.jsx persists to `giftData` state on save
- Modal closes after successful save (no validation errors)

### REQ-GIFT-011: Patina Tone Support
- Modal heading via `getPatinaCopy(DS, 'modal.gift.heading')` || "Gift Options"
- Font family from `getToneStyle(DS).fontFamily`
- Text casing from `getToneStyle(DS).casing`
- Dark mode: dark card surfaces, light text, adapted borders
- Galleria layout slot: custom heading, button, and section label components

### REQ-GIFT-012: Footer Summary
- Displays count of items marked as gifts
- Displays total gift wrap cost (count x $9.50)
- Save/confirm button (brand-colored CTA)
- Cancel link to close without saving

---

## B. Per-Item Gift Indicator

### REQ-GIFT-013: Cart Row Checkbox
- "Send as a gift" (Polished) or "This is a gift" (other modes) checkbox on each
  eligible cart item row in `CartItemRow.jsx`
- Only renders in Polished and Atelier modes (hidden in Current Design)
- Brand-colored background when checked (uses `brand.uiColor`)

### REQ-GIFT-014: Eligibility Rules
- Same rules as modal: `!isSpecialItem && !isWhiteGlove`
- Special items: gift cards, swatches, donations
- White Glove: items with furniture delivery

### REQ-GIFT-015: State Sync
- Checking the cart row checkbox calls `handleToggleGift(itemKey, isGift)` in App.jsx
- Sets `item.attributes.isGift` on the cart item
- Modal reads this state when opened — checkboxes reflect current cart state

### REQ-GIFT-016: Gift Emoji Indicator
- Gift emoji icon (🎁) shown in the checkbox label
- Styled as custom checkbox matching Allstate protection plan and B2B checkbox patterns

---

## C. Gift Data Flow

### REQ-GIFT-017: State Shape
- `giftData` state in App.jsx:
  ```js
  { giftMessage: '', sendEmail: false, emailAddress: '', giftWrap: {} }
  ```
- `giftWrap` is `{ [itemKey]: boolean }` — maps item identifiers to wrap selection

### REQ-GIFT-018: Save Wiring
- `GiftOptionsModal.onSave` calls `setGiftData(data)` in App.jsx
- Previously was `onSave={() => {}}` (no-op) — fixed in v1.0.7.6

### REQ-GIFT-019: Order Data Snapshot
- `giftData` included in `orderData` when "Place Order" is clicked
- Included in both code paths: regular checkout and dev API `goToConfirmation()`
- Snapshot is a shallow copy: `giftData: { ...giftData }`

### REQ-GIFT-020: Wrap Count Propagation
- `giftWrapCount` computed in App.jsx: `Object.values(giftData.giftWrap || {}).filter(Boolean).length`
- Passed as prop: App.jsx → CartPage → CartOrderSummary
- Used by order summary to show/hide gift wrap line item

---

## D. Order Summary Gift Wrap Line

### REQ-GIFT-021: Line Item Display
- Shown in CartOrderSummary when `giftWrapCount > 0`
- Position: between Subtotal (and promo discount, if any) and Shipping
- Format: "Gift Wrap (X Items)" on left, "$XX.XX" on right
- Uses Gift icon (Lucide) consistent with other summary line icons

### REQ-GIFT-022: Cost Calculation
- `giftWrapCount * GIFT_WRAP_PRICE` — simple multiplication
- Formatted with `formatCurrency()` for consistent decimal display

### REQ-GIFT-023: DS Token Styling
- Label uses `DS?.text?.summaryLabel || 'text-[0.9375rem]'`
- Amount uses `DS?.text?.summaryTotal || 'font-semibold text-gray-900'`
- Icon uses `DS?.text?.muted || 'text-gray-500'`
- Icon hidden in Current Design (consistent with other summary line icons)

### REQ-GIFT-024: Patina Copy
- Label via `getPatinaCopy(DS, 'summary.giftWrap') || 'Gift Wrap'`
- Atelier patinas can override the label (e.g., Meadow: "Gift Wrapping")

---

## E. Confirmation Page Display

### REQ-GIFT-025: Gift Wrap Status
- "Delivery and Gift Options" section shows actual gift data from `orderData.giftData`
- Wrap present: "Yes — X items ($XX.XX)"
- No wrap: "No"

### REQ-GIFT-026: Gift Message Display
- Message present: displayed in italic with curly quotes ("\u201C...\u201D")
- No message: "No"

### REQ-GIFT-027: eGift Notification Display
- When `sendEmail` is true and `emailAddress` is set: shows "eGift Notification"
  label with the recipient email address
- When not set: section hidden (not shown as "No")

### REQ-GIFT-028: Gift Wrap in Order Totals
- Gift wrap cost shown as line item between Protection Plans and Charitable Donation
- Format: "Gift Wrap (X Items)" with Gift icon, "$XX.XX" amount
- Gift wrap included in taxable base: `taxable = subtotal + shipping + protection + giftWrap`
- Gift wrap included in order total

---

## F. Checkout Page Options

### REQ-GIFT-029: Display Mode Setting
- `giftOptionsDisplay`: `'button'` (default) | `'card'`
- **Button mode:** Outlined button below address section, above Section 2 header
- **Card mode:** Dedicated gift options card in Delivery & Gift Options section
- Hidden in swatch checkout mode
- Hidden in Current Design (CD has gift options in Section 2 directly)

### REQ-GIFT-030: Item Count Badge
- When items are marked as gifts: "Gift Options \u00B7 N items"
- When no items marked: "Add Gift Options"
- Badge updates dynamically as items are toggled

### REQ-GIFT-031: Gift Wrap Style Setting
- `giftWrapStyle`: `'selector'` (default) | `'segmented'` | `'dropdown'`
- Controls quantity selector appearance in GiftOptionsModal
- Setting in Control Panel → Checkout Page → Gift Options

---

## G. Gift Registry Display

### REQ-GIFT-032: Registry Display Modes
- `registryDisplay`: `'off'` (default) | `'badge'` | `'grouped'` | `'card'`
- **Off:** No registry indicators
- **Badge:** Small ribbon badge on registry items in cart
- **Grouped:** Registry items grouped under a registry heading
- **Card:** Full registry card with registrant name and event details

### REQ-GIFT-033: Registry Address Pinning
- When cart contains registry items, the registrant's address is pinned at the top
  of the address book as "Registry Address"
- Allows easy switching back after selecting a different shipping address
- Address includes `isRegistrant: true` flag

### REQ-GIFT-034: Registrant Name
- Pulled from first registry item in cart: `registryName`
- Used in address book entry and occasion banners
- Displayed in Cart Page registry headers

### REQ-GIFT-035: Registry Item Detection
- `hasRegistryItems`: boolean derived from cart items
- Drives visibility of Gift Giver Persona settings in Control Panel → Gifting section
- Drives confirmation page celebration mode

---

## H. Control Panel Settings

### REQ-GIFT-036: Shopping Cart Section
- `giftCardWidget` (bool, default `false`) — Quick Add Gift Card module
- `giftCardPlacement` (`'center'` | `'sidebar'`, default `'center'`) — Widget position
- `registryDisplay` (`'off'` | `'badge'` | `'grouped'` | `'card'`, default `'off'`)
- `detailsStyle` (`'current'` | `'styled'`, default `'current'`) — Gift card detail boxes

### REQ-GIFT-037: Checkout Page Section
- `giftOptionsDisplay` (`'button'` | `'card'`, default `'button'`)
- `giftWrapStyle` (`'selector'` | `'segmented'` | `'dropdown'`, default `'selector'`)

### REQ-GIFT-038: Gift Giver Persona Settings (Gifting Section, Polished Only)
- Located in Control Panel → Gifting → Gift Giver Persona sub-group
- Six boolean toggles, all default `false`:
  - `giftOccasionBanner` — Show occasion banner
  - `giftMessagePrompt` — Auto-surface gift message prompt
  - `giftDeliveryReassurance` — Show delivery reassurance copy
  - `giftConfirmationCelebration` — Enhanced confirmation header
  - `giftRegistryProgress` — Show registry progress widget
  - `giftGroupGifting` — Suggest group gifting for $500+ items
- Detailed behavior documented in
  [gift-giver-experience/REQUIREMENTS.md](../gift-giver-experience/REQUIREMENTS.md)

### REQ-GIFT-039: Default States
- All gift-related toggles default to `false` or their most conservative option
- Gift data state initializes empty: no message, no wrap, no email

### REQ-GIFT-040: Setting Persistence
- All settings persisted via the standard Control Panel `settings` object in App.jsx
- Gift data (`giftData`) is session state — resets on page reload
- Gift item toggles (`isGift` attribute) persist as long as the cart item exists

---

## Related Documentation

| Doc | Covers |
|-----|--------|
| [Gift Card Quick Add — Requirements](../gift-card-quick-add/REQUIREMENTS.md) | Adding gift card products to cart via the Quick Add widget and GiftCardModal editor |
| [Gift Card Quick Add — UAT](../gift-card-quick-add/UAT.md) | 62+ test cases for widget, modal, card types, denominations |
| [Gift Giver Experience — Requirements](../gift-giver-experience/REQUIREMENTS.md) | Occasion-aware registry shopping: banners, persona copy, progress tracking |
| [Gift Giver Experience — UAT](../gift-giver-experience/UAT.md) | 28 test cases for occasion banners, message prompts, progress bars |
| [Promo & Gift Card Redesign — Requirements](../promo-gift-card-redesign/REQUIREMENTS.md) | Gift card / reward cert payment section in checkout |
| [PATINA-087–090](../patina-checkout/giftOptions/) | Engineering specs: modal, wrap pricing, message, email notification |
