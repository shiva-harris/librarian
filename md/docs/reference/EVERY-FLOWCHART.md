# Every Flowchart


> Created: 2026-03-21 | Last updated: 2026-04-04 | v1.0.8.52

> 200 individual path diagrams traced from source code. Each file below contains the Mermaid diagrams for one category.

**How to read these diagrams:**

- **Rounded boxes** `([...])` = pages or screens the user sees
- **Diamond shapes** `{...}` = conditional branches (decisions in the code)
- **Rectangular boxes** `[...]` = actions or state changes
- Arrows show control flow; labels on arrows show the condition
- `LR` diagrams = linear left-to-right paths; `TD` diagrams = branching flows

**Source files traced:**

| Area | Primary Source |
|------|---------------|
| Navigation & Routing | `src/App.jsx` |
| Identity & Sign-In | `src/components/checkout/CheckoutSignInGate.jsx` |
| Standard Checkout | `src/components/checkout/CheckoutPage.jsx` |
| Furniture Checkout | `src/furniture/FurnitureCheckoutPage.jsx` |
| Payment & Rewards | `CheckoutPage.jsx`, `FurnitureCheckoutPage.jsx`, `paymentCards.js` |
| Inventory Resolution | `src/hooks/useFlyoutLogic.js`, `src/hooks/useFlyoutState.js` |
| Cart Builder | `src/components/cart-builder/CartBuilder.jsx`, `roomPresets.js` |
| Error & Validation | `CheckoutPage.jsx`, `FurnitureCheckoutPage.jsx` |
| Registry Completion | `RegistryCompletionBanner.jsx`, `CartItemRow.jsx`, `SignInBanner.jsx`, `App.jsx`, `roomPresets.js` |

---

| # | Section | Diagrams | File |
|---|---------|----------|------|
| 1 | Identity & Sign-In | 18 | [01-identity-signin.md](flowcharts/01-identity-signin.md) |
| 2 | Cart Routing | 12 | [02-cart-routing.md](flowcharts/02-cart-routing.md) |
| 3 | Address & Shipping | 20 | [03-address-shipping.md](flowcharts/03-address-shipping.md) |
| 4 | Payment & Rewards | 16 | [04-payment-rewards.md](flowcharts/04-payment-rewards.md) |
| 5 | Promo & Gift Cards | 10 | [05-promo-giftcards.md](flowcharts/05-promo-giftcards.md) |
| 6 | Place Order Outcomes | 14 | [06-place-order.md](flowcharts/06-place-order.md) |
| 7 | Furniture Checkout | 11 | [07-furniture-checkout.md](flowcharts/07-furniture-checkout.md) |
| 8 | NLA/XBO Resolution | 10 | [08-nla-xbo.md](flowcharts/08-nla-xbo.md) |
| 9 | Cart Builder | 9 | [09-cart-builder.md](flowcharts/09-cart-builder.md) |
| 10 | Error & Validation | 12 | [10-errors-validation.md](flowcharts/10-errors-validation.md) |
| 11 | Feature Toggle Paths | 23 | [11-feature-toggles.md](flowcharts/11-feature-toggles.md) |
| 12 | Other (Confirmation, Navigation, Chat, Protection, Sign-In Modal, Empty Cart, Onboarding, Easter Eggs, Control Panel) | 38 | [12-other.md](flowcharts/12-other.md) |
| 13 | Registry Completion | 7 | [13-registry-completion.md](flowcharts/13-registry-completion.md) |
