# COPY-INVENTORY.md — User-Facing Copy Catalog


> Created: 2026-03-12 | Last updated: 2026-04-04 | v1.0.8.52

Every user-facing string in Patina, organized by component and category.
Used for the copy & voice audit (v0.9.96.3) to ensure consistent tone across the experience.

![Shopping cart page — Pottery Barn, Patina mode](../screenshots/cart-filled-pottery-barn.png)

---

## Cart Page

### Headers & Labels
| ID | String | File | Notes |
|----|--------|------|-------|
| `cart.title` | "Shopping Cart" | CartPage.jsx | Main heading |
| `cart.itemCount` | "({n} items)" | CartPage.jsx | Item count badge |
| `cart.signIn` | "Sign-in or create an account" | SignInBanner.jsx | CTA link |
| `cart.signInBody` | "to earn rewards, track your order history and save your information for faster checkout." | SignInBanner.jsx | |
| `cart.welcomeBack` | "Hello, and welcome back {name} — we're glad to see you again." | SignInBanner.jsx | Signed-in state (default / no completion context) |
| `cart.welcomeBack.completionEligible` | "Welcome back, {name} — your 15% registry discount is applied and ready to go." | SignInBanner.jsx | Signed-in + completion discount active |
| `cart.welcomeBack.completionExpired` | "Welcome back, {name} — your completion discount window has closed, but your registry items are still here." | SignInBanner.jsx | Signed-in + expired, within 30 days of window close |

### Empty Cart
| ID | String | File | Notes |
|----|--------|------|-------|
| `cart.empty.title` | "Your cart is empty" | CartPage.jsx | |
| `cart.empty.cta` | "Continue Shopping" | CartPage.jsx | |
| `cart.empty.recentTitle` | "TRENDING NOW" | CartPage.jsx | Carousel heading |
| `cart.empty.shopByCat` | "Shop by Category" | CartPage.jsx | Grid heading |
| `cart.empty.recommend` | "YOU MIGHT LIKE" | CartPage.jsx | Carousel heading |
| `cart.empty.savedTitle` | "Saved for Later" | CartPage.jsx | SFL section |

### Rotating Headlines (Empty Cart)
The empty cart hero area cycles through value-prop headlines on a timer. ~100 shared headlines work for every brand; each brand has its own personality-tuned set (~100 per brand). `getHeadlinesForBrand(brandId)` serves brand-specific first, then shared. In addition, each Atelier patina has its own tone-matched headline array (~100 each, 38 arrays). ~3,800 total headlines across brands + patinas.

**Brand Headlines** (production modes — served by `getHeadlinesForBrand()`):

| Brand | Count | Personality | Example |
|-------|-------|-------------|---------|
| Shared | 100 | Universal | "Start something beautiful." |
| Pottery Barn | 100 | Home, rooms, comfort | "The right sofa changes everything." |
| Williams Sonoma | 101 | Kitchen, cooking, entertaining | "Good knives make good cooks." |
| West Elm | 100 | Modern, sustainability, craft | "Clean lines, warm heart." |
| PB Kids | 99 | Nursery, baby, growing up | "Little spaces, big dreams." |
| PB Teen | 98 | Dorm, teen, self-expression | "Their room. Their vibe." |
| Mark & Graham | 99 | Personalization, gifting | "Make it yours. Literally." |
| Rejuvenation | 99 | Heritage, craft, hardware | "Craftsmanship that lasts generations." |
| Green Row | 100 | Sustainability, pre-loved | "Pre-loved pieces, newly loved rooms." |
| Dormify | 22 | Dorm, small space, college | "Small space, big personality." |

**Atelier Patina Headlines** (~100 each, tone-matched to patina voice — see `docs/features/atelier/ROTATING-HEADLINES.md` for the full inventory).

### Order Summary (Cart)
| ID | String | File | Notes |
|----|--------|------|-------|
| `cart.summary.title` | "Order Summary" | CartOrderSummary.jsx | |
| `cart.summary.subtotal` | "Subtotal" | CartOrderSummary.jsx | |
| `cart.summary.shipping` | "Shipping & Processing" (Today) / "Shipping" (Patina) | CartOrderSummary.jsx | Today shows TBD value; Patina show calculated cost or "Calculated at Checkout" |
| `cart.summary.tax` | "Tax" (Today, value TBD) | CartOrderSummary.jsx | Tax line only shown in Today; Patina omit it from the cart summary |
| `cart.summary.total` | _(no grand total line in cart summary)_ | CartOrderSummary.jsx | Cart summary shows Subtotal + Shipping + Tax (TBD) only; grand total is deferred to checkout |
| `cart.summary.checkout` | "CHECKOUT" | CartOrderSummary.jsx | Primary CTA |

### Promo Code Section
| ID | String | File | Notes |
|----|--------|------|-------|
| `cart.promo.trigger` | "Have a promo code?" | CartOrderSummary.jsx | Expandable toggle (Patina only — hidden in Today) |
| `cart.promo.placeholder` | "Enter promo code" | CartOrderSummary.jsx | Input placeholder |
| `cart.promo.hint` | "Try: SAVE10, SAVE20, WELCOME15, SHIP4FREE, TAKE25, VIP50" | CartOrderSummary.jsx | Demo code hint |

### Address Autocomplete
| ID | String | File | Notes |
|----|--------|------|-------|
| `address.autocomplete.footer` | "Powered by Bing Maps" | InlineAddressForm.jsx | Dropdown footer text (simulated integration branding) |

### Promo Exclusions Popover
Contextual popover shown when a customer clicks the exclusions link in the order summary.

| ID | String | File | Notes |
|----|--------|------|-------|
| `cart.exclusions.heading` | "Promo Exclusions" | CartOrderSummary.jsx | Popover heading |
| `cart.exclusions.furniture` | "Full-price furniture" | CartOrderSummary.jsx | Exclusion list item |
| `cart.exclusions.giftCards` | "Gift cards and reward certificates" | CartOrderSummary.jsx | Exclusion list item |
| `cart.exclusions.saleItems` | "Clearance and final-sale items" | CartOrderSummary.jsx | Exclusion list item |
| `cart.exclusions.doorstep` | "Doorstep and White Glove delivery surcharges" | CartOrderSummary.jsx | Exclusion list item |
| `cart.exclusions.protection` | "Allstate protection plans" | CartOrderSummary.jsx | Exclusion list item |

