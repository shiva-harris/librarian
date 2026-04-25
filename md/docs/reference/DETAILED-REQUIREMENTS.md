# Detailed Requirements — WSI Checkout

> Everything the checkout system needs to do, organized so you can find what you need
> without reading the whole thing. Each section is self-contained — jump to the page or
> domain you're working on.
>
> **Who reads this:** PMs for scope, engineers for specs, QA for test boundaries, designers for constraints.
> **Companion docs:** [BUSINESS-RULES.md](BUSINESS-RULES.md) (the actual rules),
> [USER-FLOWS.md](USER-FLOWS.md) (end-to-end journeys),
> [GLOSSARY.md](GLOSSARY.md) (what all the acronyms mean), [ACCESSIBILITY.md](../engineering/ACCESSIBILITY.md) (WCAG compliance)
>
> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

---

## How to Read This Document

- **REQ-xxx** — Unique IDs for traceability. Grep-friendly (e.g., `REQ-CART-012`).
- **Priority:** P0 = launch blocker, P1 = must-have for MVP, P2 = important but deferrable, P3 = nice-to-have.
- **🏢** = Real WSI business rule. **🎭** = Patina dramatization (see [BUSINESS-RULES.md](BUSINESS-RULES.md) for which is which).
- **JIRA tickets** proposed at the end of each section. Effort estimation left to engineering teams.
- Cross-references link to the specific business rule or user flow — follow them.

---

## Table of Contents

