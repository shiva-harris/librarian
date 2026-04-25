# WSI Checkout — JIRA Ticket Index


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

> Backlog of 164 tickets organized by epic, derived from
> [DETAILED-REQUIREMENTS.md](../../reference/DETAILED-REQUIREMENTS.md).
> Each ticket is a self-contained markdown file with description, acceptance criteria,
> dependencies, and design/technical notes.
>
> **Story Points:** Left blank per project convention — estimation is owned by engineering teams.
>
> **Priority key:** P0 = launch blocker, P1 = must-have for MVP, P2 = important but deferrable, P3 = nice-to-have

---

## Priority Summary

| Priority | Count | Description |
|----------|-------|-------------|
| P0 | ~65 | Launch blockers — core cart, checkout, confirmation flow |
| P1 | ~60 | Must-have for MVP — differentiated WSI features |
| P2 | ~30 | Important but deferrable enhancements |
| P3 | ~8 | Nice-to-have polish |

---

## Epics

### Foundation

#### Brand Architecture (6 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-001](brandArchitecture/PATINA-001-brand-theming-engine.md) | Brand theming engine: color, typography, logo, favicon per brand | P0 |
| [PATINA-002](brandArchitecture/PATINA-002-brand-feature-flags.md) | Brand feature flag system (BOPIS, WG, Gift Wrap, Monogram, Perishable) | P0 |
| [PATINA-003](brandArchitecture/PATINA-003-site-chrome-per-brand.md) | Site chrome adaptation: nav, footer, utility bar per brand | P0 |
| [PATINA-004](brandArchitecture/PATINA-004-product-catalog-per-brand.md) | Product catalog per brand with SKU resolution | P0 |
| [PATINA-005](brandArchitecture/PATINA-005-pb-specific-styling.md) | PB-specific styling exceptions (image ratio, lilac links) | P2 |
| [PATINA-006](brandArchitecture/PATINA-006-holiday-content-rules.md) | Holiday content participation rules per brand | P2 |

#### Identity & Authentication (11 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-007](identityAuth/PATINA-007-guest-checkout-flow.md) | Guest checkout flow with inline forms | P0 |
| [PATINA-008](identityAuth/PATINA-008-email-password-signin.md) | Email/password sign-in with address book and saved payments | P0 |
| [PATINA-009](identityAuth/PATINA-009-checkout-signin-gate.md) | Checkout sign-in gate (email lookup, sign-in, or guest) | P0 |
| [PATINA-010](identityAuth/PATINA-010-social-signin.md) | Social sign-in integration (Google, Apple) | P1 |
| [PATINA-011](identityAuth/PATINA-011-magic-link-signin.md) | Magic link / passwordless sign-in | P1 |
| [PATINA-012](identityAuth/PATINA-012-forgot-password.md) | Forgot password flow (verification code + magic link) | P1 |
| [PATINA-013](identityAuth/PATINA-013-b2b-account-detection.md) | B2B account detection and tiered discount application | P1 |
| [PATINA-014](identityAuth/PATINA-014-b2b-tax-exemption.md) | B2B tax exemption by state | P2 |
| [PATINA-015](identityAuth/PATINA-015-associate-discount.md) | Associate discount engine (40/20/20 tiers) | P1 |
| [PATINA-016](identityAuth/PATINA-016-cart-merge-strategy.md) | Cart merge strategy (guest cart wins) | P0 |
| [PATINA-017](identityAuth/PATINA-017-post-purchase-account-creation.md) | Post-purchase account creation | P2 |

#### Design System (8 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-018](designSystem/PATINA-018-ds-token-architecture.md) | Design System token architecture (`createDS()`) | P0 |
| [PATINA-019](designSystem/PATINA-019-button-tokens.md) | Button token set (primary, secondary, outlined, dark, flyout) | P0 |
| [PATINA-020](designSystem/PATINA-020-card-tokens.md) | Card token set (base, summary, modal containers) | P0 |
| [PATINA-021](designSystem/PATINA-021-form-tokens.md) | Form token set (inline inputs, labels, selects, spacing) | P0 |
| [PATINA-022](designSystem/PATINA-022-typography-tokens.md) | Typography token set (heading, subheading, body, label) | P0 |
| [PATINA-023](designSystem/PATINA-023-brand-color-integration.md) | Brand color integration with luminance-based text color | P0 |
| [PATINA-024](designSystem/PATINA-024-three-mode-styling.md) | Three-mode styling engine (Today, Patina) | P1 |
| [PATINA-025](designSystem/PATINA-025-reduced-motion.md) | Reduced motion / animation accessibility | P0 |