### Shipment Consolidation Strip
| ID | String | File | Notes |
|----|--------|------|-------|
| `consolidation.together` | "Ship all together" | CartPage.jsx | Radio option 1 |
| `consolidation.togetherDesc` | "All items arrive by [latest date]. Single delivery." | CartPage.jsx | Option 1 description |
| `consolidation.togetherCallout` | "Items will be held until all are ready to ship together" | CartPage.jsx | Callout when "together" selected |
| `consolidation.asReady` | "Ship as they're ready" | CartPage.jsx | Radio option 2 (default) |
| `consolidation.asReadyDesc` | "Items ship individually as they become available" | CartPage.jsx | Option 2 description |

### B2B Selective Checkout
| ID | String | File | Notes |
|----|--------|------|-------|
| `b2b.selectAll` | "Select All ({n} items)" | CartPage.jsx | Bulk control checkbox label |
| `b2b.moveUnchecked` | "Move unchecked to Saved" | CartPage.jsx | Bulk action link (visible when items are unchecked) |
| `b2b.checkoutCount` | "CHECKOUT ({n} items)" | CartOrderSummary.jsx | Button when all items selected |
| `b2b.checkoutPartial` | "CHECKOUT ({x} of {n} items)" | CartOrderSummary.jsx | Button when partial selection |
| `b2b.checkoutEmpty` | "CHECKOUT (0 items)" | CartOrderSummary.jsx | Button when nothing selected (disabled) |
| `b2b.emptyWarning` | "Select at least one item to check out" | CartOrderSummary.jsx | Warning below disabled button |

### Sale Event Banner
| ID | String | File | Notes |
|----|--------|------|-------|
| `cart.saleBanner.headline` | "Up to 40% Off — Premiere Event" | CartPage.jsx | Shown when Sale Mode is on |
| `cart.saleBanner.body` | "Save on select regular-priced furniture, bedding, and decor." | CartPage.jsx | |

### Share Cart Modal
| ID | String | File | Notes |
|----|--------|------|-------|
| `shareCart.title` | "Share Your Cart" | ShareCartModal.jsx | Modal heading |
| `shareCart.tab.link` | "Copy Link" | ShareCartModal.jsx | Tab label |
| `shareCart.tab.email` | "Email" | ShareCartModal.jsx | Tab label |
| `shareCart.link.help` | "Share your cart with anyone using this link" | ShareCartModal.jsx | Copy Link tab |
| `shareCart.link.meta` | "Includes personalized items — unique cart ID generated" | ShareCartModal.jsx | When cart has metadata |
| `shareCart.link.direct` | "Direct link with {n} items" | ShareCartModal.jsx | Simple cart variant |
| `shareCart.link.copy` | "COPY LINK" | ShareCartModal.jsx | Button |
| `shareCart.link.copied` | "Copied!" | ShareCartModal.jsx | Success state |
| `shareCart.email.recipientLabel` | "Recipient Email *" | ShareCartModal.jsx | Required field |
| `shareCart.email.recipientPlaceholder` | "friend@example.com" | ShareCartModal.jsx | |
| `shareCart.email.senderLabel` | "Your Email" | ShareCartModal.jsx | Optional field |
| `shareCart.email.senderPlaceholder` | "So they know who sent it" | ShareCartModal.jsx | |
| `shareCart.email.messageLabel` | "Add a Message" | ShareCartModal.jsx | Optional field |
| `shareCart.email.messagePlaceholder` | "Check out what I found..." | ShareCartModal.jsx | |
| `shareCart.email.charCount` | "{n}/200" | ShareCartModal.jsx | Character counter |
| `shareCart.email.send` | "SEND" | ShareCartModal.jsx | Button |
| `shareCart.email.sending` | "Sending..." | ShareCartModal.jsx | Loading state |
| `shareCart.email.errorRequired` | "Recipient email is required" | ShareCartModal.jsx | Validation |
| `shareCart.email.errorInvalid` | "Please enter a valid email address" | ShareCartModal.jsx | Validation |
| `shareCart.email.sentTo` | "Sent to {email}" | ShareCartModal.jsx | Success heading |
| `shareCart.email.sentBody` | "They'll receive a link to your shared cart" | ShareCartModal.jsx | Success body |
| `shareCart.email.shareAnother` | "Share with someone else" | ShareCartModal.jsx | Reset link |
| `shareCart.close` | "CLOSE" | ShareCartModal.jsx | Footer button |

### Allstate Protection Plan Modal
| ID | String | File | Notes |
|----|--------|------|-------|
| `allstate.upholstered.headline` | "Protect Your Sofa" | AllstateModal.jsx | Category: upholstered |
| `allstate.upholstered.subtitle` | "Accidents happen — stains, rips, and wear are all covered." | AllstateModal.jsx | |
| `allstate.hardSurface.headline` | "Protect Your Furniture" | AllstateModal.jsx | Category: hardSurface |
| `allstate.hardSurface.subtitle` | "Scratches, chips, and heat marks — all taken care of." | AllstateModal.jsx | |
| `allstate.lighting.headline` | "Protect Your Lighting" | AllstateModal.jsx | Category: lighting |
| `allstate.lighting.subtitle` | "Keep your fixtures shining — electrical and accidental coverage." | AllstateModal.jsx | |
| `allstate.rug.headline` | "Protect Your Rug" | AllstateModal.jsx | Category: rug |
| `allstate.rug.subtitle` | "Spills, tears, and color issues — we have you covered." | AllstateModal.jsx | |
| `allstate.electric.headline` | "Protect Your Appliance" | AllstateModal.jsx | Category: electric |
| `allstate.electric.subtitle` | "Motor failures, power surges, and drops — all covered." | AllstateModal.jsx | |
| `allstate.planTitle` | "{duration} Allstate Protection Plan" | AllstateModal.jsx | Plan info card |
| `allstate.planFor` | "For: {itemName}" | AllstateModal.jsx | |
| `allstate.monthly` | "~${monthlyCost}/mo" | AllstateModal.jsx | Monthly breakdown |
| `allstate.seeDetails` | "See full plan details" | AllstateModal.jsx | Link to Panel 2 |
| `allstate.addProtection` | "Add Protection" | AllstateModal.jsx | Primary CTA |
| `allstate.noThanks` | "No Thanks" | AllstateModal.jsx | Secondary CTA |
| `allstate.details.title` | "Plan Details" | AllstateModal.jsx | Panel 2 heading |
| `allstate.details.covered` | "What's Covered" | AllstateModal.jsx | Section header |
| `allstate.details.notCovered` | "What's Not Covered" | AllstateModal.jsx | Section header |
| `allstate.details.goodToKnow` | "Good to Know" | AllstateModal.jsx | Section header |
| `allstate.details.claimProcess` | "How to File a Claim" | AllstateModal.jsx | Section header |
| `allstate.details.terms` | "Full terms & conditions" | AllstateModal.jsx | External link |

