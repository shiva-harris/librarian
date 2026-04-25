# TODO — Today Production Parity


> Created: 2026-03-16 | Last updated: 2026-03-28 | v1.0.3.0

_Gaps identified by comparing the 7 production PB checkout screenshots
(`docs/screenshots/production-reference/`) against our Today mode._

---

## Cart Page

- [ ] **"In Stock & Ready to Ship" badge** — Production shows a stock availability badge
  per item (green dot + text). We need this in Today on cart item rows.

- [ ] **Inline delivery estimates per item** — Production shows "Order now for delivery
  Mar 19 – Mar 22 order codes" under each cart item. We show delivery dates in checkout
  but not on the cart page in Today.

- [ ] **"Fast Free Shipping" label per item** — Each eligible item in production has a
  "Fast Free Shipping" line below the delivery estimate. Separate from the delivery group
  header.

- [ ] **SKU display on cart items** — Production shows the item SKU/item number under the
  color/size attributes. We may omit this in Today.

---

## Checkout

- [ ] **"Give us feedback about this page" link** — Production has a `[+] Give us feedback
  about this page` link in the checkout footer area, above the legal links. We have this
  on the cart page but need to verify it appears in checkout in Today.

- [ ] **VeriSign / Norton security badge** — Production shows a "VeriSign / Cybertrust
  Security — SECURED SITE" badge in the bottom-left of the checkout footer. We have
  "SECURE CHECKOUT" text but not the third-party trust badge.

- [ ] **"Split payment with a second card" link** — Production shows this link below the
  credit card form fields in the Payment section. Allows splitting an order across two cards.

- [ ] **"Earn Key Rewards" signup banner** — Below the payment form, production shows a
  blue info banner about earning rewards on eligible purchases with a signup prompt. We
  have the credit card promo in the sidebar but not this inline rewards banner.

- [ ] **Delivery section item layout** — Production shows full item rows (thumbnail + name +
  SKU + price + qty) grouped by estimated delivery date window in the Delivery & Gift
  Options section. Verify our Today matches this layout vs showing a summary.

---

## Sign-in Gate

- [ ] **B2B member section** — Production's right column includes "Are you a B2B Member
  without a Pottery Barn account?" with Get Started / Apply Today links. Verify our
  Today sign-in gate includes this.

- [ ] **"Keep me signed in" checkbox** — Production shows a "Keep me signed in" checkbox
  with a security disclaimer below it ("Selecting this option will keep you logged in on
  this device..."). Verify presence in our Today gate.

---

## Checkout Footer

- [ ] **Footer link layout** — Production checkout footer shows: `Terms | Privacy |
  Accessibility | Returns` on the left, `Need Help? Call 877.812.6235` on the right,
  and `SECURE CHECKOUT` below the phone number. Verify our Today footer matches
  this specific layout.

- [ ] **"*Exclusions apply. Learn more." text** — Production shows this in the checkout
  footer near the copyright line. We have this on the cart page — verify it carries into
  checkout.

---

## Other Pending Items

- [x] **Random Order Difficulty trigger** — ~1 in 100 checkout transitions should randomly
  inject NLA/backorder/partial availability on 1-3 cart items and auto-trigger the flyout.
  Weighted profiles: single-type 85%, combos 15%.

- [x] **Add "Order Difficulty" to Glossary** — Define in the Inventory & Availability
  section as a scenario where something has gone wrong with the regular flow of the order
  (NLA, XBO, partial availability, server failure) — generally a system or inventory issue,
  not the customer's fault.

- [x] **PB Lilac false claims in remaining docs** — DETAILED-REQUIREMENTS.md, PATINA-005,
  and BUSINESS-RULES.md still claim lilac is a production PB color. Only GLOSSARY.md was
  fixed so far.
