# Quick Add Gift Card — UAT Test Plan


> Created: 2026-03-25 | Last updated: 2026-03-29 | v1.0.7.5

Covers the Quick Add Gift Card widget on the cart page, the GiftCardModal
detail editor, and gift card behavior through checkout and confirmation.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `CartPage.jsx`, `CartOrderSummary.jsx`, `GiftCardModal.jsx`, `CartItemRow.jsx`
**Settings:** `giftCardWidget` (bool), `giftCardPlacement` (`center` | `sidebar`)

---

## Prerequisites

All tests assume:
- Cart has at least one non-gift-card item (use any Quick Start preset)
- `giftCardWidget` is **enabled** in Control Panel → Shopping Cart
- Default placement is **center** unless noted otherwise
- Brand: Pottery Barn (unless noted)

**Dev API shortcuts:**
```js
window.__PATINA.setSetting('giftCardWidget', true)
window.__PATINA.setSetting('giftCardPlacement', 'center') // or 'sidebar'
window.__PATINA.goTo('cart')
```

---

## 1. Widget Visibility

### TC-1.1: Widget appears when enabled
1. Enable `giftCardWidget` in Control Panel
2. Navigate to cart page with items

**Expected:** Gift card widget visible below delivery groups (center placement).
Shows card type tabs, denomination buttons, and brand-colored card preview.

![Widget center placement](screenshots/gc-01-widget-center.png)

### TC-1.2: Widget hidden when disabled
1. Disable `giftCardWidget` in Control Panel
2. Navigate to cart page

**Expected:** No gift card widget anywhere on the page.

### TC-1.3: Widget hidden on empty cart
1. Enable `giftCardWidget`
2. Navigate to cart with zero items

**Expected:** Empty cart landing page renders (Recently Viewed, Shop by Category).
No gift card widget visible — it only appears when the cart has items.

---

## 2. Placement

### TC-2.1: Center placement
1. Set `giftCardPlacement` to `center`
2. Navigate to cart with items

**Expected:** Widget renders in main content area, below the last delivery group.
Horizontal layout: card preview image on left, controls on right.

![Center placement](screenshots/gc-01-widget-center.png)

### TC-2.2: Sidebar placement
1. Set `giftCardPlacement` to `sidebar`
2. Navigate to cart with items

**Expected:** Widget renders in order summary sidebar, below the promo code section.
Compact vertical layout, no card preview image.

![Sidebar placement](screenshots/gc-02-widget-sidebar.png)

### TC-2.3: Placement change is immediate
1. Start with center placement, widget visible
2. Change to sidebar in Control Panel

**Expected:** Widget moves to sidebar without page reload.

---

## 3. Adding Physical Gift Cards

### TC-3.1: Add $25 physical gift card
1. Select "Gift Card" tab (default)
2. Click $25 button

**Expected:**
- Confirmation message: "$25 gift card added to cart" (visible ~2 seconds)
- New cart item appears: "{Brand} Gift Card" at $25.00
- Item shows GiftCardSVG image in brand color
- Item grouped under Standard delivery
- "Edit Gift Details" link visible below SKU (details are auto-populated for demo)

![Physical card added](screenshots/gc-03-physical-added.png)
![Physical card in cart](screenshots/gc-04-physical-in-cart.png)

### TC-3.2: Add $50 physical gift card
1. Select "Gift Card" tab
2. Click $50 button

**Expected:** New cart item "{Brand} Gift Card" at $50.00 added.

### TC-3.3: Add $100 physical gift card
1. Click $100 button

**Expected:** New cart item at $100.00 added.

### TC-3.4: Add $200 physical gift card
1. Click $200 button

**Expected:** New cart item at $200.00 added.

### TC-3.5: Multiple gift cards are additive
1. Click $50 three times

**Expected:** Three separate gift card items in cart, each at $50.00. Not one
item with qty 3 — each click creates a distinct cart item.

### TC-3.6: Physical gift card has quantity stepper
1. Add a physical gift card
2. Locate it in cart

**Expected:** Quantity +/- stepper is visible. User can increase quantity
(e.g., buy 3 of the same $50 card).

---

## 4. Adding eGift Cards

### TC-4.1: Add eGift card
1. Click "eGift Card" tab
2. Click $100 button

