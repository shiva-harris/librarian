# Requirements: Share Your Cart

**Epic:** Cart Sharing & Collaboration
**Status:** In Development
> Created: 2026-03-27 | Last updated: 2026-03-29 | v1.0.7.5

---

## Ticket Summary

| Ticket | User Story | Priority |
|--------|-----------|----------|
| SHARE-001 | Copy Link encodes full cart contents into URL | P0 |
| SHARE-002 | Cart reconstruction from shared URL on page load | P0 |
| SHARE-003 | Real email sending via Cloudflare Worker + Resend | P0 |
| SHARE-004 | Branded share-cart email template | P1 |
| SHARE-005 | Cart metadata encoding (qty, personalization, gifts) | P1 |
| SHARE-006 | Share URL includes presentation state (brand, mode) | P2 |
| SHARE-007 | Share confirmation with item count and recipient feedback | P2 |

---

## Context

The Share Your Cart feature lets customers share their cart contents with someone
else — a partner, a designer, a gift registry coordinator — via a copyable link or
a branded email. The UI already exists (`ShareCartModal.jsx`) with two tabs (Copy
Link, Email) but both are currently simulated:

- **Copy Link** generates URLs with `?cart=sku1,sku2` but the app never parses
  them on load — the recipient gets an empty cart.
- **Email** has a complete form UI (recipient, sender, message) with validation
  but fakes the send with a 1200ms delay.

The infrastructure to make both real already exists:
- `urlParams.js` handles URL parsing/building with `s.*` settings passthrough
- A Cloudflare Worker (`magic-link-worker/`) with Resend API integration is
  deployed for magic link sign-in emails
- `useCart.js` has a `loadCart` action that replaces the entire cart items array

---

## Detailed Requirements

---

### SHARE-001 — Copy Link Encodes Full Cart Contents

**User Story:** As a customer, I want to copy a link that contains my exact cart
contents, so the person I share it with sees the same items I do.

**Requirements:**

1. The "Copy Link" button generates a URL that encodes all cart items.
2. Each item is encoded as a compact token: `sku:qty` (e.g., `PB-12345:2`).
3. Multiple items are comma-separated in a `cart` URL param:
   `?cart=PB-12345:2,WE-67890:1,WS-11111:3`
4. If an item has quantity 1, the `:1` suffix is optional (bare SKU implies qty 1):
   `?cart=PB-12345,WE-67890,WS-11111:3`
5. Item attributes that affect the product (personalization, gift card details,
   protection plans) are encoded as flags after the quantity using a pipe separator:
   `?cart=PB-12345:2|p,WE-67890:1|g` where `p` = has personalization, `g` = is gift,
   `w` = has protection plan (warranty).
6. The URL must remain under 2,000 characters (safe for all browsers and email
   clients). If the encoded cart exceeds this limit:
   - Fall back to the `?cartId=` pattern with a generated ID
   - Show a note in the UI: "Cart saved. Link valid for 30 days."
   - (Note: server-side storage is out of scope for the simulator — the cartId
     fallback is a placeholder that demonstrates the pattern.)
7. The generated URL preserves all current presentation state (brand, mode,
   device, settings) via the existing `s.*` parameter system.
8. Clicking "Copy" copies the full URL to the clipboard with a "Copied!" toast.

**Acceptance Criteria:**
- A cart with 5 items generates a URL with all 5 SKUs and correct quantities
- Opening the URL in a new tab reconstructs the exact same cart
- URL is under 2,000 characters for typical carts (≤ 15 items)

---

### SHARE-002 — Cart Reconstruction from Shared URL

**User Story:** As a recipient of a shared cart link, I want the page to load with
the exact items my friend shared, so I can review and potentially purchase them.

**Requirements:**

1. On app initialization, `urlParams.js` parses the `cart` parameter.
2. Each `sku:qty` token is resolved to a full product object via the brand's
   product catalog (`getCatalog(brandId)`).
3. Items are reconstructed with:
   - Product name, price, and image from the catalog lookup
   - Quantity from the URL parameter
   - Attribute flags decoded back to attributes (personalization marker, gift
     marker, protection plan marker)
