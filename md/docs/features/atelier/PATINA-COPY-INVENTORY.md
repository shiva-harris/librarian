# Patina Copy Inventory — All 15 Atelier Patinas

> Source: `src/data/patinaCopy.js` + 15 layout component directories in `src/layouts/`
> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

Every piece of user-facing copy that adapts to the active Atelier patina, from two sources:

1. **`patinaCopy.js`** — Centralized registry. Components call `getPatinaCopy(DS, key)` and
   fall back to default copy when the return is `null`. 74 call sites across 9 shared
   components.
2. **Layout components** — Hardcoded strings inside each patina's dedicated CartItemRow,
   OrderSummary, DeliveryGroup, and ProductCarousel. These are inline in JSX, not wired
   through the centralized system.

Production modes (Today, Patina) always receive `null` from `getPatinaCopy`
and use their own inline `DS.isPatina` / default copy logic. No production behavior is changed.

---

## Tone Guide

| Patina | Voice | CTA Example |
|------|-------|-------------|
| **Galleria** | Cool, minimal, editorial | Place Order |
| **Slab** | Brutalist industrial, blunt, no fluff | CONFIRM ORDER |
| **Meadow** | Pastoral, gentle, nature metaphors | Place Your Order |
| **Zen** | Contemplative, sparse, deliberate | Complete |
| **Bubblegum** | Playful, exclamatory, fun | Place My Order! |
| **Shadows** | Noir, dramatic, moody | Finalize Order |
| **Mainframe** | Retro computing, COBOL vibes, formal | SUBMIT ORDER |
| **Bauhaus** | Functional, geometric, precise | Order |
| **Solarpunk** | Optimistic, sustainable, community | Place Your Order |
| **Millennium** | Y2K nostalgia, digital, connected | Submit Order |
| **Broadsheet** | Newspaper editorial, formal, authoritative | Confirm Purchase |

---

## Source 1: patinaCopy.js Key Reference

### Cart Page Keys

| Key | Galleria | Slab | Meadow |
|-----|---------|------|--------|
| `cart.heading` | Cart | CART | Your Basket |
| `cart.emptyMessage` | Nothing here yet. | Cart is empty. Add items to proceed. | Your basket is empty — time to gather something lovely. |
| `cart.startShopping` | Browse | SHOP NOW | Explore |
| `cart.signIn` | — | — | — |
| `cart.trackOrder` | Track Order | — | — |
| `cart.continueShopping` | Continue Browsing | CONTINUE | Keep Exploring |
| `cart.trendingHeading` | Curated For You | FEATURED | Fresh Picks |
| `cart.recentlyViewedHeading` | Previously Viewed | RECENT | Recently Admired |
| `cart.savedForLater` | — | — | — |

| Key | Zen | Bubblegum | Shadows | Mainframe | Bauhaus |
|-----|-----|-----------|---------|-----------|---------|
| `cart.heading` | Cart | Your Cart! | Your Cart | SHOPPING CART | Cart |
| `cart.emptyMessage` | Empty. A fresh beginning. | Your cart is sooo empty! Let's fix that! | Nothing here. The shelves are bare. | NO ITEMS IN CART. READY FOR INPUT. | Empty cart. Begin selecting. |
| `cart.startShopping` | Begin | Let's Shop! | Browse | BEGIN SHOPPING | Shop |
| `cart.continueShopping` | Continue | Keep Going! | Continue | RESUME SHOPPING | Continue |
| `cart.trendingHeading` | Considered | What's Hot! | Noteworthy | RECOMMENDED ITEMS | Selected |
| `cart.recentlyViewedHeading` | Revisited | You Loved These! | Previously Seen | RECENTLY ACCESSED | Recent |

| Key | Solarpunk | Millennium | Broadsheet |
|-----|-----------|------------|------------|
| `cart.heading` | Your Cart | Shopping Cart | Shopping Cart |
| `cart.emptyMessage` | Your cart is empty — let's find something sustainable and beautiful. | Cart empty. Start adding items. | Your cart contains no items at this time. |
| `cart.startShopping` | Explore | Start Shopping | Browse Collection |
| `cart.continueShopping` | Keep Exploring | Continue Shopping | Return to Shopping |
| `cart.trendingHeading` | Community Favorites | Trending | Editor's Selections |
| `cart.recentlyViewedHeading` | Recently Explored | Recently Viewed | Previously Browsed |

### Cart Layout Keys (declared in patinaCopy.js, not yet wired to layout components)

These keys are forward-declared for future centralization. Currently, the layout
components use hardcoded strings instead (documented in Source 2 below). Five patinas
(Slab, Meadow, Zen, Bubblegum, Shadows) define these keys:

