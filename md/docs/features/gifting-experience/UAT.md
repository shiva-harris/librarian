# Gifting Experience — UAT Test Plan

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.6

Covers the end-to-end gift flow: marking items, selecting gift wrap, writing a
message, email notification, order summary display, checkout page surfaces, and
confirmation page rendering.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `GiftOptionsModal.jsx`, `CartItemRow.jsx`, `CartOrderSummary.jsx`,
`CheckoutPage.jsx`, `ConfirmationPage.jsx`, `App.jsx`
**Constants:** `GIFT_WRAP_PRICE = $9.50` (in `src/utils/constants.js`)

---

## In This Release (v1.0.7.6)

- Gift data now flows end-to-end: modal save persists to App.jsx state, included
  in orderData snapshots, rendered on confirmation page
- Cart order summary shows "Gift Wrap (X Items)" line between Subtotal and Shipping
- Confirmation page shows dynamic gift wrap status, quoted gift message, and eGift
  notification email (replaces hard-coded "No")
- Gift wrap cost included in confirmation page taxable base and order total
- `GIFT_WRAP_PRICE` centralized in `constants.js`

---

## Prerequisites

All tests assume:
- Polished mode enabled (Today/Patina toggle set to **Patina**)
- Cart has at least 3 items (use any Quick Start preset, e.g., "Living Room")
- Brand: Pottery Barn (unless noted)

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('stylingMode', 'polished')
window.__PATINA.goTo('cart')
// For checkout: click "Proceed to Checkout" or use goTo('checkout')
// For confirmation: window.__PATINA.goToConfirmation()
```

**Key constants:**
- Gift wrap price: $9.50 per item
- Gift message max: 250 characters
- Email regex: `^[^\s@]+@[^\s@]+\.[^\s@]+$`

---

## 1. Gift Options Modal — Visibility & Launch

### TC-GIFT-001: Open from checkout page (button mode)
1. Load a cart preset, proceed to checkout
2. Click "Add Gift Options" button (below address section)

**Expected:** Gift Options Modal opens. Shows all eligible cart items with thumbnails,
names, and "This is a gift" toggles. Focus trapped inside modal.

### TC-GIFT-002: Open from checkout page (card mode)
1. Set `giftOptionsDisplay` to `'card'` via Control Panel or dev API
2. Proceed to checkout
3. Click "Add Gift Options" in the gift card section

**Expected:** Same modal opens. Card-mode surface shows a dedicated gift section
in the Delivery & Gift Options area.

### TC-GIFT-003: Close with Escape key
1. Open Gift Options Modal
2. Press Escape

**Expected:** Modal closes. No data saved.

### TC-GIFT-004: Close with backdrop click
1. Open Gift Options Modal
2. Click the dark backdrop area outside the modal

**Expected:** Modal closes. No data saved.

### TC-GIFT-005: Close with X button
1. Open Gift Options Modal
2. Click the X button in the top-right corner

**Expected:** Modal closes. No data saved.

### TC-GIFT-006: Modal hidden in Current Design
1. Switch to Current Design mode (`stylingMode: 'currentDesign'`)
2. Proceed to checkout

**Expected:** No "Add Gift Options" button visible. Gift options are part of the
standard Section 2 (Delivery & Gift Options) in Current Design.

---

## 2. Per-Item Gift Toggle

### TC-GIFT-007: Mark item as gift in modal
1. Open Gift Options Modal
2. Check "This is a gift" for the first item

**Expected:** Checkbox fills with brand color. "Add gift wrap" toggle appears below
the item with "$9.50 per item" price.

### TC-GIFT-008: Unmark item as gift
1. Check "This is a gift" for an item
2. Check "Add gift wrap" for the same item
3. Uncheck "This is a gift"

**Expected:** Both "This is a gift" and "Add gift wrap" uncheck. Gift wrap
cascades off when the gift toggle is removed.

### TC-GIFT-009: Mark item as gift from cart row
1. On the cart page, find an eligible item
2. Check "Send as a gift" checkbox on the cart item row

**Expected:** Checkbox fills with brand color. Item is now marked as a gift.
Opening the Gift Options Modal shows this item pre-checked.

### TC-GIFT-010: Ineligible items excluded — gift cards
1. Add a gift card to the cart (via Cart Builder or Quick Add)
2. Open Gift Options Modal

**Expected:** Gift card does not appear in the eligible items list. Footer note
mentions "gift cards" as ineligible.

### TC-GIFT-011: Ineligible items excluded — White Glove
1. Load a cart with White Glove delivery items (e.g., "Living Room" preset with sofa)
2. Open Gift Options Modal

**Expected:** White Glove items do not appear in eligible items list. Footer note
mentions "furniture delivery" as ineligible.

### TC-GIFT-012: Ineligible items excluded — swatches
1. Add a free swatch item to the cart
2. Open Gift Options Modal

**Expected:** Swatch does not appear in eligible items list. Footer note mentions
"swatches" as ineligible.

---

## 3. Gift Wrap

### TC-GIFT-013: Toggle gift wrap on
1. Open Gift Options Modal
2. Mark an item as a gift
3. Check "Add gift wrap"

**Expected:** Wrap checkbox checked. Footer shows "1 item" gift wrap count and
"$9.50" total.

### TC-GIFT-014: Toggle gift wrap on multiple items
1. Mark 3 items as gifts
2. Check "Add gift wrap" for all 3

**Expected:** Footer shows "3 items" and "$28.50" (3 x $9.50).

### TC-GIFT-015: Gift wrap without gift toggle
1. Open Gift Options Modal
2. Do NOT check "This is a gift" for any item

**Expected:** "Add gift wrap" toggles are not visible. Gift wrap requires the item
to be marked as a gift first.

### TC-GIFT-016: Gift wrap price display
1. Open Gift Options Modal
2. Mark an item as a gift

**Expected:** "$9.50 per item" text visible next to the wrap toggle.

### TC-GIFT-017: Wrap-only (no message)
1. Mark 2 items as gifts with gift wrap
2. Leave gift message field empty
3. Click Save

**Expected:** Saves successfully. Gift data has wrap selections but empty message.
No validation error — message is optional.

### TC-GIFT-018: Partial wrap (some items wrapped, some not)
1. Mark 3 items as gifts
2. Wrap only 1 of the 3
3. Save

**Expected:** Saves. `giftWrap` has one `true` and two `false` entries.
Order summary shows "Gift Wrap (1 Item) $9.50".

### TC-GIFT-019: Uncheck wrap after saving
1. Save with 2 items wrapped
2. Reopen modal
3. Uncheck wrap for 1 item, save

**Expected:** Order summary updates to "Gift Wrap (1 Item) $9.50".

### TC-GIFT-020: All items wrapped
1. Mark all eligible items as gifts and wrap all
2. Save

**Expected:** Footer shows total count and full wrap cost. Order summary shows
correct count and total.

---

## 4. Gift Message

### TC-GIFT-021: Enter gift message
1. Open Gift Options Modal
2. Type "Happy Birthday! Enjoy your new home." in the message field

**Expected:** Characters appear in field. Character counter shows remaining
characters out of 250.

### TC-GIFT-022: 250-character limit
1. Type a message that reaches exactly 250 characters

**Expected:** Input stops accepting characters at 250. Counter shows "0 remaining"
or equivalent.

### TC-GIFT-023: Empty message save
1. Leave message field completely empty
2. Save

**Expected:** Saves successfully. Message is optional. Confirmation page shows
"Gift Message: No".

### TC-GIFT-024: Special characters in message
1. Enter message with quotes, ampersands, accented characters:
   "Congratulations! Here's to a wonderful year ahead & many more."

**Expected:** Characters preserved on save. Displayed correctly on confirmation page
in curly quotes.

### TC-GIFT-025: Message-only (no wrap)
1. Mark an item as a gift but don't add gift wrap
2. Type a gift message
3. Save

**Expected:** Saves. Gift message present in data. No gift wrap line in order summary.
Confirmation shows message but "Gift Wrap: No".

### TC-GIFT-026: Long message wrapping
1. Type a message near the 250-character limit

**Expected:** Text wraps naturally in the input field. On confirmation page,
the quoted message wraps without overflow.

---

## 5. eGift Email Notification

### TC-GIFT-027: Enable email notification
1. Open Gift Options Modal
2. Toggle "Send email notification to recipient"

**Expected:** Email input field appears below the toggle.

### TC-GIFT-028: Valid email save
1. Enable notification, enter "friend@example.com"
2. Save

**Expected:** Saves successfully. Confirmation page shows "eGift Notification"
with the email address.

### TC-GIFT-029: Invalid email validation
1. Enable notification, enter "not-an-email"
2. Click Save

**Expected:** Validation error: "Please enter a valid email address". Save blocked.
Modal stays open.

### TC-GIFT-030: Empty email validation
1. Enable notification toggle but leave email field empty
2. Click Save

**Expected:** Validation error: "Email address is required". Save blocked.

### TC-GIFT-031: Disable notification after entering email
1. Enter an email, then toggle notification OFF
2. Save

**Expected:** Saves without email notification. `sendEmail: false` in data.
Confirmation page does not show eGift Notification section.

### TC-GIFT-032: Email not shown when toggle off
1. Save without enabling email notification

**Expected:** Confirmation page "Delivery and Gift Options" section does not show
an "eGift Notification" line at all (not shown as "No").

---

## 6. Order Summary — Gift Wrap Line

### TC-GIFT-033: Gift wrap line appears
1. Mark 2 items as gifts with wrap, save
2. Return to cart page

**Expected:** Order summary shows "Gift Wrap (2 Items)" line between Subtotal and
Shipping. Amount: "$19.00". Gift icon visible (Polished/Atelier modes).

### TC-GIFT-034: Gift wrap line disappears
1. Have gift wrap active (line visible)
2. Reopen modal, uncheck all wrap, save

**Expected:** Gift wrap line disappears from order summary. No "$0.00" line — the
line is hidden entirely when count is 0.

### TC-GIFT-035: Single item grammar
1. Wrap exactly 1 item

**Expected:** "Gift Wrap (1 Item)" — singular "Item", not "Items".

### TC-GIFT-036: Cost calculation accuracy
1. Wrap 5 items

**Expected:** "Gift Wrap (5 Items) $47.50" (5 x $9.50 = $47.50).

### TC-GIFT-037: Gift icon hidden in Current Design
1. Switch to Current Design mode
2. Have gift wrap active

**Expected:** Gift wrap line visible but without the Gift icon prefix (Current Design
hides decorative icons in summary, matching production PB).

### TC-GIFT-038: Patina copy override
1. Switch to an Atelier patina (e.g., Meadow)
2. Have gift wrap active

**Expected:** Gift wrap label uses patina-specific copy from `getPatinaCopy(DS,
'summary.giftWrap')` if defined, otherwise falls back to "Gift Wrap".

### TC-GIFT-039: DS token styling
1. Check gift wrap line in Polished mode
2. Switch to an Atelier patina

**Expected:** Line uses DS tokens for font size (`DS.text.summaryLabel`), amount
weight (`DS.text.summaryTotal`), and icon color (`DS.text.muted`). Visual style
matches other summary lines (Subtotal, Shipping, Tax).

### TC-GIFT-040: Disclaimer text accuracy
1. View order summary with NO gift wrap

**Expected:** Disclaimer reads "Total does not include gift wrap & tax. Final total
shown at checkout." When gift wrap IS active, the disclaimer is still accurate
because the final total still excludes tax.

---

## 7. Confirmation Page — Gift Display

### TC-GIFT-041: Gift wrap shows "Yes" with details
1. Complete checkout with 2 items wrapped
2. View confirmation page

**Expected:** "Delivery and Gift Options" section shows:
- **Gift Wrap:** Yes — 2 items ($19.00)

### TC-GIFT-042: Gift wrap shows "No"
1. Complete checkout with no gift wrap

**Expected:** **Gift Wrap:** No

### TC-GIFT-043: Gift message displayed in curly quotes
1. Complete checkout with message "Happy Birthday!"

**Expected:** **Gift Message:** displayed in italic with curly quotes:
\u201CHappy Birthday!\u201D

### TC-GIFT-044: Gift message shows "No" when empty
1. Complete checkout with no gift message

**Expected:** **Gift Message:** No

### TC-GIFT-045: eGift notification email shown
1. Complete checkout with email notification to "friend@example.com"

**Expected:** Additional line:
- **eGift Notification:** friend@example.com

### TC-GIFT-046: eGift notification hidden when not set
1. Complete checkout without email notification

**Expected:** No "eGift Notification" line in the section. Clean layout without
a "No" placeholder.

### TC-GIFT-047: Gift wrap in order totals — line item
1. Complete checkout with 3 items wrapped

**Expected:** Order totals section shows "Gift Wrap (3 Items) $28.50" line between
Protection Plans and Charitable Donation (or between Shipping and Tax if no
protection/donation).

### TC-GIFT-048: Gift wrap in order totals — taxable
1. Complete checkout with 2 items wrapped ($19.00 wrap total)
2. Note the tax amount

**Expected:** Tax calculated on: subtotal + shipping + protection + **gift wrap**.
Gift wrap is included in the taxable base (California taxes gift wrap).

### TC-GIFT-049: Gift wrap in order total — grand total
1. Complete checkout with wrap

**Expected:** Order grand total includes gift wrap cost. Manual calculation:
subtotal + shipping + protection + gift wrap + tax + donations = total.

### TC-GIFT-050: Single item grammar on confirmation
1. Complete checkout with 1 item wrapped

**Expected:** "Gift Wrap (1 Item)" — singular. Both in the Delivery section
("Yes — 1 item ($9.50)") and the totals section ("Gift Wrap (1 Item)").

---

## 8. Checkout Page Surface

### TC-GIFT-051: Button mode — no gifts marked
1. Proceed to checkout with no items marked as gifts

**Expected:** Button reads "Add Gift Options" (no count badge).

### TC-GIFT-052: Button mode — gifts marked
1. Mark 2 items as gifts in the modal, save
2. Return to checkout

**Expected:** Button reads "Gift Options \u00B7 2 items".

### TC-GIFT-053: Card mode display
1. Set `giftOptionsDisplay: 'card'`
2. Proceed to checkout

**Expected:** Gift options surface appears as a card in the Delivery & Gift Options
section instead of an outlined button above it.

### TC-GIFT-054: Hidden in swatch checkout
1. Load a cart with only free swatches
2. Proceed to checkout

**Expected:** No gift options button or card visible. Swatch checkout is streamlined.

### TC-GIFT-055: Button opens modal
1. Click "Add Gift Options" button on checkout

**Expected:** Gift Options Modal opens with correct item list and any previously
saved state.

### TC-GIFT-056: Card mode opens modal
1. In card mode, click the gift options card

**Expected:** Same modal opens.

---

## 9. Data Flow & Persistence

### TC-GIFT-057: Data persists across modal open/close
1. Open modal, mark items, add wrap, write message, save
2. Reopen modal

**Expected:** All selections restored: gift toggles, wrap toggles, message text,
email settings.

### TC-GIFT-058: Data persists across page navigation
1. On cart page, mark items as gifts
2. Proceed to checkout
3. Return to cart

**Expected:** Gift indicators still checked on cart items.

### TC-GIFT-059: OrderData snapshot includes giftData
1. Complete checkout (Place Order)
2. View confirmation page

**Expected:** All gift data visible on confirmation. `orderData.giftData` contains
the saved message, email, and wrap selections.

### TC-GIFT-060: Dev API goToConfirmation includes giftData
1. Set up gift data (mark items, save modal)
2. Run `window.__PATINA.goToConfirmation()`

**Expected:** Confirmation page shows gift data from the dev API path. Both
code paths (regular checkout and dev API) include giftData in the snapshot.

### TC-GIFT-061: Gift data resets on page reload
1. Mark items as gifts, save gift options
2. Reload the page (F5)

**Expected:** Gift data cleared. `giftData` resets to empty default state.
Cart items' `isGift` attributes may also reset depending on cart persistence.

### TC-GIFT-062: Wrap count propagation
1. Mark 3 items with wrap, save
2. Check cart order summary

**Expected:** `giftWrapCount` prop reaches CartOrderSummary. Gift wrap line shows
"3 Items". Prop chain: App.jsx → CartPage → CartOrderSummary.

---

## 10. Dark Mode

### TC-GIFT-063: Modal in Polished dark mode
1. Enable Polished mode, toggle dark mode (Ctrl+Shift+M)
2. Open Gift Options Modal

**Expected:** Modal has dark card surface, light text, adapted borders. Product
thumbnails visible. Checkboxes readable with brand color accent.

### TC-GIFT-064: Modal in always-dark patina
1. Switch to Neon or Shadows (isDarkFirst patinas)
2. Open Gift Options Modal

**Expected:** Dark surfaces, light text, patina font family applied. No white
backgrounds or dark-on-dark text.

### TC-GIFT-065: Order summary in dark mode
1. Enable dark mode with gift wrap active

**Expected:** Gift wrap line item matches other summary lines: light text on dark
surface. Amount and label both readable.

### TC-GIFT-066: Confirmation page in dark mode
1. Complete checkout in dark mode
2. View confirmation

**Expected:** Gift section text is light on dark surface. Curly-quoted message
readable. eGift email line readable.

### TC-GIFT-067: Gift wrap totals line in dark mode
1. Dark mode confirmation with gift wrap

**Expected:** "Gift Wrap (X Items)" in totals section uses light text. Gift icon
visible. Amount formatted correctly.

### TC-GIFT-068: Cart row checkbox in dark mode
1. Dark mode cart page
2. Check "Send as a gift"

**Expected:** Checkbox visible with brand color fill. Label text readable on
dark surface.

---

## 11. Patina Copy Integration

### TC-GIFT-069: Galleria patina — modal overrides
1. Switch to Galleria
2. Open Gift Options Modal

**Expected:** Galleria-specific heading component, button, and section label
render instead of defaults. Layout matches Galleria aesthetic.

### TC-GIFT-070: Atelier patina — modal heading
1. Switch to Meadow (or any patina with custom gift copy)
2. Open Gift Options Modal

**Expected:** Heading uses `getPatinaCopy(DS, 'modal.gift.heading')`. Font family
and casing match the patina's tone style.

### TC-GIFT-071: Atelier patina — order summary label
1. Switch to an Atelier patina
2. Have gift wrap active on cart

**Expected:** Gift wrap label in summary uses patina copy if defined.

### TC-GIFT-072: Copy falls back to defaults
1. Switch to a patina without custom gift copy keys

**Expected:** Labels fall back to defaults: "Gift Options", "Gift Wrap", etc.
No empty strings or undefined text.

### TC-GIFT-073: Text casing applied
1. Switch to a patina with uppercase casing (e.g., Wasteland)
2. Open Gift Options Modal

**Expected:** Modal heading renders in uppercase per the patina's `casing` setting.

### TC-GIFT-074: Font family applied
1. Switch to Broadsheet (Cinzel serif) or Mainframe (IBM Plex Mono)
2. Open Gift Options Modal

**Expected:** Modal text uses the patina's font family, not system defaults.

---

## 12. Edge Cases

### TC-GIFT-075: All items ineligible
1. Load a cart with only gift cards (use Cart Builder)
2. Open Gift Options Modal

**Expected:** No eligible items shown. Modal displays a note that all items are
ineligible (gift cards). Save/confirm still accessible (saves empty gift state).

### TC-GIFT-076: Mixed eligible and ineligible
1. Load a cart with a sofa (White Glove) + a candle (parcel) + a gift card
2. Open Gift Options Modal

**Expected:** Only the candle appears as eligible. Footer notes both "furniture
delivery" and "gift cards" as ineligible reasons. Sofa and gift card excluded.

### TC-GIFT-077: Empty cart
1. Clear all cart items
2. Try to open Gift Options Modal (via checkout — but checkout requires items)

**Expected:** Cannot reach checkout with empty cart. Gift Options inaccessible.
No crash if somehow triggered with zero items.

### TC-GIFT-078: Large cart (20+ items)
1. Load multiple presets to build a 20+ item cart
2. Open Gift Options Modal

**Expected:** Modal scrolls vertically for all eligible items. Footer summary
stays fixed at bottom. Performance acceptable (no lag on toggle).

### TC-GIFT-079: Registry items + gift wrap
1. Enable `registryDisplay: 'badge'`
2. Load a cart with registry items
3. Mark registry items as gifts and add wrap

**Expected:** Registry badge and gift indicator coexist. Both features work
independently. Gift wrap cost calculated correctly.

### TC-GIFT-080: Gift wrap survives quantity change
1. Mark an item as a gift with wrap
2. Change the item's quantity in the cart

**Expected:** Gift wrap selection persists (keyed by item identifier, not quantity).
Wrap cost in summary still shows per-item count (wrap is per-item, not per-unit).

---

## Related Documentation

| Doc | Covers |
|-----|--------|
| [Gifting Experience — Requirements](REQUIREMENTS.md) | 40 requirements for this feature |
| [Gift Card Quick Add — UAT](../gift-card-quick-add/UAT.md) | Gift card widget and GiftCardModal test cases |
| [Gift Giver Experience — UAT](../gift-giver-experience/UAT.md) | Occasion-aware registry shopping test cases |
| [Promo & Gift Card Redesign](../promo-gift-card-redesign/REQUIREMENTS.md) | Gift card payment section in checkout |
