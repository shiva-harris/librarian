# Affirm BNPL — Requirements

> Feature: Affirm Buy Now Pay Later Integration
> Status: Partial (logo/button only, no SDK integration)
> Source tickets: PATINA-079

---

## Description

Affirm appears as a Buy Now Pay Later payment option in Patina. The current
implementation is visual only — the Affirm logo and button are displayed, but no
prequalification flow, application modal, or monthly payment estimation is integrated.
This is distinct from the $750+ financing choice (PATINA-080), which is a Key Rewards
Visa cardholder benefit — Affirm is a third-party BNPL provider available to any
shopper regardless of card.

---

## Requirements

1. **REQ-AFFIRM-001** — Affirm logo displayed in the payment section header in Patina
   mode alongside Apple Pay and PayPal logos.
2. **REQ-AFFIRM-002** — Affirm tab displayed in Today mode as a separate payment type
   tab, consistent with the Apple Pay and PayPal tab pattern.
3. **REQ-AFFIRM-003** — Affirm option available in PaymentMethodModal as a selectable
   payment method.
4. **REQ-AFFIRM-004** — Logo source: `public/images/affirm.svg`.
5. **REQ-AFFIRM-005** — No Affirm SDK integration, prequalification flow, or terms
   acceptance modal. The button/tab is a visual placeholder.
6. **REQ-AFFIRM-006** — No monthly payment estimate displayed (this would require Affirm
   API integration for real-time terms).
7. **REQ-AFFIRM-007** — Affirm is independent from the financing choice feature
   (`financingChoiceToggle`). The financing choice card is a CBCC cardholder benefit;
   Affirm is a third-party BNPL provider.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `financingChoiceToggle` | boolean | `true` | Controls the CBCC financing card, not Affirm. Affirm visibility is not independently toggleable. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. |

No dedicated toggle exists for Affirm. It appears whenever the payment section renders.

---

## Copy Keys

| Key | Context |
|-----|---------|
| `modal.payment.heading` | PaymentMethodModal title |
| `payment.bookHeading` | Payment section heading |

---

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page (Affirm logo in header) |
| `MODAL-PAY-DEFAULT` | Payment method modal (Affirm as option) |

---

## Dark Mode Notes

- Affirm logo SVG renders in its standard brand colors. No dark mode inversion or
  adaptation is applied — the Affirm brand colors have sufficient contrast on both
  light and dark surfaces.
- PaymentMethodModal dark mode styling applies to the surrounding tile, not the logo
  itself.

---

## Mobile Notes

- Affirm logo scales with the payment section header on mobile.
- In Today mode, the Affirm tab renders full-width in the payment tab bar.
- PaymentMethodModal renders full-screen on mobile with the Affirm option in the same
  scrollable list as other cards.

---

## Technical Notes

- **Logo:** `public/images/affirm.svg` displayed via `<img>` tag with `h-5` class.
- **Today mode:** Affirm renders as a tab with redirect placeholder text ("You'll be
  redirected to Affirm to complete your application").
- **Patina mode:** Logo appears in the payment section header row alongside Apple Pay
  and PayPal.
- **Not implemented:** Affirm prequalification modal, SDK integration, monthly payment
  estimates, application flow. These are out of scope for the simulation environment.
- **Key source files:**
  - `src/components/checkout/CheckoutPage.jsx` — Affirm logo in payment header
  - `src/components/checkout/PaymentMethodModal.jsx` — Affirm as modal option
