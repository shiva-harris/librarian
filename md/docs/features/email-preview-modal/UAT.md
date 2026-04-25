# Email Preview Modal — UAT Test Cases

> Feature: Branded order confirmation email mockup
> Source: `src/components/checkout/EmailPreviewModal.jsx`

---

## Prerequisites

- Place an order to reach the Confirmation page
- Or use `window.__PATINA.goToConfirmation()` to jump directly with mock order data

---

## Test Cases

### 1. Opening and Closing

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | Open email preview | On confirmation page, click "View Email" (or equivalent trigger). | Email Preview modal opens centered on screen with semi-transparent backdrop. |
| 1.2 | Close via backdrop | Click the dark backdrop area outside the modal. | Modal closes. |
| 1.3 | Close via X button | Click the X button in the inbox framing bar. | Modal closes. |

### 2. Inbox Framing

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | Framing bar | Open the modal. | Dark header bar with Mail icon and heading: "Here's what landed in your inbox" (or patina copy). |
| 2.2 | From field | Inspect the meta bar. | Shows "From: {BrandName} <orders@{brandid}.com>" (e.g., "Pottery Barn <orders@potterybarn.com>"). |
| 2.3 | To field | Inspect the meta bar. | Shows "To: {customer email}" from the order data. |
| 2.4 | Subject field | Inspect the meta bar. | Shows "Subject: Your order has been placed — Order #{orderNumber}". |

### 3. Email Body Content

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | Brand header banner | Inspect the top of the email body. | Brand name in uppercase, brand color background, brand logo font. |
| 3.2 | Order confirmation line | Below the banner. | "Thank you for your order" with order number and date. |
| 3.3 | Delivery groups | Order has Ship to Home and White Glove items. | Items grouped by delivery type. Each group shows the correct icon (Truck, WhiteGlove) and label. |
| 3.4 | Item details | Inspect items in a delivery group. | Each item shows name, quantity, and formatted price. |
| 3.5 | Shipping address | Scroll to address section. | Delivery address from the order is displayed. |
| 3.6 | Payment info | Scroll to payment section. | Shows card type (Visa, Mastercard, etc.) and last 4 digits. |
| 3.7 | Subtotal | Bottom of the email body. | Shows calculated subtotal of all items. |

### 4. Brand Awareness

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | PB brand email | Place order with Pottery Barn. | Banner shows "POTTERY BARN" in PB logo font. Accent color is PB near-black. From field uses potterybarn.com. |
| 4.2 | WS brand email | Place order with Williams Sonoma. | Banner shows "WILLIAMS SONOMA" in WS font. Accent is WS red. From uses williamsonoma.com. |
| 4.3 | WE brand email | Place order with West Elm. | Banner shows "WEST ELM" with WE styling. |
| 4.4 | Brand switch | Switch brand, place new order. | Email reflects the new brand's colors, font, and name. |

### 5. Delivery Type Grouping

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | Ship to Home items | Order with parcel items only. | Single delivery group with Truck icon, "Ship to Home" label. |
| 5.2 | White Glove items | Order with furniture (WG). | White Glove group with WhiteGlove icon. |
| 5.3 | BOPIS items | Order with store pickup items. | BOPIS group with Package icon. |
| 5.4 | Mixed delivery types | Order with Ship to Home, White Glove, and Doorstep items. | Three separate delivery groups, each with correct icon and items. |

### 6. Payment Display

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 6.1 | Saved card payment | Signed-in order with saved Visa. | Payment section shows "Visa ending in {last4}." |
| 6.2 | Guest card payment | Guest checkout with entered card details. | Payment section shows the entered card type and last 4 digits. |
| 6.3 | Default fallback | No payment data in orderData. | Falls back to "Visa ending in 6839." |

### 7. Patina Awareness

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 7.1 | Patina font inheritance | Switch to Broadsheet patina (Cinzel serif). Open email preview. | Modal text uses Cinzel serif font from the patina's tone style. |
| 7.2 | Patina CTA color | Switch to an Atelier patina with a custom CTA color. | Brand banner uses the patina's CTA color instead of brand.uiColor. |
| 7.3 | Patina heading copy | Switch to a patina with `modal.email.heading` defined. | Inbox bar heading uses the patina-specific copy. |

### 8. Dark Mode

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 8.1 | Dark mode email | Enable dark mode, open email preview. | Inbox bar: #2e2a27. Meta bar: #242120. Email body: #1a1714. Text is light-colored and readable. |
| 8.2 | Brand banner in dark mode | Dark mode, inspect the brand banner. | Brand color banner is unchanged. White text on brand color is still readable. |

### 9. Mobile

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 9.1 | Modal on mobile | Open email preview at 375px viewport. | Modal fits within the viewport with mx-4 horizontal margins. Content scrolls vertically. |
| 9.2 | Scrollable body | Long email with many items on mobile. | Email body scrolls independently within the modal container. |

### 10. Edge Cases

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 10.1 | Single item order | Place a one-item order. | Email shows one delivery group with one item. No empty groups. |
| 10.2 | Large order (20+ items) | Place a large order. | All items appear in the email, grouped correctly. Modal scrolls to accommodate. |
| 10.3 | No email in orderData | Order data missing email field. | To field falls back to "customer@email.com." |