---

### Shopping Cart

#### Cart Operations (11 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-026](cartOperations/PATINA-026-cart-state-management.md) | Cart state management (add, remove, update, quantity) | P0 |
| [PATINA-027](cartOperations/PATINA-027-quantity-stepper.md) | Quantity stepper with limits (1-99) and real-time total update | P0 |
| [PATINA-028](cartOperations/PATINA-028-remove-item-undo.md) | Remove item with undo bar (8s auto-dismiss) | P0 |
| [PATINA-029](cartOperations/PATINA-029-cart-persistence.md) | Cart persistence (30-day cookie/localStorage) | P1 |
| [PATINA-030](cartOperations/PATINA-030-gift-indicator.md) | Gift indicator checkbox per item | P1 |
| [PATINA-031](cartOperations/PATINA-031-save-for-later.md) | Save for Later functionality | P1 |
| [PATINA-032](cartOperations/PATINA-032-cart-sharing.md) | Cart sharing (copy link + email) | P2 |
| [PATINA-033](cartOperations/PATINA-033-protection-plan-optin.md) | Protection plan opt-in per eligible item | P1 |
| [PATINA-034](cartOperations/PATINA-034-bopis-store-picker.md) | BOPIS store picker flyout with ZIP search | P1 |
| [PATINA-035](cartOperations/PATINA-035-scarcity-urgency-badges.md) | Scarcity/urgency badges (low stock, LTO) | P2 |
| [PATINA-036](cartOperations/PATINA-036-order-total-ceiling.md) | Order total ceiling validation ($99,999) | P1 |

#### Cart Display & Delivery Grouping (5 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-037](cartDisplay/PATINA-037-delivery-group-component.md) | Delivery group component with fixed display order | P0 |
| [PATINA-038](cartDisplay/PATINA-038-cart-item-row.md) | Cart item row layout (image, details, price, actions) | P0 |
| [PATINA-039](cartDisplay/PATINA-039-delivery-status-bar.md) | Delivery status bar with stock/date/social proof | P1 |
| [PATINA-040](cartDisplay/PATINA-040-delivery-consolidation.md) | Delivery consolidation logic (14-day window merge) | P2 |
| [PATINA-041](cartDisplay/PATINA-041-shimmer-image-placeholder.md) | Shimmer image loading placeholder | P2 |

#### Cart Item Types & Special Items (8 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-042](cartItemTypes/PATINA-042-item-type-registry.md) | Item type registry with eligibility rules (40 types) | P0 |
| [PATINA-043](cartItemTypes/PATINA-043-egift-card-item.md) | eGift card item row with detail editor modal | P0 |
| [PATINA-044](cartItemTypes/PATINA-044-physical-gift-card.md) | Physical gift card item row | P1 |
| [PATINA-045](cartItemTypes/PATINA-045-free-swatch-item.md) | Free swatch item row and swatch-only checkout flow | P1 |
| [PATINA-046](cartItemTypes/PATINA-046-donation-item.md) | Donation item with custom amount | P2 |
| [PATINA-047](cartItemTypes/PATINA-047-perishable-food-item.md) | Perishable food item with CYODD flag | P1 |
| [PATINA-048](cartItemTypes/PATINA-048-personalized-item-row.md) | Personalized item row with monogram details display | P1 |
| [PATINA-049](cartItemTypes/PATINA-049-delivery-type-exclusivity.md) | Delivery type mutual exclusivity enforcement | P0 |

#### Order Summary — Cart (6 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-050](orderSummaryCart/PATINA-050-order-summary-sidebar.md) | Order summary sidebar with real-time totals | P0 |
| [PATINA-051](orderSummaryCart/PATINA-051-promo-code-input.md) | Promo code input with validation and success/error states | P0 |
| [PATINA-052](orderSummaryCart/PATINA-052-express-checkout-buttons.md) | Express checkout buttons (Apple Pay, PayPal) | P1 |
| [PATINA-053](orderSummaryCart/PATINA-053-zip-code-shipping.md) | ZIP code change with shipping zone recalculation | P1 |
| [PATINA-054](orderSummaryCart/PATINA-054-credit-card-promo-tile.md) | Credit card promo tile (tier-aware) | P2 |
| [PATINA-055](orderSummaryCart/PATINA-055-affirm-financing-banner.md) | Affirm financing banner | P2 |

