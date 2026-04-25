# PATINA-024: Two-Mode Production Styling


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-024 |
| **Title** | Two-mode production styling engine (Today, Patina) |
| **Epic / Theme** | Design System |
| **Priority** | P1 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Implement two distinct production styling modes that restyle the entire checkout experience:

| Mode | Look | Corners | Shadows | Spacing | Padding |
|------|------|---------|---------|---------|---------|
| Today | Flat, crisp | Sharp (none) | None | Normal (`space-y-6`) | `p-6` |
| Patina | Warm, polished | Sharp (none) | Soft (`shadow-sm`) | Generous (`space-y-8`) | `p-7` |

Neither production mode uses rounded corners. Patina and Today always have sharp edges.

### Source Requirements
- REQ-DS-002: Two production styling modes
- REQ-DS-007: No rounded corners in Today or Patina modes

## Acceptance Criteria

- [x] Setting `stylingMode` switches between `'currentDesign'` and `'patina'`
- [x] Today: flat appearance, no shadows, sharp corners, normal spacing
- [x] Patina: sharp corners, soft shadows on summary panels, generous spacing (`space-y-8`), warm dividers (`border-gray-100`), `font-light` headings
- [x] Mode switch applies instantly without page reload
- [x] All components respond correctly to mode changes via DS tokens
- [x] No rounded corners leak into Today or Patina modes
- [x] Dark mode is exclusive to Patina mode (`DS.isDark` is false for other modes regardless of `darkMode` setting)

## Patina-Specific Tokens

| Token | Value | Purpose |
|-------|-------|---------|
| `DS.patina.divider` | `border-gray-100` (light), `border-[#3a3533]` (dark) | Softer divider lines |
| `DS.patina.summaryBg` | `bg-gray-50` | Warm tint on summary panels |
| `DS.patina.cardHeading` | `text-xl font-light` | Designer-quality heading weight |
| `DS.patina.headerPadding` | `py-6` | More breathing room in headers |
| `DS.patina.columnGap` | `gap-10` | Wider gap between content and sidebar |
| `DS.patina.summaryAccent` | `true` | Thin brand-color top border on summary |
| `DS.patina.summarySpacing` | `space-y-4` | Roomier line items in summary |

## Dependencies

- [PATINA-018](../designSystem/PATINA-018-ds-token-architecture.md) -- DS token architecture

## Design Notes

- Patina is the "designer" mode: warm and polished but never soft (no rounded corners)
- Today is utilitarian and clean (matches production checkout as-is)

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

