# PATINA-059: Empty Cart Layout


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-059 |
| **Title** | Empty cart layout with messaging and CTAs |
| **Epic / Theme** | Empty Cart Experience |
| **Status** | **Done** — implemented in `CartPage.jsx` (empty cart branch) |
| **Priority** | P0 |
| **Story Points** | _To be estimated by engineering_ |

## Description

Empty cart page with messaging, "Start Shopping" CTA, sign-in banner, category grid,
product carousels, and Save for Later section. Wrapped in `SiteChrome` for full page chrome.

### Source Requirements
- REQ-EMPTY-001: Empty cart messaging with "Start Shopping" CTA
- REQ-EMPTY-002: Sign-in banner
- REQ-EMPTY-006: Saved for Later section visible

## Acceptance Criteria

- [x] "Your cart is empty" message with "Start Shopping" CTA
- [x] Sign-in banner: `SignInBanner` component with sign-in / create account options
- [x] Save for Later section visible below empty cart message (when SFL items exist)
- [x] Category grid: `CategoryGrid` component with brand-specific categories
- [x] Product carousels: "Recently Viewed" and "Recommendations" sections via `ProductCarousel`
- [x] Brand-appropriate styling and messaging
- [x] Two-column layout on desktop, single-column on mobile

## Dependencies

- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) — Brand theming

## Dark Mode / Font Scale

- Empty cart page inherits dark mode from `.patina-dark` wrapper on SiteChrome
- Font sizes use relative units — fontScale on `<html>` root applies automatically

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `savedForLaterDisplay` | string | `rows` | How saved-for-later items render on the empty cart page: Rows (full listing) or Cards (horizontal carousel). |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `modal.signin.heading` | modal |
| `modal.signin.createAccount` | modal |
| `modal.signin.continueGuest` | modal |
| `modal.signin.forgotPassword` | modal |
| `cart.heading` | cart |
| `cart.emptyMessage` | cart |
| `cart.startShopping` | cart |
| `cart.trackOrder` | cart |
| `cart.continueShopping` | cart |
| `cart.trendingHeading` | cart |
| `cart.recentlyViewedHeading` | cart |
| `signIn.linkText` | signIn |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-EMPTY` | Empty cart landing page (no items) |

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- Empty cart page background inherits from SiteChrome: `isDark ? darkColors.pageBg : '#ffffff'`.
- Category grid cards use `isDark` conditional for backgrounds (#242120) and text colors (#f5f0eb).
- Product carousel adapts via ProductCarousel component which checks `DS.isDark` for card backgrounds and text.
- "Continue Shopping" CTA uses `adaptedCtaColor` from `getDarkBrandColor()` for dark mode button visibility.

## Mobile Notes

- Category grid switches from multi-column to single-column on mobile: `grid-template-columns: 1fr !important`.
- Product carousel images constrain to ~150–200px height on mobile vs 250px desktop.
- Horizontal scroll on carousels managed with `overflow-x: hidden` and `.hide-scrollbar` for clean mobile experience.
- "Continue Shopping" CTA button goes full-width on mobile.

