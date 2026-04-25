# PATINA-023: Brand Color Integration with Luminance-Based Text


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-023 |
| **Title** | Brand color integration with luminance-based text color |
| **Epic / Theme** | Design System |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Integrate brand colors into all UI elements (buttons, headers, accent bars) with automatic
text color detection. When text appears on a brand-colored background, the system must
calculate luminance and choose white or dark text for sufficient contrast. Green is
prohibited in all site-facing UI.

### Dual Color System

Brands now have two color properties:
- `primaryColor` / `uiColor`: Used for chrome elements (headers, accent bars, flyout title bars)
- `ctaColor`: Used for CTA buttons (Checkout, Place Order, Continue). Falls back to `primaryColor` if not set.

Only PB (`#990000` crimson) and WS (`#af1a31` red) define explicit `ctaColor` overrides.

### Source Requirements
- REQ-DS-004: Brand color integration
- REQ-DS-005: Text color auto-detection based on luminance
- REQ-DS-006: No green in site-facing UI

## Acceptance Criteria

- [x] Buttons, headers, and accent elements use `brand.uiColor` or `brand.ctaColor` as appropriate
- [x] Luminance calculation determines white vs dark text on brand backgrounds
- [x] 4.5:1 minimum contrast ratio maintained on all brand-colored surfaces
- [x] No green (`green-*`, `emerald-*`, `lime-*`, `teal-*`) in any site-facing UI
- [x] All 9 brand colors produce readable text with auto-detection
- [x] Luminance function is reusable across components (in `formatting.js`)

## Dark Mode Adaptation

In dark mode, brand colors that would disappear on dark backgrounds are replaced with warm
complementary tones via `getDarkBrandColor(brandId)`:
- `DS.darkColors.brandUi` -- adapted UI color for dark surfaces
- `DS.darkColors.brandCta` -- adapted CTA color for dark surfaces
- Components check `DS.isDark` and swap to dark brand colors for inline styles

Example: PB's `#000000` black becomes `#d4c4a8` parchment for UI and `#cc4444` lifted
crimson for CTAs. MG's deep purple `#2C1654` becomes `#a78bca` wisteria for UI and
`#6b3fa0` amethyst for CTAs (white text at ~5.5:1 contrast).

## Dependencies

- [PATINA-001](../brandArchitecture/PATINA-001-brand-theming-engine.md) -- Brand theming engine
- [PATINA-018](../designSystem/PATINA-018-ds-token-architecture.md) -- DS token architecture

## Design Notes

- Use sky/blue for informational, amber for promotional, warm neutrals for success
- Green exception: only allowed in Control Panel "Build a Cart" button (dev tool, not site UI)
- CTA color separation allows brand chrome (headers) to differ from action buttons (e.g., PB black chrome + crimson buttons)

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `checkout.heading` | checkout |
| `checkout.placeOrder` | checkout |
| `checkout.shippingHeading` | checkout |
| `checkout.paymentHeading` | checkout |
| `checkout.giftHeading` | checkout |
| `checkout.smsHeading` | checkout |
| `checkout.reviewHeading` | checkout |
| `checkout.legalPrefix` | checkout |
| `checkout.orderProtected` | checkout |
| `checkout.errorServerTitle` | checkout |
| `checkout.errorServerMessage` | checkout |
| `checkout.errorDeclineTitle` | checkout |

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- `DS.isDark` boolean gates all dark mode styling. When true, populates `DS.dark` (raw hex palette) and `DS.darkColors` (flattened values including adapted brand colors).
- `DARK_PALETTE` remaps Tailwind grays to warm charcoal: page canvas #1a1714, card surfaces #242120, elevated #2e2a27, primary text #f5f0eb, borders #3a3533.
- `getDarkBrandColor()` calculates `ctaText` color (white or dark) based on CTA background luminance to ensure WCAG AA 4.5:1 minimum.
- Global `.patina-dark` CSS class handles Tailwind utility remapping (`bg-white` → #242120, `text-gray-900` → #f5f0eb, etc.).

## Mobile Notes

- DS tokens are viewport-agnostic — responsive behavior is handled by `useMobileLayout()` context and `@container` CSS queries.
- `fontScale` (e.g., MG at 1.22×) is NOT applied on mobile preview to prevent 375px overflow.
- `@container (max-width: 767px)` queries fire for both Device Preview frames and real mobile browsers.
- createDS() has no mobile-specific logic — styling modes are orthogonal to viewport width.

