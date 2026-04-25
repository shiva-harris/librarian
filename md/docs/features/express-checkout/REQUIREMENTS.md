# Express Checkout — Requirements

> Feature: Apple Pay + PayPal Third-Party Payment Buttons
> Status: Implemented (v0.9.99+)
> Source tickets: PATINA-052, PATINA-077, PATINA-078

---

## Description

Apple Pay and PayPal buttons appear as express checkout options in the order summary
sidebar. On the cart page they are always visible below the primary CHECKOUT CTA. On
the checkout page they are gated by the `expressCheckout` setting. These are visual
representations only in the Patina environment — no native Apple Pay sheet or PayPal
authorization flow is implemented. The buttons demonstrate correct placement, branding,
and dark mode adaptation per each provider's brand guidelines.

---

## Requirements

1. **REQ-EXPRESS-001** — Apple Pay button renders with the official SVG logo from
   `public/images/apple-pay-button.svg`. Black background in light mode, white
   background with inverted SVG in dark mode.
2. **REQ-EXPRESS-002** — PayPal button renders with official branding: yellow (#FFC439)
   background in both light and dark modes (PayPal brand guidelines prohibit background
   color changes). Text reads "PayPal Checkout."
3. **REQ-EXPRESS-003** — Both buttons appear below the "CHECKOUT" CTA in the cart order
   summary sidebar. They are always visible on the cart page (not gated by a setting).
4. **REQ-EXPRESS-004** — On the checkout page, both buttons are gated by the
   `expressCheckout` setting (default: `false`). When `expressCheckout = false`, neither
   button renders on checkout.
5. **REQ-EXPRESS-005** — Both buttons have hover opacity transitions for interactive
   feedback.
6. **REQ-EXPRESS-006** — Apple Pay: dark mode inverts the SVG via `filter: invert(1)`
   to show the light Apple logo on the dark background variant.
7. **REQ-EXPRESS-007** — PayPal: border adapts per mode — dark mode uses `#FFC439`
   border, light mode uses `#d1d5db`.
8. **REQ-EXPRESS-008** — Buttons are non-functional in the Patina simulation. Clicking
   either button does not trigger a payment flow or redirect.
9. **REQ-EXPRESS-009** — Apple Pay also appears as a tab option in the Today payment
   type tabs and as an option in the PaymentMethodModal.
10. **REQ-EXPRESS-010** — PayPal also appears as a tab option in the Today payment type
    tabs and as an option in the PaymentMethodModal.
11. **REQ-EXPRESS-011** — Affirm logo appears alongside Apple Pay and PayPal in the
    payment section header (Patina mode). On Today, Affirm is a separate tab.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `expressCheckout` | boolean | `false` | Show Apple Pay and PayPal buttons in the checkout order summary sidebar. Always visible on cart page regardless of this setting. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. |

---

## Copy Keys

| Key | Context |
|-----|---------|
| `summary.heading` | Order summary section heading |
| `summary.checkoutCta` | Primary checkout CTA text |
| `summary.subtotal` | Subtotal label |
| `summary.total` | Estimated total label |

---

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Shopping cart with items (buttons always visible) |
| `CHECKOUT-DEFAULT` | Standard checkout page (buttons gated by `expressCheckout`) |
| `MODAL-PAY-DEFAULT` | Payment method modal (Apple Pay / PayPal options) |

---

## Dark Mode Notes

- Apple Pay button switches to white background with `filter: invert(1)` on the SVG
  logo in dark mode.
- PayPal button stays yellow (#FFC439) in both modes — PayPal brand guidelines require
  this.
- Button borders adapt: PayPal gets `#FFC439` border in dark mode, `#d1d5db` in light.
- `CartOrderSummary` computes `adaptedBrandColor`, `adaptedCtaColor` via
  `getDarkBrandColor()` for surrounding context.

---

## Mobile Notes

- Buttons stack vertically below the CHECKOUT CTA on mobile.
- Order summary sidebar is `position: static` on mobile (not sticky), so buttons scroll
  with content.
- Button padding and sizing remain unchanged on mobile — full-width within the sidebar
  container.
- PayPal text label remains on a single line at 375px.

---

## Technical Notes

- **Apple Pay SVG:** `public/images/apple-pay-button.svg` (officially sourced).
- **PayPal SVG:** `public/images/paypal.svg` for the modal; text-based button in sidebar.
- **Affirm SVG:** `public/images/affirm.svg` for header logo display.
- **Today mode:** Apple Pay, PayPal, and Affirm render as separate payment type tabs
  with redirect placeholder text ("You'll be redirected to...").
- **Patina mode:** Logos appear in the payment section header row; sidebar buttons are
  controlled by `expressCheckout`.
- **Key source files:**
  - `src/components/cart-page/CartOrderSummary.jsx` — express checkout buttons
  - `src/components/checkout/CheckoutPage.jsx` — payment section logos + checkout sidebar
  - `src/components/checkout/PaymentMethodModal.jsx` — modal payment options