#### Save for Later (3 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-056](saveForLater/PATINA-056-sfl-state-management.md) | Save for Later state management (move to/from cart) | P1 |
| [PATINA-057](saveForLater/PATINA-057-sfl-display.md) | SFL display component (carousel + list modes) | P2 |
| [PATINA-058](saveForLater/PATINA-058-sfl-signin-restore.md) | SFL persistence and sign-in restore | P2 |

#### Empty Cart Experience (4 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-059](emptyCart/PATINA-059-empty-cart-layout.md) | Empty cart layout with messaging and CTAs | P0 |
| [PATINA-060](emptyCart/PATINA-060-category-grid.md) | Category grid component (brand-aware) | P1 |
| [PATINA-061](emptyCart/PATINA-061-product-carousels.md) | Product recommendation carousels | P2 |
| [PATINA-062](emptyCart/PATINA-062-cart-transition-animation.md) | Empty/filled cart transition animation | P3 |

---

### Checkout

#### Checkout Layout & Navigation (4 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-063](checkoutLayout/PATINA-063-checkout-two-column.md) | Checkout page two-column layout with sticky sidebar | P0 |
| [PATINA-064](checkoutLayout/PATINA-064-checkout-brand-theming.md) | Section ordering and brand theming | P0 |
| [PATINA-065](checkoutLayout/PATINA-065-leave-checkout-popover.md) | Leave checkout confirmation popover | P1 |
| [PATINA-066](checkoutLayout/PATINA-066-guest-signedin-layout.md) | Guest vs signed-in layout switching | P0 |

#### Shipping Address (6 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-067](shippingAddress/PATINA-067-inline-address-form.md) | Inline address form with state dropdown | P0 |
| [PATINA-068](shippingAddress/PATINA-068-address-book-modal.md) | Address book modal (100+ addresses, search, select) | P0 |
| [PATINA-069](shippingAddress/PATINA-069-multi-ship.md) | Multi-ship per-item address assignment | P2 |
| [PATINA-070](shippingAddress/PATINA-070-autocomplete-address.md) | Autocomplete address entry mode | P2 |
| [PATINA-071](shippingAddress/PATINA-071-shipping-restrictions.md) | PO Box / AK/HI shipping restriction enforcement | P0 |
| [PATINA-072](shippingAddress/PATINA-072-contextual-phone.md) | Contextual phone collection (WG scheduling, SMS) | P1 |

#### Payment Method (9 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-073](paymentMethod/PATINA-073-inline-payment-form.md) | Inline payment form with card type auto-detection | P0 |
| [PATINA-074](paymentMethod/PATINA-074-saved-payment-modal.md) | Saved payment modal with card selection | P0 |
| [PATINA-075](paymentMethod/PATINA-075-billing-address-toggle.md) | Billing address same-as-shipping toggle | P0 |
| [PATINA-076](paymentMethod/PATINA-076-split-payment.md) | Split payment (2 cards with amount allocation) | P2 |
| [PATINA-077](paymentMethod/PATINA-077-apple-pay.md) | Apple Pay integration | P1 |
| [PATINA-078](paymentMethod/PATINA-078-paypal.md) | PayPal integration | P1 |
| [PATINA-079](paymentMethod/PATINA-079-affirm-bnpl.md) | Affirm BNPL integration (modal flow) | P1 |
| [PATINA-080](paymentMethod/PATINA-080-financing-choice.md) | $750+ financing choice card (earn vs 0% APR) | P2 |
| [PATINA-081](paymentMethod/PATINA-081-cbcc-free-shipping.md) | CBCC free shipping auto-detection (WS brand) | P2 |

#### Delivery Display & Scheduling (5 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-082](deliveryScheduling/PATINA-082-delivery-group-checkout.md) | Delivery group display on checkout page | P0 |
| [PATINA-083](deliveryScheduling/PATINA-083-cyodd-calendar.md) | CYODD calendar picker (route-filtered, ZIP-dependent) | P1 |
| [PATINA-084](deliveryScheduling/PATINA-084-shipping-speed-selector.md) | Shipping speed selector (Standard vs Next-Day Rush) | P1 |
| [PATINA-085](deliveryScheduling/PATINA-085-rush-eligibility.md) | Rush eligibility engine (all-or-nothing with item blockers) | P1 |
| [PATINA-086](deliveryScheduling/PATINA-086-swatch-checkout-flow.md) | Free swatch checkout flow (no payment, $0 order) | P1 |

