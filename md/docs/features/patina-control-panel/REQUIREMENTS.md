# Patina Control Panel — Requirements

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.9

## Overview

The Control Panel is the 92-setting sidebar that makes Patina a decision environment
instead of a static prototype. Two modes — Dev (full settings) and Demo (stakeholder
presentations) — let developers explore every checkout permutation and presenters run
clean A/B comparisons without touching code. Sections show and hide based on the
current page, so the panel surfaces only what's relevant. Colloquially called the
"Admin Tool" by the team.

Accessed via a draggable FAB in the bottom-right corner, rendered in the active
brand's `uiColor`. The panel organizes settings into priority-ordered accordion
sections with brand-colored headers, sub-dividers for dense groups, and conditional
parent/child gating so advanced options stay hidden until their parent feature is enabled.

## User Story

As a presenter or developer demoing checkout designs, I want a single sidebar tool
that lets me switch brands, styling modes, feature toggles, and cart scenarios in
real time, so I can show stakeholders exactly how each decision affects the experience
without reloading or editing code.

## JIRA Tickets

| Ticket | Summary | Status |
|--------|---------|--------|
| PATINA-CP-001 | Control Panel framework — FAB, sidebar, accordion | Done |
| PATINA-CP-002 | Page-aware section visibility & auto-open | Done |
| PATINA-CP-003 | Gifting section consolidation (5 sections to 1) | Done |
| PATINA-CP-004 | Checkout Flow section merge (3 sections to 1) | Done |
| PATINA-CP-005 | NLA section sub-dividers | Done |
| PATINA-CP-006 | Section priority reordering | Done |
| PATINA-CP-007 | Feature documentation suite | Done |

## Requirements

### CP-001: Panel Framework

- Draggable FAB toggle positioned bottom-right, rendered in the brand's `uiColor`
- Sidebar panel slides in from the right edge of the viewport
- Brand-colored section headers when expanded (fill with `brandColor`, auto-contrast text via `getTextColor()`)
- Single-expand accordion — opening one section closes the previously open section
- Panel width fixed, does not resize with viewport

### CP-002: Dev Mode

- Full 92-setting panel organized into page-aware accordion sections
- Five control types: SwitchRow (binary on/off), ToggleRow (2-4 mutually exclusive options), SliderRow (numeric range), TextRow (free text input), multi-select pills (non-exclusive options)
- Every setting has a tooltip powered by its `CONFIG_META` description
- Settings changes take effect immediately — no "Apply" step

### CP-003: Demo Mode

- Simplified interface designed for stakeholder presentations
- Scenario cards (NLA, Backorder, Partial, Worst Case) with plain-language descriptions of what each scenario demonstrates
- "Begin" trigger button loads the scenario and opens the flyout
- "Reset & Try Again" clears the flyout state for a fresh run
- 4 key settings exposed for live A/B comparisons during the demo
- Hidden NLA Controls panel toggled via Ctrl+Shift+E for advanced demo tuning
- Demo Mode is only active on the checkout page — other pages show Dev Mode

### CP-004: Page-Aware Section Visibility

Sections show and hide based on `currentPage` so the panel never shows irrelevant controls:

| Page | Visible Sections |
|------|-----------------|
| Cart | Cart Display, Cart Features, Gifting |
| Checkout | Checkout Flow, Gifting, NLA/XBO Flyout, Error Simulation |
| Furniture Checkout | Furniture Checkout, NLA/XBO Flyout, Error Simulation |
| Confirmation | Confirmation |
| All pages | Your Cart, Patina View Modes |

The first relevant section auto-opens when navigating to a new page.

### CP-005: Section Organization

- Sections ordered by demo importance — the settings a presenter reaches for first appear at the top
- Domain-grouped: all gift settings together, all checkout flow settings together, all NLA settings together
- SubLabel dividers provide internal grouping within dense sections (see CP-006)
- Flat accordion only — no section nesting, no collapsible sub-sections

### CP-006: Sub-Dividers

- Lightweight `SubLabel` component: uppercase text, `tracking-wider`, `stone-400` color
- Used in Checkout Flow: Checkout Options, Paying, Shipping, Addresses
- Used in Gifting: Gift Options, Registry, Gift Giver Persona
- Used in NLA/XBO: Layout, Interaction, Onboarding
- No borders, no boxes — typographic hierarchy only, consistent with the flat design language

### CP-007: Conditional Settings

Parent/child gating hides advanced options until their parent feature is enabled:

| Parent | Children |
|--------|----------|
| Holiday Mode | Banner Style, Preview Holiday, Holiday, Deadline |
| Sale Mode | Discount, Event Name, Promo Code, Description |
| Donation Widget | Placement |
| Gift Card Widget | Placement |

