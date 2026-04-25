# PATINA-032: Cart Sharing


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-032 |
| **Title** | Cart sharing (copy link + email) |
| **Epic / Theme** | Cart Operations |
| **Status** | **Done** — implemented in `ShareCartModal.jsx` (v0.9.98.4) |
| **Priority** | P2 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Enable customers to share their cart contents via a copy-to-clipboard link or email.
Two-tab modal with "Copy Link" and "Email" tabs.

### Source Requirements
- REQ-CART-011: Share Cart: copy link or email, creates independent cart copy

## Acceptance Criteria

- [x] "Share Cart" action available on the cart page
- [x] Two-tab modal: "Copy Link" and "Email" tabs (pill toggle)
- [x] Copy link to clipboard with "Copied!" confirmation (2-second feedback)
- [x] Email tab: recipient email (required, validated), sender email (optional), message (optional, 200 char max)
- [x] Simulated send with 1.2s delay and success confirmation ("Sent to {email}")
- [x] "Share with someone else" link to send again after success
- [x] URL generation: simple carts get SKU-list param; complex carts (personalized, gift, BOPIS) get a `cartId` param
- [x] Current deep link params (brand, mode, settings) are preserved in the share URL
- [x] Supports both standalone popup and flyout body render modes (`renderMode` prop)

## Dependencies

- [PATINA-026](../cartOperations/PATINA-026-cart-state-management.md) — Cart state management

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.share.heading` | modal |
| `modal.share.copyLink` | modal |
| `modal.share.sendEmail` | modal |
| `modal.share.linkDescription` | modal |
| `modal.share.copyButton` | modal |
| `modal.share.copied` | modal |
| `modal.share.recipientLabel` | modal |
| `modal.share.senderLabel` | modal |
| `modal.share.messageLabel` | modal |
| `modal.share.messagePlaceholder` | modal |
| `modal.share.sendButton` | modal |
| `modal.share.sentDescription` | modal |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-FILLED` | Shopping cart with items (Worst Case scenario) |
| `FLYOUT-STORE-PICKER` | BOPIS store selector flyout |
| `MODAL-SHARE-CART` | Share cart via link or email modal |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- CartPage passes `DS` and `isDark` to all child components (CartItemRow, DeliveryGroup, CartOrderSummary).
- Brand color adaptation happens inline: `isDark ? darkBrand?.ui : brand?.primaryColor` for buttons, icons, and borders.
- Dark mode flyouts use `DS.darkColors.surfaceBg` (#242120) background and `#3a3533` borders.
- Quantity stepper restyled in dark mode via `.patina-dark .qty-stepper` CSS rules (dark backgrounds, warm borders).

## Mobile Notes

- CartPage uses `useMobileLayout()` hook to detect mobile/tablet and conditionally adjust layout.
- Item list stacks vertically on mobile; order summary moves below items via `flex-col` and `order:` CSS.
- Flyout width is dynamic: `w-[90vw]` on mobile vs `w-[480px]` on desktop.
- `isMobileLayout` passed through prop chain to DeliveryGroup, CartItemRow, CartOrderSummary for JS-level layout decisions.

## Technical Notes

- Component: `ShareCartModal.jsx` in `src/components/cart-page/`
- Uses DS tokens for styling (buttons, inputs, modals)
- DS-mode-aware: Atelier modes may get `rounded-md`/`rounded-lg` on tabs and inputs; Patina/Today get sharp edges

## Dark Mode / Font Scale

- Modal inherits dark mode from DS tokens (`DS.modal.*`, `DS.button.*`, `DS.input.*`)
- `uiColor` used for tab active state background, copy/send button background, and accent colors
- Font sizes use relative units — fontScale applies automatically
