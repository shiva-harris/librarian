# B2B Tax Exemption — Requirements

> Created: 2026-03-29 | v1.0.7.7

## Description

B2B/trade accounts with valid resale certificates receive state-by-state tax exemption.
Tax exemption is not blanket — it applies only when shipping to a state where the
account's certificate is on file. Combines B2B account detection (tiered discounts) with
the tax exemption logic.

Consolidates PATINA-013 and PATINA-014.

## Requirements

### B2B Account Detection

1. **REQ-B2B-001**: B2B accounts detected by `@b2b.com` email domain on sign-in.
2. **REQ-B2B-002**: Three B2B tiers with discount rates:
   - Gold: 10% (`B2B_TIERS.gold.discount`)
   - Diamond: 15% (`B2B_TIERS.diamond.discount`)
   - Platinum: 20% (`B2B_TIERS.platinum.discount`)
3. **REQ-B2B-003**: Tier name is NEVER shown to the customer. Display reads "Business
   discount applied" or the percentage.
4. **REQ-B2B-004**: B2B discount applied as a separate line item in the order summary.
5. **REQ-B2B-005**: Protection plans stripped from all cart items on B2B sign-in.
6. **REQ-B2B-006**: Promo code field locked/hidden for B2B accounts (cannot stack).
7. **REQ-B2B-007**: B2B badge visible in the account section of checkout.

### Tax Exemption

8. **REQ-B2B-008**: Tax exemption applies when the shipping state matches a state in the
   account's `taxExemptStates` array with a valid resale certificate number on file.
9. **REQ-B2B-009**: Tax line shows "$0.00" with "(Tax Exempt)" label when exemption
   applies.
10. **REQ-B2B-010**: Non-exempt states (not in `taxExemptStates`) still show calculated
    tax at the normal rate.
11. **REQ-B2B-011**: Exemption status updates dynamically when the shipping address
    changes.
12. **REQ-B2B-012**: Exemption indicator visible in the checkout order summary.

## Test Accounts

| Email | Tier | Discount | Tax Exempt States |
|-------|------|----------|-------------------|
| `alex@b2b.com` | Gold | 10% | CA, NV |
| `morgan@b2b.com` | Diamond | 15% | CA, OR, WA |
| `jordan@b2b.com` | Platinum | 20% | CA, NY, TX, FL |
| `sam@b2b.com` | Gold | 10% | TX |

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode toggle. B2B badges and tax exempt labels adapt. |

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

- B2B discount badges and notification banners adapt to dark mode via CSS cascade.
- Tax exempt label uses dark mode muted text colors for subtlety.
- Error states use amber/orange (#d97706) on both light and dark backgrounds.

## Mobile Notes

- B2B badge and discount line render full-width in the mobile order summary.
- Tax exempt indicator stacks below the tax line on mobile.
- No horizontal overflow at 375px.

## Technical Notes

- B2B account data: `src/data/b2bAccounts.js`.
- `getB2BAccount(email)` looks up by email.
- `getTaxExemption(b2bAccount, state)` returns `{ exempt: true/false, certNumber }`
  based on the account's `taxExemptStates` array and `certNumbers` map.
- `B2B_TIERS` object defines discount rates per tier.
- B2B sign-in triggers protection plan strip and promo code lock in the sign-in handler
  in `App.jsx`.
- Checkout rendering: `src/components/checkout/CheckoutPage.jsx` conditionally shows the
  B2B discount line and tax exemption indicator.
