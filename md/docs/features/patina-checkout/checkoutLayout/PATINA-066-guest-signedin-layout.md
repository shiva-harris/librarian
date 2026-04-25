# PATINA-066: Guest vs Signed-In Layout Switching


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-066 |
| **Title** | Guest vs signed-in layout switching |
| **Epic / Theme** | Checkout Layout & Navigation |
| **Priority** | P0 |
| **Status** | Done (v0.9.30+) |
| **Story Points** | _To be estimated by engineering_ |

## Description

Checkout layout differs between guest and signed-in users. Guest sees inline forms;
signed-in sees selected address/payment cards with "Change" buttons that open modals.
Progressive disclosure: gift options, SMS, multi-ship appear only when relevant.

### Source Requirements
- REQ-CHKOUT-005: Guest vs signed-in layout
- REQ-CHKOUT-006: Progressive disclosure

## Acceptance Criteria

- [x] Guest: inline address and payment forms rendered directly (`useInlineForms` prop)
- [x] Signed-in: selected address/payment displayed as summary cards
- [x] Signed-in: "Change" buttons open address book/payment modals
- [x] Gift options section appears with gift item count badge
- [x] SMS settings panel available for eligible orders
- [x] Multi-ship link appears (especially in `holidayMode`)
- [x] Guest checkout gate: `CheckoutSignInGate` modal with social sign-in, email, and guest paths
- [x] Today mode: stepped accordion with DGO (Delivery Group Ordering)

## Dark Mode

- Inline forms (`InlineAddressForm`, `InlinePaymentForm`) inherit DS tokens which adapt
  to dark mode via `DS.input.inline`, `DS.input.inlineLabel`, etc.
- Action links (Change Address, Change Payment) use `DARK_LINK_COLOR` (#7db8d4) in dark mode.

## Font Scale

- All form labels and inputs use `rem` — scale with `brand.fontScale`.

## Dependencies

- [PATINA-063](../checkoutLayout/PATINA-063-checkout-two-column.md) — Checkout layout
- [PATINA-008](../identityAuth/PATINA-008-email-password-signin.md) — Sign-in

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `deliveryGroupStyle` | string | `"[spacing]"` | Toggle visual separation between delivery date groups. |
| `holidayMode` | boolean | `false` | Holiday urgency messaging with delivery cutoff deadlines and a hard last-date (e.g. Christmas). |
| `giftCardPlacement` | string | `center` | Where the gift card widget appears: Center (main cart body, below delivery groups) or Sidebar (below order summary promo tile). |
| `registryDisplay` | string | `off` | Visual treatment for registry items: Off (no indicator), Ribbon (corner bow in brand color), Grouped (delivery group style), or Card (subtle shading). |
| `cartSortOrder` | string | `added` | Item order within delivery groups: Added (chronological) or Delivery (soonest delivery first). |
| `shipmentConsolidation` | boolean | `false` | Delivery groups with overlapping windows (within 7 days) let customers choose: ship all together or ship individually as ready. |
| `addressEntryMode` | string | `inline` | How the guest checkout address form works: Inline (full form fields) or Autocomplete (search field that expands to editable form). |
| `splitName` | boolean | `false` | Full Name = single name field (WSI default). Split Name = separate First and Last name fields. |
| `giftOptionsDisplay` | string | `button` | How gift options appear on checkout: Button (inline outlined button) or Card (dedicated gifting card between delivery and payment). |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.gift.heading` | modal |
| `modal.gift.isGiftLabel` | modal |
| `modal.gift.wrapLabel` | modal |
| `modal.gift.messageLabel` | modal |
| `modal.addressBook.heading` | modal |
| `modal.addressBook.search` | modal |
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `modal.sms.heading` | modal |
| `modal.sms.orderNotifications` | modal |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Standard checkout page |
| `MODAL-ADDR-LIST` | Address book modal (100 addresses) |
| `MODAL-GIFT-ITEMS` | Gift options modal (message + wrap) |
| `MODAL-CHECKOUT-GATE` | Checkout sign-in gate: email entry |
| `FLYOUT-MULTISHIP` | Multi-ship per-item address assignment flyout |
| `FLYOUT-SMS-DEFAULT` | SMS notification settings flyout |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- CheckoutPage computes `adaptedBrandColor`, `adaptedCtaColor`, `adaptedLinkColor` via `getDarkBrandColor()` for all child components.
- Section cards use `DS.card.base` which remaps to dark backgrounds (#242120) in `.patina-dark` CSS.
- Progress step circles use `isDark` flag for dark mode colors (white borders on dark backgrounds).
- Alert/info boxes switch: `border-sky-700/60 bg-sky-950/30` (dark) vs `border-sky-200 bg-sky-50/30` (light).

## Mobile Notes

- Sidebar order summary moves below main content on mobile via `order:` CSS properties.
- Main content and sidebar both become `width: 100% !important` on mobile (vs `flex-1` / `300px` on desktop).
- Sidebar sticky positioning removed on mobile: `.checkout-sidebar-sticky { position: static !important }`.
- Section padding reduces from `p-6` to `p-4` on mobile throughout checkout.

## Technical Notes

- `useInlineForms` prop controls guest vs signed-in rendering
- `addressEntryMode` prop: `'inline'` (default) or `'autocomplete'` (search-first)
- `splitName` prop: controls First/Last vs Full Name field layout
- `guestEmail` prop: pre-populated from sign-in gate, shown read-only