| Key | Slab | Meadow | Zen | Bubblegum | Shadows |
|-----|------|--------|-----|-----------|---------|
| `cart.removeButton` | REMOVE | Uproot | Remove | Bye Bye! | Discard |
| `cart.saveButton` | STASH | Set Aside | Save | Save for Later! | Stash |
| `cart.giftCheckbox` | GIFT | Bundle as a gift | Gift | It's a gift! | A gift, sent in secret |
| `cart.protectionAdd` | PROTECT | Add Shelter | Protect | Protect It! | Insure Against Fate |
| `cart.protectionAdded` | COVERED | Sheltered | Protected | Yay, Protected! | Under Watch |
| `cart.protectionDetails` | DETAILS | What's sheltered → | Coverage | What do I get?! | The fine print |
| `cart.saleLabel` | REDUCED | Fresh Price | Reduced | On Sale! | Marked down |
| `cart.clearanceLabel` | CLEARANCE | Last Harvest | — | Clearance Deal! | Last call |
| `cart.deliveryPrefix` | DELIVERY: | Blossoming your way | *(empty)* | Arriving | Expected |
| `cart.noImage` | NO IMAGE | Still growing | Awaiting | Pic coming soon! | Unseen |
| `cart.promoApplyButton` | APPLY | Plant | Apply | Apply! | Apply |
| `cart.promoPlaceholder` | CODE | Enter code | Code | Enter code here! | Enter code |
| `cart.promoRemoveButton` | REMOVE | Uproot | Remove | Oops, undo! | Void |
| `cart.promoAppliedSuffix` | — | planted | — | — nice one! | — redeemed |
| `cart.shippingPending` | TBD | Calculated at gathering | Later | Coming soon! | Revealed at checkout |

### Sign-In Banner Keys

| Key | Galleria | Slab | Meadow |
|-----|---------|------|--------|
| `signIn.linkText` | Sign in | LOG IN | Come on in |
| `signIn.signedOut` | to access your account details. | — Account. Addresses. Cards. Done. | — sign in and your garden of saved details awaits. Or browse as a guest — no pressure at all. |
| `signIn.signedIn` | Welcome back, {name}. Your account details are on file. | {NAME}. Logged in. Account loaded. | Welcome back, {name}. Your garden of saved details awaits. |

| Key | Zen | Bubblegum | Shadows | Mainframe | Bauhaus |
|-----|-----|-----------|---------|-----------|---------|
| `signIn.linkText` | Enter | Hey, sign in! | Step into the light | AUTHENTICATE_USER | Sign In |
| `signIn.signedOut` | — your details are remembered. | — your addresses, cards, and rewards are all saved and ready to go! Or shop as a guest — that's cool too! | — sign in to reveal your saved addresses, payment methods, and rewards. Or slip through as a guest. | // Access saved credentials, addresses, payment methods. Guest checkout also available. | — account data loaded on access. |
| `signIn.signedIn` | Welcome, {name}. | Yay! Welcome back, {name}! Your stuff is all saved and ready! | Welcome back, {name}. Your details linger in the shadows, right where you left them. | WELCOME {NAME}. Credentials loaded. Session buffer ready. | Welcome, {name}. Account data loaded. |

| Key | Solarpunk | Millennium | Broadsheet |
|-----|-----------|------------|------------|
| `signIn.linkText` | Join the community | Log In | Establish your identity |
| `signIn.signedOut` | — sign in to access your sustainable profile, saved details, and rewards. Or continue as a guest. | — your digital profile is synced and ready. Or continue as a guest. | — sign in to access your account particulars, saved addresses, and payment details. Guest checkout is also available. |
| `signIn.signedIn` | Welcome back, {name}. Your sustainable profile is ready. | Welcome back, {name}. Your digital profile is synced and ready. | Good day, {name}. Your account particulars remain on file. |

### Checkout Keys

| Key | Galleria | Slab | Meadow |
|-----|---------|------|--------|
| `checkout.heading` | Checkout | CHECKOUT | Checkout |
| `checkout.placeOrder` | Place Order | CONFIRM ORDER | Place Your Order |
| `checkout.shippingHeading` | Delivery Address | SHIPPING | Delivery Address |
| `checkout.paymentHeading` | Payment | PAYMENT | Payment Details |
| `checkout.giftHeading` | Gift Options | GIFT | — |
| `checkout.smsHeading` | Text Notifications | NOTIFICATIONS | Stay Updated |
| `checkout.reviewHeading` | Review | — | — |
| `checkout.legalPrefix` | By placing your order, you agree to our | By ordering, you accept our | By placing your order, you agree to our |
| `checkout.orderProtected` | Your order is protected. | ORDER PROTECTED. | Your order is safe with us. |
| `checkout.estimatedDelivery` | Estimated Delivery | DELIVERY DATE | Estimated Delivery Date |