### Protection Plan Modal — Category Headlines (ProtectionPlanModal.jsx)
| ID | String | File | Notes |
|----|--------|------|-------|
| `protection.headline.upholstered` | "For every 'oh no' moment." | ProtectionPlanModal.jsx | Accident photo caption |
| `protection.headline.hardSurface` | "For every 'oops' before coffee." | ProtectionPlanModal.jsx | |
| `protection.headline.rug` | "For every 'not the rug!' moment." | ProtectionPlanModal.jsx | |
| `protection.headline.lighting` | "For every 'watch out!' too late." | ProtectionPlanModal.jsx | |
| `protection.headline.electric` | "For every 'did that just happen?' moment." | ProtectionPlanModal.jsx | |
| `protection.headline.kids` | "For every 'it wasn't me!' moment." | ProtectionPlanModal.jsx | PBK/PBT/Dormify override |
| `protection.header.covered` | "WHAT'S COVERED" | ProtectionPlanModal.jsx | Uppercase tracking section header |
| `protection.header.notCovered` | "WHAT'S NOT COVERED" | ProtectionPlanModal.jsx | Uppercase tracking section header |
| `protection.header.claimProcess` | "How to File a Claim" | ProtectionPlanModal.jsx | Section header |
| `protection.dismiss` | "Not Now" | ProtectionPlanModal.jsx | Secondary dismiss CTA |

### Protection Plan CTA Verbs (by brand — ProtectionPlanModal.jsx)
| Brand | CTA Verb |
|-------|----------|
| Pottery Barn | "Protect It" |
| Williams Sonoma | "Safeguard It" |
| PB Kids | "Kid-Proof It" |
| PB Teen | "Protect It" |
| West Elm | "Keep It Flawless" |
| Mark & Graham | "Protect It" |
| Rejuvenation | "Preserve It" |
| Green Row | "Sustain It" |
| Dormify | "Dorm-Proof It" |

---

## Checkout Page

### Section Headers
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.shipping.title` | "Shipping Address" | InlineAddressForm.jsx | Guest address form |
| `checkout.payment.title` | "Payment Method" | InlinePaymentForm.jsx | Guest payment form |
| `checkout.delivery.title` | "Delivery" | CheckoutPage.jsx | Delivery groups section |
| `checkout.summary.title` | "Order Summary" | CheckoutPage.jsx | Right sidebar |
| `checkout.promo.title` | "Promo Code" | CheckoutPage.jsx | |
| `checkout.giftCard.title` | "Gift Card / Reward Certificate" | CheckoutPage.jsx | |
| `checkout.sms.title` | "SMS Notifications" | SMSSettingsPanel.jsx | |

### Buttons & Actions
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.placeOrder` | "Place Order" | CheckoutPage.jsx | Primary CTA |
| `checkout.backToCart` | "Back to Cart" | CheckoutPage.jsx | Navigation link |
| `checkout.change` | "Change" | CheckoutPage.jsx | Address/payment edit links |
| `checkout.edit` | "Edit" | CheckoutPage.jsx | |
| `checkout.addGiftMessage` | "Add Gift Message" | CheckoutPage.jsx | |
| `checkout.multiShip` | "Ship to Multiple Addresses" | CheckoutPage.jsx | Holiday mode only |

### Shipping Speed
The Shipping Speed section is conditionally hidden when all items are rush-ineligible (e.g., White Glove, perishable, BOPIS).

| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.shippingSpeed.heading` | "Shipping Speed" | CheckoutPage.jsx | Section heading (hidden when rush-ineligible) |
| `checkout.rush.description` | "Need it sooner? Get it by tomorrow." | CheckoutPage.jsx | Rush shipping option description |
| `checkout.rush.cutoff` | "Order by 4:00 PM PT for next-day delivery" | CheckoutPage.jsx | Conditional note when rush/next-day selected |

### Address Form Labels
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.address.fullName` | "Full Name" | InlineAddressForm.jsx | Label for single name field |
| `checkout.address.firstName` | "First Name" | InlineAddressForm.jsx | Label for split name field |
| `checkout.address.lastName` | "Last Name" | InlineAddressForm.jsx | Label for split name field |

### Legal Text
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.legal` | "By placing an order, you agree to our Terms of Use and acknowledge our Privacy Policy. Your payment information is encrypted and secure." | CheckoutPage.jsx | **Candidate for rewrite** — cold corporate tone |

### Promo Code Messages
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.promo.applied` | "{code}: {label}" | CheckoutPage.jsx | Success state |
| `checkout.promo.invalid` | "Invalid promo code" | CheckoutPage.jsx | Error state |
| `checkout.promo.hint` | "Try SAVE10, SAVE20, or WELCOME15." | CheckoutPage.jsx | Invalid code hint |
| `checkout.promo.placeholder` | "Enter promo code" | CheckoutPage.jsx | Input placeholder |

### Empty Cart State (Checkout)
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.empty.title` | "Your cart is empty" | CheckoutPage.jsx | When cart was emptied |
| `checkout.empty.body` | "Looks like all items have been removed. Head back to your cart to continue shopping." | CheckoutPage.jsx | |
| `checkout.empty.cta` | "Return to Cart" | CheckoutPage.jsx | Button |
| `checkout.empty.noCart` | "No cart loaded" | CheckoutPage.jsx | When no scenario loaded |
| `checkout.empty.noCartBody` | "Use the sidebar to load a scenario or build a custom cart." | CheckoutPage.jsx | |

### Error States
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.error.decline` | "Payment declined. Please try a different payment method or contact your bank." | CheckoutPage.jsx | DECLINE promo trigger |
| `checkout.error.address` | "We couldn't verify this shipping address. Please check and try again." | CheckoutPage.jsx | BADADDR promo trigger |

### Feedback
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.feedback.thanks` | "✓ Thank you for your feedback!" | CheckoutPage.jsx | Confirmation after submitting feedback |

### Trust Badges
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.trust.secure` | "Secure" | CheckoutPage.jsx | Trust badge label (Lock icon) |
| `checkout.trust.protected` | "Protected" | CheckoutPage.jsx | Trust badge label (ShieldCheck icon) |
| `checkout.trust.privacy` | "Privacy" | CheckoutPage.jsx | Trust badge label (Eye icon) |