- Child settings render indented with a left border to indicate dependency
- Context-aware hiding beyond parent/child: B2B settings hidden without a B2B account loaded, Financing hidden when cart total is below $750, Registry settings hidden without registry items in the cart

### CP-008: Brand-Aware Styling

- FAB background uses the active brand's `uiColor`
- Expanded section headers fill with `brandColor`, text auto-contrasts via `getTextColor()` (light text on dark brands, dark text on light brands)
- Toggle active states use `brandColor` as the accent
- All 8 active brands supported (PB, WS, WE, PBK, PBT, MG, RJ, GR)
- Brand switching in the panel immediately updates the FAB, headers, and toggle colors

### CP-009: Gifting Consolidation

- All gift-related settings live in a single "Gifting" section
- Visible on cart and checkout pages
- Three sub-groups via SubLabel dividers: Gift Options, Registry, Gift Giver Persona
- Consolidated from 5 former sections (Cart Display, Cart Features, Payment & Delivery, Address & Payment Modals, Gift Giver Experience) — eliminated scattered gift toggles that forced presenters to hunt across multiple sections

### CP-010: Config Export/Import

- Export: downloads the current settings, brand, and cart state as a JSON file
- Import: loads a JSON file and restores the full application state
- Round-trip preserves all 92 settings, brand selection, and cart contents
- Useful for saving demo configurations and sharing setups between team members

### CP-011: Shareable URL

- "Copy Link" encodes all non-default state into URL query parameters
- Loading a Patina URL with query parameters restores brand, settings, page, and cart
- Only non-default values are encoded — default state produces a clean URL
- Reference: CONTROL-PANEL.md for the full 92-setting parameter table

### CP-012: Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+Shift+D | Toggle Dev Tools visibility |
| Ctrl+Shift+E | Toggle NLA Controls (Demo Mode only) |
| Ctrl+Shift+M | Toggle Dark Mode (Patina / Galleria / Atelier) |
| Ctrl+Shift+A | Toggle Analytics Panel |
| Ctrl+Shift+L | Toggle Atelier section |
| Ctrl+Shift+` | Toggle Master's Bench section |

All shortcuts are global — they work regardless of focus state or which panel is open.

### CP-013: Settings Framework

- Five control types cover all setting shapes: SwitchRow (binary), ToggleRow (2-4 options), SliderRow (range), TextRow (free text), multi-select pills (non-exclusive multi-choice)
- `CONFIG_META` array in `configSchema.js` stores label, default, options, section assignment, and description for each setting
- `DEFAULT_SETTINGS` in `App.jsx` defines all 88 defaults as a flat object
- Settings state lives in `App.jsx`, passed to components via props and `onSettingChange` callback
- No external state library — plain React `useState` with prop drilling

### CP-014: Dark Mode Interaction

- The Control Panel itself stays light regardless of dark mode — readability of dense settings panels requires a light surface
- Dark mode is toggled via Ctrl+Shift+M, not via a panel setting
- 9 isDarkFirst patinas (Neon, Nice City, Shadows, Mainframe, Wasteland, Gotham, Cast Iron, Tarnished, TR-808) are always dark — the dark mode toggle is irrelevant for those

### CP-015: Session Persistence

- All settings persist in `localStorage` across page refreshes and browser restarts
- "Reset Session" clears all `localStorage` keys and reloads the page with `DEFAULT_SETTINGS`
- Cart state also persists in `localStorage`, independent of settings persistence
- URL parameters override `localStorage` on load — a shared link always wins over saved state

## Source Files

| File | Role |
|------|------|
| `src/components/controls/ControlPanel.jsx` | Core component — all sections, settings, FAB, accordion logic |
| `src/App.jsx` | `DEFAULT_SETTINGS`, settings state, `onSettingChange`, `activeSection` |
| `src/utils/configSchema.js` | `CONFIG_META` array for settings serialization and export |
| `src/utils/urlParams.js` | URL deep linking: parse query params and build shareable URLs |

## Cross-References

- **Settings reference:** [CONTROL-PANEL.md](../../../CONTROL-PANEL.md) — the full 92-setting
  table with defaults, options, and descriptions for every toggle, radio, and slider.
- **Architecture:** [ARCHITECTURE.md](../../engineering/ARCHITECTURE.md) — how settings state
  flows from App.jsx through props to every component that reads configuration.
- **Design System:** [ds.js](../../../src/utils/ds.js) — `createDS()` powers the styling modes
  that the Control Panel switches between. The panel is the primary consumer of mode selection.
- **User Guide:** [USER-GUIDE.md](../../../USER-GUIDE.md) — end-user documentation for the
  Control Panel's features and workflows.
