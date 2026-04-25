# Key Rewards Loyalty Program — Requirements

> Created: 2026-03-29 | v1.0.7.7

## Description

Key Rewards is the WSI loyalty program with three tiers: Gold (Key Rewards Visa holders),
Silver (enrolled members), and Non-member. The program determines earn rates on purchases,
drives payment-section tier badges, sidebar promo tiles, confirmation page rewards
summaries, and phone-based Silver enrollment at checkout.

Consolidates PATINA-148, PATINA-149, PATINA-150, PATINA-151, and PATINA-152.

## Requirements

### Tier Detection and Earn Rates

1. **REQ-KR-001**: Three tiers with earn rates:
   - Gold: 5% with Key Rewards Visa, 2% with other cards.
   - Silver: 2% regardless of card.
   - Non-member: 0%.
2. **REQ-KR-002**: Earn rate calculated on order total minus gift card credit:
   `Math.max(0, subtotal - giftCardCredit)`.
3. **REQ-KR-003**: Having a Key Rewards Visa IS Gold membership. The Visa card and Gold
   tier are inseparable.
4. **REQ-KR-004**: Rewards tier set on sign-in from persona data in `rewardsAccounts.js`.
   Gold members default to Key Rewards Visa; others default to Mastercard.

### Payment Section Tier Badge

5. **REQ-KR-005**: Gold badge with gradient background and "Gold Member" label +
   KeyhouseIcon.
6. **REQ-KR-006**: Silver badge with silver gradient and "Silver Member" label.
7. **REQ-KR-007**: Non-member: credit card acquisition CTA.
8. **REQ-KR-008**: Badge updates when payment method changes (Visa vs other card affects
   the displayed earn rate copy).

### Sidebar Promo Tile

9. **REQ-KR-009**: Gold + Visa: thank-you tile with 5% earn rate.
10. **REQ-KR-010**: Gold + other card: nudge to switch to Visa for higher earn rate.
11. **REQ-KR-011**: Silver / Non-member / Not signed in: credit card acquisition CTA with
    KeyHouseIcon.
12. **REQ-KR-012**: Tile appears in both cart order summary sidebar and checkout sidebar.

### Confirmation Page Rewards Summary

13. **REQ-KR-013**: "You earned $X in Key Rewards on this order (N% back)" on the
    confirmation page for Gold and Silver members.
14. **REQ-KR-014**: Mutually exclusive with financing confirmation: if
    `financingChoice === 'financing'`, monthly payment is shown instead of rewards earned.
15. **REQ-KR-015**: Gold display uses warm gold gradient background; Silver uses neutral
    gray.

### Silver Enrollment (Planned)

16. **REQ-KR-016**: (Not yet implemented) Silver enrollment at checkout via phone number
    opt-in. Silver tier is currently set at sign-in time via persona data.

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode toggle. Affects Gold/Silver badge gradients and text colors. |

## Copy Keys

| Key | Section |
|-----|---------|
| `rewards.goldBadge` | rewards |
| `rewards.silverBadge` | rewards |
| `rewards.programName` | rewards |
| `rewards.earnMessage` | rewards |
| `rewards.earningMessage` | rewards |
| `rewards.switchMessage` | rewards |
| `rewards.switchHeading` | rewards |
| `rewards.upgradeMessage` | rewards |
| `rewards.newCardMessage` | rewards |
| `rewards.freeShippingMessage` | rewards |
| `confirmation.heading` | confirmation |
| `confirmation.subheading` | confirmation |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `MODAL-PAY-DEFAULT` | Payment method selection modal |
| `CART-FILLED` | Shopping cart with items (promo tile in sidebar) |
| `CHECKOUT-DEFAULT` | Standard checkout page (tier badge in payment) |
| `CONFIRMATION-DEFAULT` | Order confirmation (rewards summary) |

## Dark Mode Notes

- Gold tier color: `isDark ? '#F5E1A0' : '#96700A'` (warm gold on dark surfaces).
- Rewards enrollment section: dark card background (#2e2a27).
- Points earned text: `isDark ? 'text-emerald-400' : 'text-emerald-600'`.
- Key Rewards Visa card art: `filter: invert(1)` in dark mode for legibility.
- Gold gradient shifts to warmer tones; `#F5D060` for Gold Member text on dark.

## Mobile Notes

- Key Rewards enrollment section goes full-width on mobile; constrained column on desktop.
- Tier badge and points display stack vertically on mobile; horizontal on desktop.
- Rewards section accordion expands full-width within the mobile content area.

## Technical Notes

- Engine: `getEarnRate(rewardsTier, cardId)` in `src/data/paymentCards.js`.
- Helper: `isKeyRewardsCard(cardId)` determines Gold membership.
- Rewards tier set on sign-in from `src/data/rewardsAccounts.js` persona data.
- Cart sidebar: `CartOrderSummary.jsx` renders 3 promo tile variants.
- Checkout: `CheckoutPage.jsx` renders tier badge in payment section.
- Furniture checkout: `FurnitureCheckoutPage.jsx` has its own promo tile and badge.
- Confirmation: `ConfirmationPage.jsx` renders rewards summary.
- `isGoldDisplay` is true for enrolled Gold OR anyone paying with Key Rewards Visa.
- Rewards base excludes gift card credit: `Math.max(0, subtotal - giftCardCredit)`.
- CBCC (Co-Branded Credit Card) free shipping: automatic for Key Rewards Visa on WS,
  with promotional banner. Handled in split tender logic as well.