### Shipping Restriction Banner
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.restriction.banner` | "Some items cannot be shipped to the selected address" | CheckoutPage.jsx | Dark mode contrast-adapted alert banner |

### Address Verification Banner
| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.avs.banner` | "We couldn't verify this shipping address. Please check and try again." | CheckoutPage.jsx | Dark mode contrast-adapted alert banner |

### Secure Checkout Reassurance
Shown in Patina modes as a contextual popup (not dead footer text).

| ID | String | File | Notes |
|----|--------|------|-------|
| `checkout.secure.saved` | "Your card is saved securely" | CheckoutPage.jsx | Popup heading |
| `checkout.secure.tokenization` | "We never store your raw card number — it's immediately replaced with a secure token by our payment processor. Your details stay safe even if our servers were ever compromised." | CheckoutPage.jsx | Tokenization explanation body |

---

## Confirmation Page

### Headers
| ID | String | File | Notes |
|----|--------|------|-------|
| `confirm.title` | "Thank you — your order is on its way!" | ConfirmationPage.jsx | Main heading (swatch variant: "Your free swatches are on the way!") |
| `confirm.orderNum` | "Order #{orderNumber}" | ConfirmationPage.jsx | |
| `confirm.email` | "Receipt → {email}" | ConfirmationPage.jsx | Receipt destination line beneath order number |

### Sections
| ID | String | File | Notes |
|----|--------|------|-------|
| `confirm.delivery` | "Delivery Details" | ConfirmationPage.jsx | |
| `confirm.payment` | "Payment Summary" | ConfirmationPage.jsx | |
| `confirm.alsoLike` | "You May Also Like" | ConfirmationPage.jsx | Sidebar carousel |
| `confirm.continue` | "Continue Shopping" | ConfirmationPage.jsx | CTA |

### Email Preview Modal
| ID | String | File | Notes |
|----|--------|------|-------|
| `emailPreview.inboxBar` | "Here's what landed in your inbox" | EmailPreviewModal.jsx | Inbox framing bar |
| `emailPreview.from` | "{brandName} <orders@{brand}.com>" | EmailPreviewModal.jsx | Email meta |
| `emailPreview.subject` | "Your order has been placed — Order #{orderNumber}" | EmailPreviewModal.jsx | Email subject |
| `emailPreview.thankYou` | "Thank you for your order!" | EmailPreviewModal.jsx | Hero heading |
| `emailPreview.orderConfirmed` | "Your order has been confirmed" | EmailPreviewModal.jsx | Subheading |
| `emailPreview.trackLink` | "Track Your Order" | EmailPreviewModal.jsx | CTA button |
| `emailPreview.footer` | "If you have questions about your order, please contact our customer service team." | EmailPreviewModal.jsx | Footer text |

---

## Flyout (NLA/XBO)

![NLA flyout showing empathetic copy tone with item status and resolution options](../screenshots/flyout-nla-group.png)

### Headers (by copy tone — derived from Styling Mode)
Copy tone is no longer a standalone setting. It is derived from the active Styling Mode: Today = Functional, Patina = Warm.

Headers vary by screen (group summary vs. individual item detail) and backorder tone (standard vs. positive).

**Group Summary screen headers** (grouped mode, showing all items of a type at once):

| Tone | NLA Group | Backorder Group (standard) | Backorder Group (positive) |
|------|-----------|---------------------------|---------------------------|
| Casual | "A Few Things Need Your Attention" | "These Need a Little More Time" | "Delivery Update" |
| Warm | "A Quick Heads Up" | "A Quick Heads Up" | "A Quick Heads Up" |
| Functional | "Some Items Are No Longer Available" | "Backordered Items" | "Revised Delivery Estimates" |

**Item Detail screen headers** (single item — grouped or ungrouped mode):

| Tone | NLA | Partial | Backorder (standard) | Backorder (positive) |
|------|-----|---------|---------------------|---------------------|
| Casual | "This One's No Longer Available" | "We're Running Low on This One" | "This One's Coming — Just Not as Fast" | "This One's on Its Way" |
| Warm | "This One's Unavailable" | "Limited Availability" | "This One's Taking Longer" | "Updated Timeline" |
| Functional | "Item No Longer Available" | "Limited Stock Available" | "Item Backordered" | "Revised Delivery Estimate" |

### Subtitles (ItemDetailScreen)
| Type | Casual | Warm | Functional |
|------|--------|------|------------|
| NLA | "This one's no longer available — could we interest you in something similar?" | "No worries — you can swap it for something similar, or just remove it." | "This item is out of stock. Remove it or choose an alternative." |
| Partial | "We don't have quite enough to fill your order — here's what we can do." | "We only have part of what you ordered. Want to swap, or take what's available?" | "We don't have the full quantity you requested." |
| Backorder (standard) | "This one's still available — just needs a bit more time to ship." | "This item has a longer-than-usual shipping time..." | "This item is backordered. Keep it or choose an in-stock alternative." |
| Backorder (positive) | "Good news — this one's still available, just with a longer lead time..." | "This item has an updated delivery timeline..." | "This item has a revised delivery estimate..." |

### Footer Buttons
| ID | String | Notes |
|----|--------|-------|
| `flyout.remove` | "Remove Item" | NLA items |
| `flyout.keep` | "Keep Item" | Backorder items |
| `flyout.seeAlts` | "See Alternatives" | Before alternatives shown |
| `flyout.reserve` | "Update Qty to {n} for ${price}" | Partial reserve |
| `flyout.done` | "Done" / "Continue" | After resolution |

### Toast Messages (ConfirmationToasts)
| Action | Message |
|--------|---------|
| Remove | "Removed: {item name}" |
| Swap | "Swapped: {old} → {new}" |
| Keep | "Keeping: {item name}" |
| Reserve | "Updated qty: {item name} (now {qty})" |

---

## Cart Item Row

### Protection Plan Copy (by brand)
These are the checkbox label headlines shown in Patina mode below the qty stepper for eligible items. Source: `PROTECTION_COPY` in CartItemRow.jsx.

| Brand | Headline |
|-------|----------|
| Pottery Barn | "Worth Protecting" |
| Williams Sonoma | "Safeguard Your Investment" |
| West Elm | "Keep It Flawless" |
| PB Kids | "Kid-Proof It" |
| PB Teen | "Accidents Happen" |
| Mark & Graham | "Protect What's Personal" |
| Rejuvenation | "Preserve the Craft" |
| Green Row | "Sustain Your Investment" |
| Dormify | "Dorm-Proof It" |