| Key | Zen | Bubblegum | Shadows | Mainframe | Bauhaus |
|-----|-----|-----------|---------|-----------|---------|
| `checkout.heading` | Checkout | Checkout! | Checkout | CHECKOUT PROCEDURE | Checkout |
| `checkout.placeOrder` | Complete | Place My Order! | Finalize Order | SUBMIT ORDER | Order |
| `checkout.shippingHeading` | Destination | Where Should We Send It? | Shipping Address | SHIPPING DESTINATION | Address |
| `checkout.paymentHeading` | Payment | Payment Time! | Payment Method | PAYMENT AUTHORIZATION | Payment |
| `checkout.smsHeading` | — | Text Me! | — | NOTIFICATION PREFERENCES | — |
| `checkout.legalPrefix` | By continuing, you agree to our | By placing your order, you agree to our | By proceeding, you agree to our | BY SUBMITTING, YOU ACCEPT | By ordering, you accept our |
| `checkout.orderProtected` | Protected. | Your order is totally protected! | Your transaction is secure. | ORDER SECURED. ENCRYPTION ACTIVE. | Order protected. |
| `checkout.estimatedDelivery` | Delivery | Estimated Delivery Date! | Estimated Delivery | ESTIMATED DELIVERY DATE | Delivery |

| Key | Solarpunk | Millennium | Broadsheet |
|-----|-----------|------------|------------|
| `checkout.heading` | Checkout | Secure Checkout | Checkout |
| `checkout.placeOrder` | Place Your Order | Submit Order | Confirm Purchase |
| `checkout.shippingHeading` | Delivery Address | Shipping Info | Delivery Address |
| `checkout.paymentHeading` | Payment | Payment Info | Payment Details |
| `checkout.legalPrefix` | By placing your order, you agree to our | By continuing, you agree to our | By completing this purchase, you accept our |
| `checkout.orderProtected` | Your order is in good hands. | Secure checkout. Your order is protected. | Your order is duly protected. |
| `checkout.estimatedDelivery` | Estimated Delivery | Estimated Delivery | Estimated Delivery Date |

### Delivery Description Keys

| Key | Galleria | Slab | Meadow |
|-----|---------|------|--------|
| `checkout.whiteGloveDescription` | Full-service delivery, placement, and packaging removal. | Full delivery, setup, packaging removal. | Delivered, placed in your room, and packaging taken away. |
| `checkout.doorstepLabel` | Doorstep Delivery | DOORSTEP | Doorstep Delivery |
| `checkout.doorstepDescription` | Delivered to your door. | To your door. | Carefully delivered to your door. |
| `checkout.addGiftOptions` | Gift Options | GIFT OPTIONS | Add Gift Options |
| `checkout.giftCardButton` | + Gift Cards or Reward Certificates | + GIFT CARDS | + Add Gift Cards or Reward Certificates |

| Key | Zen | Bubblegum | Shadows | Mainframe | Bauhaus |
|-----|-----|-----------|---------|-----------|---------|
| `checkout.whiteGloveDescription` | Delivery. Placement. Packaging removed. | We'll deliver, set up, and take away all the packaging! | In-home delivery, placement, and debris removal. | FULL-SERVICE DELIVERY, PLACEMENT, AND REMOVAL OF PACKAGING. | Delivery. Placement. Packaging removed. |
| `checkout.doorstepLabel` | Doorstep | Doorstep Delivery | Doorstep Delivery | DOORSTEP DELIVERY | Doorstep |
| `checkout.doorstepDescription` | To your door. | Delivered right to your door! | Left at your door. | DELIVERED TO DOORSTEP. | To your door. |
| `checkout.addGiftOptions` | Gift Options | Make It a Gift! | Gift Options | ADD GIFT OPTIONS | Gift |
| `checkout.giftCardButton` | + Gift Cards | + Add Gift Cards or Rewards! | + Gift Cards or Reward Certificates | > ADD GIFT CARD // REWARD CERTIFICATE | + Gift Cards |

| Key | Solarpunk | Millennium | Broadsheet |
|-----|-----------|------------|------------|
| `checkout.whiteGloveDescription` | Delivered, placed in your home, and packaging responsibly recycled. | Full-service delivery, setup, and packaging removal. | Full-service in-home delivery, placement, and packaging removal. |
| `checkout.doorstepLabel` | Doorstep Delivery | Doorstep Delivery | Doorstep Delivery |
| `checkout.doorstepDescription` | Delivered to your doorstep. | Delivered to your door. | Delivered to your doorstep. |
| `checkout.addGiftOptions` | Add Gift Options | Add Gift Options | Add Gift Options |
| `checkout.giftCardButton` | + Add Gift Cards or Reward Certificates | + Add Gift Cards or Rewards | + Add Gift Cards or Reward Certificates |

### Error Message Keys