#### Gift Options (4 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-087](giftOptions/PATINA-087-gift-options-modal.md) | Gift options modal with per-item controls | P1 |
| [PATINA-088](giftOptions/PATINA-088-gift-wrap-pricing.md) | Gift wrap pricing ($9.50/item) and eligibility enforcement | P1 |
| [PATINA-089](giftOptions/PATINA-089-gift-message.md) | Gift message textarea with character limit | P1 |
| [PATINA-090](giftOptions/PATINA-090-gift-email-notification.md) | Gift email notification option | P2 |

#### Promo Codes & Gift Cards (6 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-091](promoCodesGiftCards/PATINA-091-promo-code-engine.md) | Promo code entry, validation, and display (cart + checkout) | P0 |
| [PATINA-092](promoCodesGiftCards/PATINA-092-discount-stacking.md) | Discount stacking engine (max 2 different award types) | P1 |
| [PATINA-093](promoCodesGiftCards/PATINA-093-system-applied-promos.md) | System-applied promo detection (card PAN, account status) | P1 |
| [PATINA-094](promoCodesGiftCards/PATINA-094-gift-card-redemption.md) | Gift card redemption (16-digit + PIN, balance application) | P1 |
| [PATINA-095](promoCodesGiftCards/PATINA-095-reward-cert-redemption.md) | Reward certificate redemption (12-digit, no PIN) | P1 |
| [PATINA-096](promoCodesGiftCards/PATINA-096-gc-rc-limit.md) | Combined GC/RC limit enforcement (max 10) | P1 |

#### Order Summary — Checkout (5 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-097](orderSummaryCheckout/PATINA-097-checkout-order-summary.md) | Checkout order summary with all line items | P0 |
| [PATINA-098](orderSummaryCheckout/PATINA-098-realtime-summary-update.md) | Real-time summary update engine | P0 |
| [PATINA-099](orderSummaryCheckout/PATINA-099-rush-shipping-breakout.md) | Rush shipping breakout display | P1 |
| [PATINA-100](orderSummaryCheckout/PATINA-100-gc-credit-display.md) | Gift card credit display (itemized + combined) | P1 |
| [PATINA-101](orderSummaryCheckout/PATINA-101-associate-b2b-discount-lines.md) | Associate/B2B discount line items | P1 |

#### Place Order & Validation (6 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-102](placeOrder/PATINA-102-place-order-validation.md) | Place Order validation engine | P0 |
| [PATINA-103](placeOrder/PATINA-103-processing-animation.md) | Processing animation with auth simulation | P0 |
| [PATINA-104](placeOrder/PATINA-104-payment-declined.md) | Payment declined error flow | P0 |
| [PATINA-105](placeOrder/PATINA-105-avs-mismatch.md) | AVS mismatch error handling | P1 |
| [PATINA-106](placeOrder/PATINA-106-server-error-recovery.md) | Server error (500) recovery page | P1 |
| [PATINA-107](placeOrder/PATINA-107-swatch-order-submission.md) | Swatch-only order submission flow | P1 |

---

### Order Confirmation

#### Confirmation Page (7 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-108](confirmationPage/PATINA-108-confirmation-layout.md) | Confirmation page layout: order number, email, thank-you | P0 |
| [PATINA-109](confirmationPage/PATINA-109-delivery-grouped-items.md) | Delivery-grouped item display with dates | P0 |
| [PATINA-110](confirmationPage/PATINA-110-payment-summary.md) | Payment summary with masked card and rewards | P0 |
| [PATINA-111](confirmationPage/PATINA-111-post-purchase-account.md) | Post-purchase account creation | P2 |
| [PATINA-112](confirmationPage/PATINA-112-cross-sell.md) | Cross-sell recommendations | P2 |
| [PATINA-113](confirmationPage/PATINA-113-print-order.md) | Print order details (print-optimized CSS) | P2 |
| [PATINA-114](confirmationPage/PATINA-114-email-preview.md) | Email preview modal | P3 |

---

### Cross-Cutting Features