### Availability Status (Delivery Bar)
Shown in the grey delivery status block at the bottom of each item row when the item has an availability flag.

| ID | String | File | Notes |
|----|--------|------|-------|
| `item.availability.nla` | "Not available — this item won't be included in your order." | CartItemRow.jsx | Red ✕ icon. NLA items. |
| `item.availability.backorder` | "Ships around {monthYear} when restocked." | CartItemRow.jsx | Amber ◷ icon. Only shown when restock date is 60+ days out. |
| `item.availability.backorder.completionDiscount` | "Your 15% discount applies when it ships." | CartItemRow.jsx | Appended to backorder message for registry completion items only. |

### Promo Viz Messages
Shown inline on eligible cart items to drive promo code awareness (`promoViz` setting). Two states: awareness (no promo applied yet) and confirmation (promo active).

| ID | String | File | Notes |
|----|--------|------|-------|
| `item.promoViz.awareness` | "Use {CODE} to save {X}% on this item" | CartItemRow.jsx | Best available percentage promo, shown before any code is applied |
| `item.promoViz.applied.percent` | "{CODE} applied – saving {X}% on this item" | CartItemRow.jsx | Confirmation after percentage promo applied |
| `item.promoViz.applied.flat` | "{CODE} applied – saving ${X} on your order" | CartItemRow.jsx | Confirmation after dollar-off promo applied |
| `item.promoViz.applied.shipping` | "{CODE} applied – free shipping on this order" | CartItemRow.jsx | Confirmation after free shipping promo applied |

### Price Display
| ID | String | Notes |
|----|--------|-------|
| `item.price.each` | "each" | Suffix shown on unit price when qty > 1 (e.g., "$49.00 each") |

### Item Actions
| ID | String | Notes |
|----|--------|-------|
| `item.remove` | "Remove" | Delete item link |
| `item.saveForLater` | "Save for Later" | SFL link |
| `item.moveToCart` | "Move to Cart" | From SFL back to cart |
| `item.gift` | "This is a gift" | Gift checkbox |

---

## Modals

### Remove Item Confirmation
| ID | String | Notes |
|----|--------|-------|
| `remove.title.delete` | "Remove this item?" | Remove mode |
| `remove.title.save` | "Move this item to your Saved Cart?" | Save mode |
| `remove.confirm.delete` | "Yes, remove" | Confirm button |
| `remove.confirm.save` | "Move to Saved Cart" | Confirm button |
| `remove.cancel` | "Keep in order" | Cancel button |
| `remove.saveNote` | "Don't worry — this item will be saved to your cart for later. You can find it anytime in your Saved Cart." | Save mode info banner |

### Address Book — Add New Address
| ID | String | Notes |
|----|--------|-------|
| `addressBook.addNew.button` | "ADD NEW ADDRESS" | Button label in AddressBookModal |
| `addressBook.addNew.save` | "SAVE ADDRESS" | Save button in inline address form |
| `addressBook.addNew.cancel` | "CANCEL" | Cancel button in inline address form |

### Leave Checkout Popover
| ID | String | Notes |
|----|--------|-------|
| `leave.message` | "Are you sure you want to leave checkout?" | Popover body |
| `leave.stay` | "Stay in Checkout" | Dismiss button |
| `leave.go` | "Go to Home Page" | Confirm button |

### Back to Cart Popover
| ID | String | Notes |
|----|--------|-------|
| `backToCart.message` | "Return to your shopping cart?" | Popover body |
| `backToCart.stay` | "Stay in Checkout" | Dismiss button |
| `backToCart.go` | "Back to Cart" | Confirm button |

### Gift Card Modal
| ID | String | File | Notes |
|----|--------|------|-------|
| `giftCard.crossBrand` | "Gift cards from any WSI brand are accepted" | GiftCardModal.jsx | Cross-brand acceptance note |
| `giftCard.crossMarket` | "Cross-market redemption (US / Canada) is not available." | GiftCardModal.jsx | Geo restriction notice |

---

## Payment Features

### Saved Card Status Labels
| ID | String | File | Notes |
|----|--------|------|-------|
| `payment.card.updateRequired` | "(Update Required)" | paymentCards.js | Appended to card label when the card needs attention (expired, new number issued, billing mismatch). "Declined" is a transaction-level event — a saved card would never show "Declined" as a persisted status. |

### Key Rewards Phone Enrollment
| ID | String | File | Notes |
|----|--------|------|-------|
| `enrollment.label` | "Key Rewards" | CheckoutPage.jsx / FurnitureCheckoutPage.jsx | Section label (uppercase tracking) |
| `enrollment.checkbox.new` | "Earn 2% back on this order" | CheckoutPage.jsx / FurnitureCheckoutPage.jsx | Pre-checked checkbox label for new customers |
| `enrollment.helper.new` | "We'll use your phone number to set up your free rewards account." | CheckoutPage.jsx / FurnitureCheckoutPage.jsx | Helper text for new customers |
| `enrollment.status.enrolled` | "Enrolled — earning [tier]% back on this order" | CheckoutPage.jsx / FurnitureCheckoutPage.jsx | Status line for already-enrolled customers |
| `enrollment.helper.enrolled` | "Your phone number is your rewards account." | CheckoutPage.jsx / FurnitureCheckoutPage.jsx | Helper text for enrolled customers |
| `enrollment.changeLink` | "Use a different number for this order" | CheckoutPage.jsx / FurnitureCheckoutPage.jsx | Expand link for alternate phone |
| `enrollment.changeHelper` | "A different number creates a new rewards account." | CheckoutPage.jsx / FurnitureCheckoutPage.jsx | Helper text when changing number |
| `enrollment.helper.declined` | "You can enroll anytime at checkout." | CheckoutPage.jsx / FurnitureCheckoutPage.jsx | Helper text when checkbox unchecked |
| `enrollment.confirm.enrolled` | "You're now a Key Rewards member! Earning 2% on every purchase." | ConfirmationPage.jsx | Confirmation page — new enrollment |
| `enrollment.confirm.existing` | "Earning [tier]% back as a Key Rewards member." | ConfirmationPage.jsx | Confirmation page — existing member |

### CBCC Free Shipping
| ID | String | Notes |
|----|--------|-------|
| `cbcc.banner` | "Free standard shipping with your Key Rewards Visa" | Checkout banner |
| `cbcc.savings` | "You're saving ${amount} on shipping" | Order summary |