| Key | Galleria |
|-----|---------|
| `checkout.errorServerTitle` | An error occurred |
| `checkout.errorServerMessage` | Something went wrong on our end. Please try again. |
| `checkout.errorDeclineTitle` | Payment unsuccessful |
| `checkout.errorDeclineMessage` | This card could not be processed. Please try another. |
| `checkout.errorCvvTitle` | Verification failed |
| `checkout.errorCvvMessage` | The security code did not match. Please re-enter. |
| `checkout.errorInsufficientTitle` | Payment unsuccessful |
| `checkout.errorInsufficientMessage` | Insufficient funds. Please try a different card. |

| Key | Slab | Meadow | Zen |
|-----|------|--------|-----|
| `checkout.errorServerTitle` | SERVER ERROR | Something went wrong | An error occurred |
| `checkout.errorServerMessage` | Something broke. Try again. | We ran into an issue on our end. Please try again. | Please try again. |
| `checkout.errorDeclineTitle` | PAYMENT FAILED | This payment couldn't go through | Payment unsuccessful |
| `checkout.errorDeclineMessage` | Card declined. Use another. | Please try a different payment method. | Try another card. |
| `checkout.errorCvvTitle` | CVV MISMATCH | The security code didn't match | Code mismatch |
| `checkout.errorCvvMessage` | Security code wrong. Re-enter. | Please check the code on your card and try again. | Re-enter security code. |
| `checkout.errorInsufficientTitle` | INSUFFICIENT FUNDS | This card doesn't have enough funds | Insufficient balance |
| `checkout.errorInsufficientMessage` | Not enough balance. Use another card. | Try another card and we'll get you sorted. | Try a different card. |

| Key | Bubblegum | Shadows | Mainframe |
|-----|-----------|---------|-----------|
| `checkout.errorServerTitle` | Oops! Something went wrong! | Something went wrong | SYSTEM ERROR |
| `checkout.errorServerMessage` | Don't worry — just give it another try! | A problem on our end. Try again. | INTERNAL FAULT DETECTED. RETRY TRANSACTION. |
| `checkout.errorDeclineTitle` | Oh no, that card was declined! | Transaction failed | PAYMENT AUTHORIZATION FAILED |
| `checkout.errorDeclineMessage` | No biggie — try a different card! | That card was declined. Try another. | CARD DECLINED. SELECT ALTERNATE PAYMENT. |
| `checkout.errorCvvTitle` | Hmm, that code didn't match! | Verification failed | CVV VERIFICATION ERROR |
| `checkout.errorCvvMessage` | Check the back of your card and try again! | Security code mismatch. Re-enter. | SECURITY CODE DOES NOT MATCH. RE-ENTER. |
| `checkout.errorInsufficientTitle` | Uh oh, not enough funds! | Insufficient funds | INSUFFICIENT FUNDS ON FILE |
| `checkout.errorInsufficientMessage` | Try another card — you've got this! | The card came up short. Use another. | BALANCE INSUFFICIENT. SELECT ALTERNATE CARD. |

| Key | Bauhaus | Solarpunk | Millennium |
|-----|---------|-----------|------------|
| `checkout.errorServerTitle` | Error | Something went wrong | Server Error |
| `checkout.errorServerMessage` | Server error. Retry. | We hit a snag on our end. Please try again. | Something went wrong. Please try again. |
| `checkout.errorDeclineTitle` | Payment failed | This payment didn't go through | Payment Error |
| `checkout.errorDeclineMessage` | Card declined. Try another. | Try a different payment method. | Card declined. Try a different one. |
| `checkout.errorCvvTitle` | CVV error | Security code didn't match | CVV Mismatch |
| `checkout.errorCvvMessage` | Code mismatch. Re-enter. | Please check the code and re-enter. | Security code incorrect. Re-enter. |
| `checkout.errorInsufficientTitle` | Insufficient funds | Insufficient funds | Insufficient Funds |
| `checkout.errorInsufficientMessage` | Try a different card. | Please try a different card. | Balance too low. Try another card. |

| Key | Broadsheet |
|-----|------------|
| `checkout.errorServerTitle` | Technical Difficulty |
| `checkout.errorServerMessage` | An error has occurred. Please attempt your transaction again. |
| `checkout.errorDeclineTitle` | Payment Not Processed |
| `checkout.errorDeclineMessage` | The card on file was declined. Please select another. |
| `checkout.errorCvvTitle` | Verification Failure |
| `checkout.errorCvvMessage` | The security code provided does not match. Please re-enter. |
| `checkout.errorInsufficientTitle` | Insufficient Funds |
| `checkout.errorInsufficientMessage` | The card has insufficient balance. Please try another. |

### Furniture Checkout Keys

