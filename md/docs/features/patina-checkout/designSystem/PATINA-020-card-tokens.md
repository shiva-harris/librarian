# PATINA-020: Card Token Set


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-020 |
| **Title** | Card token set (base, summary, section, modal containers) |
| **Epic / Theme** | Design System |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Define card tokens for content containers: base cards, order summary cards, section cards,
and modal container panels. Each adapts to the active styling mode and dark mode.

### Source Requirements
- REQ-DS-001: DS token object for cards

## Acceptance Criteria

- [x] `DS.card.base` -- standard content card
- [x] `DS.card.summary` -- order summary sidebar card (sticky)
- [x] `DS.card.summaryInner` -- inner summary content area (no sticky)
- [x] `DS.card.section` -- checkout section wrapper (same as base but semantically distinct)
- [x] Cards are flat in Today, warm (`p-7`) in Patina
- [x] Modal containers: `DS.modal.overlay`, `DS.modal.container`, `DS.modal.header`, `DS.modal.flyoutHeader`, `DS.modal.flyoutContainer`
- [x] All tokens adapt to dark mode with warm charcoal surfaces

## Dark Mode Card Behavior

| Token | Light Mode | Dark Mode |
|-------|-----------|-----------|
| `card.base` | `bg-white border border-gray-200 p-7` | `border p-7` (bg/border via inline or CSS cascade) |
| `card.summary` | `bg-gray-50 border shadow-sm p-7 sticky` | `bg-[#242120] border-[#3a3533] shadow-sm p-7 sticky` |
| `modal.overlay` | `bg-black/50` | `bg-black/70` (darker for emphasis) |
| `modal.container` | `bg-white` | `bg-[#1e1b18] border border-[#3a3533]` |
| `modal.flyoutContainer` | `bg-white shadow-2xl` | `bg-[#1e1b18] border-l border-[#3a3533]` |

## Dependencies

- [PATINA-018](../designSystem/PATINA-018-ds-token-architecture.md) -- DS token architecture

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `stylingMode` | string | `currentDesign` | Current Design: production checkout as it exists today. Trendy: rounded corners + shadows. Patina: flat but warm, polished, and spacious. Atelier patinas (in the Atelier section): Galleria and 37 others. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

| Key | Section |
|-----|--------|
| `summary.heading` | summary |
| `summary.subtotal` | summary |
| `summary.shipping` | summary |
| `summary.tax` | summary |
| `summary.total` | summary |
| `summary.promoPlaceholder` | summary |
| `summary.promoLabel` | summary |
| `summary.checkoutCta` | summary |
| `summary.freeShipping` | summary |
| `summary.regularPrice` | summary |
| `summary.yourSavings` | summary |
| `summary.shippingProcessing` | summary |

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