### Financing Choice
| ID | String | Notes |
|----|--------|-------|
| `financing.earn` | "Earn 5% in rewards" | Option 1 |
| `financing.zero` | "12-month 0% interest" | Option 2 |
| `financing.monthly` | "${amount}/mo for 12 months" | Monthly breakdown |

### Split Tender
| ID | String | Notes |
|----|--------|-------|
| `split.add` | "Split payment across 2 cards" | Toggle link |
| `split.card1` | "Card 1" | Primary card label |
| `split.card2` | "Card 2" | Secondary card label |
| `split.cbcc` | "Free standard shipping with your Key Rewards Visa" | Shown when either card in a split tender is a CBCC — Gold benefits apply to entire order |

---

## Site Chrome

### Sign-In Modal
| ID | String | Notes |
|----|--------|-------|
| `signIn.title` | "Sign In" | Modal heading |
| `signIn.email.label` | "Email Address" | |
| `signIn.password.label` | "Password" | |
| `signIn.forgot` | "Forgot Password?" | Link |
| `signIn.create` | "Create Account" | Link |
| `signIn.guest` | "Continue as Guest" | Checkout gate only |
| `signIn.social.google` | "Continue with Google" | Social button |
| `signIn.social.apple` | "Continue with Apple" | Social button |
| `signIn.wrongPassword` | "Incorrect password. Please try again." | Error message |

---

## Control Panel

### Toggle Labels & Tooltips
| ID | String | File | Notes |
|----|--------|------|-------|
| `control.darkMode.label` | "Dark Mode" | ControlPanel.jsx | Toggle label |
| `control.darkMode.tooltip` | "Dark mode for Patina styling. Swaps to dark backgrounds with light text. Brand colors adapt for WCAG contrast on dark surfaces." | ControlPanel.jsx | Tooltip |

---

## Patina Furniture Checkout

Confidence-first checkout for carts with White Glove items in Patina mode. Auto-routed from App.jsx (`currentPage === 'furnitureCheckout'`).

### Headers & Navigation
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.header.secure` | "Secure Checkout" | FurnitureCheckoutPage.jsx | Page header |
| `furn.header.cartLink` | "Cart (X)" | FurnitureCheckoutPage.jsx | Header cart link with item count |
| `furn.progress.steps` | "Cart → Checkout → Confirmation" | FurnitureCheckoutPage.jsx | Progress breadcrumb |
| `furn.leave.message` | "Are you sure you want to leave checkout? Your cart will be saved." | FurnitureCheckoutPage.jsx | Leave checkout popover |
| `furn.leave.cta` | "Back to Shopping" | FurnitureCheckoutPage.jsx | Leave CTA |
| `furn.cart.popover` | "Head back to your cart? Your checkout progress is saved." | FurnitureCheckoutPage.jsx | Cart popover |
| `furn.empty.title` | "Your cart is empty" | FurnitureCheckoutPage.jsx | Empty state heading |
| `furn.empty.body` | "Looks like you haven't added anything yet..." | FurnitureCheckoutPage.jsx | Empty state description |

### Delivery & Shipping
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.delivery.addressHeading` | "Delivering to [Name]" | FurnitureCheckoutPage.jsx | Address heading |
| `furn.delivery.changeAddress` | "Change Address" | FurnitureCheckoutPage.jsx | Link |
| `furn.delivery.giftOptions` | "Add Gift Options" / "Gift Options · X items" | FurnitureCheckoutPage.jsx | Button (toggles with count) |
| `furn.delivery.yourItems` | "Your Items" | FurnitureCheckoutPage.jsx | Section heading |
| `furn.delivery.whiteGlove` | "White Glove Delivery" | FurnitureCheckoutPage.jsx | Group header |
| `furn.delivery.frontDoor` | "Front Door Delivery" | FurnitureCheckoutPage.jsx | Group header |
| `furn.delivery.whiteGloveSub` | "Delivered to room. Full setup. Packaging recycled." | FurnitureCheckoutPage.jsx | Group sublabel |
| `furn.delivery.estimated` | "Estimated Delivery: [date range]" | FurnitureCheckoutPage.jsx | Date heading |
| `furn.shipping.heading` | "Shipping Speed" | FurnitureCheckoutPage.jsx | Section heading |
| `furn.shipping.standard` | "Standard Shipping" | FurnitureCheckoutPage.jsx | Option label |
| `furn.shipping.standardTime` | "5–10 business days" | FurnitureCheckoutPage.jsx | Option timeframe |
| `furn.shipping.rush` | "Next-Day Rush ⚡ +$27.50" | FurnitureCheckoutPage.jsx | Option label |
| `furn.shipping.rushTime` | "1 business day" | FurnitureCheckoutPage.jsx | Option timeframe |
| `furn.shipping.rushHelper` | "Need it sooner? Get it by tomorrow." | FurnitureCheckoutPage.jsx | Helper text |
| `furn.shipping.rushCutoff` | "Order by 4:00 PM PT for next-day delivery" | FurnitureCheckoutPage.jsx | Cutoff note |
| `furn.shipping.blockerHeading` | "These items ship on their own schedule:" | FurnitureCheckoutPage.jsx | Rush blocker heading |

