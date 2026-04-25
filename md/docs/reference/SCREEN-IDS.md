# Screen ID Reference


> Created: 2026-03-10 | Last updated: 2026-03-29 | v1.0.7.5

Every major screen, modal, and flyout in Patina has a debug badge that appears when
**Screen IDs** is enabled in the Control Panel (General Layout section). These IDs make it
easy to reference specific screens in bug reports, design reviews, and QA conversations.

Badges are hidden in Demo Mode and during onboarding.

**See also:** [GLOSSARY.md](GLOSSARY.md) for term definitions used throughout this reference.

---

## Screen ID Navigation API

Every registered Screen ID is navigable via `window.__PATINA.goToScreenId()` or the
`?screenId=` URL parameter. This transforms Screen IDs from passive labels into an
active navigation system.

### Console API

```js
// Navigate to any screen by its ID
__PATINA.goToScreenId('CART-PATINA-DARK')
__PATINA.goToScreenId('MODAL-ADDR-LIST')
__PATINA.goToScreenId('FLYOUT-NLA')

// List all registered Screen IDs
__PATINA.listScreenIds()

// Inspect what a Screen ID does before navigating
__PATINA.getScreenId('CHECKOUT-PATINA')
// → { page: 'checkout', scenario: 'worstCase', setup: fn, description: '...' }
```

### URL Parameter

```
/patina/?screenId=CART-PATINA-DARK
/patina/?screenId=MODAL-PAY-DEFAULT
/patina/?screenId=FLYOUT-NLA
```

When `?screenId=` is present, it takes precedence over all other URL params.

### Registry File

All Screen IDs are defined in [`src/data/screenIds.js`](https://github.com/shiva-harris/patina/blob/main/src/data/screenIds.js). When adding a new page, modal,
or flyout, register its Screen ID in this file in the same PR.

---

## Navigable Screen IDs

### Cart Page States

| Screen ID | Description | Source |
|-----------|-------------|--------|
| `CART-EMPTY` | Empty cart landing page | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-FILLED` | Cart with items (Worst Case) | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-PATINA` | Cart in Patina styling | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-PATINA-DARK` | Cart in Patina dark mode | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-CURRENT-DESIGN` | Cart in Today | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-SALE-MODE` | Cart with Sale banner | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-HOLIDAY-MODE` | Cart with Holiday banner | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-NLA` | Cart with NLA items | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-BACKORDER` | Cart with backorder items | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-PARTIAL` | Cart with partial availability | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |
| `CART-WORST-CASE` | Cart with all issue types | [`CartPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/CartPage.jsx) |

### Checkout Page States

| Screen ID | Description | Source |
|-----------|-------------|--------|
| `CHECKOUT-DEFAULT` | Standard checkout | [`CheckoutPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutPage.jsx) |
| `CHECKOUT-PATINA` | Checkout in Patina | [`CheckoutPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutPage.jsx) |
| `CHECKOUT-PATINA-DARK` | Checkout in Patina dark | [`CheckoutPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutPage.jsx) |
| `CHECKOUT-CURRENT-DESIGN` | Checkout in Today | [`CheckoutPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutPage.jsx) |

### Furniture Checkout

| Screen ID | Description | Source |
|-----------|-------------|--------|
| `FURNITURE-CHECKOUT` | Furniture checkout Patina | [`FurnitureCheckoutPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/furniture/FurnitureCheckoutPage.jsx) |
| `FURNITURE-CHECKOUT-DARK` | Furniture checkout dark mode | [`FurnitureCheckoutPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/furniture/FurnitureCheckoutPage.jsx) |

### Confirmation Pages

