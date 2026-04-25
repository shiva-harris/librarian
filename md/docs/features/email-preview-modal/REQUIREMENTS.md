# Email Preview Modal — Requirements

> Feature: Branded order confirmation email mockup
> Source: `src/components/checkout/EmailPreviewModal.jsx`

---

## Description

The Email Preview Modal renders a styled "confirmation email" mockup after placing an
order. It frames the content as a real inbox experience — complete with a gray "inbox"
header bar showing From/To/Subject fields — to sell the illusion that this is what landed
in the customer's inbox.

No real email is sent. The modal is purely presentational, using order data from the
just-placed order to populate delivery groups, payment info, and item details. It is
brand-aware (logo, colors, font) and patina-aware (dark mode, tone, CTA color).

---

## Requirements

### Modal Structure

1. The modal renders as a centered overlay at `z-[9999]` with a semi-transparent backdrop.
2. Clicking the backdrop closes the modal.
3. The modal has a max width of 640px and max height of 90vh.
4. The modal structure has three layers: inbox framing bar, email meta bar, and email body.

### Inbox Framing Bar

5. A dark header bar (gray-700 light, #2e2a27 dark) with a Mail icon and heading text.
6. The heading uses patina copy (`modal.email.heading`) with fallback to "Here's what landed in your inbox."
7. A close button (X icon) on the right.

### Email Meta Bar

8. Shows From: `{brandName} <orders@{brandid}.com>`.
9. Shows To: the customer's email from `orderData.email`.
10. Shows Subject: "Your order has been placed — Order #{orderNumber}."

### Email Body

11. A brand-colored header banner with the brand name in uppercase, using the brand's logo font.
12. Order confirmation headline with order number and timestamp.
13. Delivery summary grouped by delivery type (Ship to Home, White Glove, Doorstep, BOPIS).
14. Each delivery group shows a delivery type icon (Truck, WhiteGlove, Package) and group label.
15. Items within each group show name, quantity, and price.
16. Shipping address section with the delivery address.
17. Payment information showing card type and last 4 digits.
18. A subtotal calculation at the bottom.
19. Brand-colored footer with a "Visit {brandName}" link and copyright.

### Patina Awareness

20. Font family inherits from the active patina's tone style via `getToneStyle(DS)`.
21. The accent color uses `getPatinaCtaColor(DS)` with fallback to `brand.uiColor`.
22. Dark mode adapts the inbox bar, meta bar, and email body backgrounds.

---

## Setting Keys

No dedicated setting key. The Email Preview Modal is triggered from the confirmation page
after placing an order. Its visibility depends on the "View Email" button on ConfirmationPage.

---

## Copy Keys

| Key | Usage |
|-----|-------|
| `modal.email.heading` | Inbox framing bar heading. Default: "Here's what landed in your inbox" |

---

## Screen IDs

| ID | Description |
|----|-------------|
| `MODAL-EMAIL-PREVIEW` | The email preview modal overlay |

---

## Dark Mode Notes

- Inbox framing bar: `bg-[#2e2a27]` instead of `bg-gray-700`.
- Email meta bar: `bg-[#242120]` with `border-[#3a3530]` and `text-gray-400`.
- Email body: `bg-[#1a1714]` instead of white.
- The brand-colored banner maintains its accent color in both light and dark mode.
- Text colors in the meta bar (From/To/Subject labels) need dark-mode overrides — currently hardcoded to `text-gray-800` which may fail on dark backgrounds.

---

## Mobile Notes

- The modal is constrained to `max-w-[640px]` with `mx-4` horizontal margin on mobile.
- The email body scrolls independently within the modal.
- Content stacks naturally on narrow viewports.

---

## Technical Notes

- `orderData` is passed from ConfirmationPage and contains: `orderNumber`, `email`, `items[]`, `address`, `payment`, `timestamp`.
- Payment resolution uses a `PAYMENT_LOOKUP` map built from `SAVED_CARDS` for signed-in users, or the guest payment object directly.
- Item grouping (`groupItems()`) assigns items to delivery types based on attributes: `whiteGlove`, `doorstep`, `bopis`, or `deliveryGroupType`, defaulting to `shipToHome`.
- Delivery type icons map through `ICON_MAP`: Truck, WhiteGlove (custom SVG), Package.
- The modal is lazy-loaded — only fetched when the email preview is triggered.