**Expected:**
- Confirmation: "$100 gift card added to cart"
- New cart item: "{Brand} eGift Card" at $100.00
- Item grouped under Digital delivery
- No delivery status bar (digital items skip it)

![eGift card in cart](screenshots/gc-05-egift-in-cart.png)

### TC-4.2: eGift card has no quantity stepper
1. Add an eGift card
2. Locate it in cart

**Expected:** No quantity +/- controls. eGift cards are always qty 1
(`skipQuantity: true`).

### TC-4.3: Tab selection is transient
1. Click "eGift Card" tab
2. Add a card
3. Reload the page

**Expected:** Tab resets to "Gift Card" (physical) on reload. Tab selection
is transient UI state, not persisted.

---

## 5. GiftCardModal — Physical Cards

### TC-5.1: Open modal from cart item
1. Add a physical gift card
2. Click "Edit Gift Details" link on the cart item (or "Add Gift Details" if no
 details have been set yet)

**Expected:** GiftCardModal opens with physical card fields:
To, From, Gift Message Line 1, Gift Message Line 2. The edit link is always
visible for both physical and eGift gift cards — not gated behind having
details already saved.

![Physical card modal](screenshots/gc-06-modal-physical.png)

### TC-5.2: All fields optional
1. Open modal for physical card
2. Click Save without entering anything

**Expected:** Modal saves successfully. No validation errors. All fields
are optional for physical cards.

### TC-5.3: Fill all fields
1. Open modal for physical card
2. Enter: To = "Mom", From = "Sarah", Line 1 = "Happy Birthday!", Line 2 = "Love you!"
3. Click Save

**Expected:** Modal closes. Cart item now shows gift card details:
To, From, and both message lines displayed in the details box.

![Physical card modal filled](screenshots/gc-07-modal-physical-filled.png)

### TC-5.4: Character limits
1. Open modal for physical card
2. Type more than 50 characters in any field

**Expected:** Live character counter shows "X/50". Input may be truncated or
counter turns red at limit.

### TC-5.5: Cross-brand redemption note
1. Open modal for physical card

**Expected:** Note visible: "Gift cards from any WSI brand are accepted
(Pottery Barn, Williams Sonoma, West Elm, and more)."

---

## 6. GiftCardModal — eGift Cards

### TC-6.1: Open modal from eGift cart item
1. Add an eGift card
2. Click "Edit Gift Details" link on the cart item

**Expected:** Modal opens with eGift fields: To, From, Recipient Email,
Gift Message, Delivery Date calendar.

![eGift card modal](screenshots/gc-08-modal-egift.png)

### TC-6.2: Email required
1. Open eGift modal
2. Leave Recipient Email blank
3. Click Save

**Expected:** Red border on email field. Error message: email is required.
Modal does not close.

![eGift validation errors](screenshots/gc-09-modal-egift-validation.png)

### TC-6.3: Email validation
1. Open eGift modal
2. Enter "not-an-email" in Recipient Email
3. Click Save

**Expected:** Red border + error: invalid email format.

### TC-6.4: Delivery date required
1. Open eGift modal
2. Enter valid email but no delivery date
3. Click Save

**Expected:** Red border on calendar/date field. Error: delivery date is required.

### TC-6.5: Calendar navigation
1. Open eGift modal
2. Click forward arrow to navigate to next month
3. Click a date

**Expected:** Date highlighted in brand color. Selected date shows below calendar
formatted as "Month D, YYYY" (e.g., "January 15, 2026").

### TC-6.6: Past dates disabled
1. Open eGift modal
2. Look at calendar for current month

**Expected:** All dates before today are greyed out / not clickable.
Today is the earliest selectable date.

### TC-6.7: Maximum date (12 months out)
1. Open eGift modal
2. Navigate forward 12+ months

**Expected:** Dates beyond 12 months from today are disabled.
Cannot select a date more than 1 year out.

### TC-6.8: Today marked
1. Open eGift modal
2. Look at today's date in calendar

**Expected:** Today has a subtle border ring distinguishing it from other dates.

### TC-6.9: Fill all eGift fields
1. Open eGift modal
2. Enter: To = "Dad", From = "Alex", Email = "dad@example.com",
 Message = "Enjoy!", Date = any future date
3. Click Save