### Delivery Detail Card
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.detail.whiteGloveTitle` | "White Glove Delivery & Setup" | DeliveryDetailCard.jsx | Card heading |
| `furn.detail.whiteGlovePrice` | "$149" | DeliveryDetailCard.jsx | Surcharge |
| `furn.detail.windowLabel` | "Estimated Delivery Window" | DeliveryDetailCard.jsx | Window label |
| `furn.detail.windowHelper` | "Approximately 2–4 weeks from today" | DeliveryDetailCard.jsx | Window helper |
| `furn.detail.includedHeading` | "What's included" | DeliveryDetailCard.jsx | Checklist heading |
| `furn.detail.included.room` | "Delivered to the room of your choice" | DeliveryDetailCard.jsx | Checklist item |
| `furn.detail.included.assembly` | "Full assembly and placement" | DeliveryDetailCard.jsx | Checklist item |
| `furn.detail.included.packaging` | "All packaging removed and recycled" | DeliveryDetailCard.jsx | Checklist item |
| `furn.detail.included.inspection` | "Inspection before sign-off" | DeliveryDetailCard.jsx | Checklist item |
| `furn.detail.notIncluded` | "Not included" | DeliveryDetailCard.jsx | Doorstep heading |
| `furn.detail.schedulingNote` | "A delivery specialist will contact you to schedule a convenient date and time for your delivery." | DeliveryDetailCard.jsx | Scheduling note |
| `furn.detail.chooseMethod` | "Choose Your Delivery Method" | DeliveryDetailCard.jsx | Radio heading |
| `furn.detail.mostPopular` | "Most Popular" | DeliveryDetailCard.jsx | Badge on White Glove option |
| `furn.detail.wgSubtitle` | "Room placement, assembly, and packaging removal" | DeliveryDetailCard.jsx | White Glove radio subtitle |
| `furn.detail.wgValue` | "Includes $200+ value in professional assembly & setup" | DeliveryDetailCard.jsx | Value copy |
| `furn.detail.frontDoor` | "Front Door Delivery" | DeliveryDetailCard.jsx | Radio option |
| `furn.detail.frontDoorSub` | "Delivered to your door — no assembly included" | DeliveryDetailCard.jsx | Front Door radio subtitle |

### Protection Plans
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.protection.headline.pb` | "Worth Protecting" | ProtectionPlanCard.jsx | PB brand headline |
| `furn.protection.headline.we` | "Protect Your Purchase" | ProtectionPlanCard.jsx | WE brand headline |
| `furn.protection.planTitle` | "3-Year Allstate Protection Plan" | ProtectionPlanCard.jsx | Plan name |
| `furn.protection.planPrice` | "$X" | ProtectionPlanCard.jsx | Dynamic price |
| `furn.protection.coversHeading` | "Covers:" | ProtectionPlanCard.jsx | Coverage list heading |
| `furn.protection.addPlan` | "Add Protection Plan" | ProtectionPlanCard.jsx | Button (default state) |
| `furn.protection.planAdded` | "Plan Added" | ProtectionPlanCard.jsx | Button (active state) |
| `furn.protection.details` | "What's covered →" | ProtectionPlanCard.jsx | Details link |
| `furn.protection.inline.covered` | "WHAT'S COVERED" | ProtectionPlanCard.jsx | Inline expansion section header (coverageDisplay='inline') |
| `furn.protection.inline.notCovered` | "WHAT'S NOT COVERED" | ProtectionPlanCard.jsx | Inline expansion section header |
| `furn.protection.inline.claimProcess` | "How to File a Claim" | ProtectionPlanCard.jsx | Inline expansion section header |

### Payment & Promo
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.payment.heading` | "Paying With [card]" | FurnitureCheckoutPage.jsx | Payment heading |
| `furn.payment.goldBadge` | "Gold Member" | FurnitureCheckoutPage.jsx | Tier badge |
| `furn.payment.silverBadge` | "Silver Member" | FurnitureCheckoutPage.jsx | Tier badge |
| `furn.payment.rewardsEarn` | "You'll earn 5% ($X) back in rewards on this order." | FurnitureCheckoutPage.jsx | Rewards callout |
| `furn.financing.heading` | "How would you like to be rewarded?" | FurnitureCheckoutPage.jsx | Financing choice heading |
| `furn.financing.earn` | "Earn 5% Back in Rewards" | FurnitureCheckoutPage.jsx | Option 1 |
| `furn.financing.payOverTime` | "Pay Over Time, Interest-Free" | FurnitureCheckoutPage.jsx | Option 2 |
| `furn.split.add` | "+ Split across 2 cards" | FurnitureCheckoutPage.jsx | Toggle link |
| `furn.split.heading` | "Split Tender" | FurnitureCheckoutPage.jsx | Split heading |
| `furn.split.cancel` | "Cancel split" | FurnitureCheckoutPage.jsx | Cancel link |
| `furn.payment.change` | "Change Payment" | FurnitureCheckoutPage.jsx | Link |
| `furn.split.selectSecond` | "Select Second Card" | FurnitureCheckoutPage.jsx | Link |
| `furn.split.change` | "Change" | FurnitureCheckoutPage.jsx | Link |
| `furn.promo.trigger` | "+ Add Gift Cards, Reward Certificates, or Promo Code" | FurnitureCheckoutPage.jsx | Expandable toggle |
| `furn.promo.giftCard` | "Gift Card" | FurnitureCheckoutPage.jsx | Toggle button |
| `furn.promo.rewardCert` | "Reward Certificate" | FurnitureCheckoutPage.jsx | Toggle button |
| `furn.promo.placeholder` | "Have a promo code?" | FurnitureCheckoutPage.jsx | Input placeholder |
| `furn.promo.apply` | "Apply" | FurnitureCheckoutPage.jsx | Button |

### Legal & Trust
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.legal.consent` | "Your order is protected — by continuing, you agree to our Privacy Policy and Terms of Use" | FurnitureCheckoutPage.jsx | Legal consent line |
| `furn.legal.privacyPolicy` | "Privacy Policy" | FurnitureCheckoutPage.jsx | Link |
| `furn.legal.termsOfUse` | "Terms of Use" | FurnitureCheckoutPage.jsx | Link |
| `furn.trust.heading` | "Your information is safe with us." | FurnitureCheckoutPage.jsx | Security modal heading |
| `furn.trust.cardSaved` | "Your card is saved securely" | FurnitureCheckoutPage.jsx | Security item |
| `furn.trust.encrypted` | "Everything is encrypted in transit" | FurnitureCheckoutPage.jsx | Security item |
| `furn.trust.monitoring` | "We're watching out for you" | FurnitureCheckoutPage.jsx | Security item |
| `furn.trust.personal` | "Your information stays personal" | FurnitureCheckoutPage.jsx | Security item |
| `furn.trust.dismiss` | "Got it, thanks" | FurnitureCheckoutPage.jsx | Security modal dismiss |

### SMS Notifications
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.sms.heading` | "Stay in the loop with text updates" | FurnitureCheckoutPage.jsx | Patina heading |
| `furn.sms.manage` | "Manage Text Notifications" | FurnitureCheckoutPage.jsx | Link |
| `furn.sms.addNumber` | "Add your number for real-time updates" | FurnitureCheckoutPage.jsx | No-phone state |

### Order Review
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.review.heading` | "Review Your Order" | OrderReviewSection.jsx | Section heading |
| `furn.review.description` | "Let's make sure everything is perfect before you place your order." | OrderReviewSection.jsx | Description |
| `furn.review.whiteGlove` | "White Glove" | OrderReviewSection.jsx | Delivery label |
| `furn.review.frontDoor` | "Front Door" | OrderReviewSection.jsx | Delivery label |
| `furn.review.standard` | "Standard" | OrderReviewSection.jsx | Delivery label |
| `furn.review.protectionYes` | "Protection: 3-Year Allstate Plan ✓" | OrderReviewSection.jsx | Protection added |
| `furn.review.protectionNo` | "Protection: Not added" | OrderReviewSection.jsx | Protection skipped |
| `furn.review.shippingTo` | "Shipping to:" | OrderReviewSection.jsx | Label |
| `furn.review.payment` | "Payment:" | OrderReviewSection.jsx | Label |
| `furn.review.subtotal` | "Subtotal:" | OrderReviewSection.jsx | Summary line |
| `furn.review.shipping` | "Shipping:" | OrderReviewSection.jsx | Summary line |
| `furn.review.tax` | "Tax:" | OrderReviewSection.jsx | Summary line |
| `furn.review.total` | "Order Total:" | OrderReviewSection.jsx | Summary line |

