# REQ-EXPRESS-006: Apple Pay: dark mode inverts the SVG via `filter: invert(1)`

> Created: 2026-04-13 | Feature: Express Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-EXPRESS-006 |
| **Epic** | Payments & Billing |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Apple Pay + PayPal Third-Party Payment Buttons > Status: Implemented (v0.9.99+) > Source tickets: PATINA-052, PATINA-077, PATINA-078 --- Apple Pay and PayPal buttons appear as express checkout options in the order summary sidebar. On the cart page they are always visible below the primary CHECKOUT CTA. On the checkout page they are gated by the expressCheckout setting. These are visual representations only in the Patina environment — no native Apple Pay sheet or PayPal authorization flow is implemented. The buttons demonstrate correct placement, branding, and dark mode adaptation per each provider's brand guidelines. Dark Mode Notes • Apple Pay button switches to white background with filter: invert(1) on the SVG logo in dark mode. • PayPal button stays yellow (#FFC439) in both modes — PayPal brand guidelines require this. • Button borders adapt: PayPal gets #FFC439 border in dark mode, #d1d5db in light. • CartOrderSummary computes adaptedBrandColor, adaptedCtaColor via getDarkBrandColor() for surrounding context. --- Requirements REQ-EXPRESS-001 — Apple Pay button renders with the official SVG logo from public/images/apple-pay-button.svg. Black background in light mode, white background with inverted SVG in dark mode. REQ-EXPRESS-002 — PayPal button renders with official branding: yellow (#FFC439) background in both light and dark modes (PayPal brand guidelines proh

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-EXPRESS-006_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