| Key | Galleria | Slab | Meadow |
|-----|---------|------|--------|
| `furniture.phoneLabel` | Contact number for delivery coordination | Phone number for delivery | We'll reach out to arrange your delivery |
| `furniture.phoneDescription` | Our team will reach out to schedule. | Required for scheduling. | Our team will find a time that suits you. |
| `furniture.phonePlaceholder` | Phone number | — | — |
| `furniture.phoneErrorTitle` | Phone number needed | PHONE REQUIRED | Just one more thing |
| `furniture.phoneErrorMessage` | We need a contact number to coordinate your delivery. | Add a phone number for delivery scheduling. | We need your number to coordinate your delivery. |
| `furniture.phoneSubmit` | Continue | SUBMIT | Continue |
| `furniture.smsHeading` | Text Updates | — | — |
| `furniture.reviewHeading` | Review Your Order | ORDER REVIEW | Review Your Order |
| `furniture.reviewSubheading` | Please verify the details below. | — | Take a moment to make sure everything feels right. |
| `furniture.supportCopy` | Questions? Call {phone} or | — | — |
| `furniture.supportChat` | Chat with a Specialist | Chat | Chat with Us |

| Key | Zen | Bubblegum | Shadows | Mainframe | Bauhaus |
|-----|-----|-----------|---------|-----------|---------|
| `furniture.phoneLabel` | A number where we can reach you | We'll call to set up your delivery! | Phone number for delivery arrangements | TELEPHONE NUMBER FOR DELIVERY COORDINATION | Phone for delivery scheduling |
| `furniture.phoneDescription` | For delivery coordination. | So exciting — we'll find the perfect time! | The delivery team will be in touch. | DELIVERY DEPARTMENT WILL CONTACT FOR SCHEDULING. | Required for coordination. |
| `furniture.phoneErrorTitle` | One detail remains | Oops! We need your number! | Missing information | INPUT REQUIRED: TELEPHONE | Phone required |
| `furniture.phoneErrorMessage` | A phone number is needed for delivery. | Just pop in your phone number so we can schedule your delivery! | A phone number is required to arrange delivery. | TELEPHONE NUMBER MANDATORY FOR DELIVERY PROCESSING. | Enter a phone number for delivery. |
| `furniture.phoneSubmit` | Continue | Got It! | Proceed | ENTER | Submit |
| `furniture.reviewHeading` | Review | Almost There! | Review Your Order | ORDER REVIEW | Review |
| `furniture.reviewSubheading` | Pause. Review. Proceed with intention. | Let's make sure everything looks perfect! | — | VERIFY ALL FIELDS BEFORE SUBMISSION. | — |
| `furniture.supportChat` | Speak with Us | Chat With Us! | Speak to Someone | CONTACT SUPPORT | Support |

| Key | Solarpunk | Millennium | Broadsheet |
|-----|-----------|------------|------------|
| `furniture.phoneLabel` | We'll coordinate your delivery together | Phone number for delivery | Telephone for delivery arrangement |
| `furniture.phoneDescription` | Our team will find a time that works for your household. | Our team will call to schedule. | Our delivery department will contact you to schedule. |
| `furniture.phoneErrorTitle` | One more detail | Phone number needed | Telephone required |
| `furniture.phoneErrorMessage` | We need a phone number to coordinate your delivery. | Please enter a phone number for delivery scheduling. | A telephone number is necessary for delivery coordination. |
| `furniture.phoneSubmit` | Continue | OK | Confirm |
| `furniture.reviewHeading` | Review Your Order | Order Review | Order Review |
| `furniture.reviewSubheading` | Make sure everything looks right before we proceed. | — | Please review the particulars of your order. |
| `furniture.supportChat` | Talk to Our Team | Live Chat | Contact Support |

### Order Summary Keys

| Key | Galleria | Slab | Meadow |
|-----|---------|------|--------|
| `summary.heading` | Summary | TOTAL | Your Harvest |
| `summary.subtotal` | Subtotal | — | — |
| `summary.shipping` | Delivery | — | — |
| `summary.tax` | Tax | — | — |
| `summary.total` | Total | — | — |
| `summary.promoPlaceholder` | Promo code | — | — |
| `summary.promoLabel` | Promo code | PROMO CODE | Have a seedling code? |
| `summary.checkoutCta` | Checkout | CHECKOUT | Gather & Go |
| `summary.freeShipping` | Complimentary | FREE | Complimentary |

| Key | Zen | Bubblegum | Shadows | Mainframe | Bauhaus |
|-----|-----|-----------|---------|-----------|---------|
| `summary.heading` | Summary | Your Haul! | The Reckoning | — | — |
| `summary.promoLabel` | Promo | Got a code?! | Promo code | ENTER PROMOTIONAL CODE | Promo |
| `summary.checkoutCta` | Continue | Let's Checkout! | Seal the Deal | — | — |
| `summary.freeShipping` | Free | Free! | — | — | — |

