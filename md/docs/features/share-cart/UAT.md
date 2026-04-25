# UAT: Share Your Cart


> Feature: share-cart | Version: v1.0.7.9 | Created: 2026-03-29

Covers the Copy Link tab (URL encoding and cart reconstruction), the Email tab
(real email sending via Cloudflare Worker + Resend), cart metadata encoding,
presentation state in share URLs, and confirmation feedback.

**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)
**Components:** `ShareCartModal.jsx`, `urlParams.js`, `useCart.js`, `App.jsx`
**Worker:** `magic-link-worker/` (extended with `/send-share-cart` endpoint)

---

## Prerequisites

All tests assume:
- Cart has items (use any Quick Start preset, e.g., "Kitchen Essentials")
- Default brand: Pottery Barn unless noted
- Share Cart modal accessible via cart page (share icon or button)

**Dev API shortcuts:**
```js
window.__PATINA.goTo('cart')
```

---

## 1. Copy Link -- URL Generation

### TC-1.1: Copy link generates valid URL
**Steps:**
1. Load a cart with 3-5 items
2. Open the Share Cart modal
3. Select "Copy Link" tab
4. Click "Copy"

**Expected:**
- URL copied to clipboard
- "Copied!" toast appears for ~2 seconds
- URL contains `?cart=` parameter with encoded items
- URL is under 2,000 characters

### TC-1.2: URL encodes all items with quantities
**Steps:**
1. Load a cart with items at varying quantities (e.g., 1x sofa, 3x pillows)
2. Copy the share link
3. Inspect the URL

**Expected:**
- Each item encoded as `SKU:QTY` (e.g., `PB-12345:3`)
- Items with qty 1 may omit the `:1` suffix
- Multiple items comma-separated

### TC-1.3: URL preview shown before copying
**Steps:**
1. Open Share Cart modal, Copy Link tab

**Expected:** Truncated URL preview visible in a text field so the user can
verify what is being shared before copying.

### TC-1.4: Large cart URL stays under 2,000 characters
**Steps:**
1. Load a cart with 15+ items
2. Copy the share link
3. Check URL length

**Expected:** URL is under 2,000 characters. If the full cart encoding would
exceed the limit, items are truncated from the end until it fits.

---

## 2. Cart Reconstruction from URL

### TC-2.1: Opening shared URL reconstructs cart
**Steps:**
1. Copy a share link from a 5-item cart
2. Open the URL in a new browser tab (or incognito)

**Expected:**
- Cart page loads with the exact same items
- Product names, prices, and images resolved from the brand catalog
- Quantities match the original cart
- Subtle toast: "Cart shared by a friend" (or patina-specific copy)

### TC-2.2: URL cleaned after reconstruction
**Steps:**
1. Open a shared URL with `?cart=...`
2. After the page loads, check the address bar

**Expected:** `?cart=` parameter removed from URL via `history.replaceState`.
Clean URL remains.

### TC-2.3: Invalid SKUs silently skipped
**Steps:**
1. Manually construct a URL with one valid SKU and one invalid:
   `?cart=PB-12345,FAKE-99999&brand=pottery-barn`
2. Open the URL

**Expected:** Cart loads with only the valid item. No error modal, no crash.
Invalid SKU silently skipped.

### TC-2.4: cart param takes precedence over scenario/preset
**Steps:**
1. Open URL: `?cart=PB-12345&scenario=nla&brand=pottery-barn`

**Expected:** Cart contains only PB-12345. The `cart` param takes precedence
over `scenario` and `preset`.

### TC-2.5: Empty cart param
**Steps:**
1. Open URL: `?cart=`

**Expected:** App loads normally with an empty cart. No crash.

---

## 3. Email Sending

### TC-3.1: Send share email with valid data
**Steps:**
1. Open Share Cart modal, select "Email" tab
2. Enter recipient email: `friend@example.com`
3. Enter sender email: `me@example.com` (optional)
4. Enter message: "Check out this set!"
5. Click "Send"

**Expected:**
- Loading indicator during send
- Success screen: "Sent to friend@example.com"
- Item count: "X items shared"
- "Share with someone else" reset link visible

### TC-3.2: Email validation -- missing recipient
**Steps:**
1. Leave recipient email blank
2. Click "Send"

**Expected:** Validation error on recipient email field. Email not sent.

### TC-3.3: Email validation -- invalid format
**Steps:**
1. Enter "not-an-email" as recipient
2. Click "Send"

**Expected:** Validation error: invalid email format. Email not sent.

### TC-3.4: Sender email optional
**Steps:**
1. Enter recipient email only (no sender email)
2. Click "Send"

**Expected:** Email sends successfully. Email says "Someone shared a cart
with you" instead of showing a sender name.

### TC-3.5: API failure -- graceful error
**Steps:**
1. Simulate network failure (disconnect, or if testable)
2. Try to send email

**Expected:** User-friendly error: "Couldn't send the email. Try copying the
link instead." No crash, no raw error displayed.

---

## 4. Cart Metadata Encoding

### TC-4.1: Personalized item flag
**Steps:**
1. Add a personalized/monogrammed item to cart
2. Copy share link
3. Open in new tab

**Expected:**
- URL contains `|p` flag for the personalized item
- Reconstructed cart shows a personalization badge on the item
- Detailed monogram text/color is NOT preserved (flag only)

### TC-4.2: Gift item flag
**Steps:**
1. Mark an item as a gift (gift checkbox)
2. Copy share link, open in new tab

