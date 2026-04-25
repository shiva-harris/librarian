# PATINA-022: Typography Token Set


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-022 |
| **Title** | Typography token set (heading, subheading, body, label) |
| **Epic / Theme** | Design System |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Define typography tokens for all text levels: headings, subheadings, body text, small text,
and labels. Typography adapts to the active styling mode, brand font family, and dark mode.

### Source Requirements
- REQ-DS-001: DS token object for typography

## Acceptance Criteria

- [x] `DS.text.heading` -- page and section headings
- [x] `DS.text.subheading` -- subsection headings
- [x] `DS.text.body` / `DS.text.bodyMedium` -- standard body text (bodyMedium includes `mb-4`)
- [x] `DS.text.small` -- fine print, helper text
- [x] `DS.text.label` / `DS.text.labelMedium` -- form labels and metadata
- [x] Typography tokens work with any brand's font family
- [x] Patina mode uses `font-medium` (lighter) headings vs `font-semibold` in Today
- [x] Patina mode uses warmer gray text colors (`text-gray-500`, `text-gray-600`)

## Font Scale

Brand-level font scaling is handled via `brand.fontScale` applied to the `<html>` root element.
Currently only Mark & Graham uses this (`fontScale: 1.22`). Because all Tailwind text utilities
use `rem` (relative to `<html>`), the scale propagates to all typography tokens automatically.
No fixed pixel font sizes are allowed in the codebase.

## Dark Mode Typography

| Token | Light Mode | Dark Mode |
|-------|-----------|-----------|
| `heading` | `text-xl font-medium tracking-tight` | Same classes (color via CSS cascade: `#f5f0eb`) |
| `subheading` | `font-medium mb-4 text-gray-600` | `font-medium mb-4` (color via cascade) |
| `body` | `text-sm text-gray-500 leading-relaxed` | `text-sm leading-relaxed` (color via cascade: `#b8b0a8`) |
| `small` | `text-xs text-gray-600` | `text-xs` (color via cascade) |

Dark mode text colors (from DARK_MODE_CSS cascade):
- `text-gray-900`/`text-gray-800`/`text-black` become `#f5f0eb` (primary)
- `text-gray-700` becomes `#ddd7d1`
- `text-gray-600` becomes `#cec7c0`
- `text-gray-500` becomes `#b8b0a8`
- `text-gray-400` becomes `#a09890`

## Price Display Convention

Checkout line items use a specific typography hierarchy:
- Line total: `text-lg font-bold` (dominant, scales with fontScale via rem)
- Unit price: `text-sm font-medium` (secondary)
- "each" label shown for qty > 1

## Dependencies

- [PATINA-018](../designSystem/PATINA-018-ds-token-architecture.md) -- DS token architecture

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `stylingMode` | string | `currentDesign` | Current Design: production checkout as it exists today. Trendy: rounded corners + shadows. Patina: flat but warm, polished, and spacious. Atelier patinas (in the Atelier section): Galleria and 37 others. |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

No copy keys — uses default English text.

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

