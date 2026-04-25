# PATINA-021: Form Token Set


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-021 |
| **Title** | Form token set (inline inputs, labels, selects, spacing) |
| **Epic / Theme** | Design System |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Define form tokens for all input elements: text inputs, inline labels, select dropdowns,
and form spacing. These tokens ensure consistent form styling across address, payment,
promo code, and gift message forms.

### Source Requirements
- REQ-DS-001: DS token object for forms

## Acceptance Criteria

- [x] `DS.input.base` -- standard text input (full border)
- [x] `DS.input.small` -- smaller text input
- [x] `DS.input.label` / `DS.input.labelLarge` -- standard labels
- [x] `DS.input.inline` -- checkout inline input (mode-dependent style)
- [x] `DS.input.inlineLabel` -- label for inline inputs (Patina: uppercase micro-label)
- [x] `DS.input.inlineSelect` -- styled select dropdown (mode-dependent)
- [x] `DS.input.inlineSpacing` -- form section spacing (`space-y-5` for Patina, `space-y-4` otherwise)
- [x] `DS.input.inlineMaxWidth` -- form container max width (`max-w-md`)
- [x] Form tokens adapt to both production styling modes

## Mode-Specific Form Styling

| Mode | Input Style | Label Style |
|------|------------|-------------|
| Today | Full border box (`border border-gray-300`) | Standard (`text-xs font-medium text-gray-700`) |
| Patina | Bottom-border underline (`border-0 border-b border-gray-400`) | Uppercase micro-label (`text-[11px] uppercase tracking-wider`) |

## Dark Mode Behavior

- All inputs get dark backgrounds (`#1e1b18`), dark borders (`#3a3533`), and light text (`#f5f0eb`) via DARK_MODE_CSS cascade
- Inline inputs: transparent bg with bottom border (Patina underline preserved)
- Inline labels: same uppercase micro-label style, lighter color (via CSS cascade)
- Placeholders shift to muted warm gray (`#7a726b`)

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