**Expected:** URL contains `|g` flag. Reconstructed item shows gift indicator.

### TC-4.3: Protection plan flag
**Steps:**
1. Add a protection plan to an eligible item
2. Copy share link, open in new tab

**Expected:** URL contains `|w` flag. Reconstructed item shows protection
plan checkmark.

### TC-4.4: Multiple flags on one item
**Steps:**
1. Add an item with personalization AND gift wrapping
2. Copy share link

**Expected:** URL contains combined flags (e.g., `|pg`). Both indicators
present on reconstruction.

---

## 5. Presentation State in URL

### TC-5.1: Brand preserved in share URL
**Steps:**
1. Switch to West Elm
2. Copy share link
3. Inspect URL

**Expected:** URL contains `?brand=west-elm` (or equivalent). Recipient sees
West Elm branding.

### TC-5.2: Styling mode preserved
**Steps:**
1. Set Patina mode
2. Copy share link

**Expected:** URL contains mode parameter. Recipient sees Patina styling.

### TC-5.3: Dark mode preserved
**Steps:**
1. Enable dark mode
2. Copy share link
3. Open in new tab

**Expected:** URL contains `s.darkMode=1`. Recipient sees dark mode.

### TC-5.4: Developer settings excluded
**Steps:**
1. Enable screen IDs, analytics panel, split screen
2. Copy share link

**Expected:** Developer-only settings are NOT included in the URL. Recipient
gets a clean presentation experience.

### TC-5.5: Page set to cart
**Steps:**
1. Copy share link from any page

**Expected:** URL ensures recipient lands on the cart page (`page=cart`
or equivalent).

---

## 6. Confirmation Feedback

### TC-6.1: Copied toast
**Steps:**
1. Click "Copy" on Copy Link tab

**Expected:** "Copied!" toast visible for ~2 seconds.

### TC-6.2: Email success screen
**Steps:**
1. Send email successfully

**Expected:**
- "Sent to [email]" with checkmark icon
- Item count shown
- "Share with someone else" reset link

### TC-6.3: Empty cart -- share disabled
**Steps:**
1. Start with empty cart
2. Open Share Cart modal (or look for share button)

**Expected:** Share button is disabled or hidden. Cannot share an empty cart.

---

## 7. Styling Modes

### TC-7.1: Today mode
**Steps:**
1. Set Today mode
2. Open Share Cart modal

**Expected:** Modal renders with flat Today styling. No rounded corners,
no shadows.

### TC-7.2: Patina mode
**Steps:**
1. Set Patina mode
2. Open Share Cart modal

**Expected:** Warm Patina styling. Sharp edges, polished layout.

### TC-7.3: Dark mode
**Steps:**
1. Patina + dark mode
2. Open Share Cart modal

**Expected:** Dark palette applied to modal. All text readable. Input fields
have dark backgrounds.

### TC-7.4: Atelier patina copy
**Steps:**
1. Switch to an Atelier patina (e.g., Meadow)
2. Open Share Cart modal

**Expected:** Modal headings, button text, and tab labels adapt to the
patina's tone via `getPatinaCopy()`.

---

## 8. Mobile Responsiveness

### TC-8.1: Modal at 375px
**Steps:**
1. Set Device Preview to mobile (375px)
2. Open Share Cart modal

**Expected:** Modal fills viewport width. Tabs (Copy Link / Email) usable.
URL preview truncated to fit. No horizontal overflow.

### TC-8.2: Email form at 375px
**Steps:**
1. Mobile viewport
2. Switch to Email tab

**Expected:** Form fields stack vertically. Send button full-width. Keyboard
does not cause layout issues.

---

## 9. Edge Cases

### TC-9.1: Share cart with gift cards
**Steps:**
1. Add a gift card product (physical or eGift)
2. Copy share link, open in new tab

**Expected:** Gift card reconstructed with correct type (physical vs eGift).
URL encodes `|f` or `|e` flag for card type.

### TC-9.2: Share cart with BOPIS items
**Steps:**
1. Add a BOPIS item
2. Copy share link, open in new tab

**Expected:** BOPIS flag (`|b`) encoded. Reconstructed item shows BOPIS
delivery type indicator.

### TC-9.3: Brand mismatch on reconstruction
**Steps:**
1. Share a PB cart
2. Open the URL but manually change `?brand=west-elm`

**Expected:** SKUs not found in West Elm catalog are silently skipped.
Only items that exist in the target brand's catalog appear.

### TC-9.4: Special characters in email message
**Steps:**
1. Enter a message with special characters: quotes, ampersands, angle brackets
2. Send email

**Expected:** Message properly escaped in the email. No HTML injection,
no broken layout.

---

## 10. Branded Email Template

### TC-10.1: Email contains brand name
**Steps:**
1. Set brand to Williams Sonoma
2. Send a share cart email

**Expected:** Email header includes "Williams Sonoma" brand name.

### TC-10.2: Email contains item count and total
**Steps:**
1. Share a 5-item cart totaling ~$500
2. Send email

**Expected:** Email body shows "5 items" and the cart total.

### TC-10.3: CTA button links to share URL
**Steps:**
1. Send a share cart email
2. Inspect the received email (or check the API payload)

**Expected:** "View Cart" button links to the full share URL with cart
encoding and presentation state.

### TC-10.4: Personal message included
**Steps:**
1. Enter a personal message when sending
2. Check the received email

**Expected:** Message displayed in a subtle blockquote in the email body.