### Support
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.support.question` | "Questions about your order?" | SupportBanner.jsx | Heading |
| `furn.support.phone` | "Call 877-812-4235" | SupportBanner.jsx | Phone CTA |
| `furn.support.chat` | "Chat with a Design Specialist" | SupportBanner.jsx | Chat CTA |

### Chat Widget
| ID | String | File | Notes |
|----|--------|------|-------|
| `chat.welcome` | "Hi there! I'm your {brandName} design assistant. I can help with shipping, returns, payment options, protection plans, promo codes, and more. I also know all about Patina's features — just ask! What can I help you with?" | ChatWidget.jsx | Initial bot message |
| `chat.header.title` | "{brandName} Design Specialist" | ChatWidget.jsx | Panel header |
| `chat.header.subtitle` | "Typically replies in minutes" | ChatWidget.jsx | Panel subheading |
| `chat.input.placeholder` | "Type a message..." | ChatWidget.jsx | Input placeholder |

### Place Order
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.placeOrder.cta` | "PLACE YOUR ORDER" | FurnitureCheckoutPage.jsx | Primary CTA button |
| `furn.placeOrder.processing` | "SECURING YOUR ORDER..." | FurnitureCheckoutPage.jsx | Processing state |
| `furn.placeOrder.helper` | "Your order details are confirmed above" | FurnitureCheckoutPage.jsx | Helper text |
| `furn.placeOrder.mobileTotal` | "Order Total" | FurnitureCheckoutPage.jsx | Mobile compact label |
| `furn.placeOrder.help` | "Need help? Call 877-812-4235" | FurnitureCheckoutPage.jsx | Sidebar help |

### Remove Item Modal
| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.remove.heading` | "Remove this from your order?" | FurnitureCheckoutPage.jsx | Modal heading |
| `furn.remove.description` | "This item will be removed from your order." | FurnitureCheckoutPage.jsx | Modal description |
| `furn.remove.keep` | "Keep Item" | FurnitureCheckoutPage.jsx | Cancel button |
| `furn.remove.confirm` | "Remove" | FurnitureCheckoutPage.jsx | Confirm button |

---

## Registry Completion Banner

Patina-only banner shown when a registry completion cart is loaded. Source: `RegistryCompletionBanner.jsx`.

### Header & Discount
| ID | String | File | Notes |
|----|--------|------|-------|
| `regComp.header` | "YOUR {OCCASION} REGISTRY" | RegistryCompletionBanner.jsx | All-caps. {OCCASION} = WEDDING / BIRTHDAY / GRADUATION / ANNIVERSARY / BABY / HOUSEWARMING / RETIREMENT |
| `regComp.discount` | "15% registry discount applied" | RegistryCompletionBanner.jsx | Eligible state |
| `regComp.validity` | "Valid until {date}" | RegistryCompletionBanner.jsx | Completion window end date |

### NLA and Backorder Rows
| ID | String | File | Notes |
|----|--------|------|-------|
| `regComp.nla` | "No longer available — this item won't ship with your order." | RegistryCompletionBanner.jsx | Per-item NLA row |
| `regComp.backorder` | "Ships around {monthYear} when restocked. Your 15% discount applies when it ships." | RegistryCompletionBanner.jsx | Per-item backorder row (eligible window) |
| `regComp.backorder.expired` | "Backordered — ships when restocked. Your 15% discount applies when it ships." | RegistryCompletionBanner.jsx | Variant when no specific date is available |

### Excluded Items Section
| ID | String | File | Notes |
|----|--------|------|-------|
| `regComp.excluded.count.singular` | "1 item in your registry is excluded from the completion discount." | RegistryCompletionBanner.jsx | |
| `regComp.excluded.count.plural` | "{n} items in your registry are excluded from the completion discount." | RegistryCompletionBanner.jsx | |
| `regComp.excluded.item` | "Ships at full price." | RegistryCompletionBanner.jsx | Per-excluded-item label |
| `regComp.excluded.popover.heading` | "Not eligible for the registry discount" | RegistryCompletionBanner.jsx | ⓘ popover heading |
| `regComp.excluded.popover.body` | "Some items — including lighting, kitchen electrics, perishable foods, clearance items, and gift cards — are excluded from the registry completion discount. These items will be charged at regular price." | RegistryCompletionBanner.jsx | ⓘ popover explanation |

### Expired State
| ID | String | File | Notes |
|----|--------|------|-------|
| `regComp.expired.heading` | "Your completion discount window has closed." | RegistryCompletionBanner.jsx | Expired state heading |
| `regComp.expired.body` | "Items are available at regular prices. Contact us if you have questions." | RegistryCompletionBanner.jsx | Expired state sub-copy |

---

## Furniture Checkout — WG Banner

| ID | String | File | Notes |
|----|--------|------|-------|
| `furn.wgBanner.heading` | "White Glove Delivery — included for your furniture" | FurnitureCheckoutPage.jsx | WG banner heading. Intentionally "your furniture" not "all items" — non-furniture ships separately. |
| `furn.wgBanner.body` | "Your furniture will be delivered to the room of your choice, fully assembled, with all packaging removed. Any other items in your order ship separately." | FurnitureCheckoutPage.jsx | WG banner sub-copy (mixed cart awareness) |

---

## Notes for Copy Audit

### Remaining opportunities
- **Empty cart** — Opportunity for more brand personality beyond rotating headlines.
- **Toast notifications** — Terse. Could be warmer.

### Brand-conditional copy
- Protection plan headlines vary per brand (see tables above)
- CBCC features only appear for Williams Sonoma + Key Rewards Visa
- Charities vary per brand (see `src/data/charities.jsx`)

---

## See Also

- [PATINA-BUSINESS-CASE.md](../why-patina/PATINA-BUSINESS-CASE.md) — Design philosophy and strategic context behind the copy voice
