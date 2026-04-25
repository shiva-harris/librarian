# REQ-EMPTY-001: "Your cart is empty" heading with brand-appropriate messaging.

> Created: 2026-04-13 | Feature: Empty Cart State

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-EMPTY-001 |
| **Epic** | Cart Operations |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

Empty Cart State > Source tickets: PATINA-059, PATINA-060, PATINA-061, PATINA-062 Requirements REQ-EMPTY-001 -- "Your cart is empty" heading with brand-appropriate messaging. Copy adapts per patina via copy resolver(DS, 'cart.emptyMessage'). REQ-EMPTY-002 -- "Start Shopping" / "Continue Shopping" CTA button linking to the brand's homepage (simulated). Copy key: cart.startShopping. REQ-EMPTY-003 -- Sign-in banner via SignInBanner component with sign-in and create-account options. Hidden when user is already signed in. REQ-EMPTY-004 -- "Shop by Category" grid via CategoryGrid component: - Categories are brand-specific, sourced from BRAND_CATEGORIES[brandId] in navigation.js. - Real category photos via CATEGORY_IMAGE_MAP in emptyCartData.js, mapped

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-EMPTY-001_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
