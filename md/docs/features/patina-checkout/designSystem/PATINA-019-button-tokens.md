# PATINA-019: Button Token Set


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-019 |
| **Title** | Button token set (primary, secondary, outlined, dark, flyout) |
| **Epic / Theme** | Design System |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Define button tokens for all button variants: primary (brand-colored), secondary, outlined,
dark, and flyout. Each variant must adapt to the active styling mode, brand color, and dark mode.

### Source Requirements
- REQ-DS-001: DS token object produces consistent Tailwind class strings for buttons

## Acceptance Criteria

- [x] `DS.button.primary(fullWidth)` returns primary button classes (accepts optional `fullWidth` bool, default true)
- [x] `DS.button.secondary(flex)` returns secondary variant classes (accepts optional `flex` bool)
- [x] `DS.button.outlined()` returns bordered, transparent-bg button classes
- [x] `DS.button.dark()` returns dark/inverted button classes (inverts in dark mode: dark bg becomes light)
- [x] `DS.button.flyout(flex)` returns flyout-specific button classes
- [x] All variants adapt to Today (sharp) and Patina (sharp + `tracking-wide`)
- [x] Button tokens include hover and transition states
- [x] Dark mode: secondary buttons use dark border/text styling; dark buttons invert to light bg; outlined buttons use dark border

## Dark Mode Behavior

| Token | Light Mode | Dark Mode |
|-------|-----------|-----------|
| `primary()` | Brand bg, white text | Same (brand colors adapted elsewhere via ctaColor) |
| `secondary()` | White bg, gray border | Transparent bg, color set via inline style |
| `dark()` | Dark bg, white text | Light bg (`bg-gray-100`), dark text |
| `outlined()` | Gray border, gray text | Border/text set via inline style |

## Dependencies

- [PATINA-018](../designSystem/PATINA-018-ds-token-architecture.md) -- DS token architecture

## Design Notes

- Primary buttons use brand `ctaColor` (or `uiColor`) as background via inline style
- Text color on primary buttons auto-adjusts based on luminance
- Patina mode adds `tracking-wide` to primary buttons for refined letterSpacing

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

