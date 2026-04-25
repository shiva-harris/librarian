# User Flows — Patina Checkout Decision Environment

> Created: 2026-03-14 | Last updated: 2026-04-05 | v1.0.8.67
**Last updated:** Apr 5, 2026

A comprehensive catalog of every user-facing flow in Patina, organized by journey
layer. Each flow has a clear start state, steps, and expected outcome. This document covers
what a **real customer** can do — it does not cover Control Panel developer settings, styling
mode variations, or internal tooling.

For NLA/XBO inventory resolution test cases specifically, see
[docs/features/nla-xbo-inventory/UAT.md](docs/features/nla-xbo-inventory/UAT.md).
For the named user personas referenced throughout these flows, see
[PERSONAS.md](../ux/PERSONAS.md).

---

## How to Read This Document

- **Precondition** = what must be true before the flow starts
- **Steps** = the user's actions, in order
- **Expected Result** = what the user should see when the flow completes
- **Test accounts** are listed in [Appendix A](#appendix-a--test-accounts) for quick reference

Flows are numbered within each layer (e.g., 1.3 = Layer 1, flow 3). Cross-references use
this numbering (e.g., "see flow 2.4").

---

![Checkout page showing the full signed-in experience with shipping, payment, and order summary](../screenshots/checkout-full-pottery-barn.png)

## Layer 1: Identity & Sign-In

These flows cover how a user establishes their identity. Patina randomly assigns one
of 8 session personas on page load (Sarah Mitchell, James Hartwell, Elena Vasquez, David
Thornton, Priya Kapoor, Michael Brennan, Olivia Chen, Marcus Reid), each with a Key Rewards
tier (Gold, Silver, or non-member).

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 1.1 | Continue as guest | Not signed in. | 1. Click "Checkout" from the cart page. 2. Sign-in modal appears. 3. Click "Continue as Guest." | Proceeds to checkout. No address book or saved payments — inline forms are shown instead. Guest email field appears at the top of checkout. |
| 1.2 | Sign in with email + password | Not signed in. | 1. Click "Sign In" from the masthead or the checkout sign-in gate. 2. Enter any email address. 3. Enter any password and submit. | Modal closes. Masthead shows the user's name. 100-address book and 5 saved payment cards become available. Key Rewards tier (if any) activates. |
| 1.3 | Sign in as B2B user | Not signed in. | 1. Open sign-in modal. 2. Enter a B2B email (e.g., `alex@b2b.com`). 3. Enter any password. | B2B mode activates: tier discount auto-applied (10/15/20%), promo code field locked, protection plans stripped from cart, "Business discount applied" shown in order summary. Tax exemption activates if shipping to an eligible state. |
| 1.4 | Sign in as associate | Not signed in. | 1. Open sign-in modal. 2. Enter an associate email (e.g., `jamie@wsi.com`). 3. Enter any password. | Associate mode activates: 40% discount on standard items (20% on electrics/sale items), promo code locked to "Associate Discount," discount shown as its own line item. |
| 1.5 | Sign in with specific rewards tier | Not signed in. | 1. Open sign-in modal. 2. Enter a rewards email (e.g., `gold@rewards.com`). 3. Enter any password. | Rewards tier overrides the session persona's random tier. Gold: default card switches to Key Rewards Visa, financing choice unlocks for orders ≥$750. Silver: 2% earn rate. `none@rewards.com`: non-member baseline. |
| 1.6 | Create new account | Not signed in. | 1. Open sign-in modal. 2. Enter an email containing "new" or "unknown" (e.g., `newuser@test.com`). | Modal routes to the "Create Account" screen instead of the password screen. Completing it signs the user in. |
| 1.7 | Social sign-in (Google / Apple) | Not signed in. | 1. Open sign-in modal. 2. Click the Google or Apple sign-in button. | Simulated OAuth — signs in immediately with a generated persona. Same result as email sign-in (address book, saved cards, rewards tier). |
| 1.8 | Forgot password | On sign-in modal password screen. | 1. Click "Forgot Password?" link. | Shows the forgot password screen. User can enter email to "receive a reset link" (simulated — returns to sign-in). |
| 1.9 | Sign in mid-checkout | Guest user on checkout page. | 1. Click "Sign In" in the checkout header or sign-in banner. 2. Complete sign-in. | Checkout refreshes with full signed-in capabilities (address book, saved payments, rewards). Cart contents are preserved. |
| 1.10 | Sign out | Signed in. | 1. Click the user icon / account link in the masthead. 2. Select "Sign Out." | Returns to guest state. Address book and saved payments are no longer available. Rewards tier resets to the session persona's random tier. Cart contents are preserved. |
| 1.11 | Saved items on sign-in | Not signed in, no items in Save for Later. | 1. Sign in via any method. | If the Save for Later list is empty, 3 random brand-appropriate items are auto-generated as saved items to simulate a returning customer. |
| 1.12 | Magic Link sign-in | Not signed in, Magic Link Sign-In setting ON. | 1. Open sign-in modal. 2. Enter an email address. 3. On the password screen, click "Email me a sign-in link." 4. A real email is sent via a Cloudflare Worker (`patina-magic-link.shivaforfun.workers.dev`) powered by the Resend API. 5. Check email and click the magic link URL. | The magic link URL contains a `magicToken`, `email`, and `ts` (timestamp) parameter. On page load, `parseMagicLinkParams()` extracts and `validateMagicToken()` verifies them. If valid, the user is auto-signed in with the email from the token. Token expires after 10 minutes. If Magic Link Sign-In is OFF, the "Email me a sign-in link" option is hidden and only password and social sign-in are available. |

---

## Layer 2: Cart — Building & Managing

These flows cover everything a user can do on the cart page, from an empty cart through a
fully loaded order.

### Empty Cart

![Empty cart landing page with category tiles, recently viewed carousel, and start shopping prompt](../screenshots/cart-empty-pottery-barn.png)

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 2.1 | Empty cart landing | No items in cart. | 1. Navigate to the cart page. | Empty cart hero is displayed with "Your cart is empty" messaging. Three carousels appear: Recently Viewed, Shop by Category (brand-aware tiles), and Recommendations. "Start Shopping" button links to the brand's home concept. |
| 2.2 | Browse by category | Empty cart. | 1. Click a category tile in the "Shop by Category" grid. | Simulated navigation — the tile highlights. In a real implementation this would navigate to a PLP. |
| 2.3 | Move saved item to cart | Empty cart, items in Save for Later. | 1. Scroll to the Save for Later carousel. 2. Click "Add to Cart" on a saved item. | Item moves from SFL to the active cart. Cart transitions from empty to filled state. SFL count decrements. |
| 2.4 | Remove saved item | Items in Save for Later. | 1. Click "Remove" on a saved item in the SFL carousel. | Item is permanently removed from Save for Later. |

### Cart Builder

![Cart Builder Quick Start grid showing preset carts organized into sections](../screenshots/cart-builder-quickstart.png)

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 2.5 | Quick Start — load a preset | Cart Builder open. | 1. Click "Quick Start" tab. 2. Browse 4 sections (Quick Carts, Rooms, Unique Rooms, Events). 3. Click a preset card. | Preset card highlights. Cart Preview panel on the right populates with the preset's items, resolved against the current brand's product catalog. Click "Load Cart" to apply. |
| 2.6 | Quick Start — multi-select presets | Cart Builder open, Quick Start tab. | 1. Click multiple preset cards. | Each clicked preset toggles on/off. Cart Preview accumulates items from all selected presets. Load Cart applies the combined set. |
| 2.7 | Quick Start — brand-filtered presets | Cart Builder open. | 1. Switch brand (e.g., to Williams-Sonoma). 2. Open Cart Builder. | Brand-irrelevant presets are hidden (e.g., WS-only kitchen presets don't show for Pottery Barn). Presets without brand restrictions show for all brands. |
| 2.8 | Custom cart — add items | Cart Builder open, Custom tab. | 1. Click "Custom" tab. 2. Browse the 40-category item type grid. 3. Click a category (e.g., "Sofa"). 4. Adjust quantity, toggle attributes (sale %, gift wrap, monogram, delivery type). 5. Click "Add." | Item appears in Cart Preview with the selected attributes. Real product name and image are pulled from the active brand's catalog. |
| 2.9 | Load cart from builder | Cart Preview has items. | 1. Click "Load Cart." | Cart Builder closes. Cart page populates with the built items, grouped by delivery type. Order summary calculates totals. |

### Managing Cart Items

![Filled shopping cart with delivery-grouped items, quantity steppers, and item details](../screenshots/cart-filled-pottery-barn.png)

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 2.10 | Change item quantity | Cart has items. | 1. Click the + or − button on an item's quantity stepper. | Quantity updates (clamped 1–10). Line item total, subtotal, and order summary recalculate immediately. |
| 2.11 | Remove an item | Cart has items. | 1. Click "Remove" on a cart item. 2. Confirm in the inline confirmation prompt. | Item is removed from cart. If it was the last item, cart transitions to the empty state. |
| 2.12 | Save for Later | Cart has items. | 1. Click "Save for Later" on a cart item. | Item moves from the active cart to the Save for Later list. It appears in the SFL carousel on the empty cart page and can be moved back (see flow 2.3). |
| 2.13 | Mark item as gift | Cart has items. | 1. Check the "This is a gift" checkbox on a cart item. | Gift indicator appears on the item. Gift options (message, wrapping) become available during checkout. |
| 2.14 | Add protection plan | Cart has an eligible item (furniture, lighting, rug, or WS electric). | 1. Click the protection plan offer below the item. | Protection plan toggles on. Plan price (~11% of item's effective price, rounded to nearest dollar) appears as a line item. Plan is added to order summary totals. |
| 2.15 | Remove protection plan | Item has a protection plan added. | 1. Click the protection plan toggle again, or click "Remove" on the plan line. | Protection plan is removed. Totals recalculate. |
| 2.16 | Edit personalization | Cart has a personalizable item (monogram pillow, tote, etc.). | 1. Click "Edit Personalization" on the item. | PersonalizationModal opens with 3 steps: Select Design → Edit Text + Color → Summary. Live preview shows the selected web font. Completing the flow adds a $17 personalization surcharge. |
| 2.17 | Edit gift card | Cart has a gift card item. | 1. Click "Edit" on the gift card item. | GiftCardModal opens. User can edit denomination, recipient, message, and delivery method (eGift = instant email, physical = shipped). Changes reflect in the cart on save. |
| 2.18 | Switch item to BOPIS | Cart has a ship-to-home item in a BOPIS-eligible brand. | 1. Click "Pick Up In Store" or the BOPIS option on an item. | StorePickerFlyout slides in from the right. User searches by ZIP, filters by distance (10/25/50/100 miles), and selects a store. Item switches to in-store pickup with the selected store's details. |
| 2.19 | Edit ZIP code | Cart has items with shipping. | 1. Click "Edit" next to the ZIP code in the shipping estimate area. 2. Enter a new 5-digit ZIP. | Shipping estimate recalculates. If the ZIP is in Alaska or Hawaii, a long-distance surcharge appears in the order summary. |
| 2.20 | Apply promo code | Cart has items. Not a B2B or associate user. | 1. Expand the "Have a Promo Code?" section. 2. Enter a promo code. 3. Click "Apply." | Valid code: discount appears as a line item (percentage, flat dollar, or free shipping). Invalid code: error message displayed inline. |
| 2.20a | Gift Card Quick Add | Cart has items, `giftCardWidget` ON. | 1. In the cart order summary sidebar, locate the "Add Gift Card" widget. 2. Click "Add Gift Card." 3. GiftCardModal opens with two tabs: Physical and eGift. 4. For Physical: enter recipient name, address, amount ($25–$500), and optional message. For eGift: enter recipient email, amount, optional message, and delivery date (inline calendar). 5. Click "Add to Cart." | A new gift card line item is added to the cart. Physical cards appear in the Ship to Home delivery group; eGift cards appear in the Digital delivery group. Order summary totals update to include the gift card amount. The gift card can be edited later via flow 2.17. If `giftCardWidget` is OFF, the sidebar widget is hidden. |

### Delivery Grouping

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 2.21 | Items grouped by delivery type | Cart has items with different delivery methods. | 1. Load a cart with mixed delivery types (e.g., Ship to Home + White Glove + BOPIS). | Items are visually grouped under delivery type headers. Each group shows its delivery icon, label, and estimated delivery window. 9 possible groups: Ship to Home, White Glove, BOPIS, Ship-to-Store, Digital, Perishable, Doorstep, Free Swatches, Backorder. |
| 2.22 | Toggle cart sort order | Cart has items. | 1. Toggle the sort order control (added order vs. delivery type). | Items re-sort: "Added Order" shows items in the order they were added; "Delivery Type" groups by delivery method with defined display order. |
| 2.23a | Share cart via link | Cart has items. | 1. Click the "SHARE" button on the cart page. 2. In the ShareCartModal, click "Copy Link." | A shareable URL is generated with the cart state encoded in URL parameters. The URL is copied to the clipboard via the Clipboard API (`navigator.clipboard.writeText`), with a `document.execCommand('copy')` fallback for environments without Clipboard API support. Toast confirms "Link copied." The recipient gets an independent copy of the cart — changes they make don't affect your cart and vice versa. |
| 2.23b | Share cart via email | Cart has items. | 1. Click "SHARE." 2. Switch to the "Email" tab. 3. Enter a recipient email and optional sender email. 4. Click "Send." | A real email is sent via a Cloudflare Worker (`patina-magic-link.shiva-harris.workers.dev/send-share-cart`) powered by the Resend API. The email contains a branded share cart link with the cart state encoded in URL parameters. Toast confirms "Email sent." If the API call fails, an error message is shown inline. |

### Order Summary Sidebar

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 2.23 | Key Rewards financing choice | Signed in as Gold-tier member with a Visa card and cart total ≥ $750. | 1. Review the Key Rewards financing section in the order summary. 2. Toggle between "Earn 5% back" and "0% APR for 12 months." | Financing choice updates. The 0% option shows a calculated monthly payment amount. Choice carries through to checkout and confirmation. |
| 2.24 | Proceed to checkout | Cart has items. | 1. Click "Proceed to Checkout." | Navigates to the checkout page. If not signed in, the sign-in gate appears first (see flow 1.1 / 1.2 / 1.8). |

![Annotated cart-to-checkout transition showing the proceed to checkout flow](../screenshots/annotated/annotated-flow-cart-to-checkout.png)
*Annotated screenshot: the cart-to-checkout transition, highlighting the key elements a user interacts with when proceeding from cart to checkout.*

![Animated walkthrough of the full cart to confirmation flow](../screenshots/animated/flow-cart-to-confirmation.gif)
*Animated walkthrough: the complete flow from cart page through checkout to order confirmation.*

---

## Layer 3: Checkout

These flows cover the checkout page — from entering shipping information through placing
the order.

![Checkout page with shipping address, payment method, and order review sections](../screenshots/checkout-full-pottery-barn.png)

### Shipping Address

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.1 | Select saved address | Signed in, on checkout page. | 1. Click "Change Address" in the shipping section. | AddressBookModal opens with 100 addresses. User can search by name/city/state, use A–Z letter navigation, or scroll. Selecting an address closes the modal and updates the shipping section. |
| 3.1a | Select saved address (A/B variant) | A/B Address Book ON, signed in, Today mode. | 1. Navigate to checkout. 2. Default address is shown in a single card. 3. Click "Change >" or "Select Existing Address >" to open the AddressBookModal. 4. Select a different address. | AddressBookModal opens (respects global Modal Display setting — popup or flyout). Selecting an address closes the modal and updates the default-address card. Multi-ship is accessible via the "Other Shipping Options" section below the address card. |
| 3.2 | Enter address as guest | Guest user on checkout page. | 1. Fill in the inline address form (name, street, city, state, ZIP). | Address validates in real time. Shipping estimate updates based on the entered ZIP. |
| 3.2a | Address autocomplete | Guest user, typing in street address field. | 1. Type 2+ characters in the Address Line 1 field. 2. Wait 200ms for suggestions to appear. 3. Use arrow keys to navigate or click a suggestion. | Dropdown shows up to 5 matching addresses with MapPin icons and "Powered by Bing Maps" footer. Selecting a suggestion auto-populates street, city, state, and ZIP. Name and phone remain for the user to enter. Keyboard: arrows to highlight, Enter to select, Escape to dismiss. |
| 3.2b | Add new address from Address Book | Signed in, AddressBookModal open. | 1. Click "ADD NEW ADDRESS." 2. Fill in the inline address form (with autocomplete). 3. Click "SAVE ADDRESS." | InlineAddressForm renders inside the modal with full autocomplete. Saving generates a new address, adds it to the saved list, and auto-selects it. Cancel returns to the address list. |
| 3.3 | Multi-ship | Signed in, cart has 2+ items. | 1. Click "Ship to Multiple Addresses." | MultiShipPanel opens. Each item gets its own address assignment dropdown. User can assign different saved addresses to different items. |

### Payment

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.4 | Select saved payment | Signed in, on checkout page. | 1. Click "Change Payment Method." | PaymentMethodModal opens with 5 saved cards (Visa, Mastercard, Amex). Selecting a card closes the modal. Card details (masked number, expiry) display in the payment section. |
| 3.5 | Enter payment as guest | Guest user on checkout page. | 1. Fill in the inline payment form (card number, expiry, CVV). | Card type auto-detects from the number prefix (Visa, MC, Amex). Form validates in real time. |
| 3.6 | Split payment | On checkout page. | 1. Click "+ Split across 2 cards." 2. Select a second card from PaymentMethodModal (opens in secondary mode). 3. Enter the dollar amount for the second card. | Order total splits across two cards. Both card details display in the payment section with amounts. Remaining balance auto-calculates for the first card. If either card is a Key Rewards Visa (CBCC), the entire order earns at the 5% Gold rate and gets CBCC benefits (free shipping at WS). Auth ordering: CBCC/PLCC card is always authorized last. |
| 3.6a | Remove split payment | Split payment is active. | 1. Click "Remove" or the X on the second card. | Second card is removed. Full order total reverts to the primary card. CBCC benefits recalculate based on whether the remaining card qualifies. |

### 3rd Party Payment

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.6b | 3rd Party Payment — Apple Pay | On checkout page, `expressCheckout` ON. | 1. In the order summary, locate the Apple Pay button (displayed when `expressCheckout` is enabled). 2. Click the Apple Pay button. | Simulated Apple Pay authorization runs (no real Apple Pay integration). Order is placed with Apple Pay as the payment method. Navigates to the confirmation page. Payment section on confirmation shows "Apple Pay" as the payment method. If `expressCheckout` is OFF, the Apple Pay button is hidden. |
| 3.6c | 3rd Party Payment — PayPal | On checkout page, `expressCheckout` ON. | 1. In the order summary, locate the PayPal button (displayed when `expressCheckout` is enabled). 2. Click the PayPal button. | Simulated PayPal redirect and authorization (no real PayPal integration). Order is placed with PayPal as the payment method. Navigates to the confirmation page. Payment section on confirmation shows "PayPal" as the payment method. If `expressCheckout` is OFF, the PayPal button is hidden. |

### Gift & Special Options

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.7 | Add gift message + wrap | Cart has items marked as gifts (see flow 2.13). | 1. Click "Gift Options" in checkout. | GiftOptionsModal opens. User can add a gift message (character-limited textarea) and toggle gift wrapping (+$9.50 each, for eligible items). Message and wrap selections persist per item. |
| 3.8 | SMS notification preferences | On checkout page. | 1. Click to expand SMS notification preferences. | SMSSettingsPanel shows toggles: Order Confirmation (default on), Hot Deals, Key Rewards updates. Phone number collection is contextual — required only for White Glove delivery scheduling. |
| 3.9 | Donation widget | Donation widget enabled, on cart or checkout page. | 1. Review the donation section. 2. Select a round-up amount or enter a custom donation. | Donation amount adds to the order total. Brand-specific charity name and logo are displayed. Donation line item appears in the order summary. |

### CYODD (Choose Your Own Delivery Date)

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.10 | Select delivery date for perishables | Cart has perishable items (e.g., WS food gifts). | 1. In the checkout delivery section, click the CYODD calendar picker. 2. Browse available dates (route-filtered). 3. Select a date. | Selected date appears as the delivery date for the perishable item group. Unavailable dates are grayed out. Calendar filters dates based on shipping route. |

### Shipping Speed (Rush / Next-Day)

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.11 | Select next-day rush shipping | Cart has only parcel (Ship to Home) items, on checkout page. | 1. In the "Shipping Speed" card, select "Next-Day Rush ⚡ +$27.50." | Radio selects next-day. Shipping & Processing total increases by $27.50. Order summary shows "⚡ Includes +$27.50 next-day rush" breakout note below the shipping line. Total updates in real time. |
| 3.12 | Switch back to standard shipping | Next-day rush is selected. | 1. Select "Standard Shipping" radio. | Shipping & Processing total decreases by $27.50. Rush breakout note disappears from order summary. |
| 3.13 | Next-day rush ineligible (WG items) | Cart contains White Glove, Doorstep, perishable, digital, BOPIS, Ship to Store, or backordered items. | 1. View the "Shipping Speed" card. | If only some items are ineligible: Next-Day Rush radio is grayed out and disabled with item-level blocker callouts. If *all* items are ineligible (e.g., furniture-only cart): the entire Shipping Speed section is hidden — no point showing a radio group with no valid choice. |
| 3.14 | Auto-reset on cart change | Next-day rush is selected, cart has all parcel items. | 1. Add a White Glove item to the cart (e.g., via Cart Builder). 2. Return to checkout. | Shipping speed auto-resets to Standard Shipping. Next-Day Rush becomes grayed out with the new WG item shown as a blocker. |
| 3.15 | Rush shipping on confirmation page | Order placed with next-day rush selected. | 1. Place an order with next-day rush active (flow 3.11 → flow 3.26). 2. View the confirmation page. | Shipping method section shows "⚡ Next-Day Rush Shipping." Shipping total on confirmation includes the $27.50 surcharge. |

### Free Swatch Checkout

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.16 | Enter swatch checkout from cart | Cart contains free swatch items (from Cart Builder "Free Swatches" preset or Custom mode). | 1. On the cart page, locate the "Free Swatches" delivery group. 2. Click "Order Swatches Only" in the group header. | Navigates to checkout in swatch-only mode. Only swatch items are shown. CTA reads "REQUEST FREE SWATCHES." No payment section, no gift options, no SMS section. Order summary shows Items $0, Shipping FREE, Total $0. |
| 3.17 | Submit swatch order | On checkout page in swatch mode. | 1. Verify shipping address. 2. Click "REQUEST FREE SWATCHES." | Brief processing animation (600ms, no card auth). Navigates to confirmation page. Heading: "Your free swatches are on the way!" Order number starts with 7 (vs. regular 9). Payment section shows "No payment required — free swatches." |
| 3.18 | Swatch items removed after order | Cart had swatch items + regular items. | 1. Add swatches and regular items via Cart Builder. 2. Click "Order Swatches Only." 3. Complete swatch checkout. 4. Click "Continue Shopping." | Returns to cart page. Free swatch items are removed. Regular (non-swatch) items remain in cart. |
| 3.19 | Swatch-only cart via preset | No cart loaded. | 1. Open Cart Builder → Quick Start. 2. Select "Free Swatches" preset. 3. Click "Load Shopping Cart." | Cart shows 4 free swatch items grouped under "Free Swatches" delivery group with Palette icon. Subtotal $0, Shipping FREE. "Order Swatches Only" link visible in group header. |

### B2B-Specific Checkout

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.20 | B2B tier discount applied | Signed in as B2B user. | 1. Proceed to checkout. | Tier discount (10/15/20%) auto-applied to all eligible items. "Business discount applied" line item shows in order summary. Promo code field is disabled and locked. |
| 3.21 | B2B tax exemption | Signed in as B2B user, shipping to an exempt state. | 1. Set shipping address to a state in the account's `taxExemptStates` list. | Tax line shows $0.00 or "Tax Exempt." Certificate number displayed for reference (e.g., "TX-CA-2024-8847"). If shipping to a non-exempt state, normal tax applies. |
| 3.22 | B2B protection plans stripped | Signed in as B2B user, cart had protection plans before sign-in. | 1. Sign in with a B2B email while the cart has protection plans. | All protection plans are automatically removed. A notice appears: "X protection plan(s) removed — trade accounts are not eligible for Allstate protection plans." |

### Associate-Specific Checkout

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.23 | Associate discount applied | Signed in as associate. | 1. Proceed to checkout. | 40% discount on standard items, 20% on electrics and sale items. "Associate Discount" appears as a locked promo code. Discount value shown as its own line item in order summary. |

### Legal & Compliance

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.24 | View Terms & Conditions | On cart or checkout page. | 1. Click the "Terms & Conditions" link. | LegalModal opens with Terms content. Scrollable, dismissible. |
| 3.25 | View Privacy Policy | On cart or checkout page. | 1. Click the "Privacy Policy" link. | LegalModal opens with Privacy content. Scrollable, dismissible. |

### Placing the Order

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 3.26 | Place order successfully | All checkout fields complete, all items resolved. | 1. Click "Place Order." | Order is placed. Cart is cleared. App navigates to the Confirmation page (see Layer 4). Order data is snapshot for the confirmation display. |
| 3.27 | Leave checkout confirmation | On checkout page with items in cart. | 1. Click the back button, logo, or any navigation link that would leave checkout. | ConfirmationPopover appears: "Leave checkout? Your cart will be saved." User can confirm (leaves) or cancel (stays on checkout). |
| 3.28 | Place order — validation gate | Checkout is incomplete (missing address, payment, or unresolved items). | 1. Click "Place Order." | Button is disabled or shows a validation error. User cannot place the order until all required fields are complete and all inventory issues are resolved. |

![Annotated checkout completion showing the Place Order flow](../screenshots/annotated/annotated-flow-checkout-place.png)
*Annotated screenshot: the checkout completion flow, highlighting the Place Order button, validation state, and order summary before submission.*

---

## Layer 4: Order Confirmation

![Order confirmation page with delivery groups, payment summary, and order number](../screenshots/confirmation-page.png)

![Annotated confirmation page showing key order details and layout](../screenshots/annotated/annotated-flow-confirmation.png)
*Annotated screenshot: the order confirmation page, highlighting the order number, delivery groups, payment summary, and post-order actions.*

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 4.1 | View order confirmation | Order has been placed (flow 3.26). | 1. Confirmation page loads automatically after Place Order. | Displays: order number (randomly generated), order date/time, thank-you message. Items grouped by delivery type with estimated delivery dates. Payment summary with masked card number and Key Rewards earn rate. If next-day rush was selected, "⚡ Next-Day Rush Shipping" is shown under the shipping method. |
| 4.2 | You May Also Like recommendations | On confirmation page. | 1. Scroll to the recommendations section. | Carousel or grid of brand-catalog products displayed. Products are pulled from the active brand's catalog. |
| 4.3 | Continue shopping | On confirmation page. | 1. Click "Continue Shopping." | Navigates back to the cart page (empty cart state). |
| 4.4 | Registry items on confirmation | Order contained gift registry items. | 1. Review confirmation page. | Registry items are marked with the appropriate registry indicator matching the selected Gift Registry display mode. |
| 4.5 | Preview confirmation email | On confirmation page (Patina). | 1. Click "Preview Email." | EmailPreviewModal opens showing a branded confirmation email mockup in an "inbox" frame (gray header bar with From/To/Subject). Includes brand-colored header with logo, delivery-grouped items, shipping address, and payment summary. Purely presentational — no real email sent. |
| 4.6 | Print order details | On confirmation page. | 1. Click "Print Order Details." | Browser print dialog opens with a print-optimized layout. |
| 4.7 | Create account post-purchase | Guest user on confirmation page. | 1. Review the "Create Account" section. 2. Enter a password (5-rule validation). 3. Click the brand-colored CTA. | Account is created. Success message with sign-in link is shown. No auto-sign-in — the user can sign in next time they visit. Pre-filled editable email field at top. |
| 4.8 | Split payment on confirmation | Order was placed with split payment. | 1. Review the payment section on confirmation. | Both cards are displayed with their respective amounts. If either was a Key Rewards Visa, Gold-rate earn amount is shown. |
| 4.9 | Financing on confirmation | Order used 0% APR financing. | 1. Review the payment section on confirmation. | Monthly payment breakdown displayed (12 months × amount). "0% APR for 12 months" label shown. |

---

## Layer 5: Inventory Resolution (Flyout)

The flyout handles inventory resolution during checkout. For detailed NLA/XBO/Partial test cases, see the
dedicated [UAT document](docs/features/nla-xbo-inventory/UAT.md). This layer covers the
high-level user flows.

![NLA flyout showing group summary with unavailable items and resolution options](../screenshots/flyout-nla-group.png)

![Annotated NLA flyout trigger showing inventory issue detection](../screenshots/annotated/annotated-flow-nla-trigger.png)
*Annotated screenshot: triggering the NLA flyout, showing how inventory issues are detected and the flyout is invoked.*

![Annotated NLA flyout group summary with resolution options](../screenshots/annotated/annotated-flow-nla-group.png)
*Annotated screenshot: the NLA flyout group summary screen, highlighting item status badges, resolution actions, and navigation controls.*

![Animated walkthrough of the NLA resolution flow](../screenshots/animated/flow-nla-resolution.gif)
*Animated walkthrough: the full NLA resolution flow from flyout opening through item-by-item resolution to confirmation toast.*

### Loading Scenarios

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 5.1 | Load NLA scenario | Cart Builder or scenario selector available. | 1. Load the "NLA" scenario preset. 2. Click "Trigger Flyout." | Cart populates with items, some marked as No Longer Available (out of stock). Flyout slides in from the right, blocking checkout. NLA items shown with "OUT OF STOCK" badges. |
| 5.2 | Load Backorder scenario | Same as 5.1. | 1. Load the "Backorder" scenario preset. 2. Trigger flyout. | Flyout shows items with extended delivery dates (>60 days). Badges show "BACKORDERED" or "REVISED ESTIMATE" (for positive-tone setting). |
| 5.3 | Load Partial scenario | Same as 5.1. | 1. Load the "Partial" scenario preset. 2. Trigger flyout. | Flyout shows items where requested qty exceeds available stock (e.g., "Only 3 of 5 available"). |
| 5.4 | Load Worst Case scenario | Same as 5.1. | 1. Load the "Worst Case" scenario preset. 2. Trigger flyout. | Cart has a mix of NLA, backorder, and partial items. Flyout processes groups in order: NLA → Partial → Backorder. |

### Resolving Items

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 5.5 | Remove an NLA item | Flyout open, viewing an NLA item. | 1. Click "Remove." | Item is queued for removal. Flyout advances to the next unresolved item (or closes if all are resolved). |
| 5.6 | Remove all NLA items | Flyout open, group summary showing multiple NLA items. | 1. Click "Remove All." | All NLA items in the group are queued for removal. Flyout advances to the next group or closes. |
| 5.7 | Swap an item with an alternative | Flyout open, viewing an item with alternatives. | 1. Browse the alternatives panel (carousel, stacked list, or grid layout). 2. Select an alternative. 3. Confirm the swap. | Original item is replaced by the selected alternative. Price and delivery info update to the alternative's values. |
| 5.8 | Keep a backordered item | Flyout open, viewing a backordered item. | 1. Click "Keep" to accept the extended delivery timeline. | Item stays in the cart with the revised delivery date. Flyout advances. |
| 5.9 | Keep all backordered items | Flyout open, group summary showing multiple backordered items. | 1. Click "Keep All." | All backordered items in the group are kept with extended delivery dates. Flyout advances to the next group or closes. |
| 5.10 | Accept partial quantity | Flyout open, viewing a partially available item. | 1. Click "Update Qty to X for $Y." | Item quantity adjusts to the available amount. Price recalculates. Flyout advances. |
| 5.11 | Resolve mixed cart (Worst Case) | Flyout open with NLA + Partial + Backorder groups. | 1. Resolve all NLA items (remove or swap). 2. Resolve all partial items (accept qty, swap, or remove). 3. Resolve all backorder items (keep, swap, or remove). | Flyout closes after the last item is resolved. Confirmation toast summarizes all changes (e.g., "2 removed, 1 swapped, 1 qty updated"). Cart reflects all decisions. |

### Flyout Navigation

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 5.12 | Group summary → item detail | Flyout open, group has 2+ items. | 1. View the group summary screen. 2. Click into a specific item. | Flyout transitions (800ms fade) to the item detail screen showing the item's full card and alternatives. |
| 5.13 | Navigate back in flyout | On an item detail screen. | 1. Click the back button. | Flyout returns to the previous screen (group summary or prior item). Navigation uses a history stack. |
| 5.14 | Flyout is blocking | Flyout is open. | 1. Attempt to interact with the checkout page behind the flyout (click, scroll, type). | The flyout cannot be dismissed. No close button, no click-outside-to-close. The page behind is non-interactive. The only path forward is resolving every item. |

### Post-Flyout

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 5.15 | Confirmation toast | All flyout items resolved, flyout just closed. | 1. Observe the toast notification. | Toast appears summarizing changes (e.g., "Removed 1 item. 1 swapped for 'Benchwright Dining Table'. Your cart has been updated."). Auto-dismisses after 5 seconds. |
| 5.16 | All items removed → empty cart | All items in the cart were NLA, user removed all of them. | 1. Remove every item in the flyout. | Flyout closes. Cart transitions to empty state. User can continue shopping or load a new cart. |

### Concierge Resolution (Patina Mode)

In Patina mode, inventory resolution uses the ConciergePanel instead of the standard
flyout. Same business logic, different presentation — warm personal-shopper language.

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 5.17 | Concierge NLA resolution | Patina mode active, NLA scenario loaded. | 1. Trigger flyout. | ConciergePanel slides in (not the standard flyout). NLA items shown with warm "This one got away" language instead of clinical "OUT OF STOCK" badges. |
| 5.18 | Concierge swap with alternative | ConciergePanel open, viewing item with alternatives. | 1. Browse alternatives (framed as "We found these for you"). 2. Select one. | Same swap outcome as standard flyout. Warm confirmation toast instead of standard notification. |
| 5.19 | Concierge resolution summary | All ConciergePanel items resolved. | 1. Resolve final item. | ConciergePanel closes. Warm toast summarizes changes with personal-shopper tone. Cart updates identically to standard flyout. |
| 5.20 | Fallback to standard flyout | Today mode active. | 1. Load NLA scenario. 2. Trigger flyout. | Standard flyout renders (not ConciergePanel). All flows 5.1–5.16 apply unchanged. |

---

## Layer 6: Cross-Cutting Features

These features operate across pages and aren't tied to a single step in the checkout journey.

### Promotional Modes

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.1 | Sale Mode pricing | Sale Mode enabled. | 1. View cart items. | Items with sale prices show crossed-out original prices with sale prices highlighted. Savings amount displayed per item and in order summary ("Your Savings" line). |
| 6.2 | Holiday Mode banners | Holiday Mode enabled. | 1. View the cart or checkout page. | Promotional banners appear with holiday-themed delivery copy and messaging. Styling is brand-aware. |

### Gift Registry

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.3 | Gift Registry — Badge mode | Gift Registry set to "Badge." | 1. View cart items that are marked as registry gifts. | A small ribbon icon badge appears on registry items. Subtle, non-intrusive indicator. |
| 6.4 | Gift Registry — Grouped mode | Gift Registry set to "Grouped." | 1. View the cart. | Registry items are grouped in their own section, separate from regular items. |
| 6.5 | Gift Registry — Card mode | Gift Registry set to "Card." | 1. View the cart. | Registry items display in a dedicated card layout with the registrant's name and registry details. |

### Registry Completion

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.40 | Load completion preset | Patina mode, PB brand (or WS/WE/PBK/PBT). | 1. Open Cart Builder. 2. Select "Complete the Registry" preset. 3. Click "Load Shopping Cart." | Cart loads with 14 items. App automatically signs in as Nadia Graham. RegistryCompletionBanner renders: "YOUR WEDDING REGISTRY — 15% registry discount applied — Valid until [date]." SignInBanner shows: "Welcome back, Nadia — your 15% registry discount is applied and ready to go." |
| 6.41 | NLA item in completion cart | Completion preset loaded (flow 6.40). | 1. View the RegistryCompletionBanner. 2. View the NLA item's delivery bar. | Banner row: image, name, "No longer available — this item won't ship with your order." CartItemRow delivery bar shows red ✕ indicator. |
| 6.42 | Backorder item in completion cart | Completion preset loaded (flow 6.40). | 1. View the RegistryCompletionBanner. 2. View the backorder item's delivery bar. | Banner row: "Ships around [Month Year] when restocked. Your 15% discount applies when it ships." CartItemRow delivery bar shows amber ◷ "Backordered" (only because restock date is 60+ days out). |
| 6.43 | Excluded item in completion cart | Completion preset loaded (flow 6.40). | 1. Scroll to the bottom of the RegistryCompletionBanner. | Footer: "One item ships at standard pricing." Clicking "What's excluded?" opens inline tooltip listing excluded categories. |
| 6.44 | Completion discount in order summary | Completion preset loaded (flow 6.40). | 1. View the cart order summary. | "Registry Completion Discount (15%)" line item visible. Amount = 15% of eligible items subtotal. |
| 6.45 | Proceed to checkout from completion cart | Completion preset loaded, cart reviewed. | 1. Click "Complete Your Registry" (CTA replaces "Proceed to Checkout"). | Standard checkout loads. Discount line persists. Promo field locked to "Registry Completion Discount — 15% applied." |
| 6.46 | Expired completion state | `registryCompletion` set to `'expired'` in Control Panel. | 1. Load any cart with registry items. 2. View cart page (Patina). | RegistryCompletionBanner: "Your completion discount window has closed. Items are available at regular prices." SignInBanner expired greeting visible if within 30 days of window close. |
| 6.47 | URL param completion entry | n/a. | 1. Load `?preset=registryCompletion` URL param. | Same as flow 6.40: cart loads, Nadia auto signs in, banner renders. |

### Device Responsiveness

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.6 | Mobile layout (375px) | Viewport at mobile width or Device Preview set to Mobile. | 1. View any page. | Single-column layout. Images stack vertically. Desktop-only chrome (UtilityBar, PrimaryNav) is hidden. Cart summary moves below items. No horizontal overflow. |
| 6.7 | Tablet layout (768px) | Viewport at tablet width or Device Preview set to Tablet. | 1. View any page. | Adjusted spacing and layout. Some elements stack while others remain side-by-side. Touch-friendly tap targets. |

See also: Device Preview flows 6.29–6.31 for the framed preview mode with Ctrl+Shift+E.

### Onboarding

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.8 | First-time walkthrough | Onboarding not yet completed. | 1. Load the app for the first time (or with onboarding reset). | OnboardingModal appears with a multi-step walkthrough explaining Patina's purpose and controls. Coach marks highlight key UI elements with a finger-pointer animation. |
| 6.9 | Scenario-specific coach marks | A scenario is loaded with onboarding hints. | 1. Load a scenario that has coach mark definitions. | Contextual coach marks appear near relevant UI elements, explaining what to look for in this specific scenario. |

### Furniture Checkout (Patina Only)

The furniture checkout is a confidence-first funnel that auto-routes when the cart has White Glove items in Patina mode. It shares all modals with the main app but has its own layout, delivery cards, and review section.

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.13 | Auto-route to furniture checkout | Any mode except Today, cart has White Glove items. | 1. Click "Proceed to Checkout." | Instead of the standard checkout, the furniture checkout renders inline (same SPA). Wider spacing, larger images, rich delivery cards, and warm copy tone. Today always uses standard checkout regardless of cart contents. |
| 6.14 | Delivery detail cards | On furniture checkout, viewing White Glove items. | 1. Review a White Glove item's DeliveryDetailCard. | Card shows: visual delivery window bar, "What's Included" checklist (room placement, assembly, packaging removal), scheduling info. User can switch eligible items between White Glove and Doorstep delivery via radio buttons. |
| 6.15 | Inline protection plans | On furniture checkout, eligible item visible. | 1. Review the ProtectionPlanCard below an eligible item. 2. Click "Add Protection Plan." | Full card (not a checkbox) shows coverage highlights, price (~11% of item price), and toggle button. Added state shows brand-tinted background with "Added" badge. |
| 6.16 | Coverage details — inline mode | Furniture checkout, coverageDisplay = 'inline'. | 1. Click "What's covered →" on a ProtectionPlanCard. | Card expands in-place showing category-specific coverage: covered list (checkmarks), not-covered list (×), claim process (3 steps), and fine print. Click "Hide details ↑" to collapse. |
| 6.17 | Coverage details — modal mode | Furniture checkout, coverageDisplay = 'modal'. | 1. Click "What's covered →" on a ProtectionPlanCard. | AllstateModal opens (as popup or flyout, per the global `modalDisplay` setting). Two-panel layout: overview with hero image → details with coverage lists and terms. |
| 6.18 | Order review section | On furniture checkout, all sections filled. | 1. Scroll to the OrderReviewSection before Place Order. | Dedicated review summary: items with images, delivery selections, protection plans, payment method, and calculated totals. One final confirmation moment before committing. |
| 6.19 | Support banner | On furniture checkout. | 1. Review the SupportBanner near the bottom. | Persistent support bar with phone number (877-812-4235) and "Chat with a Design Specialist" link. Acknowledges that furniture buyers often have questions. |
| 6.20 | B2B in furniture checkout | Signed in as B2B, on furniture checkout. | 1. Review the page. | B2B company banner with tier badge appears below header. Tier discount applied to subtotal. Tax exemption alerts shown if shipping to an eligible state. |
| 6.21 | Associate in furniture checkout | Signed in as associate, on furniture checkout. | 1. Review the order summary. | Associate employee banner shown. Per-item associate discount applied. Discount appears as its own line in the order summary sidebar. |
| 6.22 | Furniture confirmation | Order placed from furniture checkout. | 1. Place order via furniture checkout. | Furniture-specific confirmation page renders with delivery details, protection plan summary, and warm "We'll take care of everything" copy. |

### Chat Widget

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.23 | Open chat widget | Chat FAB visible (bottom-right corner). | 1. Click the chat FAB (MessageCircle icon). | Slide-up panel appears with brand-colored header (Design Specialist name matches active brand). Welcome message offers help with checkout topics and Patina features. |
| 6.24 | Ask a checkout question | Chat panel open. | 1. Type a checkout question (e.g., "what's your return policy?"). 2. Press Enter or click Send. | Typing indicator (3 dots) appears for 1–2 seconds. Bot responds with a warm, knowledgeable answer from the 50+ topic FAQ knowledge base. Covers shipping, returns, payment, protection plans, promo codes, gift options, inventory, Key Rewards, and more. |
| 6.25 | Ask about Patina | Chat panel open. | 1. Type a Patina question (e.g., "what is Patina?" or "how do I switch brands?"). | Bot responds with Patina meta-knowledge: features, modes, brands, control panel, cart builder, keyboard shortcuts, easter eggs, tech stack, design system, and more. |
| 6.26 | Unrecognized question | Chat panel open. | 1. Type something the FAQ doesn't cover. | Bot responds with a warm fallback (rotates through 4 variations instead of repeating the same message). Suggests calling 877-812-4235 and offers alternative topics. |
| 6.27 | Close chat widget | Chat panel open. | 1. Click the X button in the header, press Escape, or click outside the panel. | Panel closes. FAB reappears. Chat history is lost (no persistence — intentional for a simulator). |

### Dark Mode

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.28 | Toggle dark mode | Patina styling mode active. | 1. Press Ctrl+Shift+M or enable dark mode in the Control Panel. | Entire UI switches to a warm dark palette (#1a1714 canvas, #242120 card surfaces, #f5f0eb text). Brand accent colors adapt via getDarkBrandColor() — near-black brands (PB, WE) get warm visible alternatives. WCAG contrast maintained. All pages render in dark mode: cart, checkout, confirmation, furniture checkout, modals, chat widget. |

### Device Preview

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.29 | Mobile preview | Any page. | 1. Press Ctrl+Shift+E or enable Device Preview → Mobile in Control Panel. | Page renders inside a 375×812 mobile device frame. Single-column layout, stacked images, hidden desktop chrome (UtilityBar, PrimaryNav), compact item images (100px), no horizontal overflow. |
| 6.30 | Tablet preview | Any page. | 1. Enable Device Preview → Tablet in Control Panel. | Page renders inside a 768×1024 tablet frame. Adjusted spacing, some elements stack while others remain side-by-side. Touch-friendly sizing. |
| 6.31 | Exit device preview | In mobile or tablet preview. | 1. Press Ctrl+Shift+E again or disable Device Preview. | Returns to full desktop layout. |

### Measure Guide

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.32 | Open measure guide | Patina mode, cart has furniture/rug/chandelier items. | 1. Click "Measure Guide" link on an eligible cart item. | MeasureGuideFlyout opens with product-specific measurement tips and a room planning checklist. Covers doorway clearance, hallway width, room dimensions. Respects popup/flyout modalDisplay setting. |

### Site Chrome

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.10 | Brand switching | Any page. | 1. Click a sister brand link in the UtilityBar (dark top bar). | Entire site re-patinas: logo, colors, fonts, category navigation, footer content, and product images all update to the selected brand. 9 brands available (WS, PB, WE, PBK, PBT, MG, RJ, GR). |
| 6.11 | Category navigation | Any page. | 1. Browse the CategoryNav bar below the masthead. | Brand-specific category links displayed. Categories change per brand (e.g., WS shows "Cooking" and "Cutlery"; PB shows "Living" and "Bedroom"). |
| 6.12 | Footer navigation | Any page. | 1. Scroll to the site footer. | 5-column footer with brand-appropriate links, legal text, and secondary navigation. Content is brand-specific. |

### Memphis DC Pickup

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 6.33 | Memphis DC Pickup | Signed in as an eligible associate (e.g., `marcus@wsi.com` with `memphisDcEligible: true`), `memphisDcPickup` ON. | 1. Sign in with an associate email flagged as Memphis DC eligible. 2. Enable the "Memphis DC Pickup" toggle in the Control Panel. 3. On the checkout page, observe the shipping address section shows the Memphis distribution center address as the shipping destination. 4. Place order. | The Memphis DC address overrides the default shipping address. Confirmation page shows the Memphis DC pickup address instead of a residential address. If the associate is not flagged as `memphisDcEligible`, or `memphisDcPickup` is OFF, the toggle is hidden and standard address selection applies. |

---

## Layer 7: New Features (v0.9.99.61)

Features shipped in the current release cycle: Key Rewards Phone Enrollment, Shipment
Consolidation, B2B Selective Checkout, and retrofit toggles for split payment, financing
choice, and rush shipping.

### Key Rewards Phone Enrollment

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 7.1 | Non-member guest — enrollment pre-checked | Guest or non-member (`none@rewards.com`), on checkout page. | 1. Proceed to checkout. 2. In the payment card, locate the "Key Rewards" section. 3. Observe checkbox "Earn 2% back on this order" is pre-checked. 4. Observe phone field is pre-populated with the billing address phone. 5. Click **Place Order**. | Confirmation page shows: "You're now a Key Rewards member! Earning 2% on every purchase." and the enrolled phone number. Enrollment is captured in orderData. |
| 7.2 | Non-member guest — unchecks enrollment | Guest or non-member, on checkout page. | 1. Proceed to checkout. 2. Uncheck the "Earn 2% back on this order" checkbox. 3. Observe: phone input hides, helper text changes to "You can enroll anytime at checkout." 4. Click **Place Order**. | Confirmation page shows no mention of Key Rewards enrollment. No guilt copy, no "you missed out" messaging. |
| 7.3 | Silver member — enrolled status with different number | Signed in as Silver (`silver@rewards.com`), on checkout page. | 1. Proceed to checkout. 2. In the payment card, observe: "Enrolled — earning 2% back on this order" with enrolled phone shown read-only. 3. Click "Use a different number for this order." 4. Enter an alternative phone number. 5. Place order. | Confirmation reflects the alternative phone. Helper text during entry warns "A different number creates a new rewards account." |
| 7.4 | Gold/CBCC member — enrollment hidden | Signed in as Gold (`gold@rewards.com`) with Key Rewards Visa selected. | 1. Proceed to checkout. 2. Inspect the payment card section. | No enrollment checkbox, no phone field, no "Key Rewards" enrollment section. Gold members with CBCC are already at the highest tier. |

### Shipment Consolidation

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 7.5 | 2+ parcel items within 7 days — ship together | `shipmentConsolidation` ON, cart has 2+ Ship to Home items with delivery dates within 7 days. | 1. View the delivery group on the cart page. 2. Observe the consolidation radio strip: "Ship all together" and "Ship as they're ready" (default). 3. Select "Ship all together." | All items in the group show the latest delivery date. Callout: "Items will be held until all are ready to ship together." Single shipment confirmed. |
| 7.6 | Ship as ready (default) | `shipmentConsolidation` ON, cart has eligible items. | 1. View the delivery group. 2. Observe "Ship as they're ready" is selected by default. | Items ship individually as available. Description: "Items ship individually as they become available." No hold messaging. |
| 7.7 | Mixed WG + parcel — per-group choices | `shipmentConsolidation` ON, cart has both White Glove and Ship to Home items (each group with 2+ items within 7 days). | 1. View the cart page. 2. Observe: each eligible delivery group has its own independent consolidation strip. 3. Select different options for different groups. | Consolidation choices are per-group, not per-order. White Glove and Ship to Home groups each manage their own consolidation independently. |
| 7.8 | Ineligible items — no strip | `shipmentConsolidation` ON, cart has Digital or Free Swatch items, or a group with only 1 item or dates >7 days apart. | 1. View the delivery group. | No consolidation radio strip appears. Digital and Free Swatch groups are always excluded. Groups with 1 item or dates >7 days apart do not qualify. |

### B2B Selective Checkout

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 7.9 | B2B user — unchecks items for partial checkout | Signed in as B2B (`alex@b2b.com`), `b2bSelectiveCheckout` ON, cart has 3+ items. | 1. On the cart page, observe per-item checkboxes (all checked by default). 2. Uncheck 1–2 items. 3. Observe checkout button changes to "CHECKOUT (X of N items)." 4. Click Checkout. | Only checked items proceed to checkout. Unchecked items remain in the cart for future orders. |
| 7.10 | B2B user — unchecks all items | Signed in as B2B, `b2bSelectiveCheckout` ON. | 1. Uncheck all items (or use "Select All" toggle to deselect all). 2. Observe checkout button: "CHECKOUT (0 items)" — disabled. 3. Warning: "Select at least one item to check out." | Checkout button is disabled. Cannot proceed with zero items selected. |
| 7.11 | B2B user — moves unchecked to Saved | Signed in as B2B, `b2bSelectiveCheckout` ON, some items unchecked. | 1. Click "Move unchecked to Saved" link (visible when items are unchecked). | Unchecked items move to Save for Later. Remaining checked items stay in the active cart. SFL count updates. |
| 7.12 | B2B user — places partial order | Signed in as B2B, `b2bSelectiveCheckout` ON, partial selection. | 1. Uncheck 1 item. 2. Proceed to checkout. 3. Place order. 4. Return to cart. | Order is placed for checked items only. Unchecked items remain in the cart. Selection resets to include all remaining items. |

### Retrofit Toggles

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 7.13 | Split payment toggled off | `splitPayment` OFF, on checkout page. | 1. Review the payment section. | The "+ Split across 2 cards" link is hidden. No way to access split payment. Payment section shows single card only. |
| 7.14 | Financing choice toggled off | `financingChoice` OFF, signed in with Key Rewards Visa, cart total >= $750. | 1. Proceed to checkout. 2. Review the payment section. | The "$750+ financing choice" card (Earn 5% vs 0% APR) is hidden regardless of card type or subtotal. Payment section shows rewards earning without the choice toggle. |
| 7.15 | Rush shipping toggled off | `rushShipping` OFF, cart has only parcel items. | 1. Proceed to checkout. 2. Review the page between address and payment sections. | The "Shipping Speed" section is hidden entirely. Standard shipping is assumed. No radio group, no rush option. |

---

## Layer 8: Address Verification, Error States & Promotional Modes

These flows cover address validation feedback, checkout error recovery, and promotional
banner configuration.

### Address Verification

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 8.1 | Guest enters address — close match, uses suggested | `addressVerification` ON, guest checkout. | 1. Enter an address with a minor issue (wrong ZIP, missing suffix). 2. Submit. 3. AVS modal appears showing the suggested address. 4. Click "Use Suggested Address." | Address updates to the USPS-standardized version. Modal closes. Checkout continues with the corrected address. |
| 8.2 | Guest enters address — close match, keeps original | `addressVerification` ON, guest checkout. | 1. Enter an address with a minor issue. 2. Submit. 3. AVS modal appears. 4. Click "Use Address as Entered." | Original address is kept as-is. Modal closes. Checkout continues with the user's original input. |
| 8.3 | Guest enters address — not found, edits | `addressVerification` ON, guest checkout. | 1. Enter an address that cannot be matched (e.g., invalid street). 2. Submit. 3. "Address Not Found" modal appears. 4. Click "Edit Address." | Modal closes. Address form fields are re-enabled for editing. User corrects and resubmits. |
| 8.4 | Guest enters address — not found, uses as entered | `addressVerification` ON, guest checkout. | 1. Enter an unverifiable address. 2. Submit. 3. "Address Not Found" modal appears. 4. Click "Use Address as Entered." | Original address is accepted without verification. Modal closes. Checkout continues. |
| 8.5 | Guest enters address — validation errors (Patina vs CD) | `addressVerification` ON, guest checkout. | 1. Submit the address form with missing required fields (no street, no ZIP). 2. Observe error display. | Patina mode: errors appear progressively in amber as each field is visited (progressive disclosure). Today mode: all errors appear simultaneously in red on submit. Both block progression until resolved. |

### Checkout Error States

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 8.6 | Place order — card declined, retry | `simulateDecline` ON, on checkout page. | 1. Click "Place Order." 2. Payment error banner appears: "Your card was declined." 3. Click "Try a Different Card" or select another card. 4. Click "Place Order" again. | Error clears on retry. With `simulateDecline` OFF, order completes successfully. Error banner shows recovery actions (change card, contact bank). |
| 8.7 | Place order — CVV mismatch, re-enter | `simulateCvvError` ON, on checkout page. | 1. Click "Place Order." 2. Error banner: "CVV/security code does not match." 3. Re-enter the CVV field. 4. Click "Place Order" again. | Error highlights the CVV field. After correction and with simulation off, order completes. |
| 8.8 | Place order — insufficient funds, switch card | `simulateInsufficientFunds` ON, on checkout page. | 1. Click "Place Order." 2. Error banner: "Insufficient funds." 3. Select a different payment card. 4. Click "Place Order" again. | Error suggests switching cards. With simulation off, retry succeeds. |
| 8.9 | Place order — session timeout, sign back in | `simulateSessionTimeout` ON, on checkout page. | 1. Session timeout overlay appears over the checkout page. 2. Click "Sign Back In." | Overlay dismisses. User is returned to the checkout page with their cart and selections intact. |
| 8.10 | Double-click Place Order — duplicate prevention | On checkout page, no error simulations active. | 1. Rapidly double-click "Place Order." | Only one order is placed. A duplicate prevention toast appears briefly: "Order already being processed." Button disables after first click to prevent re-entry. |

### Promotional Modes

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 8.11 | Toggle Sale Mode — configure and observe | Cart has items. | 1. Open Control Panel → Cart Features. 2. Toggle Sale Mode ON. 3. Adjust sale percent (slider), event name, optional promo code, and description. | Sale banner appears at the top of the cart with the configured percentage and event name (e.g., "Up to 40% Off Premiere Event"). Promo code shows if set. Description auto-generates per brand when empty. |
| 8.12 | Toggle Holiday Mode — configure and observe | Cart has items. | 1. Open Control Panel → Cart Features. 2. Toggle Holiday Mode ON. 3. Set holiday name and deadline date. | Holiday banner appears with urgency messaging and the configured deadline (e.g., "Order by Dec. 20 for Christmas delivery"). Delivery copy updates to reflect the holiday timeline. |
| 8.13 | Load Sale Event preset — auto-populate | Cart Builder open, Quick Start tab. | 1. Select a sale-themed preset (e.g., "Presidents Day Sale"). 2. Load cart. 3. Observe Sale Mode auto-activates in Control Panel. | Sale Mode turns on with preset-configured values: sale percent, event name, and optional promo code pre-populated. Banner reflects the preset's sale configuration. |

---

## Layer 9: Persona-Specific Checkout Flows

These flows exercise the 7 brand and scenario gap personas added in v1.0.8.67. Each persona
targets a specific brand, feature, or buyer archetype that no existing persona covers. See
[PERSONAS.md](../ux/PERSONAS.md) for full backstories.

### Peggy Caldwell — MG Monogram Multi-Ship

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 9.1 | Multi-ship personalized MG order | Signed in as Peggy (Gold). Brand: Mark & Graham. | 1. Build cart: 5 MG personalized items (leather tote, wine glasses, throw blanket, passport cover, cutting board). 2. Add personalization to each item (different monogram text per item). 3. Enable multi-ship, assign each item to a different address from the address book. 4. Add a unique gift message to each item. 5. Proceed to checkout. | Checkout shows 5 separate shipments, each with its own recipient address, gift message, and personalization details. MG fontScale (1.22x) is active — all form fields, buttons, and labels are larger. |
| 9.2 | MG fontScale readability at checkout | Signed in as Peggy (Gold). Brand: Mark & Graham. Cart loaded. | 1. Proceed to checkout. 2. Verify all form fields (address, payment) are readable at 1.22x scale. 3. Verify buttons are appropriately sized. 4. Verify order summary text and line items are clear. | No text truncation, no layout overflow, no cramped spacing. The 1.22x fontScale produces a checkout that feels approachable for the 60+ demographic. |
| 9.3 | MG personalization + financing | Signed in as Peggy (Gold). Brand: MG. Cart total > $750. | 1. Build cart with 5+ personalized MG items totaling over $750. 2. Proceed to checkout. 3. Verify financing choice card appears. | Financing choice card (5% rewards vs 0% APR) appears. Personalization surcharges ($17 each) are included in the total that triggers the threshold. CBCC free shipping applies on WS, not MG. |

### Nora Okafor — Green Row Sustainability

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 9.4 | GR end-to-end checkout | Signed in as Nora (Silver). Brand: Green Row. | 1. Build cart: 3-4 GR items (dining table, bedding, vases) + 1-2 WE accent pieces. 2. Proceed to checkout. 3. Complete checkout through confirmation. | GR brand experience renders correctly: logo, colors, fonts, navigation, footer. Mixed delivery groups: White Glove for the table, standard for small items. Order confirmation shows all items grouped by delivery type. |
| 9.5 | GR mixed delivery groups | Signed in as Nora. Brand: GR. Cart has WG + standard items. | 1. Build cart with 1 GR dining table (White Glove) + 3 smaller items (Ship to Home). 2. View cart page — verify delivery group separation. 3. Proceed to checkout. | Two delivery groups: White Glove (table) and Ship to Home (bedding, vases). Each group shows its delivery window. Protection plan offered on the table. |

### Chef Anthony Russo — WS Large Cart + CYODD

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 9.6 | WS large cart with CYODD | Signed in as Anthony (Gold). Brand: Williams Sonoma. | 1. Build cart: 10 WS items including 2-3 perishable food items (olive oil, pasta) and 7-8 cookware/serveware items. 2. View cart — verify CYODD calendar appears for perishable items. 3. Select delivery dates for perishables. 4. Proceed to checkout. | CYODD calendar appears for perishable items only. Route-filtered dates shown. Non-perishable items show standard delivery windows. Cart total ~$2,200. |
| 9.7 | WS financing + CBCC free shipping | Signed in as Anthony (Gold, Key Rewards Visa). Brand: WS. Cart total > $750. | 1. Build $2,200 WS-only cart. 2. Proceed to checkout. 3. Verify financing choice card appears. 4. Verify CBCC free shipping banner. | Financing choice card (5% vs 0% APR) appears. CBCC free shipping applied — shipping line shows $0.00 with "Free shipping with your Key Rewards Visa" messaging. |
| 9.8 | WS mixed delivery types | Signed in as Anthony. Brand: WS. | 1. Build cart with cookware (Ship to Home), perishables (CYODD), and a linen tablecloth (Ship to Home). 2. View delivery groups on cart page. | Three or more delivery groups: Ship to Home (cookware + linens), CYODD (perishables with selected dates). Each group correctly labeled with its delivery window. |

### Zoe Nakamura-Park — PBT Guest Dorm Checkout

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 9.9 | PBT guest checkout with promo | Not signed in (guest). Brand: Pottery Barn Teen. | 1. Build cart: PBT dorm essentials (bedding set, desk lamp, storage ottoman, shower caddy, personalized pillowcase, string lights). 2. Proceed to checkout — sign-in gate appears. 3. Click "Continue as Guest." 4. Enter guest email. 5. Apply promo code WELCOME15. 6. Complete inline address and payment forms. | Guest checkout renders inline forms (no address book, no saved cards). Promo code applies if valid. Total ~$450. No rewards messaging, no tier badges. |
| 9.10 | PBT split payment | Guest checkout on PBT. Cart loaded. | 1. Enable split payment during checkout. 2. Enter first card (Zoe's debit) for accessories portion. 3. Enter second card (parent's Visa) for furniture portion. 4. Allocate amounts between cards. 5. Place order. | Split payment UI shows two card entries with amount allocation. Total split correctly across both cards. Confirmation shows both payment methods with their respective amounts. |
| 9.11 | PBT personalization on single item | Brand: PBT. Cart has a personalizable item. | 1. Add a PBT personalizable pillowcase to cart. 2. Click "Edit Personalization." 3. Complete 3-step flow: select design, enter initials, choose color. 4. Verify personalization surcharge ($17) in cart totals. | Personalization modal works on PBT. Design options are brand-appropriate. Surcharge appears as a line item. Preview shows the selected font and text. |

### Graham Whitfield — RJ Project Order

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 9.12 | RJ large project order | Signed in as Graham (Silver). Brand: Rejuvenation. | 1. Build cart: 12 RJ items — 3 pendant lights (WG), 8 sets cabinet pulls (Ship to Home), plus 1 PB dining table (WG). 2. View cart page — verify delivery grouping. 3. Proceed to checkout. 4. Place order. | Multiple delivery groups: White Glove (pendants + PB table), Ship to Home (hardware). Cart total ~$3,800. RJ brand experience renders correctly throughout. Silver tier badges shown. |
| 9.13 | RJ + PB mixed brand order | Signed in as Graham. Primary: RJ. | 1. Build cart with mostly RJ items + 1 PB item. 2. Verify both brands' products display correctly in cart. 3. Proceed through checkout. 4. Verify confirmation page groups items by delivery type, not by brand. | Items grouped by delivery type (White Glove vs Ship to Home), not by brand. Both RJ and PB products show correct product images and names. |
| 9.14 | RJ protection plans on lighting | Brand: RJ. Cart has chandelier or pendant lights. | 1. Add pendant lights to cart. 2. Verify protection plan offer appears below lighting items. 3. Add protection plan. 4. Verify plan pricing (~11% of item price). | Protection plans offered on RJ lighting (eligible category). Plan price calculated correctly. Plan appears as its own line item in order summary. |

### Diane & Richard Ashford — Maximum Cart Complexity

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 9.15 | 18-item furniture checkout | Signed in as Diane (Gold). Brand: Pottery Barn. | 1. Build cart: 18 items — sofa, loveseat, dining table, 6 chairs, bed frame, 2 nightstands, dresser, rug, 2 lamps, bedding, towels, WS knife block. 2. Cart auto-routes to furniture checkout (White Glove items present, not Today mode). 3. Review FurnitureCheckoutPage layout with all items. | Furniture checkout renders with all 18 items. Multiple White Glove delivery groups. Ship to Home group for soft goods and WS knife block. Protection plans offered on all eligible furniture pieces. |
| 9.16 | Protection plans on all furniture | Signed in as Diane. Furniture checkout active. | 1. Add Allstate protection plan to every eligible furniture item (sofa, loveseat, table, chairs, bed, nightstands, dresser, rug, lamps). 2. Verify each plan priced at ~11% of the item. 3. Verify all plans appear in order summary. | Multiple protection plans stack correctly. Order summary shows each plan as a line item. Total recalculates accurately with all plans added. |
| 9.17 | $16K+ order with financing | Signed in as Diane (Gold, Key Rewards Visa). Cart total > $15,000. | 1. Build the 18-item cart. 2. Proceed to checkout. 3. Verify financing choice card appears. 4. Select 0% APR option (appropriate for this total). 5. Place order. | Financing choice card appears at the $16K+ threshold. Both options (5% rewards vs 0% APR for 12 months) clearly displayed. Confirmation page shows selected financing choice, all delivery groups, and complete order total. |
| 9.18 | Multi-delivery-group confirmation | Order placed with 18 items across multiple delivery types. | 1. Place order for Diane's 18-item cart. 2. View confirmation page. 3. Scroll through all delivery groups. | Confirmation page renders all delivery groups (3+ groups: multiple White Glove windows + Ship to Home). Each group shows its items, delivery window, and tracking placeholder. "You May Also Like" sidebar appears. |

### Lillian Beaumont — 60+ Cross-Brand Luxury

| # | Flow | Precondition | Steps | Expected Result |
|---|------|-------------|-------|-----------------|
| 9.19 | Cross-brand cart with gift wrap | Signed in as Lillian (Gold). Brand: Mark & Graham (for fontScale). | 1. Build cart: 2 MG items (journal, wine carrier — personalized), 2 WS items (serving board, measuring cups), 2 PB items (throw, candle). 2. Add gift wrap to all 6 items. 3. Proceed to checkout. | Gift wrap indicator on all 6 items. Gift wrap charges appear in order summary. Mixed brand products all display correctly. MG fontScale (1.22x) active. |
| 9.20 | 60+ readability audit flow | Signed in as Lillian. Brand: MG (fontScale active). | 1. Navigate: cart page → checkout → place order → confirmation. 2. At each step, verify: form fields are large enough to read, buttons are obviously clickable, trust signals (secure checkout badge, payment icons) are visible, confirmation messages are clear. | Full flow at 1.22x fontScale is readable and navigable. No text truncation, no overlapping elements, no ambiguous buttons. Trust signals visible at every step. |
| 9.21 | MG personalization for gifts | Signed in as Lillian. Brand: MG. Cart has personalizable items. | 1. Add MG leather journal and wine carrier to cart. 2. Add personalization to both (different monogram text). 3. Add gift wrap and gift message to both. 4. Proceed through checkout. | Both items show personalization details + gift wrap + gift message in checkout review. Personalization surcharges and gift wrap charges calculated correctly. |

---

## Appendix A — Test Accounts

### B2B Accounts

Sign in with any of these emails (any password works) to activate B2B mode:

| Email | Name | Company | Tier | Discount | Tax-Exempt States |
|-------|------|---------|------|----------|-------------------|
| `alex@b2b.com` | Alex Rivera | Rivera Design Studio | Gold | 10% | CA, NV |
| `morgan@b2b.com` | Morgan Chen | Cascade Hospitality Group | Diamond | 15% | CA, OR, WA |
| `jordan@b2b.com` | Jordan West | West & Associates Interiors | Platinum | 20% | CA, NY, TX, FL |
| `sam@b2b.com` | Sam Patel | Patel Properties LLC | Gold | 10% | TX |

### Associate Accounts

Sign in with these emails (any password works) to activate associate mode:

| Email | Name | Employee ID | Store |
|-------|------|-------------|-------|
| `jamie@wsi.com` | Jamie Torres | WSI-44821 | Williams Sonoma — Union Square |
| `casey@wsi.com` | Casey Liu | WSI-31290 | Pottery Barn — Corte Madera |

### Key Rewards Accounts

Sign in with these emails (any password works) to set a specific rewards tier:

| Email | Name | Tier | What it unlocks |
|-------|------|------|-----------------|
| `gold@rewards.com` | Sarah Mitchell | Gold | Key Rewards financing (5% earn vs 0% APR for 12 months), Visa as default card |
| `silver@rewards.com` | James Hartwell | Silver | 2% rewards display |
| `none@rewards.com` | David Thornton | Non-member | No rewards tier — baseline experience |

> **Note:** If you sign in with a regular email (not `@b2b.com`, `@wsi.com`, or
> `@rewards.com`), the app uses the session persona's randomly assigned tier. Use the
> rewards test accounts above for deterministic, reproducible testing.

---

## Appendix B — Flow Count Summary

| Layer | Flows | Description |
|-------|-------|-------------|
| 1. Identity & Sign-In | 11 | Guest, sign-in, B2B, associate, rewards tier, social, mid-checkout |
| 2. Cart | 26 | Empty cart, builder, item management, delivery groups, share cart, order summary |
| 3. Checkout | 22 | Address (autocomplete, add new), payment (split), gifts, SMS, CYODD, B2B/associate, legal, place order |
| 4. Confirmation | 9 | Order review, email preview, create account, split/financing display, recommendations |
| 5. Inventory Resolution | 20 | Scenarios, resolution actions, navigation, post-flyout, concierge resolution Patina |
| 6. Cross-Cutting | 32 | Promos, registry, responsive, onboarding, furniture checkout (10 flows), chat widget (5), dark mode, device preview (3), measure guide, chrome |
| 7. New Features | 15 | Key Rewards enrollment (4), shipment consolidation (4), B2B selective checkout (4), retrofit toggles (3) |
| 8. Verification, Errors & Promos | 13 | Address verification (5), checkout error states (5), promotional modes (3) |
| 9. Persona-Specific Flows | 21 | Peggy MG monogram (3), Nora GR (2), Anthony WS chef (3), Zoe PBT dorm (3), Graham RJ project (3), Ashfords furniture (4), Lillian 60+ luxury (3) |
| Total | **169** | |