#### Pricing & Tax Engine (6 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-115](pricingTax/PATINA-115-pricing-engine.md) | Pricing engine (effective price, discounts, line totals) | P0 |
| [PATINA-116](pricingTax/PATINA-116-price-formatting.md) | Price formatting rules ($.97 clearance, $.99 sale, FREE display) | P0 |
| [PATINA-117](pricingTax/PATINA-117-vertex-tax.md) | Vertex tax integration (item-level, category-aware) | P0 |
| [PATINA-118](pricingTax/PATINA-118-cart-totals-calculator.md) | Cart totals calculator (subtotal, surcharges, tax, grand total) | P0 |
| [PATINA-119](pricingTax/PATINA-119-savings-display.md) | Savings calculation and display | P1 |
| [PATINA-120](pricingTax/PATINA-120-surcharge-handling.md) | Personalization + gift wrap surcharge handling | P1 |

#### Shipping & Delivery Costs (7 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-121](shippingCosts/PATINA-121-standard-parcel.md) | Standard parcel tier calculation | P0 |
| [PATINA-122](shippingCosts/PATINA-122-white-glove-rate.md) | White Glove flat rate by zone/threshold | P0 |
| [PATINA-123](shippingCosts/PATINA-123-doorstep-rate.md) | Doorstep flat rate by zone/tier | P0 |
| [PATINA-124](shippingCosts/PATINA-124-zip-zone-mapping.md) | ZIP-to-zone mapping engine | P0 |
| [PATINA-125](shippingCosts/PATINA-125-akhi-surcharge.md) | AK/HI surcharge | P1 |
| [PATINA-126](shippingCosts/PATINA-126-rush-surcharge.md) | Next-day rush surcharge | P1 |
| [PATINA-127](shippingCosts/PATINA-127-cbcc-free-shipping-engine.md) | CBCC free shipping auto-detection | P2 |

#### Protection Plans — Allstate (5 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-128](protectionPlans/PATINA-128-protection-plan-pricing.md) | Protection plan pricing engine (11% of effective price) | P1 |
| [PATINA-129](protectionPlans/PATINA-129-protection-plan-eligibility.md) | Protection plan eligibility by category + brand | P1 |
| [PATINA-130](protectionPlans/PATINA-130-protection-plan-checkbox.md) | Per-item opt-in checkbox in cart row | P1 |
| [PATINA-131](protectionPlans/PATINA-131-whats-covered-modal.md) | "What's covered" detail modal (category-specific) | P2 |
| [PATINA-132](protectionPlans/PATINA-132-b2b-protection-strip.md) | B2B protection plan strip on sign-in | P1 |

#### Personalization & Monogramming (5 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-133](personalization/PATINA-133-personalization-modal.md) | PersonalizationModal: 3-step editor | P1 |
| [PATINA-134](personalization/PATINA-134-design-template-system.md) | Design template system (8 fonts, character limits) | P1 |
| [PATINA-135](personalization/PATINA-135-brand-color-palettes.md) | Brand-specific color palettes | P1 |
| [PATINA-136](personalization/PATINA-136-personalization-details-display.md) | Personalization details display (cart + checkout) | P1 |
| [PATINA-137](personalization/PATINA-137-non-returnable-warning.md) | Non-returnable warning and delivery window extension | P1 |

#### Inventory Resolution — NLA/XBO (10 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-138](inventoryResolution/PATINA-138-flyout-container.md) | Flyout container: slide-in, blocking, non-dismissible | P0 |
| [PATINA-139](inventoryResolution/PATINA-139-availability-detection.md) | Availability state detection and grouping (NLA, backorder, partial) | P0 |
| [PATINA-140](inventoryResolution/PATINA-140-group-summary-screen.md) | Group summary screen | P0 |
| [PATINA-141](inventoryResolution/PATINA-141-item-detail-screen.md) | Item detail screen with alternatives | P0 |
| [PATINA-142](inventoryResolution/PATINA-142-resolution-actions.md) | Resolution actions (remove, swap, keep, reserve partial) | P0 |
| [PATINA-143](inventoryResolution/PATINA-143-alternative-engine.md) | Alternative product recommendation engine | P0 |
| [PATINA-144](inventoryResolution/PATINA-144-decision-queue.md) | Decision queue and atomic cart update | P0 |
| [PATINA-145](inventoryResolution/PATINA-145-toast-confirmation.md) | Toast confirmation system | P1 |
| [PATINA-146](inventoryResolution/PATINA-146-bulk-actions.md) | Bulk actions (Remove All, Keep All) | P1 |
| [PATINA-147](inventoryResolution/PATINA-147-inventory-reservation.md) | Inventory reservation (20-minute hold) | P1 |

