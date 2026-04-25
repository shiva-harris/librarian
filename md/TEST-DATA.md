# TEST-DATA.md — Test Credentials & Input Reference


> Created: 2026-03-12 | Last updated: 2026-03-29 | v1.0.7.5

All data resets on page reload. Copy-paste anything below.

---

## Signing In

### Test Personas

A persona is randomly assigned each session. Key Rewards tier affects earn rates, promo tiles, and financing.

| Name | Rewards Tier | What You'll See |
|------|-------------|-----------------|
| Sarah Mitchell | Gold | 5% rewards with Key Rewards Visa, financing offer at $750+ |
| James Hartwell | Silver | 2% rewards, Silver tier badge, upgrade nudge |
| Elena Vasquez | Gold | 5% rewards with Key Rewards Visa, financing offer at $750+ |
| David Thornton | Non-member | No rewards badge, "Apply Today" credit card promo |
| Priya Kapoor | Silver | 2% rewards, Silver tier badge, upgrade nudge |
| Michael Brennan | Gold | 5% rewards with Key Rewards Visa, financing offer at $750+ |
| Olivia Chen | Silver | 2% rewards, Silver tier badge, upgrade nudge |
| Marcus Reid | Non-member | No rewards badge, "Apply Today" credit card promo |

**Distribution:** 3 Gold, 3 Silver, 2 Non-member. Reload the page to get a different persona.

### How to Sign In

| Method | Input | Result |
|--------|-------|--------|
| **Email + password** | Any email, any password | Signs in with the session persona |
| **Google / Apple** | Just click | Same result |
| **Wrong password** | Password: `wrong` | Error state |
| **Account not found** | Email containing `new` or `unknown` | "No account found" screen |
| **Verification code** | Any 6 digits (`123456`) | Always accepted |

### B2B (Business) Accounts

Any password works with these emails.

| Email | Name | Company | Discount | Tax-Exempt States |
|-------|------|---------|----------|-------------------|
| alex@b2b.com | Alex Rivera | Rivera Design Studio | 10% | CA, NV |
| morgan@b2b.com | Morgan Chen | Cascade Hospitality Group | 15% | CA, OR, WA |
| jordan@b2b.com | Jordan West | West & Associates Interiors | 20% | CA, NY, TX, FL |
| sam@b2b.com | Sam Patel | Patel Properties LLC | 10% | TX |

Discounts show as "Business discount applied" in order summary. Tax exemption available when shipping to an exempt state ("Apply tax exemption" link below Tax).

---

## Payment Cards

### Saved Cards (Signed-In Users)

| Card | Network | Last 4 | Expiry | Special Behavior |
|------|---------|--------|--------|-----------------|
| Key Rewards Visa | Visa | 6839 | 08/27 | Earns 5% rewards (Gold tier). Free shipping at Williams Sonoma. Orders $750+ unlock 0% financing. |
| Mastercard | Mastercard | 4521 | 12/26 | Standard card — no special perks. |
| American Express | Amex | 1005 | 03/28 | Standard card — no special perks. |
| Visa (Declined) | Visa | 0002 | 01/25 | **Triggers payment decline** — Place Order will fail with an error banner. |
| Mastercard (Expired) | Mastercard | 9999 | 06/23 | **Triggers payment decline** — same error behavior. |

**Split payment:** Any two cards can be combined. If either card is the Key Rewards Visa, Gold shipping benefits apply to the entire order.

### Guest Checkout Cards

| Card Type | Card Number | Expiry | CVV | Notes |
|-----------|-------------|--------|-----|-------|
| Visa | 4111 1111 1111 6839 | 08/27 | 123 | Matches the saved Key Rewards Visa |
| Mastercard | 5155 0000 0000 4521 | 12/26 | 456 | Standard Mastercard |
| American Express | 3714 000000 01005 | 03/28 | 7890 | Amex uses 4-digit CVV |
| Discover | 6011 0000 0000 1234 | 06/27 | 321 | Discover network |
| Visa (Declined) | 4000 0000 0000 0002 | 01/25 | 999 | **Triggers payment decline** on Place Order |
| MC (Expired) | 5100 0000 0000 9999 | 06/23 | 888 | **Triggers payment decline** on Place Order |

Any card number with the right prefix works (4 = Visa, 51-55 = MC, 34/37 = Amex, 6011/65 = Discover). Any cardholder name.

---

## Promo Codes

Case-insensitive. Enter on the cart or checkout page.

| Code | Effect | Value |
|------|--------|-------|
| SAVE10 | Percent off | 10% |
| SAVE20 | Percent off | 20% |
| WELCOME15 | Percent off | 15% |
| TAKE25 | Flat discount | $25 off |
| VIP50 | Flat discount | $50 off |
| SHIP4FREE | Free shipping | Waives standard shipping |

Entering an unrecognized code shows the hint: *"Try SAVE10, SAVE20, or WELCOME15."*

---

## Gift Cards & Reward Certificates

### Test Gift Cards

16-digit card number + 8-digit PIN.

| Card Number | PIN | Simulated Balance |
|-------------|-----|-------------------|
| 6141 8720 0035 4419 | 90217483 | $50–$500 (random) |
| 6141 8720 0091 7206 | 45830162 | $50–$500 (random) |
| 6141 8720 0064 3851 | 71049328 | $50–$500 (random) |

### Test Reward Certificates

12-digit number, no PIN.

| Certificate Number | Simulated Balance |
|--------------------|-------------------|
| 720048153926 | $50–$500 (random) |
| 720091284067 | $50–$500 (random) |
| 720035871240 | $50–$500 (random) |

### Rules

- Max **10 combined** per order
- Full balance applied (no partial redeem)
- Gift card products in the cart block gift card payment (reward certs still allowed)
- Cross-brand (WS card works at PB, etc.)
- Balance randomized $50-$500 each time

---

## Scenarios

Load from the Control Panel to test the NLA/XBO inventory flyout.

| Scenario | What It Tests |
|----------|--------------|
| Item NLA | 1 item no longer available — you are offered alternatives to swap in |
| Item Backorder | 1 item on extreme backorder — decide whether to wait or remove |
| Partial Availability | 1 item with reduced stock — choose how many to keep |
| Worst Case | 13 items: 4 NLA + 2 partial + 3 backordered — all problem types at once |

---

## Test Addresses

100 addresses generated fresh each session. First address is always the persona's default.

| Address Detail | What It Tests |
|----------------|--------------|
| Alaska (AK) addresses | $25 long-distance shipping surcharge |
| Hawaii (HI) addresses | $25 long-distance shipping surcharge |
| All other states | Standard zone-based shipping rates |

### Addresses That Trigger AVS Errors

Select one of these, then click Place Order to see the "Did you mean?" correction prompt.

| Name | Address | City, State ZIP | Why It Fails |
|------|---------|-----------------|-------------|
| Tim Cook | 1 Infinite Loop | Cupertino, CA 95014 | Undeliverable — commercial campus |
| Jane Doe | 123 Test Street | Nowhere, KS 66002 | City/ZIP mismatch |

---

## Keyboard Shortcuts

| Shortcut | What It Does |
|----------|-------------|
| Ctrl+Shift+M | Toggle dark mode (Patina only) |
| Ctrl+Shift+P | Pineapple Explosion (easter egg) |
| Ctrl+Shift+L | Reticulating Splines (easter egg) |