| Key | Solarpunk | Millennium | Broadsheet |
|-----|-----------|------------|------------|
| `summary.promoLabel` | Have a promo code? | Promo code | Promotional Code |

### Order Summary Layout Keys (declared in patinaCopy.js, not yet wired)

Five patinas define these keys for future centralization:

| Key | Slab | Meadow | Zen | Bubblegum | Shadows |
|-----|------|--------|-----|-----------|---------|
| `summary.subtotalLabel` | SUBTOTAL | Subtotal | Subtotal | Subtotal | Subtotal |
| `summary.savingsLabel` | SAVINGS | Seeds Saved | Saved | You saved! Woohoo! | A reprieve |
| `summary.shippingLabel` | SHIPPING | Delivery | Shipping | Shipping | Shipping |
| `summary.totalLabel` | TOTAL | Your Harvest Total | Total | Grand Total! | The Sum |
| `summary.legalText` | BY ORDERING, YOU ACCEPT OUR TERMS + PRIVACY. | By gathering your order, you agree to our terms of use and privacy policy. | Terms apply. | By shopping with us, you agree to our terms and privacy policy! | By proceeding, you accept the terms. No turning back. |

### Confirmation Page Keys

| Key | Galleria | Slab | Meadow |
|-----|---------|------|--------|
| `confirmation.heading` | Order Confirmed | ORDER CONFIRMED | Order Placed |
| `confirmation.subheading` | Thank you for your order. | Your order has been placed. | Thank you — your order is on its way. |
| `confirmation.orderNumberLabel` | Order number: | Order number: | Your order number is: |
| `confirmation.emailReceiptLabel` | Receipt sent to | Receipt sent to | Your receipt will arrive at |
| `confirmation.printButton` | Print | PRINT | Print your order details |
| `confirmation.emailPreviewButton` | Preview Email | VIEW EMAIL | Preview Email |
| `confirmation.conciergeHeading` | Your dedicated concierge | YOUR CONCIERGE | Your personal guide |
| `confirmation.conciergeMessage` | A specialist will follow up on your order. | A specialist will contact you. | We'll reach out to make sure everything arrives just right. |
| `confirmation.shippingDetailsHeading` | Delivery Details | SHIPPING DETAILS | Delivery Details |

| Key | Zen | Bubblegum | Shadows | Mainframe | Bauhaus |
|-----|-----|-----------|---------|-----------|---------|
| `confirmation.heading` | Complete | Yay! Order Placed! | Order Confirmed | ORDER PROCESSED SUCCESSFULLY | Confirmed |
| `confirmation.subheading` | Your order has been placed. Rest easy. | Your order is confirmed — we're so excited for you! | The details are settled. Your order is underway. | YOUR ORDER HAS BEEN ENTERED INTO THE SYSTEM. | Order placed successfully. |
| `confirmation.orderNumberLabel` | Order: | Your order number is: | Order number: | ORDER NUMBER: | Order: |
| `confirmation.emailReceiptLabel` | Receipt sent to | Your receipt is heading to | A receipt will be sent to | RECEIPT DISPATCHED TO | Receipt to |
| `confirmation.printButton` | Print | Print It! | Print Details | PRINT ORDER | Print |
| `confirmation.emailPreviewButton` | Email | Preview Email! | Preview Email | PREVIEW EMAIL | Email |
| `confirmation.conciergeHeading` | Your guide | Your personal shopper! | Your assigned specialist | ASSIGNED REPRESENTATIVE | Concierge |
| `confirmation.conciergeMessage` | Someone will follow up. | Someone amazing will follow up with you! | Someone will be in touch regarding your order. | A REPRESENTATIVE WILL FOLLOW UP ON YOUR ORDER. | Follow-up will be arranged. |
| `confirmation.shippingDetailsHeading` | Delivery | Shipping Details! | Shipping Details | SHIPPING ORDER DETAILS | Shipping |

| Key | Solarpunk | Millennium | Broadsheet |
|-----|-----------|------------|------------|
| `confirmation.heading` | Order Confirmed | Order Submitted! | Purchase Confirmed |
| `confirmation.subheading` | Thank you for your thoughtful purchase. | Your order has been successfully placed. | Your order has been received and will be dispatched in due course. |
| `confirmation.orderNumberLabel` | Your order number is: | Order number: | Your order number: |
| `confirmation.emailReceiptLabel` | Your receipt is on its way to | Receipt will be emailed to | A receipt shall be dispatched to |
| `confirmation.printButton` | Print your details | Print Receipt | Print Order |
| `confirmation.emailPreviewButton` | Preview Email | Preview Email | Preview Correspondence |
| `confirmation.conciergeHeading` | Your community liaison | Your account specialist | Your appointed liaison |
| `confirmation.conciergeMessage` | We'll reach out to make sure everything arrives well. | A specialist will follow up shortly. | A representative will be in contact regarding your order. |
| `confirmation.shippingDetailsHeading` | Delivery Details | Shipping Details | Dispatch Details |