#### Loyalty Program — Key Rewards (5 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-148](loyaltyProgram/PATINA-148-key-rewards-engine.md) | Key Rewards tier detection and earn rate engine | P1 |
| [PATINA-149](loyaltyProgram/PATINA-149-payment-tier-badge.md) | Payment section tier badge | P2 |
| [PATINA-150](loyaltyProgram/PATINA-150-sidebar-promo-tile.md) | Sidebar promo tile (tier-aware messaging) | P2 |
| [PATINA-151](loyaltyProgram/PATINA-151-silver-enrollment.md) | Silver enrollment flow (phone opt-in) | P1 |
| [PATINA-152](loyaltyProgram/PATINA-152-confirmation-rewards-summary.md) | Confirmation page rewards summary | P2 |

#### Accessibility (7 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-153](accessibility/PATINA-153-focus-trap-hook.md) | Focus trap hook (reusable) | P0 |
| [PATINA-154](accessibility/PATINA-154-skip-link-landmarks.md) | Skip link + semantic landmarks | P0 |
| [PATINA-155](accessibility/PATINA-155-aria-modal-attributes.md) | ARIA modal attributes on all dialogs/flyouts | P0 |
| [PATINA-156](accessibility/PATINA-156-focus-visible-reduced-motion.md) | Focus-visible outline + reduced motion CSS | P0 |
| [PATINA-157](accessibility/PATINA-157-form-accessibility.md) | Form accessibility audit (labels, aria-invalid, aria-required) | P1 |
| [PATINA-158](accessibility/PATINA-158-live-region-audit.md) | Live region audit (role=alert, role=status, aria-live) | P0 |
| [PATINA-159](accessibility/PATINA-159-color-contrast-audit.md) | Color contrast audit and hardening pass | P0 |

#### Responsive & Mobile (5 tickets)
| ID | Title | Priority |
|----|-------|----------|
| [PATINA-160](responsiveMobile/PATINA-160-mobile-cart-layout.md) | Mobile-responsive cart layout (single column, stacked summary) | P0 |
| [PATINA-161](responsiveMobile/PATINA-161-mobile-checkout-layout.md) | Mobile-responsive checkout layout | P0 |
| [PATINA-162](responsiveMobile/PATINA-162-mobile-confirmation-layout.md) | Mobile-responsive confirmation layout | P0 |
| [PATINA-163](responsiveMobile/PATINA-163-tablet-breakpoint.md) | Tablet breakpoint adjustments | P1 |
| [PATINA-164](responsiveMobile/PATINA-164-touch-target-audit.md) | Touch target audit (44x44px minimum) | P0 |

---

## Dependency Map

```
BRAND THEMING (PATINA-001..006)
  |-- Site Chrome (PATINA-003)
  |-- Product Catalog (PATINA-004)
  |-- Feature Flags (PATINA-002)

DESIGN SYSTEM (PATINA-018..025)
  |-- All UI components

PRICING ENGINE (PATINA-115..120)
  |-- Cart Totals (PATINA-118)
  |-- Checkout Summary (PATINA-097)
  |-- Confirmation Page (PATINA-110)
  |-- Protection Plans (PATINA-128)

SHIPPING ENGINE (PATINA-121..127)
  |-- Cart Summary estimated (PATINA-050)
  |-- Checkout Summary calculated (PATINA-097)
  |-- Rush Shipping (PATINA-084)
  |-- ZIP Zone Mapping (PATINA-124)

AUTH / IDENTITY (PATINA-007..017)
  |-- Guest vs Signed-In Layout (PATINA-066)
  |-- Address Book / Saved Payments (PATINA-068, PATINA-074)
  |-- B2B + Associate Discounts (PATINA-013, PATINA-015)
  |-- Key Rewards Tier (PATINA-148)
  |-- Protection Plan B2B Strip (PATINA-132)

INVENTORY RESOLUTION (PATINA-138..147)
  |-- NLA/XBO Detection (PATINA-139)
  |-- Flyout -> Cart Update (PATINA-144)
  |-- Alternative Recommendations (PATINA-143)
```

---

*Generated from [DETAILED-REQUIREMENTS.md](../../reference/DETAILED-REQUIREMENTS.md). Total: 164 tickets across 26 epics.*
