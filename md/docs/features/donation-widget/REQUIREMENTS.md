# Donation Widget — Requirements

> Feature: Brand-specific charitable donation widget on the cart page
> Source: `src/components/cart-page/CartPage.jsx`, `src/data/charities.jsx`

---

## Description

The Donation Widget lets customers add a charitable donation to their order during
checkout. Each WSI brand partners with a specific charity that aligns with its identity
(e.g., Pottery Barn with Habitat for Humanity, Williams Sonoma with No Kid Hungry,
West Elm with One Tree Planted). The widget renders as a banner with the charity name,
tagline, description, and preset donation amount buttons ($1, $5, $10, $25, $100).

Donations are converted into real cart line items via `useCart.addItem()` and appear in
the order summary as a separate "Charitable Donation" line. They are not taxed and are
excluded from the product subtotal count.

---

## Requirements

### Widget Display

1. The donation widget is controlled by the `donationWidget` toggle (default off).
2. When enabled, the widget renders at the location specified by `donationPlacement`: center (inline in cart), sidebar (in order summary), or checkout (on checkout page).
3. The widget shows the brand-specific charity: name, tagline, and description from `charities.jsx`.
4. An SVG logo for each charity renders in the widget's image area (150x150px container).
5. Five preset donation amounts are displayed: $1, $5, $10, $25, $100.

### Brand-Charity Mapping

6. Each of the 9 brands maps to a specific charity:
   - Pottery Barn: Habitat for Humanity
   - Williams Sonoma: No Kid Hungry
   - West Elm: One Tree Planted
   - PB Kids: St. Jude Children's Research Hospital
   - PB Teen: DoSomething.org
   - Mark and Graham: Dress for Success
   - Rejuvenation: Rebuilding Together
   - Green Row: World Wildlife Fund
   - Dormify: Thrive Scholars
7. If a brand has no charity defined, the widget falls back to Habitat for Humanity.
8. Switching brands updates the charity name, description, tagline, and logo.

### Cart Integration

9. Selecting a donation amount creates a cart item with `itemTypeId: 'donation'`.
10. The donation item appears in the cart with a Heart icon (not a product photo) and "Tax Deductible" note.
11. Donations appear in the "Digital" delivery group.
12. Quantity controls are hidden for donation items (`skipQuantity: true`).
13. Protection plans are suppressed for donation items (`skipProtection: true`).
14. Removing the donation uses the standard cart removal flow with undo notification.

### Order Summary

15. Donations appear as a separate "Charitable Donation" line below savings in the order summary.
16. Donations are excluded from the product subtotal item count.
17. Donations are included in the grand total but not taxed.

### Thank You Message

18. When a donation is in the cart, a thank-you message appears at the `donationPlacement` location.
19. The message includes the donation amount and adapts to the active patina via `getPatinaCopy(DS, 'cart.donationThank')`.

---

## Setting Keys

| Key | Type | Default | Options | Description |
|-----|------|---------|---------|-------------|
| `donationWidget` | boolean | `false` | — | Enable the donation widget |
| `donationPlacement` | string | `'center'` | `'center'`, `'sidebar'`, `'checkout'` | Where the donation widget renders |

---

## Copy Keys

| Key | Usage |
|-----|-------|
| `cart.donationThank` | Thank-you message after donation is added. Supports `{amount}` placeholder. |

---

## Screen IDs

No dedicated screen ID for the donation widget. It renders within the cart page (`PAGE-CART`).

---

## Dark Mode Notes

- Charity logo SVGs use neutral colors that work on both light and dark backgrounds.
- The donation banner and thank-you message inherit the active patina's dark mode palette.
- Amount buttons adapt border and background colors for dark surfaces.

---

## Mobile Notes

- Donation amount buttons wrap to two rows on narrow viewports.
- The charity description may truncate or wrap but should never overflow.
- Placement modes all render cleanly on 375px.

---

## Technical Notes

- `getCharity(brandId)` in `charities.jsx` returns the charity object for a brand, falling back to `pottery-barn`.
- `CharityLogoSVG({ brandId })` renders the charity's SVG logo as a React component.
- Donations are created via `handleAddDonation()` in App.jsx, which calls `useCart.addItem()` with the `donation` item type.
- `calculateCartTotals()` in `pricing.js` separates donations: no discounts/surcharges applied, not counted in product item count, included in grand total but not taxed. Returns a `donationTotal` field.
- The `donation` item type in `itemTypes.js` has `isDonation: true`, `isPhysical: false`, `isFree: false`, `skipQuantity: true`, `skipProtection: true`.
