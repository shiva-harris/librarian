# DDA-001: Cart Page (`pageName: "SHOPPING CART"`)

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

| Field | Value |
|-------|-------|
| **Ticket ID** | DDA-001 |
| **Title** | Cart Page (`pageName: "SHOPPING CART"`) |
| **Epic / Theme** | Analytics & Instrumentation |
| **Priority** | P0 |
| **Status** | Done |

## Description

window.digitalData = { events: [...],           // addComponent, updateLayer, elementInteraction, etc. history: [...],          // SPARC DataLayerRecorder component lifecycle entries page: { pageName: "SHOPPING CART", pageCategory: { primaryCategory: "shoppingcart" }, attributes: { architecture: "dp", cmCategoryId: "CHECKOUT", cmPageId: "SHOPPING CART", designChat: "salesforce", expressCheckout: false, expressEligible: false, pwa: false, shoppingCartPage: true, technology: "dp", }, hitDepth: 5, }, x_cart: { attributes: { itemCount: N }, orders: [{ orderType: "normal", items: [...] }], price: undefined, }, x_state: { market: "USA", countryCode: "USA", currencyCode: "USD" }, x_user: { profile: { authenticationStatus: "Anonymous" | "Authenticated", loyaltyTier: "non-member" | "silver" | "gold", designTradeMemberTier: "non-member" | "trade", }, }, type: "mixin", version: "0.1", };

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

![Default](../screenshots/dda-001-cart-page-pagename-shopping-cart.png)
![Dark mode](../screenshots/dda-001-cart-page-pagename-shopping-cart-dark.png)
![Mobile](../screenshots/dda-001-cart-page-pagename-shopping-cart-mobile.png)

## Dark Mode Notes

_To be documented during enrichment pass._

## Mobile Notes

_To be documented during enrichment pass._

## Technical Notes

See REQUIREMENTS.md for implementation details.
