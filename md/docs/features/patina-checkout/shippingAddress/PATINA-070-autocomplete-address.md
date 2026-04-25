# PATINA-070: Autocomplete Address Entry


> Created: 2026-03-15 | Last updated: 2026-03-29 | v1.0.7.5

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-070 |
| **Title** | Autocomplete address entry mode |
| **Epic / Theme** | Shipping Address |
| **Priority** | P2 |
| **Status** | Partial — UI shell implemented, no real geocoding |
| **Story Points** | _To be estimated by engineering_ |

## Description

Search-bar style address entry that shows a search field first, then expands to the
full address form on focus/interaction.

### Source Requirements
- REQ-ADDR-007: Autocomplete address entry mode (search bar to full form)

## Acceptance Criteria

- [x] Single search input with MapPin and Search icons
- [x] Clicking/focusing search field expands to full address form
- [x] "Search for a different address" link collapses back to search mode
- [x] Controlled by `addressEntryMode` setting ('inline'|'autocomplete')
- [ ] Address suggestions from geocoding/address service — **not implemented** (simulated; no API)
- [ ] Selection populates all address fields — **not implemented** (no real autocomplete API)

## Dark Mode

- Inherits DS form token adaptation via `DS.input.inline`.

## Font Scale

- Uses `rem` — scales with `brand.fontScale`.

## Dependencies

- [PATINA-067](../shippingAddress/PATINA-067-inline-address-form.md) — Inline address form

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `addressEntryMode` | string | `inline` | How the guest checkout address form works: Inline (full form fields) or Autocomplete (search field that expands to editable form). |
| `darkMode` | boolean | `false` | Dark mode for Patina and Galleria. Patina uses warm charcoal; Galleria uses cool near-black. Brand colors adapt for WCAG contrast. |

## Copy Keys

No copy keys — uses default English text.

## Screen IDs

See docs/reference/SCREEN-IDS.md for navigation.

## Screenshots

See `docs/features/patina-checkout/screenshots/` for captured screenshots.
Run `node docs/tools/batch-screenshots.cjs --feature patina-checkout` to regenerate.

## Dark Mode Notes

- FloatingInput component uses `isDark` param to style borders and backgrounds: `isDark ? '#1e1b18' : 'white'`.
- Input fields get dark styling via CSS: `background-color: #1e1b18`, `border-color: #3a3533`, `color: #f5f0eb`.
- Placeholder text maps to warm muted tone: `.patina-dark input::placeholder { color: #7a726b }`.
- Error states use `isDark` conditional: amber borders (#d97706) in dark mode vs red (#dc2626) in light mode.

## Mobile Notes

- Address form stacks all fields vertically on mobile; desktop uses multi-column grid layout.
- City / State / ZIP row (normally `flex-[3]` / `flex-[3]` / `flex-[2]` side-by-side on desktop) stacks to full-width on mobile.
- Input field padding reduces from `p-4` (desktop) to `p-3` (mobile) for space efficiency.
- Address book modal renders full-screen on mobile with sheet-up animation; centered overlay on desktop.

## Technical Notes

- Implemented within `InlineAddressForm.jsx` via `mode='autocomplete'` prop
- `expanded` state controls whether search-only or full form is shown
- Search field uses Lucide `Search` + `MapPin` icons