### Foundation
1. [Brand Architecture](#1-brand-architecture)
2. [Identity & Authentication](#2-identity--authentication)
3. [Design System](#3-design-system)

### Shopping Cart
4. [Cart Operations](#4-cart-operations)
5. [Cart Display & Delivery Grouping](#5-cart-display--delivery-grouping)
6. [Cart Item Types & Special Items](#6-cart-item-types--special-items)
7. [Order Summary Sidebar (Cart)](#7-order-summary-sidebar-cart)
8. [Save for Later](#8-save-for-later)
9. [Empty Cart Experience](#9-empty-cart-experience)

### Checkout
10. [Checkout Layout & Navigation](#10-checkout-layout--navigation)
11. [Shipping Address](#11-shipping-address)
12. [Payment Method](#12-payment-method)
13. [Delivery Display & Scheduling](#13-delivery-display--scheduling)
14. [Gift Options](#14-gift-options)
15. [Promo Codes & Gift Cards](#15-promo-codes--gift-cards)
16. [Order Summary Sidebar (Checkout)](#16-order-summary-sidebar-checkout)
17. [Place Order & Validation](#17-place-order--validation)

### Order Confirmation
18. [Confirmation Page](#18-confirmation-page)

### Cross-Cutting Features
19. [Pricing & Tax Engine](#19-pricing--tax-engine)
20. [Shipping & Delivery Costs](#20-shipping--delivery-costs)
21. [Protection Plans (Allstate)](#21-protection-plans-allstate)
22. [Personalization & Monogramming](#22-personalization--monogramming)
23. [Inventory Resolution (NLA/XBO)](#23-inventory-resolution-nlaxbo)
24. [Loyalty Program (Key Rewards)](#24-loyalty-program-key-rewards)
25. [Accessibility](#25-accessibility)
26. [Responsive & Mobile](#26-responsive--mobile)

### Appendix
- [A. JIRA Ticket Summary](#appendix-a--jira-ticket-summary)
- [B. Priority Matrix](#appendix-b--priority-matrix)
- [C. Dependency Map](#appendix-c--dependency-map)

---

## 1. Brand Architecture

> Nine brands, one checkout codebase. Each brand has its own colors, fonts, logo, catalog,
> and feature flags. The checkout adapts to all of them.
>
> **Rules:** [BUSINESS-RULES.md §1](BUSINESS-RULES.md#1-brand-architecture--rules)

![Brand identity comparison across Pottery Barn, Williams Sonoma, and West Elm](../screenshots/annotated/annotated-brand-pb-identity.png)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-BRAND-001 | Each brand has its own primary color, typography (font family), logo (SVG wordmark), and favicon | P0 | 🏢 |
| REQ-BRAND-002 | Cart isolation — no cross-brand carts. Each brand operates as a separate checkout | P0 | 🏢 |
| REQ-BRAND-003 | Brand switching updates all site chrome: utility bar, masthead, navigation categories, footer, product catalog | P0 | 🏢 |
| REQ-BRAND-004 | Feature flags per brand control availability of: BOPIS, Ship to Store, White Glove, Gift Wrap, Monogram, Perishable Foods | P0 | 🏢 |
| REQ-BRAND-005 | US and Canada operate as separate sites per brand with appropriate currency display (USD vs CAD) | P1 | 🏢 |
| REQ-BRAND-006 | Holiday-themed content is assortment-driven (not all brands participate in all holidays) | P2 | 🏢 |
| REQ-BRAND-007 | Company-wide sale events include all brands including Rejuvenation | P1 | 🏢 |
| REQ-BRAND-008 | Pottery Barn has unique styling: landscape product image aspect ratio, optional lilac action link color (Patina-originated) | P2 | 🎭 |
| REQ-BRAND-009 | Brand-specific charity partners for donation widget integration | P2 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-001](docs/features/patina-checkout/brandArchitecture/PATINA-001-brand-theming-engine.md) | Brand theming engine: color, typography, logo, favicon per brand | P0 |
| [PATINA-002](docs/features/patina-checkout/brandArchitecture/PATINA-002-brand-feature-flags.md) | Brand feature flag system (BOPIS, WG, Gift Wrap, Monogram, Perishable) | P0 |
| [PATINA-003](docs/features/patina-checkout/brandArchitecture/PATINA-003-site-chrome-per-brand.md) | Site chrome adaptation: nav, footer, utility bar per brand | P0 |
| [PATINA-004](docs/features/patina-checkout/brandArchitecture/PATINA-004-product-catalog-per-brand.md) | Product catalog per brand with SKU resolution | P0 |
| [PATINA-005](docs/features/patina-checkout/brandArchitecture/PATINA-005-pb-specific-styling.md) | PB-specific styling exceptions (image ratio, lilac links) | P2 |
| [PATINA-006](docs/features/patina-checkout/brandArchitecture/PATINA-006-holiday-content-rules.md) | Holiday content participation rules per brand | P2 |

---

## 2. Identity & Authentication

> Guest, signed-in, B2B, and associate users all get different checkouts. Identity determines
> which features appear (address book, saved payments, discounts) and which disappear
> (protection plans for B2B, promo codes for associates).
>
> **Rules:** [BUSINESS-RULES.md §25](BUSINESS-RULES.md#25-accounts--authentication),
> [Flows:](USER-FLOWS.md#layer-1-identity--sign-in)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-AUTH-001 | Guest checkout with inline address and payment forms | P0 | 🏢 |
| REQ-AUTH-002 | Email + password sign-in with address book (100+ addresses) and saved payment methods (12+ cards) | P0 | 🏢 |
| REQ-AUTH-003 | Sign-in gate at checkout: email entry → account lookup → sign-in or continue as guest | P0 | 🏢 |
| REQ-AUTH-004 | Social sign-in: Google and Apple OAuth | P1 | 🏢 |
| REQ-AUTH-005 | Magic link (passwordless) sign-in as alternative to password entry | P1 | 🏢 |
| REQ-AUTH-006 | Forgot password flow: verification code or magic link | P1 | 🏢 |
| REQ-AUTH-007 | B2B/trade account detection by email domain with tiered discounts (10/15/20%) | P1 | 🏢 |
| REQ-AUTH-008 | B2B tax exemption: state-by-state based on resale certificate on file | P2 | 🏢 |
| REQ-AUTH-009 | Associate (employee) account with tiered discount (40% standard, 20% electrics/sale) | P1 | 🏢 |
| REQ-AUTH-010 | Cart merge strategy on sign-in: guest cart wins, no surprise cart inflation | P0 | 🏢 |
| REQ-AUTH-011 | Signing in from checkout gate does NOT restore saved-for-later items (prevents surprise at point of purchase) | P1 | 🏢 |
| REQ-AUTH-012 | Post-purchase account creation on the confirmation page | P2 | 🏢 |
| REQ-AUTH-013 | Key Rewards tier detection on sign-in (Gold, Silver, non-member) affecting earn rate and payment defaults | P1 | 🏢 |
| REQ-AUTH-014 | B2B sign-in strips protection plans from cart with notification banner | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-007](docs/features/patina-checkout/identityAuth/PATINA-007-guest-checkout-flow.md) | Guest checkout flow with inline forms | P0 |
| [PATINA-008](docs/features/patina-checkout/identityAuth/PATINA-008-email-password-signin.md) | Email/password sign-in with address book & saved payments | P0 |
| [PATINA-009](docs/features/patina-checkout/identityAuth/PATINA-009-checkout-signin-gate.md) | Checkout sign-in gate (email → lookup → sign-in/guest) | P0 |
| [PATINA-010](docs/features/patina-checkout/identityAuth/PATINA-010-social-signin.md) | Social sign-in integration (Google, Apple) | P1 |
| [PATINA-011](docs/features/patina-checkout/identityAuth/PATINA-011-magic-link-signin.md) | Magic link / passwordless sign-in | P1 |
| [PATINA-012](docs/features/patina-checkout/identityAuth/PATINA-012-forgot-password.md) | Forgot password flow (code + magic link) | P1 |
| [PATINA-013](docs/features/patina-checkout/identityAuth/PATINA-013-b2b-account-detection.md) | B2B account detection & tiered discount application | P1 |
| [PATINA-014](docs/features/patina-checkout/identityAuth/PATINA-014-b2b-tax-exemption.md) | B2B tax exemption by state | P2 |
| [PATINA-015](docs/features/patina-checkout/identityAuth/PATINA-015-associate-discount.md) | Associate discount engine (40/20/20 tiers) | P1 |
| [PATINA-016](docs/features/patina-checkout/identityAuth/PATINA-016-cart-merge-strategy.md) | Cart merge strategy (guest cart wins) | P0 |
| [PATINA-017](docs/features/patina-checkout/identityAuth/PATINA-017-post-purchase-account-creation.md) | Post-purchase account creation | P2 |

---

## 3. Design System

> One function (`createDS(mode)`) powers the entire visual layer. Three modes, nine brands,
> dark mode, fontScale — all expressed through tokens, not per-component overrides.
>
> **See:** [DESIGN-SYSTEM-PLAN.md](../why-patina/DESIGN-SYSTEM-PLAN.md),
> [BUSINESS-RULES.md §34](BUSINESS-RULES.md#34-color-restrictions)

![Three design system modes: Today (flat),  and Patina (warm)](../screenshots/animated/flow-ds-modes.gif)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-DS-001 | Design system token object produces consistent Tailwind class strings for buttons, cards, forms, typography, spacing, modals | P0 | — |
| REQ-DS-002 | Two production styling modes: Today (flat/sharp) and Patina (warm/spacious), plus Atelier experimental modes | P1 | — |
| REQ-DS-003 | All components consume DS tokens instead of hardcoded Tailwind classes | P1 | — |
| REQ-DS-004 | Brand color integration: buttons, headers, accent bars use brand's primary/UI color | P0 | 🏢 |
| REQ-DS-005 | Text color auto-detection: white or dark text based on brand color luminance | P0 | 🏢 |
| REQ-DS-006 | No green in site-facing UI (not part of any WSI brand palette) | P0 | 🏢 |
| REQ-DS-007 | No rounded corners in production modes (Today and Patina) | P1 | — |
| REQ-DS-008 | Reduced motion support: respect `prefers-reduced-motion` OS setting | P0 | 🏢 |
| REQ-DS-009 | Dark mode for Patina: warm dark palette with brand color adaptation, scoped to Patina mode only | P2 | — |
| REQ-DS-010 | fontScale support: per-brand font size multiplier on html root, all font sizes in rem (no px) | P1 | — |
| REQ-DS-011 | All font sizes must use rem units — no fixed pixel font sizes — to ensure fontScale compatibility | P1 | — |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-018](docs/features/patina-checkout/designSystem/PATINA-018-ds-token-architecture.md) | Design System token architecture (`createDS()`) | P0 |
| [PATINA-019](docs/features/patina-checkout/designSystem/PATINA-019-button-tokens.md) | Button token set (primary, secondary, outlined, dark, flyout) | P0 |
| [PATINA-020](docs/features/patina-checkout/designSystem/PATINA-020-card-tokens.md) | Card token set (base, summary, modal containers) | P0 |
| [PATINA-021](docs/features/patina-checkout/designSystem/PATINA-021-form-tokens.md) | Form token set (inline inputs, labels, selects, spacing) | P0 |
| [PATINA-022](docs/features/patina-checkout/designSystem/PATINA-022-typography-tokens.md) | Typography token set (heading, subheading, body, label) | P0 |
| [PATINA-023](docs/features/patina-checkout/designSystem/PATINA-023-brand-color-integration.md) | Brand color integration with luminance-based text color | P0 |
| [PATINA-024](docs/features/patina-checkout/designSystem/PATINA-024-three-mode-styling.md) | Three-mode styling engine (Today, Patina) | P1 |
| [PATINA-025](docs/features/patina-checkout/designSystem/PATINA-025-reduced-motion.md) | Reduced motion / animation accessibility | P0 |

---

## 4. Cart Operations

> **Why:** The cart is the primary workspace for building and managing an order. Every
> item manipulation (add, remove, quantity change, attribute toggle) must update totals
> in real time and enforce business rules around limits and eligibility.
>
> **See:** [BUSINESS-RULES.md §3](BUSINESS-RULES.md#3-cart-operations--limits),
> [USER-FLOWS.md Layer 2](USER-FLOWS.md#layer-2-cart--building--managing)

![Filled shopping cart with delivery groups and item management controls](../screenshots/cart-filled-pottery-barn.png)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-CART-001 | Add items to cart with unique IDs, quantities, and attributes | P0 | 🏢 |
| REQ-CART-002 | Remove items with undo opportunity (dismissible bar, ~8 second auto-dismiss) | P0 | 🏢 |
| REQ-CART-003 | Quantity stepper: min 1, max 99 per SKU, disabled at limits | P0 | 🏢 |
| REQ-CART-004 | Max 99 unique SKUs per cart | P1 | 🏢 |
| REQ-CART-005 | Order total ceiling: max $99,999 — exceeding triggers error at cart-to-checkout | P1 | 🏢 |
| REQ-CART-006 | Cart persistence: 30 days, timer resets on visit | P1 | 🏢 |
| REQ-CART-007 | Real-time total recalculation on any quantity or attribute change | P0 | 🏢 |
| REQ-CART-008 | "This is a gift" checkbox on eligible items (not White Glove, not special items) | P1 | 🏢 |
| REQ-CART-009 | Mark item for Save for Later (moves to SFL list) | P1 | 🏢 |
| REQ-CART-010 | Cart always reflects current selling price — no price lock | P0 | 🏢 |
| REQ-CART-011 | Share Cart: copy link or email, creates independent cart copy for recipient | P2 | 🏢 |
| REQ-CART-012 | Cart sort: by order added or by delivery type | P2 | — |
| REQ-CART-013 | Protection plan opt-in checkbox for eligible items (~11% of effective price) | P1 | 🏢 |
| REQ-CART-014 | BOPIS store switching: "Switch to In-Store Pickup" with store picker flyout | P1 | 🏢 |
| REQ-CART-015 | Scarcity badges: "Only X left" and "Selling fast" on low-stock items | P2 | 🏢 |
| REQ-CART-016 | Limited Time Offer urgency badge on eligible items | P2 | 🏢 |
| REQ-CART-017 | Social proof text: "Over X people recently added this" | P3 | 🎭 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-026](docs/features/patina-checkout/cartOperations/PATINA-026-cart-state-management.md) | Cart state management (add, remove, update, quantity) | P0 |
| [PATINA-027](docs/features/patina-checkout/cartOperations/PATINA-027-quantity-stepper.md) | Quantity stepper with limits (1-99) and real-time total update | P0 |
| [PATINA-028](docs/features/patina-checkout/cartOperations/PATINA-028-remove-item-undo.md) | Remove item with undo bar (8s auto-dismiss) | P0 |
| [PATINA-029](docs/features/patina-checkout/cartOperations/PATINA-029-cart-persistence.md) | Cart persistence (30-day cookie/localStorage) | P1 |
| [PATINA-030](docs/features/patina-checkout/cartOperations/PATINA-030-gift-indicator.md) | Gift indicator checkbox per item | P1 |
| [PATINA-031](docs/features/patina-checkout/cartOperations/PATINA-031-save-for-later.md) | Save for Later functionality | P1 |
| [PATINA-032](docs/features/patina-checkout/cartOperations/PATINA-032-cart-sharing.md) | Cart sharing (copy link + email) | P2 |
| [PATINA-033](docs/features/patina-checkout/cartOperations/PATINA-033-protection-plan-optin.md) | Protection plan opt-in per eligible item | P1 |
| [PATINA-034](docs/features/patina-checkout/cartOperations/PATINA-034-bopis-store-picker.md) | BOPIS store picker flyout with ZIP search | P1 |
| [PATINA-035](docs/features/patina-checkout/cartOperations/PATINA-035-scarcity-urgency-badges.md) | Scarcity/urgency badges (low stock, LTO) | P2 |
| [PATINA-036](docs/features/patina-checkout/cartOperations/PATINA-036-order-total-ceiling.md) | Order total ceiling validation ($99,999) | P1 |

---

## 5. Cart Display & Delivery Grouping

> **Why:** Items must be visually grouped by delivery method so customers understand when
> and how each part of their order will arrive. This reduces "where is my order?" calls
> and sets accurate delivery expectations.
>
> **See:** [BUSINESS-RULES.md §20](BUSINESS-RULES.md#20-delivery-types--routing),
> [USER-FLOWS.md flows 2.21–2.22](USER-FLOWS.md#delivery-grouping)

![Annotated delivery types showing the 9 delivery group types](../screenshots/annotated/annotated-delivery-types.png)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-GROUP-001 | Items grouped by delivery type in fixed display order: BOPIS → Ship to Store → Ship to Home → Perishable → Doorstep → White Glove → Digital → Free Swatches → Backordered | P0 | 🏢 |
| REQ-GROUP-002 | Each group shows: colored accent border, delivery icon, delivery type label, estimated delivery window | P0 | 🏢 |
| REQ-GROUP-003 | Empty groups are hidden (no empty headers) | P0 | — |
| REQ-GROUP-004 | Delivery consolidation: Ship to Home and White Glove items within 14-day window merged into single group | P2 | 🏢 |
| REQ-GROUP-005 | Each item row displays: product image, name, SKU, quantity stepper, unit price, line total, and action links (Remove, Save for Later, Edit) | P0 | 🏢 |
| REQ-GROUP-006 | Delivery status bar per item: stock status, delivery date, social proof text | P1 | 🏢 |
| REQ-GROUP-007 | Product images load with shimmer placeholder to prevent layout shift | P2 | — |

![Annotated CartItemRow anatomy showing all zones](../screenshots/annotated/annotated-cartitemrow-anatomy.png)

*Anatomy of a cart item row — image, product details, pricing column, and delivery status bar.*

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-037](docs/features/patina-checkout/cartDisplay/PATINA-037-delivery-group-component.md) | Delivery group component with fixed display order | P0 |
| [PATINA-038](docs/features/patina-checkout/cartDisplay/PATINA-038-cart-item-row-layout.md) | Cart item row layout (image, details, price, actions) | P0 |
| [PATINA-039](docs/features/patina-checkout/cartDisplay/PATINA-039-delivery-status-bar.md) | Delivery status bar with stock/date/social proof | P1 |
| [PATINA-040](docs/features/patina-checkout/cartDisplay/PATINA-040-delivery-consolidation.md) | Delivery consolidation logic (14-day window merge) | P2 |
| [PATINA-041](docs/features/patina-checkout/cartDisplay/PATINA-041-shimmer-placeholder.md) | Shimmer image loading placeholder | P2 |

---

## 6. Cart Item Types & Special Items

> **Why:** The cart must handle 40+ item types across 11 categories, each with different
> delivery eligibility, pricing rules, and display treatment. Special items (gift cards,
> swatches, donations) require entirely different row layouts.
>
> **See:** [BUSINESS-RULES.md §5–6](BUSINESS-RULES.md#5-item-type-eligibility)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-ITEM-001 | Each item type defines: delivery eligibility, gift wrap/monogram eligibility, warranty eligibility, price range, and special flags | P0 | 🏢 |
| REQ-ITEM-002 | eGift Card: digital delivery, editable To/From/Message/Date, no protection plan | P0 | 🏢 |
| REQ-ITEM-003 | Physical Gift Card: fixed denomination SKUs ($25–$500), ships like regular product | P1 | 🏢 |
| REQ-ITEM-004 | Gift card denominations: physical = fixed SKUs; eGift = $25 min, $500 max | P1 | 🏢 |
| REQ-ITEM-005 | Free Swatches: $0 price displayed as "FREE", static quantity, own delivery group, "Order Swatches Only" checkout flow | P1 | 🏢 |
| REQ-ITEM-006 | Donations: custom amount, no tax, no discounts, tracked separately from product subtotal | P2 | 🏢 |
| REQ-ITEM-007 | Perishable Foods: WS-only, non-returnable, CYODD calendar eligible | P1 | 🏢 |
| REQ-ITEM-008 | Personalized items: monogram text, design, thread color, $17 surcharge, 3–5 day added delivery | P1 | 🏢 |
| REQ-ITEM-009 | White Glove Required items (sofa, dining table, bed frame, dresser) cannot be downgraded to doorstep | P0 | 🏢 |
| REQ-ITEM-010 | White Glove Default items (accent chair, bookcase, etc.) can optionally use doorstep | P1 | 🏢 |
| REQ-ITEM-011 | Mutual exclusivity: delivery type (WG|Doorstep|BOPIS|STS — pick one), sale type (onSale|clearance|outlet — pick one) | P0 | 🏢 |
| REQ-ITEM-012 | Gift card cross-brand redemption: accepted across all WSI brands within the same market (US or CA), not cross-market | P1 | 🏢 |
| REQ-ITEM-013 | Cannot purchase a gift card using a gift card as payment | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-042](docs/features/patina-checkout/cartItemTypes/PATINA-042-item-type-registry.md) | Item type registry with eligibility rules (40 types) | P0 |
| [PATINA-043](docs/features/patina-checkout/cartItemTypes/PATINA-043-egift-card-row.md) | eGift card item row with detail editor modal | P0 |
| [PATINA-044](docs/features/patina-checkout/cartItemTypes/PATINA-044-physical-gift-card.md) | Physical gift card item row | P1 |
| [PATINA-045](docs/features/patina-checkout/cartItemTypes/PATINA-045-free-swatch-row.md) | Free swatch item row and swatch-only checkout flow | P1 |
| [PATINA-046](docs/features/patina-checkout/cartItemTypes/PATINA-046-donation-item.md) | Donation item with custom amount | P2 |
| [PATINA-047](docs/features/patina-checkout/cartItemTypes/PATINA-047-perishable-food-item.md) | Perishable food item with CYODD flag | P1 |
| [PATINA-048](docs/features/patina-checkout/cartItemTypes/PATINA-048-personalized-item-row.md) | Personalized item row with monogram details display | P1 |
| [PATINA-049](docs/features/patina-checkout/cartItemTypes/PATINA-049-delivery-exclusivity.md) | Delivery type mutual exclusivity enforcement | P0 |

---

## 7. Order Summary Sidebar (Cart)

> **Why:** The order summary is the customer's running total and the gateway to checkout.
> It must update in real time and provide clear financial transparency: what they're
> paying, what they're saving, and what happens next.
>
> **See:** [BUSINESS-RULES.md §13](BUSINESS-RULES.md#13-pricing--discounts)

![Order summary sidebar with totals, promo code, and checkout buttons](../screenshots/cart-order-summary.png)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-SUMMARY-001 | Sticky sidebar showing: subtotal, shipping estimate, estimated tax, savings, and grand total | P0 | 🏢 |
| REQ-SUMMARY-002 | "Proceed to Checkout" primary CTA button | P0 | 🏢 |
| REQ-SUMMARY-003 | Express checkout buttons: Apple Pay, PayPal (toggled by setting) | P1 | 🏢 |
| REQ-SUMMARY-004 | Affirm financing promotion banner with prequalification link | P2 | 🏢 |
| REQ-SUMMARY-005 | Promo code inline input: expand, enter code, apply — with success pill and error states | P0 | 🏢 |
| REQ-SUMMARY-006 | ZIP code indicator with change/edit functionality for shipping zone recalculation | P1 | 🏢 |
| REQ-SUMMARY-007 | Credit card promo tile: Key Rewards earn rate, tier-aware messaging | P2 | 🏢 |
| REQ-SUMMARY-008 | Shipping display: "Calculated at Checkout" or actual calculated rates | P1 | 🏢 |
| REQ-SUMMARY-009 | Savings line item showing total discount amount | P1 | 🏢 |
| REQ-SUMMARY-010 | Donation tracked as separate line item (no discounts, no tax applied) | P2 | 🏢 |
| REQ-SUMMARY-011 | Legal consent text above checkout buttons: Terms & Conditions and Privacy Policy links | P0 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-050](docs/features/patina-checkout/orderSummaryCart/PATINA-050-order-summary-sidebar.md) | Order summary sidebar with real-time totals | P0 |
| [PATINA-051](docs/features/patina-checkout/orderSummaryCart/PATINA-051-promo-code-input.md) | Promo code input with validation and success/error states | P0 |
| [PATINA-052](docs/features/patina-checkout/orderSummaryCart/PATINA-052-express-checkout-buttons.md) | Express checkout buttons (Apple Pay, PayPal) | P1 |
| [PATINA-053](docs/features/patina-checkout/orderSummaryCart/PATINA-053-zip-code-shipping-zone.md) | ZIP code change with shipping zone recalculation | P1 |
| [PATINA-054](docs/features/patina-checkout/orderSummaryCart/PATINA-054-credit-card-promo-tile.md) | Credit card promo tile (tier-aware) | P2 |
| [PATINA-055](docs/features/patina-checkout/orderSummaryCart/PATINA-055-affirm-financing-banner.md) | Affirm financing banner | P2 |

---

## 8. Save for Later

> **Why:** Customers often want to defer a purchase decision without losing the item.
> Save for Later preserves items outside the active cart, reducing abandonment and
> enabling future re-engagement.
>
> **See:** [USER-FLOWS.md flows 2.3–2.4, 2.12](USER-FLOWS.md#managing-cart-items)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-SFL-001 | Move item from active cart to Save for Later list | P1 | 🏢 |
| REQ-SFL-002 | Move item from SFL back to active cart | P1 | 🏢 |
| REQ-SFL-003 | Remove item from SFL permanently | P1 | 🏢 |
| REQ-SFL-004 | SFL persists across sessions (localStorage / account sync) | P1 | 🏢 |
| REQ-SFL-005 | Display as horizontal card carousel or full-width list rows | P2 | — |
| REQ-SFL-006 | On sign-in, restore 2–3 saved items from account if SFL is empty | P2 | 🏢 |
| REQ-SFL-007 | SFL items not included in cart totals, quantity counts, or shipping calculations | P0 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-056](docs/features/patina-checkout/saveForLater/PATINA-056-sfl-state-management.md) | Save for Later state management (move to/from cart) | P1 |
| [PATINA-057](docs/features/patina-checkout/saveForLater/PATINA-057-sfl-display-component.md) | SFL display component (carousel + list modes) | P2 |
| [PATINA-058](docs/features/patina-checkout/saveForLater/PATINA-058-sfl-persistence.md) | SFL persistence and sign-in restore | P2 |

---

## 9. Empty Cart Experience

> **Why:** An empty cart is not a dead end — it's a re-engagement opportunity. The empty
> state should help customers start shopping with relevant products and category navigation.

![Empty cart with sign-in prompt, category tiles, and product carousels](../screenshots/cart-empty-pottery-barn.png)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-EMPTY-001 | Empty cart messaging with "Start Shopping" CTA | P0 | 🏢 |
| REQ-EMPTY-002 | Sign-in banner: "Sign in or create an account" with email/password form | P1 | 🏢 |
| REQ-EMPTY-003 | "Shop by Category" grid with brand-specific category tiles and real photos | P1 | 🏢 |
| REQ-EMPTY-004 | Product recommendation carousels (Recently Viewed, Recommendations) | P2 | 🏢 |
| REQ-EMPTY-005 | Animated transition between empty and filled cart states | P3 | — |
| REQ-EMPTY-006 | Saved for Later section visible on empty cart | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-059](docs/features/patina-checkout/emptyCart/PATINA-059-empty-cart-layout.md) | Empty cart layout with messaging and CTAs | P0 |
| [PATINA-060](docs/features/patina-checkout/emptyCart/PATINA-060-category-grid.md) | Category grid component (brand-aware) | P1 |
| [PATINA-061](docs/features/patina-checkout/emptyCart/PATINA-061-product-carousels.md) | Product recommendation carousels | P2 |
| [PATINA-062](docs/features/patina-checkout/emptyCart/PATINA-062-cart-transition-animation.md) | Empty/filled cart transition animation | P3 |

---

## 10. Checkout Layout & Navigation

> **Why:** Checkout is the highest-stakes page. Information architecture, visual hierarchy,
> and navigation must minimize cognitive load and guide the customer from "what do I need
> to fill in?" to "Place Order" with confidence.
>
> **See:** [USER-FLOWS.md Layer 3](USER-FLOWS.md#layer-3-checkout),
> [USABILITY.md §2](USABILITY.md#2-information-architecture)

![Annotated checkout page zones](../screenshots/annotated/annotated-checkoutpage-zones.png)

*Checkout page layout — shipping address, payment method, delivery groups, and sticky order summary sidebar.*

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-CHKOUT-001 | Two-column layout: main content (left) + sticky order summary sidebar (right) | P0 | — |
| REQ-CHKOUT-002 | Section ordering: Shipping Address → Shipping Speed → Payment → Delivery Groups → Gift Options → Promo/Gift Cards → Order Summary | P0 | 🏢 |
| REQ-CHKOUT-003 | Brand-aware theming: accent strip below header, brand-colored delivery separators, brand-tinted info banners | P0 | 🏢 |
| REQ-CHKOUT-004 | "Leave checkout?" confirmation popover when navigating away | P1 | 🏢 |
| REQ-CHKOUT-005 | Guest vs signed-in layout: inline forms for guest, modal-based selection for signed-in | P0 | 🏢 |
| REQ-CHKOUT-006 | Progressive disclosure: gift options, SMS, multi-ship appear only when relevant | P1 | — |
| REQ-CHKOUT-007 | Flat card sections (no nested cards or deep visual hierarchy) | P1 | — |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-063](docs/features/patina-checkout/checkoutLayout/PATINA-063-checkout-two-column-layout.md) | Checkout page two-column layout with sticky sidebar | P0 |
| [PATINA-064](docs/features/patina-checkout/checkoutLayout/PATINA-064-section-ordering-theming.md) | Section ordering and brand theming | P0 |
| [PATINA-065](docs/features/patina-checkout/checkoutLayout/PATINA-065-leave-checkout-popover.md) | Leave checkout confirmation popover | P1 |
| [PATINA-066](docs/features/patina-checkout/checkoutLayout/PATINA-066-guest-signedin-layout.md) | Guest vs signed-in layout switching | P0 |

---

## 11. Shipping Address

> **Why:** Accurate shipping addresses are critical for delivery success. The system must
> support both inline guest entry and a large saved address book for returning customers,
> with multi-ship capability for holiday gifting.
>
> **See:** [BUSINESS-RULES.md §26](BUSINESS-RULES.md#26-checkout--payment),
> [USER-FLOWS.md flows 3.1–3.3](USER-FLOWS.md#shipping-address)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-ADDR-001 | Inline address form: first/last name, street, apt/suite, city, state dropdown (50 states + DC), ZIP | P0 | 🏢 |
| REQ-ADDR-002 | Signed-in: address book modal with 100+ addresses, search by name/city/state | P0 | 🏢 |
| REQ-ADDR-003 | Address book layout modes: rows or tile cards | P2 | — |
| REQ-ADDR-004 | A–Z quick-navigation index for large address books | P3 | — |
| REQ-ADDR-005 | Recently used addresses surfaced at top | P2 | 🏢 |
| REQ-ADDR-006 | Multi-ship: assign different delivery addresses per item | P2 | 🏢 |
| REQ-ADDR-007 | Autocomplete address entry mode (search bar → full form) | P2 | 🏢 |
| REQ-ADDR-008 | PO Box restriction: all items blocked from PO Box delivery | P0 | 🏢 |
| REQ-ADDR-009 | Alaska/Hawaii: White Glove and Doorstep delivery blocked; $25 long-distance surcharge | P1 | 🏢 |
| REQ-ADDR-010 | APO/FPO addresses treated as domestic | P2 | 🏢 |
| REQ-ADDR-011 | Phone number collected contextually (White Glove scheduling, SMS opt-in) — NOT part of address form | P1 | 🏢 |
| REQ-ADDR-012 | Shipping estimate updates on address/ZIP change | P0 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-067](docs/features/patina-checkout/shippingAddress/PATINA-067-inline-address-form.md) | Inline address form with state dropdown | P0 |
| [PATINA-068](docs/features/patina-checkout/shippingAddress/PATINA-068-address-book-modal.md) | Address book modal (100+ addresses, search, select) | P0 |
| [PATINA-069](docs/features/patina-checkout/shippingAddress/PATINA-069-multi-ship.md) | Multi-ship per-item address assignment | P2 |
| [PATINA-070](docs/features/patina-checkout/shippingAddress/PATINA-070-autocomplete-address.md) | Autocomplete address entry mode | P2 |
| [PATINA-071](docs/features/patina-checkout/shippingAddress/PATINA-071-shipping-restrictions.md) | PO Box / AK/HI shipping restriction enforcement | P0 |
| [PATINA-072](docs/features/patina-checkout/shippingAddress/PATINA-072-contextual-phone.md) | Contextual phone collection (WG scheduling, SMS) | P1 |

---

## 12. Payment Method

> **Why:** Payment is the final trust gate. The system must handle credit cards, gift cards,
> reward certificates, split payment, express pay (Apple Pay, PayPal, Affirm), and
> co-branded credit card benefits — all while maintaining PCI compliance.
>
> **See:** [BUSINESS-RULES.md §17](BUSINESS-RULES.md#17-credit-cards--financing),
> [BUSINESS-RULES.md §26](BUSINESS-RULES.md#26-checkout--payment),
> [USER-FLOWS.md flows 3.4–3.6](USER-FLOWS.md#payment)

![Checkout payment section](../screenshots/checkout-payment.png)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-PAY-001 | Inline payment form: card number (auto-formatted), expiry (MM/YY), CVV (masked), cardholder name | P0 | 🏢 |
| REQ-PAY-002 | Card type auto-detection from number prefix (Visa, Mastercard, Amex, Discover) | P0 | 🏢 |
| REQ-PAY-003 | Signed-in: saved payment modal with 12+ cards, brand/tier display | P0 | 🏢 |
| REQ-PAY-004 | Billing address: "Same as shipping" checkbox with separate billing form when unchecked | P0 | 🏢 |
| REQ-PAY-005 | Split payment across 2 cards with amount allocation and balance auto-calculation | P2 | 🏢 |
| REQ-PAY-006 | Express checkout: Apple Pay, PayPal buttons | P1 | 🏢 |
| REQ-PAY-007 | Affirm Buy Now Pay Later integration (modal, not redirect) | P1 | 🏢 |
| REQ-PAY-008 | CVN/CVV verification field (optional display) | P1 | 🏢 |
| REQ-PAY-009 | $750+ financing choice: Earn 5% back OR 0% for 12 months (Key Rewards Visa only) | P2 | 🏢 |
| REQ-PAY-010 | Financing choice forfeits all rewards on that order | P2 | 🏢 |
| REQ-PAY-011 | Split payment and financing are mutually exclusive | P2 | 🏢 |
| REQ-PAY-012 | CBCC free shipping detection: Key Rewards Visa + WS brand → free standard parcel shipping | P2 | 🏢 |
| REQ-PAY-013 | Gift card + CBCC interaction: free shipping is a cardholder benefit (tied to card selection, not charge amount) | P2 | 🏢 |
| REQ-PAY-014 | Split tender CBCC: if either card in a 2-card split is a Key Rewards Visa, Gold benefits (free shipping) apply to the order | P2 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-073](docs/features/patina-checkout/paymentMethod/PATINA-073-inline-payment-form.md) | Inline payment form with card type auto-detection | P0 |
| [PATINA-074](docs/features/patina-checkout/paymentMethod/PATINA-074-saved-payment-modal.md) | Saved payment modal with card selection | P0 |
| [PATINA-075](docs/features/patina-checkout/paymentMethod/PATINA-075-billing-address-toggle.md) | Billing address same-as-shipping toggle | P0 |
| [PATINA-076](docs/features/patina-checkout/paymentMethod/PATINA-076-split-payment.md) | Split payment (2 cards with amount allocation) | P2 |
| [PATINA-077](docs/features/patina-checkout/paymentMethod/PATINA-077-apple-pay.md) | Apple Pay integration | P1 |
| [PATINA-078](docs/features/patina-checkout/paymentMethod/PATINA-078-paypal.md) | PayPal integration | P1 |
| [PATINA-079](docs/features/patina-checkout/paymentMethod/PATINA-079-affirm-bnpl.md) | Affirm BNPL integration (modal flow) | P1 |
| [PATINA-080](docs/features/patina-checkout/paymentMethod/PATINA-080-financing-choice.md) | $750+ financing choice card (earn vs 0% APR) | P2 |
| [PATINA-081](docs/features/patina-checkout/paymentMethod/PATINA-081-cbcc-free-shipping.md) | CBCC free shipping auto-detection (WS brand) | P2 |

---

## 13. Delivery Display & Scheduling

> **Why:** Customers need to know when their items will arrive. Delivery information must
> be clear, grouped logically, and — for perishable items — include the ability to choose
> a delivery date.
>
> **See:** [BUSINESS-RULES.md §20–22](BUSINESS-RULES.md#20-delivery-types--routing),
> [USER-FLOWS.md flows 3.10–3.15](USER-FLOWS.md#cyodd-choose-your-own-delivery-date)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-DELIV-001 | Items grouped by delivery type on checkout page (same grouping as cart) | P0 | 🏢 |
| REQ-DELIV-002 | Each group shows delivery window estimate | P0 | 🏢 |
| REQ-DELIV-003 | CYODD calendar picker for WS perishable items: route-filtered dates, ZIP-dependent | P1 | 🏢 |
| REQ-DELIV-004 | White Glove scheduling info with carrier contact phone | P1 | 🏢 |
| REQ-DELIV-005 | Shipping speed selection: Standard vs Next-Day Rush (+$27.50 flat) | P1 | 🏢 |
| REQ-DELIV-006 | Rush eligibility is all-or-nothing: any ineligible item blocks rush for entire order | P1 | 🏢 |
| REQ-DELIV-007 | Ineligible rush items: White Glove, Doorstep, perishable, digital, swatch, BOPIS, Ship to Store, backordered | P1 | 🏢 |
| REQ-DELIV-008 | Rush auto-resets to standard if cart changes make it ineligible | P1 | 🏢 |
| REQ-DELIV-009 | Next-day cutoff: 4:00 PM Pacific | P1 | 🏢 |
| REQ-DELIV-010 | Free swatch checkout: separate "Order Swatches Only" flow with $0 total, no payment required | P1 | 🏢 |
| REQ-DELIV-011 | Shipping Speed section conditionally hidden when no items in the cart are eligible for speed selection (e.g., all items are White Glove, BOPIS, or digital) | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-082](docs/features/patina-checkout/deliveryScheduling/PATINA-082-delivery-group-display.md) | Delivery group display on checkout page | P0 |
| [PATINA-083](docs/features/patina-checkout/deliveryScheduling/PATINA-083-cyodd-calendar.md) | CYODD calendar picker (route-filtered, ZIP-dependent) | P1 |
| [PATINA-084](docs/features/patina-checkout/deliveryScheduling/PATINA-084-shipping-speed-selector.md) | Shipping speed selector (Standard vs Next-Day Rush) | P1 |
| [PATINA-085](docs/features/patina-checkout/deliveryScheduling/PATINA-085-rush-eligibility-engine.md) | Rush eligibility engine (all-or-nothing with item blockers) | P1 |
| [PATINA-086](docs/features/patina-checkout/deliveryScheduling/PATINA-086-swatch-checkout-flow.md) | Free swatch checkout flow (no payment, $0 order) | P1 |

---

## 14. Gift Options

> **Why:** Gift purchasing is a significant checkout use case, especially during holidays.
> The system must support per-item gift messaging, wrapping, and email notifications
> while respecting item eligibility rules.
>
> **See:** [BUSINESS-RULES.md §8](BUSINESS-RULES.md#8-gift-indicator--gift-options)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-GIFT-001 | Gift options modal showing all gift-eligible items with product thumbnails | P1 | 🏢 |
| REQ-GIFT-002 | Per-item "This is a gift" checkbox in the modal | P1 | 🏢 |
| REQ-GIFT-003 | Gift wrap toggle per item ($9.50 each) | P1 | 🏢 |
| REQ-GIFT-004 | Shared gift message textarea (250 character limit, text only, no emoji) | P1 | 🏢 |
| REQ-GIFT-005 | Email notification option for gift recipient | P2 | 🏢 |
| REQ-GIFT-006 | Ineligible items noted separately: gift cards, swatches, donations, White Glove furniture | P1 | 🏢 |
| REQ-GIFT-007 | Footer shows live summary: count of gift-marked items + wrap total | P1 | — |
| REQ-GIFT-008 | Gift wrap style controls: selector, segmented, or dropdown | P3 | — |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-087](docs/features/patina-checkout/giftOptions/PATINA-087-gift-options-modal.md) | Gift options modal with per-item controls | P1 |
| [PATINA-088](docs/features/patina-checkout/giftOptions/PATINA-088-gift-wrap-pricing.md) | Gift wrap pricing ($9.50/item) and eligibility enforcement | P1 |
| [PATINA-089](docs/features/patina-checkout/giftOptions/PATINA-089-gift-message.md) | Gift message textarea with character limit | P1 |
| [PATINA-090](docs/features/patina-checkout/giftOptions/PATINA-090-gift-email-notification.md) | Gift email notification option | P2 |

---

## 15. Promo Codes & Gift Cards

> **Why:** Promo codes, gift cards, and reward certificates are separate tender types with
> distinct validation, stacking, and display rules. Getting these right prevents revenue
> leaks and customer frustration.
>
> **See:** [BUSINESS-RULES.md §15](BUSINESS-RULES.md#15-promo-codes--discount-stacking)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-PROMO-001 | One customer-entered promo code per order | P0 | 🏢 |
| REQ-PROMO-002 | System-applied promos (invisible to customer) from card detection, account status | P1 | 🏢 |
| REQ-PROMO-003 | Promo types: percentage off, flat dollar off, free shipping | P0 | 🏢 |
| REQ-PROMO-004 | Different award types can combine (max 2). Same award type cannot stack | P1 | 🏢 |
| REQ-PROMO-005 | Applied promo shows as success pill with code, label, discount amount, and X to remove | P0 | — |
| REQ-PROMO-006 | Invalid code shows inline error message | P0 | 🏢 |
| REQ-PROMO-007 | Promo state shared between cart and checkout pages | P1 | — |
| REQ-PROMO-008 | B2B and associate accounts: promo code field locked | P1 | 🏢 |
| REQ-PROMO-009 | Gift card redemption: 16-digit number + 8-digit PIN, simulated balance applied | P1 | 🏢 |
| REQ-PROMO-010 | Reward certificate redemption: 12-digit number, no PIN | P1 | 🏢 |
| REQ-PROMO-011 | Combined limit: max 10 gift cards + reward certificates per order | P1 | 🏢 |
| REQ-PROMO-012 | Gift card balance: entire remaining balance applied, cannot partially use | P1 | 🏢 |
| REQ-PROMO-013 | Gift card cross-brand within same market (US-to-US, CA-to-CA), no cross-market | P1 | 🏢 |
| REQ-PROMO-014 | Cannot use gift card as payment when purchasing a gift card | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-091](docs/features/patina-checkout/promoCodesGiftCards/PATINA-091-promo-code-entry.md) | Promo code entry, validation, and display (cart + checkout) | P0 |
| [PATINA-092](docs/features/patina-checkout/promoCodesGiftCards/PATINA-092-discount-stacking.md) | Discount stacking engine (max 2 different award types) | P1 |
| [PATINA-093](docs/features/patina-checkout/promoCodesGiftCards/PATINA-093-system-applied-promo.md) | System-applied promo detection (card PAN, account status) | P1 |
| [PATINA-094](docs/features/patina-checkout/promoCodesGiftCards/PATINA-094-gift-card-redemption.md) | Gift card redemption (16-digit + PIN, balance application) | P1 |
| [PATINA-095](docs/features/patina-checkout/promoCodesGiftCards/PATINA-095-reward-cert-redemption.md) | Reward certificate redemption (12-digit, no PIN) | P1 |
| [PATINA-096](docs/features/patina-checkout/promoCodesGiftCards/PATINA-096-gc-rc-limit.md) | Combined GC/RC limit enforcement (max 10) | P1 |

---

## 16. Order Summary Sidebar (Checkout)

> **Why:** The checkout order summary is the customer's last check before committing to
> a purchase. It must reflect every adjustment in real time and provide clear, transparent
> pricing.

![Checkout order summary with totals and Place Order button](../screenshots/checkout-order-summary.png)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-CHKSUM-001 | Sticky sidebar with: subtotal, shipping, tax, savings, surcharges, promo discount, gift card credit, grand total | P0 | 🏢 |
| REQ-CHKSUM-002 | "Place Your Order" primary CTA button | P0 | 🏢 |
| REQ-CHKSUM-003 | Express checkout buttons (Apple Pay, PayPal) | P1 | 🏢 |
| REQ-CHKSUM-004 | Real-time update on any checkout change (address, payment, promo, quantity) | P0 | 🏢 |
| REQ-CHKSUM-005 | Rush shipping breakout note below shipping line when next-day selected | P1 | 🏢 |
| REQ-CHKSUM-006 | Split payment per-card breakdown display | P2 | 🏢 |
| REQ-CHKSUM-007 | Gift card/reward cert credit itemized list + combined line | P1 | 🏢 |
| REQ-CHKSUM-008 | Alaska/Hawaii surcharge as separate line item | P1 | 🏢 |
| REQ-CHKSUM-009 | Associate discount as own line item ("Associate Discount ... -$XX.XX") | P1 | 🏢 |
| REQ-CHKSUM-010 | B2B tier discount as own line item ("Business discount applied") | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-097](docs/features/patina-checkout/orderSummaryCheckout/PATINA-097-checkout-order-summary.md) | Checkout order summary with all line items | P0 |
| [PATINA-098](docs/features/patina-checkout/orderSummaryCheckout/PATINA-098-realtime-summary-update.md) | Real-time summary update engine | P0 |
| [PATINA-099](docs/features/patina-checkout/orderSummaryCheckout/PATINA-099-rush-shipping-breakout.md) | Rush shipping breakout display | P1 |
| [PATINA-100](docs/features/patina-checkout/orderSummaryCheckout/PATINA-100-gift-card-credit-display.md) | Gift card credit display (itemized + combined) | P1 |
| [PATINA-101](docs/features/patina-checkout/orderSummaryCheckout/PATINA-101-associate-b2b-discount.md) | Associate/B2B discount line items | P1 |

---

## 17. Place Order & Validation

> **Why:** The Place Order moment is the culmination of the checkout flow. It must validate
> all fields, handle errors gracefully, provide processing feedback, and transition cleanly
> to the confirmation page.
>
> **See:** [BUSINESS-RULES.md §29](BUSINESS-RULES.md#29-checkout-error-states),
> [USER-FLOWS.md flows 3.26–3.28](USER-FLOWS.md#placing-the-order)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-ORDER-001 | Place Order validates: address complete, payment complete, all inventory resolved | P0 | 🏢 |
| REQ-ORDER-002 | Processing animation (~1.5s) with card authorization simulation | P0 | — |
| REQ-ORDER-003 | Order data snapshot for confirmation page before clearing cart | P0 | 🏢 |
| REQ-ORDER-004 | Payment declined error with retry and card-switch options | P0 | 🏢 |
| REQ-ORDER-005 | Address verification failure (AVS mismatch) error handling | P1 | 🏢 |
| REQ-ORDER-006 | Server error (500) recovery screen with branded error page, retry, and return to cart | P1 | 🏢 |
| REQ-ORDER-007 | Button disabled state when validation incomplete | P0 | — |
| REQ-ORDER-008 | Swatch order: no payment validation, shorter processing animation, "REQUEST FREE SWATCHES" CTA | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-102](docs/features/patina-checkout/placeOrder/PATINA-102-place-order-validation.md) | Place Order validation engine | P0 |
| [PATINA-103](docs/features/patina-checkout/placeOrder/PATINA-103-processing-animation.md) | Processing animation with auth simulation | P0 |
| [PATINA-104](docs/features/patina-checkout/placeOrder/PATINA-104-payment-declined.md) | Payment declined error flow | P0 |
| [PATINA-105](docs/features/patina-checkout/placeOrder/PATINA-105-avs-mismatch.md) | AVS mismatch error handling | P1 |
| [PATINA-106](docs/features/patina-checkout/placeOrder/PATINA-106-server-error-recovery.md) | Server error (500) recovery page | P1 |
| [PATINA-107](docs/features/patina-checkout/placeOrder/PATINA-107-swatch-order-submission.md) | Swatch-only order submission flow | P1 |

---

## 18. Confirmation Page

> **Why:** Order confirmation is the customer's receipt and reassurance that their order
> was placed successfully. It must show everything they need: order number, items, delivery
> estimates, payment details, and next steps.
>
> **See:** [USER-FLOWS.md Layer 4](USER-FLOWS.md#layer-4-order-confirmation)

![Order confirmation page with delivery groups, payment summary, and cross-sell](../screenshots/confirmation-page.png)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-CONF-001 | Order number (randomly generated), order date/time, thank-you message | P0 | 🏢 |
| REQ-CONF-002 | Email confirmation address display | P0 | 🏢 |
| REQ-CONF-003 | Items grouped by delivery type with estimated delivery dates | P0 | 🏢 |
| REQ-CONF-004 | Payment summary: masked card number, rewards earn rate | P0 | 🏢 |
| REQ-CONF-005 | "Continue Shopping" CTA returning to empty cart | P0 | 🏢 |
| REQ-CONF-006 | "You May Also Like" cross-sell product recommendations | P2 | 🏢 |
| REQ-CONF-007 | Post-purchase account creation (password entry + requirements, auto-collapse after success) | P2 | 🏢 |
| REQ-CONF-008 | "Preview Email" — brand-styled email mockup in modal | P3 | — |
| REQ-CONF-009 | "Print Order Details" — print-optimized output hiding interactive chrome | P2 | 🏢 |
| REQ-CONF-010 | Guest orders show "GUEST" badge next to order number | P3 | — |
| REQ-CONF-011 | Rush shipping displayed as "Next-Day Rush Shipping" under shipping method | P1 | 🏢 |
| REQ-CONF-012 | Key Rewards earn summary: "You earned $X in Key Rewards" for Gold/Silver members | P2 | 🏢 |
| REQ-CONF-013 | Swatch order: unique heading ("Your free swatches are on the way!"), order number prefix 7, "No payment required" in payment section | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-108](docs/features/patina-checkout/confirmationPage/PATINA-108-confirmation-layout.md) | Confirmation page layout: order number, email, thank-you | P0 |
| [PATINA-109](docs/features/patina-checkout/confirmationPage/PATINA-109-delivery-grouped-items.md) | Delivery-grouped item display with dates | P0 |
| [PATINA-110](docs/features/patina-checkout/confirmationPage/PATINA-110-payment-summary.md) | Payment summary with masked card and rewards | P0 |
| [PATINA-111](docs/features/patina-checkout/confirmationPage/PATINA-111-post-purchase-account.md) | Post-purchase account creation | P2 |
| [PATINA-112](docs/features/patina-checkout/confirmationPage/PATINA-112-cross-sell-recommendations.md) | Cross-sell recommendations | P2 |
| [PATINA-113](docs/features/patina-checkout/confirmationPage/PATINA-113-print-order-details.md) | Print order details (print-optimized CSS) | P2 |
| [PATINA-114](docs/features/patina-checkout/confirmationPage/PATINA-114-email-preview-modal.md) | Email preview modal | P3 |

---

## 19. Pricing & Tax Engine

> **Why:** Every dollar amount the customer sees must be correct. The pricing engine
> handles multiple discount types, surcharges, tax calculations, and formatting rules
> that differ between regular, sale, and clearance items.
>
> **See:** [BUSINESS-RULES.md §13–14](BUSINESS-RULES.md#13-pricing--discounts)

![Annotated pricing breakdown showing subtotal, shipping, tax, and total](../screenshots/annotated/annotated-pricing-breakdown.png)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-PRICE-001 | Effective unit price: `basePrice × (1 - discount% / 100)` | P0 | 🏢 |
| REQ-PRICE-002 | Discount priority: only ONE sale type active per item (onSale > clearance > outlet) | P0 | 🏢 |
| REQ-PRICE-003 | Clearance prices always end in $.97 | P0 | 🏢 |
| REQ-PRICE-004 | Sale prices end in $.99 | P1 | 🏢 |
| REQ-PRICE-005 | Regular prices: strip `.00` — display $149, not $149.00 | P1 | 🏢 |
| REQ-PRICE-006 | Zero-dollar items display "FREE" | P0 | 🏢 |
| REQ-PRICE-007 | Line total: effectivePrice × quantity, rounded to nearest cent | P0 | 🏢 |
| REQ-PRICE-008 | Personalization surcharge: $17 per item | P1 | 🏢 |
| REQ-PRICE-009 | Gift wrap fee: $9.50 per item | P1 | 🏢 |
| REQ-PRICE-010 | Tax engine: Vertex integration for item-level tax calculation by category and jurisdiction | P0 | 🏢 |
| REQ-PRICE-011 | Tax exclusions: donations (tax-deductible), delivery surcharges, shipping fees | P0 | 🏢 |
| REQ-PRICE-012 | Grand total: subtotal + surcharges + shipping + tax + donations - promo discount - GC credit | P0 | 🏢 |
| REQ-PRICE-013 | B2B tax exemption: $0 tax when shipping to state with valid exemption on file | P2 | 🏢 |
| REQ-PRICE-014 | Savings calculation: (basePrice × qty) - (effectivePrice × qty) per item, summed across cart | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-115](docs/features/patina-checkout/pricingTax/PATINA-115-pricing-engine.md) | Pricing engine (effective price, discounts, line totals) | P0 |
| [PATINA-116](docs/features/patina-checkout/pricingTax/PATINA-116-price-formatting.md) | Price formatting rules ($.97 clearance, $.99 sale, FREE display) | P0 |
| [PATINA-117](docs/features/patina-checkout/pricingTax/PATINA-117-vertex-tax-integration.md) | Vertex tax integration (item-level, category-aware) | P0 |
| [PATINA-118](docs/features/patina-checkout/pricingTax/PATINA-118-cart-totals-calculator.md) | Cart totals calculator (subtotal, surcharges, tax, grand total) | P0 |
| [PATINA-119](docs/features/patina-checkout/pricingTax/PATINA-119-savings-calculation.md) | Savings calculation and display | P1 |
| [PATINA-120](docs/features/patina-checkout/pricingTax/PATINA-120-surcharge-handling.md) | Personalization + gift wrap surcharge handling | P1 |

---

## 20. Shipping & Delivery Costs

> **Why:** Shipping is one of the top reasons for cart abandonment. Costs must be
> transparent, zone-aware, and correctly calculated for parcel, White Glove, doorstep,
> and free delivery types.
>
> **See:** [BUSINESS-RULES.md §19](BUSINESS-RULES.md#19-shipping--delivery-costs)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-SHIP-001 | Standard parcel: tiered by order total ($6–10% of total) | P0 | 🏢 |
| REQ-SHIP-002 | White Glove: one flat rate for ALL WG items, varies by zone and order total threshold | P0 | 🏢 |
| REQ-SHIP-003 | Doorstep: one flat rate for ALL doorstep items, three tiers per zone | P0 | 🏢 |
| REQ-SHIP-004 | Free delivery: BOPIS, Ship to Store, Digital, Free Swatches = $0 | P0 | 🏢 |
| REQ-SHIP-005 | ZIP code to zone mapping (Local, Metro, Regional, National) | P0 | 🏢 |
| REQ-SHIP-006 | Alaska/Hawaii $25 flat surcharge | P1 | 🏢 |
| REQ-SHIP-007 | Next-day rush: $27.50 flat on top of standard shipping | P1 | 🏢 |
| REQ-SHIP-008 | No automatic free shipping threshold — always promo-driven | P0 | 🏢 |
| REQ-SHIP-009 | Heavy/bulky item surcharge: variable per product | P2 | 🏢 |
| REQ-SHIP-010 | CBCC free shipping: auto-applied when Key Rewards Visa selected (WS brand, standard parcel only) | P2 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-121](docs/features/patina-checkout/shippingCosts/PATINA-121-standard-parcel-tiers.md) | Standard parcel tier calculation | P0 |
| [PATINA-122](docs/features/patina-checkout/shippingCosts/PATINA-122-white-glove-flat-rate.md) | White Glove flat rate by zone/threshold | P0 |
| [PATINA-123](docs/features/patina-checkout/shippingCosts/PATINA-123-doorstep-flat-rate.md) | Doorstep flat rate by zone/tier | P0 |
| [PATINA-124](docs/features/patina-checkout/shippingCosts/PATINA-124-zip-zone-mapping.md) | ZIP-to-zone mapping engine | P0 |
| [PATINA-125](docs/features/patina-checkout/shippingCosts/PATINA-125-ak-hi-surcharge.md) | AK/HI surcharge | P1 |
| [PATINA-126](docs/features/patina-checkout/shippingCosts/PATINA-126-rush-surcharge.md) | Next-day rush surcharge | P1 |
| [PATINA-127](docs/features/patina-checkout/shippingCosts/PATINA-127-cbcc-free-shipping.md) | CBCC free shipping auto-detection | P2 |

---

## 21. Protection Plans (Allstate)

> **Why:** Protection plans generate incremental revenue and reduce post-purchase regret
> for high-consideration items. The opt-in must be seamless, correctly priced, and aware
> of brand and item eligibility.
>
> **See:** [BUSINESS-RULES.md §7](BUSINESS-RULES.md#7-protection-plans-allstate)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-PROT-001 | Pricing: ~11% of effective unit price (sale price if on sale), rounded to nearest dollar | P1 | 🏢 |
| REQ-PROT-002 | Eligible categories: furniture, lighting, rugs; WS adds electrics | P1 | 🏢 |
| REQ-PROT-003 | Both White Glove and Ship to Home items in eligible categories are covered | P1 | 🏢 |
| REQ-PROT-004 | Brand-specific protection plan headlines (9 brands, 9 different headlines) | P2 | 🏢 |
| REQ-PROT-005 | Opt-in checkbox per eligible item in cart | P1 | 🏢 |
| REQ-PROT-006 | "What's covered" detail modal: category-specific coverage, exclusions, claim process | P2 | 🏢 |
| REQ-PROT-007 | B2B/trade accounts: protection plans not available, strip on sign-in with notification | P1 | 🏢 |
| REQ-PROT-008 | Protection plan amount included in cart totals but excluded from discount calculations | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-128](docs/features/patina-checkout/protectionPlans/PATINA-128-protection-plan-pricing.md) | Protection plan pricing engine (11% of effective price) | P1 |
| [PATINA-129](docs/features/patina-checkout/protectionPlans/PATINA-129-protection-plan-eligibility.md) | Protection plan eligibility by category + brand | P1 |
| [PATINA-130](docs/features/patina-checkout/protectionPlans/PATINA-130-per-item-opt-in.md) | Per-item opt-in checkbox in cart row | P1 |
| [PATINA-131](docs/features/patina-checkout/protectionPlans/PATINA-131-whats-covered-modal.md) | "What's covered" detail modal (category-specific) | P2 |
| [PATINA-132](docs/features/patina-checkout/protectionPlans/PATINA-132-b2b-protection-strip.md) | B2B protection plan strip on sign-in | P1 |

---

## 22. Personalization & Monogramming

> **Why:** Personalization (monogramming, embroidery) is a high-margin differentiator
> for WSI, done in-house at distribution centers. The checkout must support a multi-step
> design editor, display personalization details, and handle the $17 surcharge and
> extended delivery window.
>
> **See:** [BUSINESS-RULES.md §9](BUSINESS-RULES.md#9-personalization--monogramming)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-PERS-001 | Three-step personalization editor: Select Design → Edit Text + Color → Summary | P1 | 🏢 |
| REQ-PERS-002 | 8 design templates with font families and character limits (3 for monogram, 9 for name) | P1 | 🏢 |
| REQ-PERS-003 | Brand-specific color palettes for thread/embroidery colors | P1 | 🏢 |
| REQ-PERS-004 | Brand personality ordering: formal styles first for PB/MG, playful first for PBK/PBT/DM | P2 | 🏢 |
| REQ-PERS-005 | $17 personalization surcharge per item | P1 | 🏢 |
| REQ-PERS-006 | 3–5 business days added to delivery window | P1 | 🏢 |
| REQ-PERS-007 | Personalization details visible on both cart and checkout pages with "Edit Design" link | P1 | 🏢 |
| REQ-PERS-008 | Personalized items are non-returnable (warning displayed) | P1 | 🏢 |
| REQ-PERS-009 | Mark & Graham defaults monogram to ON | P2 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-133](docs/features/patina-checkout/personalization/PATINA-133-personalization-modal.md) | PersonalizationModal: 3-step editor | P1 |
| [PATINA-134](docs/features/patina-checkout/personalization/PATINA-134-design-template-system.md) | Design template system (8 fonts, character limits) | P1 |
| [PATINA-135](docs/features/patina-checkout/personalization/PATINA-135-brand-color-palettes.md) | Brand-specific color palettes | P1 |
| [PATINA-136](docs/features/patina-checkout/personalization/PATINA-136-personalization-display.md) | Personalization details display (cart + checkout) | P1 |
| [PATINA-137](docs/features/patina-checkout/personalization/PATINA-137-non-returnable-warning.md) | Non-returnable warning and delivery window extension | P1 |

---

## 23. Inventory Resolution (NLA/XBO)

> **Why:** This is the core innovation. When items become unavailable during or after
> carting, the customer needs a guided resolution flow — not an abrupt error message.
> The flyout walks customers through each problem item, offering alternatives and
> preserving the sale.
>
> **See:** [BUSINESS-RULES.md §4](BUSINESS-RULES.md#4-inventory--availability),
> [USER-FLOWS.md Layer 5](USER-FLOWS.md#layer-5-inventory-resolution-flyout),
> [docs/features/nla-xbo-inventory/REQUIREMENTS.md](docs/features/nla-xbo-inventory/REQUIREMENTS.md),
> [docs/features/nla-xbo-inventory/UAT.md](docs/features/nla-xbo-inventory/UAT.md)

![NLA flyout with group summary and resolution options](../screenshots/flyout-nla-group.png)

![Animated NLA resolution flow](../screenshots/animated/flow-nla-resolution.gif)

*The full NLA resolution flow: flyout opens → group summary → item detail → alternatives → resolution → toast confirmation.*

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-INV-001 | Three availability states requiring resolution: NLA (no stock, no PO), Backorder (PO exists, delayed), Partial (reduced qty) | P0 | 🏢 |
| REQ-INV-002 | Flyout slides in from right, blocking checkout. Cannot be dismissed without resolving all items | P0 | — |
| REQ-INV-003 | Group summary screen: all NLA items listed, then partial, then backorder | P0 | — |
| REQ-INV-004 | Item detail screen: single item with alternatives carousel | P0 | — |
| REQ-INV-005 | NLA resolution options: Remove or Swap for alternative | P0 | 🏢 |
| REQ-INV-006 | Backorder resolution options: Keep with revised date, Swap, or Remove | P0 | 🏢 |
| REQ-INV-007 | Partial resolution options: Reserve available qty, Swap, or Remove | P0 | 🏢 |
| REQ-INV-008 | Bulk actions: "Remove All" and "Keep All" on group summary screens | P1 | — |
| REQ-INV-009 | Alternative product selection criteria: same category, in stock, same or earlier delivery | P0 | 🏢 |
| REQ-INV-010 | Alternatives displayed as carousel, stacked list, or grid | P1 | — |
| REQ-INV-011 | Toast confirmation after each resolution (auto-dismiss 5s) | P1 | — |
| REQ-INV-012 | Decisions queued and applied atomically on flyout close | P0 | — |
| REQ-INV-013 | Cart updates after flyout closes: items removed, swapped, or quantity adjusted | P0 | 🏢 |
| REQ-INV-014 | Inventory reservation: items in cart held for 20 minutes before release | P1 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-138](docs/features/patina-checkout/inventoryResolution/PATINA-138-flyout-container.md) | Flyout container: slide-in, blocking, non-dismissible | P0 |
| [PATINA-139](docs/features/patina-checkout/inventoryResolution/PATINA-139-availability-detection.md) | Availability state detection and grouping (NLA, backorder, partial) | P0 |
| [PATINA-140](docs/features/patina-checkout/inventoryResolution/PATINA-140-group-summary-screen.md) | Group summary screen | P0 |
| [PATINA-141](docs/features/patina-checkout/inventoryResolution/PATINA-141-item-detail-screen.md) | Item detail screen with alternatives | P0 |
| [PATINA-142](docs/features/patina-checkout/inventoryResolution/PATINA-142-resolution-actions.md) | Resolution actions (remove, swap, keep, reserve partial) | P0 |
| [PATINA-143](docs/features/patina-checkout/inventoryResolution/PATINA-143-alternative-recommendation.md) | Alternative product recommendation engine | P0 |
| [PATINA-144](docs/features/patina-checkout/inventoryResolution/PATINA-144-decision-queue.md) | Decision queue and atomic cart update | P0 |
| [PATINA-145](docs/features/patina-checkout/inventoryResolution/PATINA-145-toast-confirmation.md) | Toast confirmation system | P1 |
| [PATINA-146](docs/features/patina-checkout/inventoryResolution/PATINA-146-bulk-actions.md) | Bulk actions (Remove All, Keep All) | P1 |
| [PATINA-147](docs/features/patina-checkout/inventoryResolution/PATINA-147-inventory-reservation.md) | Inventory reservation (20-minute hold) | P1 |

---

## 24. Loyalty Program (Key Rewards)

> **Why:** Key Rewards drives repeat purchases and card adoption. Checkout must display
> correct earn rates, tier-appropriate messaging, and financing options based on the
> customer's loyalty tier and selected payment method.
>
> **See:** [BUSINESS-RULES.md §16](BUSINESS-RULES.md#16-key-rewards-loyalty-program)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-LOYALTY-001 | Three tiers: Gold (5% with Visa, 2% otherwise), Silver (2%), Non-member (0%) | P1 | 🏢 |
| REQ-LOYALTY-002 | Tier badge in payment section: Gold gradient, Silver gradient, or enrollment CTA | P2 | 🏢 |
| REQ-LOYALTY-003 | Sidebar promo tile: tier-aware messaging (thank-you, upgrade nudge, acquisition) | P2 | 🏢 |
| REQ-LOYALTY-004 | Silver enrollment: phone number opt-in at checkout (99% of enrollment happens at checkout) | P1 | 🏢 |
| REQ-LOYALTY-005 | Rewards earned in $10 increments, 30-day vesting period | P2 | 🏢 |
| REQ-LOYALTY-006 | First-time CBCC bonus: 10% total on first purchase (5% regular + 5% bonus) | P2 | 🏢 |
| REQ-LOYALTY-007 | Earn rate matrix: Gold+Visa=5%, Gold+other=2%, Silver=2%, Non-member=0% | P1 | 🏢 |
| REQ-LOYALTY-008 | US-only program (not available on Canadian sites) | P1 | 🏢 |
| REQ-LOYALTY-009 | Confirmation page: "You earned $X in Key Rewards" for Gold/Silver | P2 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-148](docs/features/patina-checkout/loyaltyProgram/PATINA-148-tier-detection-earn-rate.md) | Key Rewards tier detection and earn rate engine | P1 |
| [PATINA-149](docs/features/patina-checkout/loyaltyProgram/PATINA-149-tier-badge.md) | Payment section tier badge | P2 |
| [PATINA-150](docs/features/patina-checkout/loyaltyProgram/PATINA-150-sidebar-promo-tile.md) | Sidebar promo tile (tier-aware messaging) | P2 |
| [PATINA-151](docs/features/patina-checkout/loyaltyProgram/PATINA-151-silver-enrollment.md) | Silver enrollment flow (phone opt-in) | P1 |
| [PATINA-152](docs/features/patina-checkout/loyaltyProgram/PATINA-152-confirmation-rewards.md) | Confirmation page rewards summary | P2 |

---

## 25. Accessibility

> **Why:** WCAG 2.1 AA compliance is both a legal requirement and a moral imperative.
> Checkout must be fully operable by keyboard, comprehensible by screen readers, and
> comfortable for users with visual or motor impairments.
>
> **See:** [ACCESSIBILITY.md](../engineering/ACCESSIBILITY.md)

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-A11Y-001 | Skip-to-main-content link as first focusable element | P0 | 🏢 |
| REQ-A11Y-002 | Focus trap in all modals and flyouts (Tab/Shift+Tab cycling, focus restore on close) | P0 | 🏢 |
| REQ-A11Y-003 | Escape key closes all modals and flyouts | P0 | 🏢 |
| REQ-A11Y-004 | All modals: `role="dialog"`, `aria-modal="true"`, descriptive `aria-label` | P0 | 🏢 |
| REQ-A11Y-005 | `aria-label` on all icon-only buttons (close, cart, account, quantity controls) | P0 | 🏢 |
| REQ-A11Y-006 | `role="alert"` on error banners for screen reader announcement | P0 | 🏢 |
| REQ-A11Y-007 | `role="status"` + `aria-live="polite"` on toast notifications | P0 | 🏢 |
| REQ-A11Y-008 | `:focus-visible` outline on all interactive elements (2px blue, 2px offset) | P0 | 🏢 |
| REQ-A11Y-009 | `prefers-reduced-motion` kills all animations site-wide | P0 | 🏢 |
| REQ-A11Y-010 | Minimum 4.5:1 contrast ratio on all text (gray-500+ on white) | P0 | 🏢 |
| REQ-A11Y-011 | Semantic HTML: `<main>`, `<nav>`, `<header>`, `<footer>`, `<aside>`, `<form>` | P0 | 🏢 |
| REQ-A11Y-012 | All form fields: explicit `<label>` with matching `htmlFor`/`id` | P0 | 🏢 |
| REQ-A11Y-013 | `aria-expanded` on all accordion/collapsible toggle buttons | P1 | 🏢 |
| REQ-A11Y-014 | `aria-invalid` + `aria-describedby` on form fields in error state | P1 | 🏢 |
| REQ-A11Y-015 | `aria-required="true"` on all required form fields | P1 | 🏢 |
| REQ-A11Y-016 | No feature requires a mouse — all keyboard-operable | P0 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-153](docs/features/patina-checkout/accessibility/PATINA-153-focus-trap-hook.md) | Focus trap hook (reusable) | P0 |
| [PATINA-154](docs/features/patina-checkout/accessibility/PATINA-154-skip-link-landmarks.md) | Skip link + semantic landmarks | P0 |
| [PATINA-155](docs/features/patina-checkout/accessibility/PATINA-155-aria-modal-attributes.md) | ARIA modal attributes on all dialogs/flyouts | P0 |
| [PATINA-156](docs/features/patina-checkout/accessibility/PATINA-156-focus-visible-reduced-motion.md) | Focus-visible outline + reduced motion CSS | P0 |
| [PATINA-157](docs/features/patina-checkout/accessibility/PATINA-157-form-accessibility.md) | Form accessibility audit (labels, aria-invalid, aria-required) | P1 |
| [PATINA-158](docs/features/patina-checkout/accessibility/PATINA-158-live-region-audit.md) | Live region audit (role=alert, role=status, aria-live) | P0 |
| [PATINA-159](docs/features/patina-checkout/accessibility/PATINA-159-color-contrast-audit.md) | Color contrast audit and hardening pass | P0 |

---

## 26. Responsive & Mobile

> **Why:** A significant portion of WSI traffic is mobile. The checkout must render
> correctly and be fully functional at 375px+ viewport widths.

### Requirements

| ID | Requirement | Priority | Business Rule |
|----|------------|----------|---------------|
| REQ-MOBILE-001 | Single-column layout at mobile widths (375px+) | P0 | 🏢 |
| REQ-MOBILE-002 | Order summary moves below items on mobile | P0 | 🏢 |
| REQ-MOBILE-003 | Touch-friendly tap targets (minimum 44×44px) | P0 | 🏢 |
| REQ-MOBILE-004 | No horizontal overflow on any page at any viewport width | P0 | 🏢 |
| REQ-MOBILE-005 | Desktop-only chrome hidden on mobile (utility bar, primary nav) | P1 | 🏢 |
| REQ-MOBILE-006 | Tablet layout at 768px+ (adjusted spacing, selective stacking) | P1 | 🏢 |
| REQ-MOBILE-007 | Flyouts and modals overlay full viewport on mobile | P0 | 🏢 |

### JIRA Tickets

| Ticket | Title | Priority |
|--------|-------|----------|
| [PATINA-160](docs/features/patina-checkout/responsiveMobile/PATINA-160-mobile-cart-layout.md) | Mobile-responsive cart layout (single column, stacked summary) | P0 |
| [PATINA-161](docs/features/patina-checkout/responsiveMobile/PATINA-161-mobile-checkout-layout.md) | Mobile-responsive checkout layout | P0 |
| [PATINA-162](docs/features/patina-checkout/responsiveMobile/PATINA-162-mobile-confirmation-layout.md) | Mobile-responsive confirmation layout | P0 |
| [PATINA-163](docs/features/patina-checkout/responsiveMobile/PATINA-163-tablet-breakpoints.md) | Tablet breakpoint adjustments | P1 |
| [PATINA-164](docs/features/patina-checkout/responsiveMobile/PATINA-164-touch-target-audit.md) | Touch target audit (44×44px minimum) | P0 |

---

## Appendix A — JIRA Ticket Summary

### By Domain (Total: ~163 tickets)

| Domain | Tickets |
|--------|---------|
| Brand Architecture | 6 |
| Identity & Auth | 11 |
| Design System | 8 |
| Cart Operations | 11 |
| Cart Display & Grouping | 5 |
| Item Types & Special | 8 |
| Order Summary (Cart) | 6 |
| Save for Later | 3 |
| Empty Cart | 4 |
| Checkout Layout | 4 |
| Shipping Address | 6 |
| Payment Method | 9 |
| Delivery & Scheduling | 5 |
| Gift Options | 4 |
| Promo Codes & Gift Cards | 6 |
| Order Summary (Checkout) | 5 |
| Place Order | 6 |
| Confirmation Page | 7 |
| Pricing & Tax | 6 |
| Shipping Costs | 7 |
| Protection Plans | 5 |
| Personalization | 5 |
| Inventory Resolution | 10 |
| Loyalty (Key Rewards) | 5 |
| Accessibility | 7 |
| Responsive/Mobile | 5 |
| **Total** | **~163** |

---

## Appendix B — Priority Matrix

### P0 — Launch Blockers (~65 tickets)

These must be complete before any customer can check out. They represent the core
shopping cart → checkout → confirmation flow with basic pricing, tax, and payment.

**Key P0 items:**
- Cart state management (add, remove, quantity, totals)
- Delivery grouping and item row display
- Checkout layout with address + payment sections
- Pricing engine (discounts, tax, totals)
- Shipping rate calculation (parcel, WG, doorstep)
- Place Order flow with validation and confirmation page
- Guest checkout with inline forms
- Accessibility fundamentals (focus trap, ARIA, keyboard nav, contrast)
- Mobile-responsive layouts for all pages

### P1 — Must-Have for MVP (~60 tickets)

These differentiate the WSI checkout from a generic e-commerce experience. They can
ship shortly after launch but should not be deferred beyond the first quarter.

**Key P1 items:**
- Sign-in with address book and saved payments
- Protection plans, personalization, gift options
- BOPIS store picker
- Inventory resolution flyout (NLA/XBO)
- Key Rewards loyalty tier display
- Promo code application
- Gift card/reward certificate redemption
- Rush shipping selection
- CYODD calendar for perishables

### P2 — Important but Deferrable (~30 tickets)

These enhance the experience but are not required for a functional checkout.

**Key P2 items:**
- Multi-ship per item
- Split payment across 2 cards
- $750+ financing choice
- CBCC free shipping auto-detection
- Cart sharing (link + email)
- Post-purchase account creation
- Cross-sell recommendations
- A–Z address book navigation

### P3 — Nice-to-Have (~8 tickets)

Polish items that improve the experience but have minimal revenue impact.

---

## Appendix C — Dependency Map

```
BRAND THEMING ─────────────────────────────────────────────────────────┐
  ├── Site Chrome (nav, footer, masthead)                              │
  ├── Product Catalog (per-brand SKUs, images)                         │
  └── Feature Flags (BOPIS, WG, Gift Wrap, Monogram, Perishable)      │
                                                                       │
DESIGN SYSTEM ──────────────────────────────────────────────────── All UI
  ├── Tokens (buttons, cards, forms, typography, spacing)              │
  └── Brand color integration                                          │
                                                                       │
PRICING ENGINE ──────┬── Cart Totals                                   │
                     ├── Checkout Order Summary                        │
                     ├── Confirmation Page                             │
                     └── Protection Plan Pricing                       │
                                                                       │
SHIPPING ENGINE ─────┬── Cart Summary (estimated)                      │
                     ├── Checkout Summary (calculated)                 │
                     ├── Rush Shipping                                 │
                     └── ZIP Zone Mapping                              │
                                                                       │
AUTH / IDENTITY ─────┬── Guest vs Signed-In Layout                     │
                     ├── Address Book / Saved Payments                 │
                     ├── B2B Discount + Tax Exemption                  │
                     ├── Associate Discount                            │
                     ├── Key Rewards Tier                              │
                     └── Protection Plan Eligibility (B2B strip)       │
                                                                       │
CART OPERATIONS ─────┬── Item Management                               │
                     ├── Delivery Grouping ──── Checkout Display       │
                     ├── Order Summary ──────── Place Order            │
                     └── Save for Later                                │
                                                                       │
INVENTORY ───────────┬── NLA/XBO Detection                             │
                     ├── Flyout Resolution ──── Cart Update            │
                     └── Alternative Recommendations                   │
```

---

*This document is the "what" and "why." For implementation guidance, see
[DEV-GUIDE.md](../engineering/DEV-GUIDE.md). For business rules that inform these requirements, see
[BUSINESS-RULES.md](BUSINESS-RULES.md). For end-to-end user flows, see
[USER-FLOWS.md](USER-FLOWS.md).*
