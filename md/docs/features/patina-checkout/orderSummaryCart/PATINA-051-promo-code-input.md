# PATINA-051: Promo Code Input


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-051 |
| **Title** | Promo code input with validation and success/error states |
| **Epic / Theme** | Order Summary (Cart) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Status: Implemented

## Description

Expandable promo code input in the order summary: "Have a promo code?" toggle expands
to show text input + Apply button. Shows success pill with code/label/discount/remove
button, or error message for invalid codes. State shared between cart and checkout pages.

### Dark Mode
Promo toggle link and Apply button use `adaptedBrandColor` / `adaptedCtaColor` for dark
mode visibility. Success pill background uses brand tint with alpha channel.

### Source Requirements
- REQ-SUMMARY-005: Promo code inline input with success and error states
- REQ-PROMO-001: One customer-entered promo code per order
- REQ-PROMO-005: Applied promo shows as success pill
- REQ-PROMO-006: Invalid code shows inline error

## Acceptance Criteria

- [x] Collapsible "Have a promo code?" toggle with ChevronDown/ChevronUp icons
- [x] Text input + "Apply" button (brand-colored CTA)
- [x] Enter key submits promo code
- [x] Success: pill with code, discount label, amount, X to remove
- [x] Free shipping promos show "Free Shipping" badge in success pill
- [x] Error: inline error message for invalid codes
- [x] One promo code per order (pill replaces input after successful apply)
- [x] Promo state shared between cart and checkout pages
- [x] Auto-expands when a promo is already applied (restored from session)
- [x] Today mode: "*Exclusions apply. Learn more." popover with promo-specific exclusion list
- [x] Hint text shows available codes: SAVE10, SAVE20, WELCOME15, SHIP4FREE, TAKE25, VIP50
- [x] Dark mode: adapted brand colors for toggle, Apply button, and success pill

## Dependencies

- [PATINA-050](../orderSummaryCart/PATINA-050-order-summary-sidebar.md) — Order summary sidebar
- [PATINA-091](../promoCodesGiftCards/PATINA-091-promo-code-engine.md) — Promo code engine

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |
| `summary.promoPlaceholder` | summary |
| `summary.promoLabel` | summary |
| `summary.checkoutCta` | summary |
| `summary.freeShipping` | summary |
| `summary.regularPrice` | summary |
| `summary.yourSavings` | summary |
| `summary.shippingProcessing` | summary |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- CartOrderSummary computes `adaptedBrandColor`, `adaptedCtaColor`, and `adaptedCtaTextColor` via `getDarkBrandColor()` for dark mode.
- Promo tile uses `isDark` conditional: dark backgrounds (#2e2a27) with warm borders (#3a3533) in dark mode.
- Apple Pay / PayPal buttons invert via `filter: invert(1)` in dark mode to show light logos on dark surfaces.
- Shipping icon color uses `isDark ? DS?.darkColors?.brandUi : brand?.uiColor` for brand-aware adaptation.

## Mobile Notes

- Sidebar order summary is sticky on desktop but `position: static !important` on mobile via container query.
- Padding reduces from `p-6`/`p-7` to `p-4` on mobile for tighter spacing.
- Promo code input and Apply button stack vertically on mobile; side-by-side on desktop.
- Gift card tabs use `flex-wrap` on mobile to allow labels to wrap onto second line.

