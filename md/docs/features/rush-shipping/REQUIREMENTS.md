# Rush Shipping — Requirements

> Feature: rush-shipping | Source: PATINA-085, PATINA-126 | Status: Done (v0.9.99+)

## Description

Next-day rush shipping is an order-level upgrade that adds a $27.50 flat surcharge on top
of standard shipping. It is all-or-nothing: if any single item in the cart is ineligible,
the rush option disappears for the entire order. This matches real WSI behavior where
carrier contracts require all items in a shipment to use the same shipping speed.

The feature has two halves: the eligibility engine (PATINA-085) that determines whether
rush is available, and the surcharge calculation (PATINA-126) that adds the cost. Both
are controlled by the `rushShippingToggle` setting.

---

## Requirements

### Eligibility Engine

1. `getNextDayEligibility(items)` in `src/utils/eligibility.js` evaluates all cart items.
2. Returns `{ eligible: boolean, blockers: Array<{ name, reason }> }`.
3. Eligible only when `blockers.length === 0` — all-or-nothing at the order level.
4. Ineligible delivery group types (defined in `RUSH_INELIGIBLE_TYPES` Set):
   - `whiteGlove` — "White Glove items require scheduled delivery"
   - `doorstep` — "Doorstep delivery items use freight carriers"
   - `perishable` — "Perishable items ship on a set delivery schedule"
   - `digital` — "Digital items have no physical shipment"
   - `freeSwatch` — "Free swatches ship directly from the vendor"
   - `bopis` — "Store pickup items are picked up, not shipped"
   - `shipToStore` — "Ship-to-Store items use store transfer logistics"
   - `backorder` — "Backordered items are not currently in stock"
5. Only Ship to Home parcel items (`deliveryGroupType: 'shipToHome'`) are rush-eligible.
6. Donation items (`itemTypeId: 'donation'`) are skipped — they are not shippable and
   do not block rush eligibility.
7. Each blocker includes a human-readable `reason` string for UI messaging.

### Rush Shipping UI

8. When all items are eligible and `rushShippingToggle` is `true`, a shipping speed
   selector appears in the checkout shipping section.
9. Two options: Standard shipping and Next-Day Rush.
10. When any item is ineligible, the shipping speed section is hidden entirely (not
    disabled — removed from the DOM).
11. Rush auto-resets to standard via `useEffect` when eligibility changes (e.g., user
    adds an ineligible item to the cart).

### Surcharge Calculation

12. `NEXT_DAY_SURCHARGE = 27.50` — flat surcharge defined in `src/data/shippingRates.js`.
13. Surcharge is added on top of the standard shipping cost (not a replacement).
14. Applied only when `shippingSpeed === 'nextDay'` AND `rushEligibility.eligible`.
15. Shown as an amber sub-line in the order summary: "Includes +$27.50 next-day rush"
    with a Zap icon.
16. Included in `effectiveShippingWithRush` which feeds into the grand total.
17. Removed immediately when switching back to standard shipping.
18. Rush surcharge auto-reverts when eligibility is lost (cart change adds ineligible item).

### State Management

19. `shippingSpeed` state in App.jsx: `'standard'` | `'nextDay'`.
20. `rushEligibility` computed from cart items on every cart change.
21. `useEffect` watches eligibility and resets `shippingSpeed` to `'standard'` when
    eligibility becomes `false`.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `rushShippingToggle` | boolean | `true` | Show/hide the rush shipping option entirely |
| `darkMode` | boolean | `false` | Dark mode adaptation for shipping cards |

## Copy Keys

No patina-specific copy keys. Uses default English text for the shipping speed selector.
Atelier patinas inherit the standard labels.

## Screen IDs

The shipping speed selector renders inline within the checkout page. It inherits the
`CHECKOUT-DEFAULT` screen context. No dedicated screen ID.

---

## Dark Mode Notes

- Shipping method cards use `isDark` conditional: `#2e2a27` background with `#3a3533`
  borders in dark mode.
- Cost display inherits primary text color (`#f5f0eb` dark, `#1f2937` light).
- Amber rush surcharge text uses `text-amber-400` in dark mode vs `text-amber-600` in light.
- Shipping icon color adapts via `isDark ? DS.darkColors.brandUi : brand.uiColor`.

## Mobile Notes

- Shipping method cards stack vertically on mobile; side-by-side on desktop.
- Card padding reduces from `p-4` to `p-3` on mobile.
- Delivery time text wraps to 2-3 lines on mobile; single line on desktop.
- Cost and estimated delivery swap from side-by-side (desktop) to stacked (mobile).

## Technical Notes

- **Eligibility:** `getNextDayEligibility()` in `src/utils/eligibility.js`
- **Surcharge:** `NEXT_DAY_SURCHARGE` in `src/data/shippingRates.js`
- **State:** `shippingSpeed` in App.jsx, `rushEligibility` computed in CheckoutPage.jsx
- **Auto-reset:** `useEffect` in CheckoutPage watches `rushEligibility.eligible` and
  resets `shippingSpeed` to `'standard'` when it flips to `false`
- **Personalized items:** Mentioned in rate table docs as +2 days, but not modeled as
  rush blockers in the current implementation
