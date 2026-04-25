# Credit Card Art — Requirements

> Feature: Brand Wordmark + Randomized Color Palette Card Art
> Status: Implemented (v0.9.99+)
> Source tickets: None (undocumented feature)

---

## Description

Saved payment cards display with realistic credit card art: SVG-rendered cards with
brand wordmarks, network logos, EMV chips, contactless indicators, and masked card
numbers. Each card has a deterministic color derived from its card ID — the same card
always renders with the same color. Key Rewards Visa (CBCC) cards use the active
brand's primary color as the card surface, making them visually co-branded. Non-CBCC
cards pull from a curated palette of 12 premium colors (deep navy, matte black,
burgundy, slate charcoal, midnight blue, plum, bronze, dark teal, espresso, royal
purple, steel blue, copper).

Card art appears in: the checkout payment section, PaymentMethodModal card tiles,
confirmation page payment summary, and the credit card promo tile in the order summary.

---

## Requirements

### Card Rendering

1. **REQ-CARD-001** — Each saved card renders as an SVG (340x214 viewBox) with:
   card body with gradient, EMV chip, contactless indicator, masked card number
   (dots + last 4), cardholder name ("VALUED MEMBER"), expiry, and network logo.
2. **REQ-CARD-002** — Network-specific artwork:
   - **Visa:** italic "VISA" text in bottom-right.
   - **Mastercard:** overlapping red/orange/yellow circles.
   - **American Express:** "AMERICAN EXPRESS" text with Amex blue (#006FCF) gradient.
3. **REQ-CARD-003** — EMV chip rendered as a gold gradient rectangle with internal
   circuit lines. Contactless indicator (three arcs) to the right of the chip.

### Color System

4. **REQ-CARD-004** — Key Rewards Visa uses the active brand's `primaryColor` as the
   card surface color. This makes the card visually co-branded (PB = near-black card,
   WS = red card, WE = dark charcoal card, etc.).
5. **REQ-CARD-005** — Non-CBCC cards use a deterministic color from `CARD_COLORS`
   palette, hashed from the card ID. Same card ID always produces the same color.
6. **REQ-CARD-006** — `CARD_COLORS` palette contains 12 premium bank-realistic colors.
   No neons, pastels, or brand-inappropriate tones.
7. **REQ-CARD-007** — Amex overrides: Key Rewards Amex uses Amex blue (#006FCF).
   Non-Key-Rewards Amex uses the hashed palette color with an Amex blue gradient stop.
8. **REQ-CARD-008** — Card body has a subtle pattern overlay (ellipses at 3-5% opacity)
   for depth, plus a drop shadow (`drop-shadow(0 4px 12px rgba(0,0,0,0.25))`).

### Brand Co-Branding

9. **REQ-CARD-009** — Key Rewards Visa cards display the brand's SVG wordmark logo in
   the bottom-left corner (white, 70% opacity, brightness-inverted to ensure visibility
   on colored surfaces).
10. **REQ-CARD-010** — Non-Key-Rewards cards display the brand name as text in the
    bottom-left ("Pottery Barn", "Williams Sonoma", etc.) in Georgia serif, 60% opacity.

### Display Contexts

11. **REQ-CARD-011** — Card art renders as thumbnails in the checkout payment section
    (signed-in users, Patina/Trendy modes only).
12. **REQ-CARD-012** — Card art renders in PaymentMethodModal card tiles with network
    and brand coloring.
13. **REQ-CARD-013** — Card art renders in the confirmation page payment summary.
14. **REQ-CARD-014** — Card art hidden in Today production mode (checkout payment header
    uses `.card-art { display: none !important }` CSS override).

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. |

No dedicated toggle exists for credit card art — it renders automatically in Patina and
Trendy modes.

---

## Copy Keys

No patina-specific copy keys. Card art is purely visual (SVG rendering with static
labels like "VALUED MEMBER" and "VISA").

---

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CHECKOUT-DEFAULT` | Checkout page (card art in payment section) |
| `MODAL-PAY-DEFAULT` | PaymentMethodModal (card art thumbnails) |
| `CONFIRM-DEFAULT` | Confirmation page (card art in payment summary) |

---

## Dark Mode Notes

- Card art SVG maintains its own internal contrast (white text on colored gradient),
  so it renders well on both light and dark page backgrounds.
- Key Rewards Visa card color adapts in dark mode: `CheckoutPage` passes
  `isDark ? adaptedBrandColor : brand.primaryColor` as `brandColor`, ensuring near-black
  brand colors (PB, WE) become visible warm tones on dark surfaces via
  `getDarkBrandColor()`.
- PayPal and Apple Pay buttons (adjacent in the modal) use `filter: invert(1)` in dark
  mode, but card art does not need inversion — it has its own internal color scheme.

---

## Mobile Notes

- Card art thumbnail height constrained to ~100px on mobile vs 150px desktop.
- PaymentMethodModal card grid switches from 2-column to single-column on mobile via
  container query.
- Card art on the confirmation page uses mobile-appropriate sizing.
- SVG viewBox scales proportionally — no pixel-based sizing issues on narrow viewports.

---

## Technical Notes

- **SVG component:** `CreditCardSVG` in `src/utils/productSvg.jsx`.
- **Props:** `brandName`, `brandColor`, `network` ('visa'|'mastercard'|'amex'), `last4`,
  `expiry`, `isKeyRewardsCard`, `cardId`, `logoSvg`.
- **Color hash:** `getCardColor(cardId)` — deterministic hash of card ID string,
  modulo 12 palette entries.
- **Palette:** `CARD_COLORS` array: 12 premium colors (navy, black, burgundy, charcoal,
  midnight blue, plum, bronze, dark teal, espresso, purple, steel blue, copper).
- **Card data:** `SAVED_CARDS` in `src/data/paymentCards.js` — each card has `color`
  (override or null for brand color) and `isKeyRewardsCard` flag.
- **CSS hide rule:** `.checkout-payment-header .card-art { display: none !important }`
  in `src/styles/index.css` hides card art in Today mode.
- **Key source files:**
  - `src/utils/productSvg.jsx` — `CreditCardSVG` component, `CARD_COLORS`, `getCardColor()`
  - `src/data/paymentCards.js` — `SAVED_CARDS` array, card metadata
  - `src/components/checkout/CheckoutPage.jsx` — card art in payment section
  - `src/components/checkout/PaymentMethodModal.jsx` — card art in modal tiles
  - `src/components/checkout/ConfirmationPage.jsx` — card art in payment summary
  - `src/styles/index.css` — Today mode card art hide rule
