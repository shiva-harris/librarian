# PATINA-072: Contextual Phone Collection


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-072 |
| **Title** | Contextual phone collection (WG scheduling, SMS) |
| **Epic / Theme** | Shipping Address |
| **Priority** | P1 |
| **Status** | Done (v0.9.50+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Phone number collected contextually when needed (White Glove scheduling, SMS opt-in)
rather than as a required field on the address form. In Patina modes, phone is
NOT part of the address form. In Today mode, phone IS part of the address form
(matching production PB layout).

### Source Requirements
- REQ-ADDR-011: Phone collected contextually, not part of address form

## Acceptance Criteria

- [x] Today: phone field IS part of the address form (production PB layout)
- [x] Patina: phone NOT in address form — collected contextually
- [x] WG delivery section: phone field in brand-tinted scheduling banner with explanation
- [x] SMS notification: separate phone via `SMSSettingsPanel.jsx`
- [x] WG phone field clearly labeled with DS-mode-specific copy:
  - Patina: "We'll call to schedule your in-home delivery"
  - Today: "Phone required for delivery scheduling"
- [x] Phone format validation: `formatPhoneInput()` for (xxx) xxx-xxxx
- [x] WG phone validated before Place Order (error if missing for WG orders)

## Dark Mode

- WG scheduling banner adapts: brand-tinted in light, warm charcoal in dark.
- Phone icon uses `darkBrand.ui` color in dark mode.

## Font Scale

- Phone input and labels use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-067](../shippingAddress/PATINA-067-inline-address-form.md) — Address form
- [PATINA-037](../cartDisplay/PATINA-037-delivery-group-component.md) — Delivery groups

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.sms.heading` | modal |
| `modal.sms.orderNotifications` | modal |
| `modal.sms.deals` | modal |
| `checkout.heading` | checkout |
| `checkout.placeOrder` | checkout |
| `checkout.shippingHeading` | checkout |
| `checkout.paymentHeading` | checkout |
| `checkout.giftHeading` | checkout |
| `checkout.smsHeading` | checkout |
| `checkout.reviewHeading` | checkout |
| `checkout.legalPrefix` | checkout |
| `checkout.orderProtected` | checkout |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-SMS-DEFAULT` | SMS notification settings flyout |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- FloatingInput component uses `isDark` param to style borders and backgrounds: `isDark ? '#1e1b18' : 'white'`.
- Input fields get dark styling via CSS: `background-color: #1e1b18`, `border-color: #3a3533`, `color: #f5f0eb`.
- Placeholder text maps to warm muted tone: `.patina-dark input::placeholder { color: #7a726b }`.
- Error states use `isDark` conditional: amber borders (#d97706) in dark mode vs red (#dc2626) in light mode.

## Mobile Notes

- Address form stacks all fields vertically on mobile; desktop uses multi-column grid layout.
- City / State / ZIP row (normally `flex-[3]` / `flex-[3]` / `flex-[2]` side-by-side on desktop) stacks to full-width on mobile.
- Input field padding reduces from `p-4` (desktop) to `p-3` (mobile) for space efficiency.
- Address book modal renders full-screen on mobile with sheet-up animation; centered overlay on desktop.

## Technical Notes

- WG phone: `whiteGlovePhone` + `onWhiteGlovePhoneChange` props on CheckoutPage
- SMS phone: `smsPhone` + `onSmsPhoneChange` props on CheckoutPage
- WG phone validation in `handlePlaceOrderWithValidation()` — blocks order if < 10 digits
- Error banner copy adapts per DS mode (warm/current)
