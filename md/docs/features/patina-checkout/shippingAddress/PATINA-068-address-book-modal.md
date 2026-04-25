# PATINA-068: Address Book Modal


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-068 |
| **Title** | Address book modal (100+ addresses, search, select) |
| **Epic / Theme** | Shipping Address |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Modal for signed-in users to select from 100+ saved addresses. Supports search by
name/city/state, row or tile layout modes, and recently used addresses at top.

### Source Requirements
- REQ-ADDR-002: Address book modal with 100+ addresses, search
- REQ-ADDR-003: Layout modes (rows or tiles)
- REQ-ADDR-005: Recently used at top

## Acceptance Criteria

- [x] Modal displays all saved addresses (100+)
- [x] Search by name, city, state, ZIP, phone
- [x] Row layout mode (compact list)
- [x] Layout toggle controlled by `addressLayout` setting
- [x] Recently used addresses surfaced at top (controlled by `showLastUsed` setting)
- [x] A-Z quick-navigation index (controlled by `showAlphaIndex` prop)
- [x] Selected address populates checkout and updates shipping rates
- [x] Registrant (virtual) entry pinned at position 0, immune to search/reorder
- [x] "Add New Address" button at top
- [x] "Ship to Multiple Addresses" link (opens MultiShipPanel)
- [x] Focus trap and Escape key dismiss (WCAG 2.1)

## Dark Mode

- `isDark` prop from DS drives dark-adapted styling.
- Link color switches to `#7db8d4` (warm sky) in dark mode.
- Modal container uses `DS.modal.container` which adapts.

## Font Scale

- All text uses `rem` — scales with `brand.fontScale`.

## Dependencies

- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) — Sign-in
- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `modalDisplay` | string | `flyout` | Popup shows modals centered on screen. Flyout slides panels in from the side. |
| `addressLayout` | string | `rows` | Rows: traditional address list. Tiles: visual card grid. |
| `showLastUsed` | boolean | `false` | Surface recently-shipped-to addresses at the top of the list. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.addressBook.heading` | modal |
| `modal.addressBook.search` | modal |
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `signIn.linkText` | signIn |
| `signIn.signedOut` | signIn |
| `signIn.signedIn` | signIn |
| `signIn.gateHeading` | signIn |
| `signIn.gateSubtext` | signIn |
| `address.bookHeading` | address |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `MODAL-ADDR-LIST` | Address book modal (100 addresses) |
| `FLYOUT-MULTISHIP` | Multi-ship per-item address assignment flyout |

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

- Component: `AddressBookModal.jsx`
- Address data: `src/data/addresses.js` with `generateRandomAddresses(100)`
- Props: `addresses`, `selectedId`, `onSelect`, `onClose`, `DS`, `addressLayout`, `showAlphaIndex`, `showLastUsed`, `onOpenMultiShip`
- Max dimensions: 700px wide, `calc(100vh - 32px)` height, max 900px