| Screen ID | Description | Source |
|-----------|-------------|--------|
| `CONFIRMATION-DEFAULT` | Standard confirmation | [`ConfirmationPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/ConfirmationPage.jsx) |
| `CONFIRMATION-PATINA` | Confirmation in Patina | [`ConfirmationPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/ConfirmationPage.jsx) |
| `CONFIRMATION-PATINA-DARK` | Confirmation in Patina dark | [`ConfirmationPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/ConfirmationPage.jsx) |
| `CONFIRMATION-CURRENT-DESIGN` | Confirmation in Today | [`ConfirmationPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/ConfirmationPage.jsx) |
| `FURNITURE-CONFIRMATION` | Furniture confirmation | [`FurnitureConfirmationPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/furniture/FurnitureConfirmationPage.jsx) |
| `FURNITURE-CONFIRMATION-DARK` | Furniture confirmation dark | [`FurnitureConfirmationPage.jsx`](https://github.com/shiva-harris/patina/blob/main/src/furniture/FurnitureConfirmationPage.jsx) |

### Modals

| Screen ID | Description | Source |
|-----------|-------------|--------|
| `MODAL-ADDR-LIST` | Address book modal | [`AddressBookModal.jsx#L130`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/AddressBookModal.jsx#L130) |
| `MODAL-PAY-DEFAULT` | Payment method modal | [`PaymentMethodModal.jsx#L58`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/PaymentMethodModal.jsx#L58) |
| `MODAL-GIFT-ITEMS` | Gift options modal | [`GiftOptionsModal.jsx#L161`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/GiftOptionsModal.jsx#L161) |
| `MODAL-LEGAL-TERMS` | Terms & Conditions | [`LegalModal.jsx#L54`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/LegalModal.jsx#L54) |
| `MODAL-LEGAL-PRIVACY` | Privacy Policy | [`LegalModal.jsx#L54`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/LegalModal.jsx#L54) |
| `MODAL-GIFT-CARD` | Gift card editor | [`GiftCardModal.jsx#L252`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/GiftCardModal.jsx#L252) |
| `MODAL-PERSONALIZATION` | Personalization editor | [`PersonalizationModal.jsx#L116`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/PersonalizationModal.jsx#L116) |
| `MODAL-EMAIL-PREVIEW` | Email preview (confirmation) | [`EmailPreviewModal.jsx#L95`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/EmailPreviewModal.jsx#L95) |
| `MODAL-ALLSTATE` | Allstate detail modal | [`AllstateModal.jsx#L219`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/AllstateModal.jsx#L219) |
| `MODAL-PROTECTION-PLAN` | Protection plan coverage | [`ProtectionPlanModal.jsx#L245`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/ProtectionPlanModal.jsx#L245) |
| `MODAL-SHARE-CART` | Share cart modal | [`ShareCartModal.jsx#L156`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/ShareCartModal.jsx#L156) |
| `MODAL-CART-BUILDER` | Cart builder overlay | [`CartBuilder.jsx#L478`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-builder/CartBuilder.jsx#L478) |
| `MODAL-ONBOARDING` | Onboarding walkthrough | [`OnboardingModal.jsx#L61`](https://github.com/shiva-harris/patina/blob/main/src/components/onboarding/OnboardingModal.jsx#L61) |
| `MODAL-SIGNIN-EMAIL` | Sign-in modal | [`SignInModal.jsx#L736`](https://github.com/shiva-harris/patina/blob/main/src/components/layout/SignInModal.jsx#L736) |

### Checkout Sign-In Gate Screens

| Screen ID | Description | Source |
|-----------|-------------|--------|
| `MODAL-CHECKOUT-GATE` | Gate: email entry | [`CheckoutSignInGate.jsx#L697`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutSignInGate.jsx#L697) |
| `MODAL-CHECKOUT-GATE-PASSWORD` | Gate: password | [`CheckoutSignInGate.jsx#L697`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutSignInGate.jsx#L697) |
| `MODAL-CHECKOUT-GATE-GUEST` | Gate: guest checkout | [`CheckoutSignInGate.jsx#L697`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutSignInGate.jsx#L697) |
| `MODAL-CHECKOUT-GATE-FORGOT` | Gate: forgot password | [`CheckoutSignInGate.jsx#L697`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutSignInGate.jsx#L697) |
| `MODAL-CHECKOUT-GATE-CODE` | Gate: verification code | [`CheckoutSignInGate.jsx#L697`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutSignInGate.jsx#L697) |
| `MODAL-CHECKOUT-GATE-MAGIC` | Gate: magic link | [`CheckoutSignInGate.jsx#L697`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutSignInGate.jsx#L697) |
| `MODAL-CHECKOUT-GATE-NEWPASS` | Gate: new password | [`CheckoutSignInGate.jsx#L697`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/CheckoutSignInGate.jsx#L697) |

### Flyout Panels

| Screen ID | Description | Source |
|-----------|-------------|--------|
| `FLYOUT-STORE-PICKER` | BOPIS store selector | [`StorePickerFlyout.jsx#L74`](https://github.com/shiva-harris/patina/blob/main/src/components/cart-page/StorePickerFlyout.jsx#L74) |
| `FLYOUT-MULTISHIP` | Multi-ship address assignment | [`MultiShipPanel.jsx#L76`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/MultiShipPanel.jsx#L76) |
| `FLYOUT-SMS-DEFAULT` | SMS notification settings | [`SMSSettingsPanel.jsx#L88`](https://github.com/shiva-harris/patina/blob/main/src/components/checkout/SMSSettingsPanel.jsx#L88) |
| `FLYOUT-NLA` | NLA inventory flyout | [`Flyout.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/flyout/Flyout.jsx) |
| `FLYOUT-BACKORDER` | Backorder resolution flyout | [`Flyout.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/flyout/Flyout.jsx) |
| `FLYOUT-PARTIAL` | Partial availability flyout | [`Flyout.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/flyout/Flyout.jsx) |
| `FLYOUT-WORST-CASE` | Worst case resolution flyout | [`Flyout.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/flyout/Flyout.jsx) |

### Dev Tools

| Screen ID | Description | Source |
|-----------|-------------|--------|
| `DEV-MASTER-CARD-LIST` | Master Card List | [`MasterCardList.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/dev/MasterCardList.jsx) |
| `DEV-ANALYTICS-PANEL` | Analytics panel | [`AnalyticsPanel.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/dev/AnalyticsPanel.jsx) |
| `DEV-SPLIT-SCREEN` | Split-screen comparison | [`SplitScreenContainer.jsx`](https://github.com/shiva-harris/patina/blob/main/src/components/dev/SplitScreenContainer.jsx) |

All Screen IDs are navigable via `goToScreenId('ID')` or `?screenId=ID` URL parameter.

---

## Dynamic Screen IDs (Badge-Only)

These Screen IDs appear as debug badges but are not in the navigable registry because they
are generated dynamically based on flyout state. Use `goToScreenId('FLYOUT-NLA')` etc. to
reach the flyout, then interact with it to reach specific screens.

### NLA / XBO Inventory Flyout

The inventory resolution flyout generates dynamic IDs based on the current state.
The format is: `FLYOUT-{MODE}-{TYPE}-{SCREEN}`

**Mode:**
- `GRP` = Grouped (multiple items of same type shown together)
- `UNG` = Ungrouped (items shown individually)

**Type:**
- `NLA` = No Longer Available (out of stock)
- `BO` = Extreme BackOrder (delivery > 60 days)
- `PART` = Partial Availability (some quantity available)

**Screen:**
- `SUMMARY` = Group summary showing all affected items (grouped mode only)
- `ITEM` = Single item detail view
- `ITEM-ALTS` = Single item with alternatives panel expanded

#### Grouped Mode

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-GRP-NLA-SUMMARY` | All NLA items listed as a group |
| `FLYOUT-GRP-NLA-ITEM` | Single NLA item detail |
| `FLYOUT-GRP-NLA-ITEM-ALTS` | Single NLA item with alternatives shown |
| `FLYOUT-GRP-BO-SUMMARY` | All backordered items listed as a group |
| `FLYOUT-GRP-BO-ITEM` | Single backorder item detail |
| `FLYOUT-GRP-BO-ITEM-ALTS` | Single backorder item with alternatives shown |
| `FLYOUT-GRP-PART-SUMMARY` | All partially available items listed as a group |
| `FLYOUT-GRP-PART-ITEM` | Single partial availability item detail |
| `FLYOUT-GRP-PART-ITEM-ALTS` | Single partial item with alternatives shown |

#### Ungrouped Mode

| Screen ID | Description |
|-----------|-------------|
| `FLYOUT-UNG-NLA-ITEM` | NLA item detail (no group summary) |
| `FLYOUT-UNG-NLA-ITEM-ALTS` | NLA item with alternatives shown |
| `FLYOUT-UNG-BO-ITEM` | Backorder item detail |
| `FLYOUT-UNG-BO-ITEM-ALTS` | Backorder item with alternatives shown |
| `FLYOUT-UNG-PART-ITEM` | Partial availability item detail |
| `FLYOUT-UNG-PART-ITEM-ALTS` | Partial item with alternatives shown |

---

## Modal-as-Flyout IDs (Badge-Only)

When the Control Panel's Modal Display setting is "Flyout", modals render as right-sliding
panels instead of centered popups. These get their own flyout-prefixed IDs:

| Screen ID | Equivalent Modal |
|-----------|-----------------|
| `FLYOUT-ADDR-LIST` | Address Book |
| `FLYOUT-PAY-DEFAULT` | Payment Method |
| `FLYOUT-GIFT-DEFAULT` | Gift Options |
| `FLYOUT-PROTECTION-PLAN` | Protection Plan |

---

## Sign-In Modal Screens (Badge-Only)

The Sign-In modal has multiple screens. The ID changes as the user progresses through the flow.

| Screen ID | Description |
|-----------|-------------|
| `MODAL-SIGNIN-EMAIL` | Email entry (initial screen) |
| `MODAL-SIGNIN-PASSWORD` | Password entry (existing account) |
| `MODAL-SIGNIN-NOTFOUND` | Account not found |
| `MODAL-SIGNIN-CREATE` | Create new account |
| `MODAL-SIGNIN-FORGOT` | Forgot password |
| `MODAL-SIGNIN-CODE` | 6-digit verification code entry |
| `MODAL-SIGNIN-MAGIC` | Magic link confirmation |
| `MODAL-SIGNIN-NEWPASS` | Set new password |

---

## Quick Reference by Page

### Cart Page
`CART-EMPTY`, `CART-FILLED`, `CART-PATINA`, `CART-PATINA-DARK`, `CART-CURRENT-DESIGN`, `CART-SALE-MODE`, `CART-HOLIDAY-MODE`, `CART-NLA`, `CART-BACKORDER`, `CART-PARTIAL`, `CART-WORST-CASE`, `MODAL-CART-BUILDER`, `MODAL-PROTECTION-PLAN`, `MODAL-ALLSTATE`, `MODAL-SHARE-CART`, `MODAL-GIFT-CARD`, `MODAL-PERSONALIZATION`, `FLYOUT-STORE-PICKER`

### Checkout Page
`CHECKOUT-DEFAULT`, `CHECKOUT-PATINA`, `CHECKOUT-PATINA-DARK`, `CHECKOUT-CURRENT-DESIGN`, `MODAL-ADDR-LIST`, `MODAL-PAY-DEFAULT`, `MODAL-GIFT-ITEMS`, `MODAL-LEGAL-TERMS`, `MODAL-LEGAL-PRIVACY`, `FLYOUT-SMS-DEFAULT`, `FLYOUT-MULTISHIP`, all `FLYOUT-*` inventory IDs, all `MODAL-CHECKOUT-GATE-*` screens

### Furniture Checkout
`FURNITURE-CHECKOUT`, `FURNITURE-CHECKOUT-DARK`

### Confirmation Page
`CONFIRMATION-DEFAULT`, `CONFIRMATION-PATINA`, `CONFIRMATION-PATINA-DARK`, `CONFIRMATION-CURRENT-DESIGN`, `FURNITURE-CONFIRMATION`, `FURNITURE-CONFIRMATION-DARK`, `MODAL-EMAIL-PREVIEW`

### Dev Tools
`DEV-MASTER-CARD-LIST`, `DEV-ANALYTICS-PANEL`, `DEV-SPLIT-SCREEN`

### Any Page
`MODAL-SIGNIN-EMAIL`, `MODAL-ONBOARDING`