4. If a SKU is not found in the current brand's catalog (e.g., brand was changed
   or product was removed), skip it silently — don't error.
5. The reconstructed cart replaces any existing cart contents (same behavior as
   loading a preset or scenario).
6. A subtle toast or banner appears: "Cart shared by a friend" (or patina-specific
   copy via `getPatinaCopy(DS, 'cart.sharedBanner')`).
7. The `cart` URL parameter is consumed and then removed from the URL (clean URL)
   using `history.replaceState` — same pattern as existing `scenario` and `preset`
   param handling.
8. If both `cart` and `preset`/`scenario` params are present, `cart` takes
   precedence (explicit share > demo presets).

**Acceptance Criteria:**
- A URL with `?cart=PB-12345:2,PB-67890:1&brand=pottery-barn` loads a 2-item cart
- Invalid SKUs are silently skipped (no crash, no error modal)
- The URL is cleaned after load (no `?cart=` in the address bar)

---

### SHARE-003 — Real Email Sending via Cloudflare Worker

**User Story:** As a customer, I want to email my cart to someone, so they receive
a branded email with a link to my exact cart.

**Requirements:**

1. The Cloudflare Worker (`magic-link-worker/`) is extended with a new endpoint:
   `POST /send-share-cart`.
2. Request payload:
   ```json
   {
     "recipientEmail": "friend@example.com",
     "senderEmail": "me@example.com",
     "senderMessage": "Check out this living room set!",
     "shareUrl": "https://shiva-harris.github.io/patina/?cart=...",
     "itemCount": 5,
     "cartTotal": "$2,495.00",
     "brandName": "Pottery Barn"
   }
   ```
3. Email validation: recipient email is required and must be valid format.
   Sender email is optional (if omitted, email says "Someone shared a cart").
4. The worker sends the email via Resend API using the branded template
   (SHARE-004).
5. CORS allows requests from the Patina domain and localhost dev servers.
6. Rate limiting: max 5 share emails per IP per hour (prevent abuse).
7. The `ShareCartModal.jsx` is updated to call the real endpoint instead of
   the simulated 1200ms delay.
8. If the API call fails (network error, rate limit, etc.), show a graceful
   error: "Couldn't send the email. Try copying the link instead."
9. On success, the existing success screen is shown: "Sent to friend@example.com"

**Acceptance Criteria:**
- Entering a valid email and clicking "Send" delivers a real email within 30 seconds
- The email contains a working link that reconstructs the cart
- Rate limiting prevents more than 5 sends per hour from the same source
- Network failures show a user-friendly error, not a crash

---

### SHARE-004 — Branded Share-Cart Email Template

**User Story:** As a recipient, I want the email to look polished and on-brand,
so I trust the link and know who sent it.

**Requirements:**

1. The email template matches the Patina visual language (stone/charcoal palette,
   clean typography — same family as the magic link template).
2. Email header includes the brand name (e.g., "Pottery Barn").
3. Body includes:
   - Sender line: "Shared by [sender email]" or "Someone shared a cart with you"
   - Item count: "5 items · $2,495.00"
   - Optional personal message (if provided): displayed in a subtle blockquote
   - CTA button: "View Cart" linking to the share URL
4. Footer includes: "Powered by Patina · Williams-Sonoma, Inc."
5. The template is pure HTML/CSS (no images, no external resources) for maximum
   email client compatibility.
6. The email is responsive and looks good on mobile email clients.

**Acceptance Criteria:**
- Email renders correctly in Gmail, Apple Mail, and Outlook
- CTA button links to the share URL and opens in a new tab
- Personal message, if included, is visible and properly escaped

---

### SHARE-005 — Cart Metadata Encoding

**User Story:** As a customer sharing a personalized cart, I want the recipient to
see that items have personalization, gift wrapping, or protection plans, so the
shared cart is a faithful representation of what I built.

**Requirements:**

1. Attribute flags are encoded as single characters after the quantity:
   - `p` = item has personalization/monogramming
   - `g` = item is marked as a gift
   - `w` = item has a protection plan (warranty)
   - `s` = item has a sale price applied
