# Promo Code & Gift Card/Reward Certificate Redesign


> Created: 2026-03-18 | Last updated: 2026-03-29 | v1.0.7.5

**Feature ID:** PATINA-PROMO-REDESIGN
**Date:** 2026-03-19
**Status:** Implemented
**Priority:** High

---

## Problem Statement

The current "+ Add Gift Cards, Reward Certificates, or Promo Code" link bundles three
different payment instruments behind a single toggle. When expanded alongside Split
Payment and Key Rewards enrollment, the payment section becomes overwhelming — a wall
of inputs with no clear hierarchy.

Additionally, promo code state is duplicated: each checkout page maintains its own local
`appliedPromo` state that shadows the App-level state. A promo applied on the cart page
doesn't carry through to checkout, and going back to cart loses the checkout promo.

## Goals

1. **Separate promo codes from gift cards / reward certificates** — different instruments,
   different locations, different customer mental models
2. **Promo code lives in the sidebar** — visible, accessible, one input, no expansion needed
3. **Gift cards / reward certificates get their own clear section** — customers with physical
   cards need space and clarity
4. **Promo state persists across all pages** — cart → checkout → confirmation → back to cart
5. **Reduce cognitive load** in the payment section

## Design

### Promo Code — Sidebar Only

- **Location:** Order Summary sidebar on both Patina Checkout and Patina Furniture Checkout
- **UI:** Collapsible `<details>` with "Have a promo code?" label + Tag icon
- **When applied:** Shows the PromoTicketSVG or text label inline in the sidebar totals
- **Remove:** X button next to the applied promo in the totals area
- **No promo link in the main column** — the "+ Add Gift Cards..." link becomes just
  "+ Add Gift Cards or Reward Certificates"
- **Cart page:** Already has promo in CartOrderSummary sidebar — no change needed there

### Gift Cards / Reward Certificates — Main Column

- **Location:** Own section in the payment card, below Key Rewards enrollment
- **Header:** "Gift Cards & Reward Certificates" with CreditCard icon
- **Toggle tabs:** "Gift Card" / "Reward Certificate" (same as current)
- **Gift card blocker:** Still shown when buying a gift card product
- **Applied cards list:** Shown inline with remove buttons
- **Max 10 cards:** Counter and limit message preserved

### Promo State Persistence

- **Single source of truth:** `appliedPromo` in App.jsx (already exists)
- **Lift local state:** Remove local `appliedPromo` / `setAppliedPromo` from
  CheckoutPage.jsx and FurnitureCheckoutPage.jsx
- **Pass down:** App.jsx passes `appliedPromo`, `onApplyPromo`, `onRemovePromo` as props
- **Persistence flow:**
  1. Customer applies SAVE20 on cart page → App.jsx state updates
  2. Clicks Checkout → CheckoutPage reads `appliedPromo` prop → shows "SAVE20 — 20% Off"
  3. Customer clicks back to cart → cart still shows SAVE20 applied
  4. Places order → Confirmation shows promo in totals
  5. Removing promo on ANY page removes it everywhere

### Gift Card State Persistence

- Same pattern: lift `appliedCards` to App.jsx
- Gift cards applied on checkout persist if customer goes back to cart

## Pages Affected

| Page | Promo | Gift Cards |
|------|-------|-----------|
| Cart (CartOrderSummary) | Sidebar — already there | Not available on cart |
| Patina Checkout | Sidebar only (remove from main) | Main column, own section |
| Patina Furniture Checkout | Sidebar only (remove from main) | Main column, own section |
| Confirmation | Display in totals | Display in totals |

## Control Panel

No new toggles needed — this is a structural change, not a feature toggle.

## Acceptance Criteria

- [ ] Promo code entry only in sidebar on both checkout pages
- [ ] Applied promo shows in sidebar totals with remove button
- [ ] "Have a promo code?" in sidebar, not main column
- [ ] Gift cards / reward certs have own section in payment area
- [ ] Main column link says "+ Add Gift Cards or Reward Certificates" (no "Promo")
- [ ] Promo applied on cart persists to checkout
- [ ] Promo applied on checkout persists back to cart
- [ ] Promo shows on confirmation page
- [ ] Gift cards applied on checkout persist back to cart
- [ ] All 3 modes render correctly
- [ ] Dark mode renders correctly
- [ ] Mobile responsive

---

## Related Documentation

| Doc | Covers |
|-----|--------|
| [Gifting Experience — Requirements](../gifting-experience/REQUIREMENTS.md) | Gift options modal, wrap, message, confirmation display |
| [Gift Card Quick Add — Requirements](../gift-card-quick-add/REQUIREMENTS.md) | Adding gift card products to cart via Quick Add widget |
| [Gift Giver Experience — Requirements](../gift-giver-experience/REQUIREMENTS.md) | Occasion-aware registry shopping with persona banners |
