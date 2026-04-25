# Mother's Day Patina: "I ❤️ Mom"


> Created: 2026-03-27 | Last updated: 2026-03-29 | v1.0.7.5

## Overview

A seasonal Atelier patina for Mother's Day (May 10, 2026). Heartfelt, warm, entertaining,
and loving. Light-first. The checkout experience should feel like picking out the perfect
gift for someone who deserves it -- not transactional, but personal.

**Patina ID:** `mothersday`
**Display Name:** I ❤️ Mom
**Light/Dark:** Light-first (dark mode opt-in via Ctrl+Shift+M)
**Target Date:** Live before May 1, 2026 (10 days before Mother's Day)

---

## Visual Identity

### Color Palette
- **Primary background:** Warm cream/blush (`#fdf6f0` range)
- **Card surfaces:** Soft white with warm undertone (`#fffaf7`)
- **Accent color:** Dusty rose / warm pink (`#d4869c` range)
- **Secondary accent:** Soft gold (`#c9a96e` range)
- **Text primary:** Warm charcoal (`#3d2c2c`)
- **Text muted:** Warm mauve-gray (`#8a7070`)
- **CTA buttons:** Warm rose with white text
- **Borders:** Soft pink-tinged gray

### Typography
- **Heading font:** A warm serif -- something like Cormorant Garamond or Playfair Display
- **Body font:** Clean, warm sans-serif -- the brand font or a complementary one
- **Tone:** Lowercase-friendly, not shouty. Warm and conversational.

### Visual Motifs
- Hearts (subtle, not Valentine's-level)
- Soft floral touches (peonies, roses -- Mother's Day flowers)
- Warm gradients (cream to blush)
- Gold accents for premium feel
- Handwritten-style flourishes where appropriate

---

## Copy Tone

The voice is **warm, personal, and slightly emotional** -- like writing in a card, not
a corporate checkout. Every string should feel like it was written by someone who actually
loves their mom.

### Key Copy Directions

| Context | Default Copy | Mother's Day Copy |
|---------|-------------|-------------------|
| Cart heading | "Shopping Cart" | "Gifts for Mom" |
| Checkout button | "Proceed to Checkout" | "Ready to Make Her Day" |
| Order summary | "Order Summary" | "The Perfect Package" |
| Save for Later | "Save for Later" | "Save This Idea" |
| Remove item | "Remove" | "Not This One" |
| Place Order | "Place Order" | "Send the Love" |
| Confirmation heading | "Order Confirmed" | "She's Going to Love It" |
| Empty cart | "Your cart is empty" | "Start shopping for Mom" |
| Delivery heading | "Ship to Home" | "Deliver to Mom" |
| Protection plan | "Add Protection" | "Protect Her Gift" |
| Promo code | "Have a promo code?" | "Have a little something extra?" |
| Help line | "Need help?" | "Need gift advice?" |

### Rotating Headlines (Empty Cart)
Brand-specific, warm, gift-focused. Examples:
- "She gave you everything. Give her something beautiful."
- "The woman who made your house a home deserves the best."
- "Brunch is nice. But have you seen our kitchenware?"
- "For the mom who says she doesn't need anything (she does)."

---

## Layout Slots (5 required)

### 1. MothersdayCartItemRow
- Warm card styling with blush/cream palette
- Heart icon accent on gift-eligible items
- Soft pink sale badges
- Gold-tinted protection plan prompts

### 2. MothersdayOrderSummary
- Warm serif heading
- Blush background with gold accents
- "The Perfect Package" heading
- Promo code section with warm styling
- Place Order as "Send the Love"

### 3. MothersdayDeliveryGroup
- Delivery type badges with floral/warm colors
- Heart motif on gift-wrapped items
- Warm date formatting

### 4. MothersdayProductCarousel
- Soft shadow cards on blush background
- "She'd Love These Too" or "More Ideas for Mom" heading
- Gold-accented price display

### 5. MothersdayDeliveryDetailCard (Furniture Checkout)
- Warm delivery card with rose/gold accents
- Confidence-building copy focused on gift delivery

---

## Design System Tokens

```
isMothersday: true
isDark: false (opt-in dark mode available)
Font family: heading serif + body sans-serif
Card backgrounds: warm cream/blush
Button: warm rose CTA
Border: soft pink-gray
```

---

## Dark Mode Palette

When toggled on:
- **Page canvas:** Deep warm burgundy-brown (`#1e1518`)
- **Card surfaces:** Dark rose-tinted (`#2a1e22`)
- **Text primary:** Warm cream (`#f5ede8`)
- **Text muted:** Soft mauve (`#c4a8a8`)
- **Accent:** Brighter rose for contrast
- **CTA:** Rose with cream text

Requires `darkModeCss.js` selectors (`.mothersday-dark`).

---

## Technical Requirements

1. Add `mothersday` to `createDS()` in `ds.js`
2. Add `isMothersday` boolean flag
3. Create 5 layout slot components in `src/layouts/mothers-day/`
4. Add patina copy block to `patinaCopy.js` (~80 keys)
5. Add `PATINA_TONES` entry with font and casing
6. Add to `ATELIER_PATINA_IDS` and `ATELIER_MAP`
7. Add rotating headlines to brand headlines system
8. Add Google Font to `index.html` if new font needed
9. Add `darkModeCss.js` selectors for dark mode
10. Register in Control Panel ATELIER section
11. Add to `VALID_MODES` in `urlParams.js` for direct linking

---

## Dependencies

- Egg Hunt patina as structural template (same 5-slot pattern)
- Google Font for heading serif (TBD -- Cormorant Garamond or similar)
- No new npm packages required

---

## Out of Scope

- Gift card-specific UI (existing Gift Card Modal is sufficient)
- Mother's Day-specific product images (use existing brand catalogs)
- Email template changes (confirmation email already adapts to patina)
