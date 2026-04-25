# PATINA-018: Design System Token Architecture


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-018 |
| **Title** | Design System token architecture (`createDS()`) |
| **Epic / Theme** | Design System |
| **Priority** | P0 |
| **Status** | Implemented (v0.9.99.38) |

## Description

Build the core Design System token generator: `createDS(mode, opts)` returns an object of
Tailwind class strings organized by category (buttons, cards, forms, typography, spacing,
modals, page, patina). All components consume these tokens instead of hardcoded Tailwind classes.

### Source Requirements
- REQ-DS-001: DS token object produces consistent Tailwind class strings
- REQ-DS-003: All components consume DS tokens instead of hardcoded Tailwind classes

## Acceptance Criteria

- [x] `createDS(mode, opts)` accepts `'currentDesign'` or `'patina'` (plus Atelier mode strings) and returns token object
- [x] Token categories: `button`, `card`, `modal`, `input`, `text`, `spacing`, `page`, `patina`
- [x] Mode booleans exposed: `DS.isCurrentDesign`, `DS.isPatina`
- [x] Dark mode boolean: `DS.isDark` (true only when mode is `'patina'` AND `opts.darkMode` is true)
- [x] Raw dark palette: `DS.dark` object with hex values for inline styles (only populated when isDark)
- [x] Dark color tokens: `DS.darkColors` with `pageBg`, `surfaceBg`, `elevatedBg`, `inputBg`, `border`, `borderSubtle`, `textPrimary`, `textSecondary`, `textMuted`, `textFaint`, `salePrice`, `link`, `brandUi`, `brandCta`
- [x] Patina extras: `DS.patina.divider`, `.summaryBg`, `.cardHeading`, `.headerPadding`, `.columnGap`, `.summaryAccent`, `.summarySpacing`
- [x] Token object is memoized via `useMemo` in App.jsx based on `stylingMode`, `darkMode`, and `brandId`
- [x] All components receive DS as a prop and use tokens for styling

## Dependencies

- None (foundational)

## Design Notes

- DS is passed as a prop, not via context (keeps dependency explicit)
- Tokens return class strings, not individual CSS properties
- Dark mode is exclusive to Patina mode -- ignored when mode is `currentDesign`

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

## Technical Notes

- Implementation in `src/utils/ds.js`
- `createDS` signature: `createDS(mode, { darkMode, brandId })`
- `getDarkBrandColor(brandId)` exported for components needing dark brand colors outside DS
- Memoized in App.jsx: `useMemo(() => createDS(settings.stylingMode, { darkMode: settings.darkMode, brandId }), [settings.stylingMode, settings.darkMode, brandId])`
- Dark mode CSS is runtime-injected via `DARK_MODE_CSS` string constant in App.jsx, applied as a `<style>` tag inside `.patina-dark` wrapper divs