---

## Source 2: Layout Component Copy

Hardcoded strings in the layout slot components (`src/layouts/<patina>/`). These are
inline in JSX, not pulled from `patinaCopy.js`. Organized by patina, then by component.

### Galleria

**GalleriaCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | Remove |
| Save button | Save |
| Gift checkbox | Send as gift |
| Delivery prefix | Arrives {deliveryText} |
| Protection (not added) | Add Protection |
| Protection (added) | Protection Added |
| Protection details | What's Covered |
| Sale label | Sale / Clearance |

**GalleriaOrderSummary.jsx:** Uses `getPatinaCopy` for heading, CTA, promo label,
free shipping label.

### Slab

**SlabCartItemRow.jsx:** Uses patinaCopy keys `cart.removeButton`, `cart.saveButton`,
etc. (defined but not yet wired via `getPatinaCopy`). Currently hardcodes via the
patinaCopy.js declarations.

| Element | Copy |
|---------|------|
| Remove button | REMOVE |
| Save button | STASH |
| Gift checkbox | GIFT |
| Delivery prefix | DELIVERY: {deliveryText} |
| Protection (not added) | PROTECT |
| Protection (added) | COVERED |
| Protection details | DETAILS |
| Sale label | REDUCED / CLEARANCE |
| No image fallback | NO IMAGE |

**SlabOrderSummary.jsx:** Uses `getPatinaCopy` for heading (`TOTAL`), promo label
(`PROMO CODE`), CTA (`CHECKOUT`), free shipping (`FREE`).

### Meadow

**MeadowCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | Uproot |
| Save button | Set Aside |
| Gift checkbox | Bundle as a gift |
| Delivery prefix | Blossoming your way {deliveryText} |
| Protection (not added) | Add Shelter |
| Protection (added) | Sheltered |
| Protection details | What's sheltered → |
| Sale label | Fresh Price / Last Harvest |
| No image fallback | Still growing |

**MeadowOrderSummary.jsx:**

| Element | Copy |
|---------|------|
| Heading | Your Harvest |
| Subtotal label | Subtotal |
| Savings label | Seeds Saved |
| Shipping label | Delivery |
| Total label | Your Harvest Total |
| Free shipping | Complimentary |
| CTA | Gather & Go |
| Legal text | By gathering your order, you agree to our terms of use and privacy policy. |

### Zen

**ZenCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | Remove |
| Save button | Save |
| Gift checkbox | Gift |
| Delivery prefix | *(empty)* |
| Protection (not added) | Protect |
| Protection (added) | Protected |
| Protection details | Coverage |
| Sale label | Reduced |
| No image fallback | Awaiting |

**ZenOrderSummary.jsx:**

| Element | Copy |
|---------|------|
| Heading | Summary |
| Subtotal label | Subtotal |
| Savings label | Saved |
| Shipping label | Shipping |
| Total label | Total |
| Free shipping | Free |
| CTA | Continue |
| Legal text | Terms apply. |

### Bubblegum

**BubblegumCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | Bye Bye! |
| Save button | Save for Later! |
| Gift checkbox | It's a gift! |
| Delivery prefix | Arriving {deliveryText} |
| Protection (not added) | Protect It! |
| Protection (added) | Yay, Protected! |
| Protection details | What do I get?! |
| Sale label | On Sale! / Clearance Deal! |
| No image fallback | Pic coming soon! |

**BubblegumOrderSummary.jsx:**

| Element | Copy |
|---------|------|
| Heading | Your Haul! |
| Subtotal label | Subtotal |
| Savings label | You saved! Woohoo! |
| Shipping label | Shipping |
| Total label | Grand Total! |
| Free shipping | Free! |
| CTA | Let's Checkout! |
| Legal text | By shopping with us, you agree to our terms and privacy policy! |

### Shadows

**ShadowsCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | Discard |
| Save button | Stash |
| Gift checkbox | A gift, sent in secret |
| Delivery prefix | Expected {deliveryText} |
| Protection (not added) | Insure Against Fate |
| Protection (added) | Under Watch |
| Protection details | The fine print |
| Sale label | Marked down / Last call |
| No image fallback | Unseen |

**ShadowsOrderSummary.jsx:**

| Element | Copy |
|---------|------|
| Heading | The Reckoning |
| Subtotal label | Subtotal |
| Savings label | A reprieve |
| Shipping label | Shipping |
| Total label | The Sum |
| CTA | Seal the Deal |
| Legal text | By proceeding, you accept the terms. No turning back. |

