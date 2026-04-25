# PATINA-067: Inline Address Form


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-067 |
| **Title** | Inline address form with state dropdown |
| **Epic / Theme** | Shipping Address |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Inline shipping address form for guest checkout with two name modes: single Full Name
field (Today default, matching production PB) or split First/Last Name
(Patina when `splitName` is true). Fields: name, street, apt/suite, city,
state dropdown (50 states + DC), ZIP.

### Source Requirements
- REQ-ADDR-001: Inline address form fields
- REQ-ADDR-012: Shipping estimate updates on address change

## Acceptance Criteria

- [x] Today: Full Name (single field) — production PB layout
- [x] Patina: respect `splitName` prop for First/Last split
- [x] Street address, Apt/Suite/Unit (optional), City, State dropdown, ZIP
- [x] State dropdown with all 50 states + DC
- [x] ZIP field: digits only, max 5 characters
- [x] Form adapts to DS mode: bottom-border in Today/Patina
- [x] All fields have proper labels and `aria-required`
- [x] Guest email shown read-only at top (Today) or as subtext Patina
- [x] Autocomplete mode: search bar first, expands to full form on focus
- [x] Today: phone field included in address form (production layout)
- [x] Patina: phone NOT in address form (collected contextually — see PATINA-072)
- [x] Apt field width: half-width (Today), 2/5 width Patina

## Dark Mode

- Form tokens (`DS.input.inline`, `DS.input.inlineLabel`) adapt via DS layer.
- Focus ring color: `brand.uiColor` 

## Font Scale

- All labels and inputs use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout
- [PATINA-021](../designSystem/PATINA-021-form-tokens.md) — Form tokens

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `splitName` | boolean | `false` | Full Name = single name field (WSI default). Split Name = separate First and Last name fields. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |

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

- Component: `InlineAddressForm.jsx` (extracted from CheckoutPage)
- Props: `address`, `onChange`, `mode` ('inline'|'autocomplete'), `DS`, `brand`, `guestEmail`, `splitName`
- Exports `US_STATES` array (used by InlinePaymentForm for billing address)
- Container width: no max-w in Today (full-width), `DS.input.inlineMaxWidth` in Patina
