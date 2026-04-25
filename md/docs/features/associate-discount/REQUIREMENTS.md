# Associate Discount — Requirements

> Created: 2026-03-29 | v1.0.7.7

## Description

WSI associates (employees) receive a tiered discount on all eligible items: 40% off
standard-priced merchandise, 20% off electrics (WS brand), and 20% off items already on
sale. The discount appears as a separate line item in the order summary and cannot stack
with promo codes. Some associates are eligible for Memphis Distribution Center pickup.

Consolidates PATINA-015.

## Requirements

1. **REQ-AD-001**: Associate accounts detected by `@wsi.com` email domain on sign-in.
2. **REQ-AD-002**: Three discount tiers based on item category:
   - Standard merchandise: 40% (`ASSOCIATE_DISCOUNT_RATES.standard`).
   - Electrics (WS only — stand mixer, blender, espresso machine, food processor): 20%
     (`ASSOCIATE_DISCOUNT_RATES.electrics`).
   - Sale/clearance items (any item where `salePrice < price`): 20%
     (`ASSOCIATE_DISCOUNT_RATES.saleItems`).
3. **REQ-AD-003**: Discount displayed as "Associate Discount" line in the order summary
   with the calculated total savings.
4. **REQ-AD-004**: Promo code field permanently set to "Associate Discount" and cannot be
   changed (no stacking).
5. **REQ-AD-005**: Discount calculated correctly across mixed carts (regular + sale +
   electrics items). Each item uses its applicable rate.
6. **REQ-AD-006**: `getAssociateDiscountRate(item)` determines the rate:
   - If `itemTypeId` is in `ELECTRICS_TYPES` set: 20%.
   - Else if item is on sale (`salePrice && salePrice < price`): 20%.
   - Else: 40%.
7. **REQ-AD-007**: Memphis DC Pickup: associates flagged `memphisDcEligible: true` can
   ship orders to the Memphis Distribution Center address for pickup.

## Test Accounts

| Email | Name | Employee ID | Store | Memphis DC |
|-------|------|-------------|-------|------------|
| `jamie@wsi.com` | Jamie Torres | WSI-44821 | WS Union Square | No |
| `casey@wsi.com` | Casey Liu | WSI-31290 | PB Corte Madera | No |
| `marcus@wsi.com` | Marcus Williams | WSI-58234 | Memphis DC | Yes |

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode toggle. Associate discount line adapts. |

## Copy Keys

| Key | Section |
|-----|---------|
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |

## Dark Mode Notes

- Associate discount line in the order summary adapts to dark mode text colors via CSS
  cascade.
- Associate badge/indicator uses warm accent colors suitable for dark surfaces.

## Mobile Notes

- Associate discount line renders full-width in the mobile order summary.
- No layout changes specific to associate mode.
- Memphis DC pickup address card follows standard address card mobile layout.

## Technical Notes

- Associate data: `src/data/associateAccounts.js`.
- `getAssociateAccount(email)` looks up by email (lowercase comparison).
- `getAssociateDiscountRate(item)` returns `0.20` or `0.40` based on item
  characteristics.
- `ELECTRICS_TYPES`: `standMixer`, `blender`, `espressoMachine`, `foodProcessor`.
- `ASSOCIATE_DISCOUNT_RATES`: `{ standard: 0.40, electrics: 0.20, saleItems: 0.20 }`.
- `MEMPHIS_DC_ADDRESS` exported for eligible associates' ship-to option.
- Discount calculation happens in `App.jsx`/`CheckoutPage.jsx` — iterates cart items,
  applies per-item rate, sums for the order-level discount line.
