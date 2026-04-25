# REQ-EXPRESS-003: Both buttons appear below the "CHECKOUT" CTA in the cart order

> Created: 2026-04-13 | Feature: Express Checkout

| Field | Value |
|-------|-------|
| **Ticket ID** | REQ-EXPRESS-003 |
| **Epic** | Payments & Billing |
| **Priority** | Medium (P2) |
| **Status** | Not Started |
| **Issue Type** | Story |

## Description

> Feature: Apple Pay + PayPal Third-Party Payment Buttons > Status: Implemented (v0.9.99+) > Source tickets: PATINA-052, PATINA-077, PATINA-078 --- Apple Pay and PayPal buttons appear as express checkout options in the order summary sidebar. On the cart page they are always visible below the primary CHECKOUT CTA. On the checkout page they are gated by the expressCheckout setting. These are visual representations only in the Patina environment — no native Apple Pay sheet or PayPal authorization flow is implemented. The buttons demonstrate correct placement, branding, and dark mode adaptation per each provider's brand guidelines. Requirements REQ-EXPRESS-001 — Apple Pay button renders with the official SVG logo from public/images/apple-pay-button.svg. Black background in light mode, white background with inverted SVG in dark mode. REQ-EXPRESS-002 — PayPal button renders with official branding: yellow (#FFC439) background in both light and dark modes (PayPal brand guidelines prohibit background color changes). Text reads "PayPal Checkout." REQ-EXPRESS-003 — Both buttons appear below the "CHECKOUT" CTA in the cart order summary sidebar. They are always visible on the cart page (not gated by a setting). REQ-EXPRESS-004 — On the checkout page, both buttons are gated by the expressCheckout setting (default: false). When expressCheckout = false, neither button renders on checkout. REQ-

## Acceptance Criteria

_See REQUIREMENTS.md §REQ-EXPRESS-003_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