2. Full personalization details (monogram text, color, font) are NOT encoded in
   the URL — only the flag. The recipient sees "Personalized" but not the specific
   details. (Full detail encoding would blow the URL length budget.)
3. Gift card items encode their type: `e` = eGift, `f` = physical gift card.
4. BOPIS items encode their delivery type: `b` = BOPIS pickup.
5. On reconstruction, flagged items get the appropriate visual indicators
   (personalization badge, gift ribbon, protection plan checkmark) even though
   the detailed configuration is not preserved.

**Acceptance Criteria:**
- A cart with a personalized item generates a URL with the `p` flag
- Reconstructed cart shows the personalization badge on the item
- URL remains compact (flags add at most 4–5 characters per item)

---

### SHARE-006 — Presentation State in Share URL

**User Story:** As a customer sharing my cart, I want the recipient to see the same
brand, styling mode, and settings I have active, so the experience matches.

**Requirements:**

1. The share URL includes the current brand (`?brand=west-elm`).
2. The share URL includes the current styling mode (`?mode=polished`).
3. Non-default settings that affect the visual presentation are included via the
   existing `s.*` parameter system (e.g., `s.darkMode=1`, `s.saleMode=1`).
4. Settings that are developer-only (screen IDs, analytics panel, split screen)
   are excluded from the share URL.
5. The `page=cart` parameter is always set to ensure the recipient lands on the
   cart page.

**Acceptance Criteria:**
- Sharing from West Elm + Patina dark mode generates a URL with
  `?brand=west-elm&mode=polished&s.darkMode=1`
- Recipient sees the same brand and mode without manually configuring anything

---

### SHARE-007 — Share Confirmation Feedback

**User Story:** As a customer, I want clear feedback after sharing my cart, so I
know it worked.

**Requirements:**

1. After copying the link, the "Copied!" toast appears for 2 seconds (already
   implemented).
2. After sending an email, the success screen shows:
   - "Sent to [email]" with a checkmark icon
   - Item count: "5 items shared"
   - "Share with someone else" reset link
3. If the cart is empty, the Share button is disabled or hidden.
4. The share URL is displayed in a truncated preview field so users can verify
   what's being shared before copying.

**Acceptance Criteria:**
- Non-empty cart: Share button visible, generates valid URL
- Empty cart: Share button disabled or hidden
- Success state shows recipient email and item count

---

## Technical Notes

### URL Encoding Format
```
?cart=SKU:QTY|FLAGS,SKU:QTY|FLAGS,...
```

Examples:
- Simple: `?cart=PB-12345,PB-67890:3`
- With flags: `?cart=PB-12345:2|pw,WE-67890|g,WS-11111:3`
- Full URL: `https://shiva-harris.github.io/patina/?cart=PB-12345:2,WE-67890&brand=pottery-barn&mode=polished`

### Cart Reconstruction Flow
```
URL loaded → parseUrlParams() extracts cart param
  → splitCartTokens() parses SKU:QTY|FLAGS tokens
  → resolveProducts(tokens, brandId) looks up each SKU in catalog
  → loadCart(resolvedItems) replaces current cart
  → history.replaceState() cleans URL
  → show "Cart shared by a friend" toast
```

### Cloudflare Worker Extension
The existing `magic-link-worker/` is extended with:
- New route: `POST /send-share-cart`
- New email template: `share-cart-template.js`
- Shared CORS and rate-limiting logic with the magic link endpoint

### Files to Modify
- `src/utils/urlParams.js` — Add `cart` param parsing + cart token encoder/decoder
- `src/hooks/useCart.js` — No changes needed (loadCart already exists)
- `src/App.jsx` — Add cart reconstruction in URL init useEffect
- `src/components/cart-page/ShareCartModal.jsx` — Wire real API call, update URL generation
- `magic-link-worker/src/index.js` — Add `/send-share-cart` route
- `magic-link-worker/src/share-cart-template.js` — New branded email template
- `src/data/patinaCopy.js` — Add `cart.sharedBanner` copy for all patinas

### Out of Scope
- Server-side cart storage (cartId pattern is a demo placeholder)
- Full personalization detail encoding (monogram text, font, color)
- Cart expiration or versioning
- Analytics tracking on share link clicks
