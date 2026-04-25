# DDA-002: Checkout Page (`pageName: "CHECKOUT: SINGLE_PAGE"`)

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | DDA-002 |
| **Title** | Checkout Page (`pageName: "CHECKOUT: SINGLE_PAGE"`) |
| **Epic / Theme** | Analytics & Instrumentation |
| **Priority** | P0 |
| **Status** | Done |

## Description

window.digitalData = { // Same structure but different values: page: { pageName: "CHECKOUT: SINGLE_PAGE", pageCategory: { primaryCategory: "checkout", categories: ["checkout"] }, attributes: { architecture: "mfe", checkoutType: "regular", expressActive: false, mobile: false, pwa: false, technology: "vue", }, }, cart: { attributes: { hasConveyableConsolidation: false, hasInHomeConsolidation: false, autoConsolidationEligibility: "Ineligible", upsAccessPointEligibility: "Ineligible", }, items: [{ sku: "1298455", porchInstallationService: false, primaryGroupId: "dream-recliner" }], subOrders: [{ address: {}, deliveryGroups: [...], eligibleServiceLevels: [...] }], }, // events, history, x_state, x_user same pattern as cart };

## Acceptance Criteria

- [ ] See REQUIREMENTS.md for acceptance criteria

## Setting Keys

No dedicated setting keys for this ticket.

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Dependencies

No direct dependencies identified.

## Screenshots

![Default](../screenshots/dda-002-checkout-page-pagename-checkout-single-page.png)
![Dark mode](../screenshots/dda-002-checkout-page-pagename-checkout-single-page-dark.png)
![Mobile](../screenshots/dda-002-checkout-page-pagename-checkout-single-page-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