**Expected:** Modal closes. Cart item shows all details: To, From, Email,
Message, and "Deliver on: [date]".

### TC-6.10: Message character limit (250)
1. Open eGift modal
2. Type a long message in Gift Message

**Expected:** Live counter shows "X/250". Limit is 250 characters for eGift
(vs 50 per line for physical cards).

### TC-6.11: Error clears on input
1. Open eGift modal, click Save (triggers email error)
2. Start typing in the email field

**Expected:** Red border and error message clear as soon as user begins typing.

---

## 7. Brand Awareness

### TC-7.1: Widget uses brand color
1. Set brand to Pottery Barn
2. View gift card widget

**Expected:** Card preview, active tab highlight, and button hover states all
use PB brand color (#111827).

![Pottery Barn widget](screenshots/gc-10-brand-pottery-barn.png)

### TC-7.2: Brand switch updates widget
1. View widget with PB
2. Switch to West Elm

**Expected:** Card preview + colors update to WE palette (#212121). Product
name changes to "West Elm Gift Card" / "West Elm eGift Card".

### TC-7.3: All 8 brands render correctly
Test with: WS, PB, WE, PBK, PBT, MG, RJ, GR

**Expected:** Each brand shows its wordmark on the card preview SVG,
uses its brand color for accents, and names cards with the brand name.

![Williams Sonoma widget](screenshots/gc-10-brand-williams-sonoma.png)
![West Elm widget](screenshots/gc-10-brand-west-elm.png)

---

## 8. Dark Mode

### TC-8.1: Patina dark mode
1. Set styling mode to Patina
2. Toggle dark mode (Ctrl+Shift+M)
3. View gift card widget

**Expected:** Widget adapts — dark backgrounds (#242120), light text (#f5f0eb),
dark borders (#3a3530). Card preview legible on dark surface.

![Patina dark mode widget](screenshots/gc-11-dark-polished-widget.png)

### TC-8.2: GiftCardModal in dark mode
1. Dark mode enabled
2. Open GiftCardModal

**Expected:** Modal has dark background, light text, dark input fields.
Calendar date selection uses brand color. All text readable (WCAG AA).

![GiftCardModal in dark mode](screenshots/gc-12-dark-polished-modal.png)

### TC-8.3: Always-dark patinas
1. Switch to design mode (always dark)
2. View widget and open modal

**Expected:** Both render with dark palette. No white backgrounds or
light-mode artifacts.

![experimental design mode (always-dark) widget](screenshots/gc-13-dark-experimental design mode-widget.png)

---

## 9. design mode Copy

### TC-9.1: Copy keys override defaults
1. Switch to an design mode (e.g., design mode)
2. View gift card widget

**Expected:** Heading, description, tab labels, and confirmation message
use patina-specific copy from `copy resolver()`, not defaults.

![design mode patina copy](screenshots/gc-14-design exploration-design mode.png)

### TC-9.2: Verify 5 copy keys
Check these keys render patina-specific text (not the defaults listed):

| Key | Default (should NOT appear in design exploration) |
|-----|---------------------------------------|
| `giftCard.heading` | "Add a Gift Card" |
| `giftCard.description` | "The perfect gift for any occasion." |
| `giftCard.physical` | "Gift Card" |
| `giftCard.egift` | "eGift Card" |
| `giftCard.addedConfirm` | "${amount} gift card added to cart" |

### TC-9.3: Production modes show defaults
1. Switch to Today
2. View widget

**Expected:** Default English copy renders. `copy resolver()` returns null
for production modes, fallbacks display.

---

## 10. Checkout Flow

### TC-10.1: Physical gift card in checkout
1. Add a physical gift card with details filled
2. Proceed to checkout

**Expected:** Gift card appears in order review under Standard delivery group.
Details (To, From, Message) visible.

### TC-10.2: eGift card in checkout
1. Add an eGift card with all details filled
2. Proceed to checkout

**Expected:** eGift card appears under Digital delivery group. Shows recipient
email and scheduled delivery date.

### TC-10.3: Mixed cart (gift cards + regular items)
1. Load a Quick Start preset (e.g., "Kitchen Essentials")
2. Add one physical gift card and one eGift card
3. Proceed to checkout

**Expected:** Regular items in their delivery groups, physical gift card in
Standard group, eGift in Digital group. All render correctly with no layout breaks.

![Checkout with mixed gift cards](screenshots/gc-15-checkout-mixed.png)

---

## 11. Confirmation Page

### TC-11.1: Physical gift card on confirmation
1. Complete checkout with a physical gift card

**Expected:** Confirmation page shows gift card in Standard delivery group.
Details visible. Shipping estimate shown.

![Confirmation with gift cards](screenshots/gc-16-confirmation.png)

### TC-11.2: eGift card on confirmation
1. Complete checkout with an eGift card

**Expected:** Confirmation shows eGift under Digital delivery. Message:
"Will be delivered by email on [date]".

---

## 12. Protection Plans & Special Handling

### TC-12.1: No protection plan offered
1. Add a gift card (either type)

**Expected:** No Allstate protection plan checkbox or pricing appears.
Gift cards are `skipProtection: true`.

### TC-12.2: No monogramming offered
1. Add a gift card

**Expected:** No personalization/monogram option. Gift cards are
`monogramEligible: false`.

### TC-12.3: Physical gift card is gift-wrappable
1. Add a physical gift card
2. Check for gift wrap option

**Expected:** Gift wrap option is available (`giftWrapEligible: true`).

### TC-12.4: eGift card is NOT gift-wrappable
1. Add an eGift card

**Expected:** No gift wrap option (`giftWrapEligible: false` — digital item).

---

## 13. Mobile Responsiveness

### TC-13.1: Widget at 375px (center)
1. Set Device Preview to mobile (375px)
2. Enable widget, center placement

**Expected:** Widget stacks vertically. No horizontal overflow. Denomination
buttons wrap to fit. Card preview may be hidden or scaled.

![Mobile widget](screenshots/gc-17-mobile-widget.png)

### TC-13.2: Widget at 375px (sidebar)
1. Set Device Preview to mobile
2. Set sidebar placement

**Expected:** On mobile, sidebar collapses below main content. Widget
renders in collapsed sidebar area with no overflow.

### TC-13.3: GiftCardModal at 375px
1. Mobile viewport
2. Open GiftCardModal

**Expected:** Modal fills viewport width. Calendar is usable — dates are
tappable, month navigation works. No horizontal scroll.

![Mobile modal](screenshots/gc-18-mobile-modal.png)

---

## 14. Edge Cases

### TC-14.1: Add gift card to empty cart
1. Start with empty cart
2. Enable widget

**Expected:** Widget should not be visible on empty cart page (empty cart
shows the landing experience, not the cart layout).

### TC-14.2: Remove all non-gift-card items
1. Cart has regular items + gift card
2. Remove all regular items, leaving only gift card

**Expected:** Cart still renders with the gift card. Widget remains visible
(cart is not empty).

### TC-14.3: Save for Later a gift card
1. Add a gift card
2. Click "Save for Later"

**Expected:** Gift card moves to Saved for Later section. Can be moved back
to cart via "Move to Cart".

### TC-14.4: Order total updates
1. Note the order total
2. Add a $100 gift card

**Expected:** Order total increases by $100.00. Tax calculated appropriately
(gift cards may be tax-exempt depending on jurisdiction — verify behavior
matches the simulator's tax rules).

---

## 15. Control Panel Integration

### TC-15.1: Toggle in correct section
1. Open Control Panel

**Expected:** `Gift Card Widget` toggle appears in the Shopping Cart section.

![Control panel toggle](screenshots/gc-19-control-panel-toggle.png)

### TC-15.2: Placement setting conditional visibility
1. Disable `giftCardWidget`

**Expected:** Placement setting (center/sidebar) is hidden.

2. Enable `giftCardWidget`

**Expected:** Placement setting becomes visible.

### TC-15.3: Settings persist across page changes
1. Enable widget, set sidebar placement
2. Navigate to checkout, then back to cart

**Expected:** Widget still enabled, still in sidebar position.

---

## Related Documentation

| Doc | Covers |
|-----|--------|
| [Gift Card Quick Add — Requirements](REQUIREMENTS.md) | 13 requirements for this feature |
| [Gifting Experience — UAT](../gifting-experience/UAT.md) | Gift options modal, wrap, message, confirmation page tests |
| [Gift Giver Experience — UAT](../gift-giver-experience/UAT.md) | Occasion-aware registry shopping tests |