### Mainframe

**MainframeCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | > REMOVE_ITEM |
| Save button | > STASH_ITEM |
| Gift toggle (off) | [_] GIFT_FLAG: DISABLED |
| Gift toggle (on) | [X] GIFT_FLAG: ENABLED |
| Delivery prefix | DELIVERY_WINDOW: {deliveryText} |
| Delivery surcharge | DELIVERY_SURCHARGE: +${amount} |
| Protection (not added) | [_] ENABLE_PROTECTION_PLAN |
| Protection (added) | [+] PROTECTION_PLAN: ENABLED ... [SELECTED] |
| Protection details | >>> VIEW_COVERAGE_MANIFEST |
| Promo viz | [PROMO] {code} APPLIED |

### Bauhaus

**BauhausCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | Remove |
| Save button | Save |
| Gift checkbox | This is a gift |
| Delivery prefix | Arrives {deliveryText} |
| Protection (not added) | Add Protection |
| Protection (added) | Protected |
| Protection details | What's Covered |
| Sale label | SALE / CLEARANCE |

### Solarpunk

**SolarpunkCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | Remove |
| Save button | Set aside for later |
| Gift checkbox | Share as a gift |
| Delivery prefix | On its way {deliveryText} |
| Protection (not added) | Add sustainable protection |
| Protection (added) | Protected |
| Protection details | What's covered? |

### Millennium

**MillenniumCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | Delete |
| Save button | Bookmark |
| Gift checkbox | Send as e-gift |
| Protection (not added) | Add Digital Protection |
| Protection (added) | Digital Protection Active |
| Protection details | Details |
| Promo viz | > {code} applied |

### Broadsheet

**BroadsheetCartItemRow.jsx:**

| Element | Copy |
|---------|------|
| Remove button | Remove from catalogue |
| Save button | Set Aside |
| Gift checkbox | This item is intended as a gift |
| Protection (not added) | Enrol in Protection |
| Protection (added) | Protection Enrolled |
| Protection details | Coverage Details |
| Promo viz | Promotional concession applied: {code} |

## Wiring Reference

74 `getPatinaCopy()` call sites across these components:

| Component | Call Sites | Keys Used |
|-----------|-----------|-----------|
| `FurnitureCheckoutPage.jsx` | 33 | checkout.*, furniture.*, summary.promoLabel |
| `CheckoutPage.jsx` | 12 | checkout.errorServer*, checkout.errorDecline*, checkout.errorCvv*, checkout.errorInsufficient*, checkout.estimatedDelivery, checkout.whiteGlove*, checkout.doorstep* |
| `ConfirmationPage.jsx` | 9 | confirmation.orderNumberLabel, confirmation.emailReceiptLabel, confirmation.printButton, confirmation.emailPreviewButton, confirmation.conciergeHeading, confirmation.conciergeMessage, confirmation.shippingDetailsHeading |
| `CartPage.jsx` | 5 | cart.startShopping, cart.signIn, cart.trackOrder, cart.trendingHeading |
| `CartOrderSummary.jsx` | 5 | summary.heading, summary.checkoutCta, summary.promoPlaceholder |
| `SupportBanner.jsx` | 3 | furniture.supportCopy, furniture.supportChat |
| `OrderReviewSection.jsx` | 2 | furniture.reviewHeading, furniture.reviewSubheading |
| `SiteChrome.jsx` | 1 | cart.recentlyViewedHeading |
| `SlabOrderSummary.jsx` | 5 | summary.heading, summary.promoLabel, summary.checkoutCta, summary.freeShipping |

### How It Works

```jsx
import { getPatinaCopy } from '../data/patinaCopy.js';

// Returns patina-specific text, or null for production modes
const copy = getPatinaCopy(DS, 'checkout.placeOrder');

// Use with fallback to existing logic
<button>{copy || (DS.isPatina ? 'Place Your Order' : 'Place Order')}</button>
```

Production modes (Today, Patina) always get `null` from `getPatinaCopy`,
falling through to their existing `DS.isPatina` / default copy logic. No production
behavior is changed.

### Centralization Status

Copy delivery follows two patterns:

1. **Centralized via `getPatinaCopy()`** — Shared components (CheckoutPage, CartPage,
   ConfirmationPage, FurnitureCheckoutPage) call `getPatinaCopy` at 74 call sites. All
   15 patinas define values for these keys.

2. **Hardcoded in layout components** — Each patina's dedicated layout components
   (CartItemRow, OrderSummary, DeliveryGroup, ProductCarousel) have strings inline
   in JSX. Five patinas (Slab, Meadow, Zen, Bubblegum, Shadows) have forward-declared
   `cart.*` and `summary.*` keys in patinaCopy.js for future centralization, but these
   keys are not yet consumed by any component.
