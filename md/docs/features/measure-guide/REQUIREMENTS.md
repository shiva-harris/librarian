# Make Sure It Fits — Requirements

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.7

## Overview

A product-specific measurement guide that opens from cart item rows for furniture,
rugs, lighting, and other large-format items. Helps customers verify their space
can accommodate the item before committing to a high-value purchase — reducing
returns, delivery failures, and post-purchase regret.

Called "Make Sure It Fits" in Polished mode, "Measure Guide" in Today mode.
Renders as either a right-panel flyout or a centered popup modal depending on
the `modalDisplay` setting.

## User Story

As a customer buying furniture or a large item, I want to see a product-specific
measurement checklist before checkout, so I can confirm the item will fit in my
space and through my doorways before a White Glove delivery is scheduled.

## JIRA Tickets

| Ticket | Summary | Status |
|--------|---------|--------|
| PATINA-MG-001 | Measure Guide flyout — initial implementation | Done |
| PATINA-MG-002 | Product image + oversized item badge | Done |
| PATINA-MG-003 | Expand coverage to all WG and furniture-eligible items | Done |
| PATINA-MG-004 | Dark mode support | Done |
| PATINA-MG-005 | Atelier patina tone integration | Done |
| PATINA-MG-006 | Mobile viewport support | Verify |

## Requirements

### MG-001: Control Panel Toggle

- Setting: `measureGuide` (boolean, default `true`)
- When enabled, "Make Sure It Fits" / "Measure Guide" links appear on eligible cart items
- When disabled, no measurement links appear anywhere
- Located in Control Panel → Furniture Checkout

### MG-002: Eligible Item Types

Measurement guides are available for 12 product categories:

| Category | Item Type ID | Delivery | Guide Title |
|----------|-------------|----------|-------------|
| Furniture | `sofa` | WG only | Will Your Sofa Fit? |
| Furniture | `diningTable` | WG only | Will Your Table Fit the Room? |
| Furniture | `bedFrame` | WG only | Will Your Bed Fit? |
| Furniture | `dresser` | WG only | Will Your Dresser Fit? |
| Furniture | `accentChair` | WG or Doorstep | Will Your Chair Fit the Space? |
| Furniture | `bookcase` | WG or Doorstep | Will Your Bookcase Fit? |
| Furniture | `desk` | WG or Doorstep | Will Your Desk Fit Your Workspace? |
| Furniture | `deskChair` | WG or Doorstep | Will Your Chair Fit Your Desk? |
| Furniture | `fileCabinet` | WG or Doorstep | Will Your File Cabinet Fit? |
| Decor | `rug` | WG or Doorstep | Will Your Rug Anchor the Room? |
| Lighting | `chandelier` | WG only | Will Your Chandelier Fit? |
| Lighting | `lamp` | Parcel or WG | Will Your Lamp Fit the Space? |

Eligibility is determined by `item.itemTypeId` against the `MEASURE_GUIDE_TYPES` set
in `measurementGuides.js`.

### MG-003: Cart Item Link

- Link text: "Make Sure It Fits" (Polished) or "Measure Guide" (Today)
- Appears in the action links row of `CartItemRow`, after "Save for Later"
- Separated by pipe `|` divider consistent with other action links
- Only visible when `!DS.isCurrentDesign` (hidden in Today mode by default) AND
  `measureGuide` setting is enabled AND item type is in `MEASURE_GUIDE_TYPES`
- Uses the DS text link styling (`DS.text.link`)

### MG-004: Modal Display Modes

Respects the global `modalDisplay` setting:

| Mode | Rendering |
|------|-----------|
| `flyout` | Right-panel flyout via `FlyoutContainer` with `isModalFlyout` |
| `popup` | Centered modal, max-width 32rem, max-height 90vh, scrollable |

Both modes share identical content — only the chrome differs.

### MG-005: Product Image Display

- 96×96 pixel product thumbnail displayed to the left of the item name
- Uses real product photo via `getProductImageUrl(item.imageKey)` when available
- Falls back to SVG `ProductImage` component when no real photo exists
- Image has a subtle background fill (`#f3f4f6` light, `#1a1714` dark)

### MG-006: Oversized Item Indicator

- Badge: "OVERSIZED ITEM — WHITE GLOVE DELIVERY" with Package icon
- Displayed below the product name when the item is oversized
- Oversized = `item.attributes.whiteGlove === true` OR `item.attributes.delivery === 'whiteGlove'` OR `item.sizeClass === 'large'`
- Badge uses brand `uiColor` in light mode, warm gold `#d4a574` in dark mode
- Uppercase, extra-small text, semibold, wide tracking

### MG-007: Category-Specific Header

- Each guide has a unique title and subtitle tailored to the product category
- Category icon displayed in an 8×8 tinted box next to the title:
  - Default: Ruler (furniture)
  - Rug: Move (arrows)
  - Chandelier: ArrowUpDown
  - File Cabinet: Package
  - Lamp: Lamp
- Title inherits Atelier patina casing via `toneStyle.casing`

### MG-008: Dimension Parsing

- Product names are regex-parsed for embedded dimensions (e.g., `96"`, `72×84`)
- When found, displayed below the product name: "Dimensions: 72" W × 84" D" or "Width: 96""
- Pattern: `(\d{2,3})[""″]?\s*[×xX]\s*(\d{2,3})` for W×D, `(\d{2,3})[""″]` for width-only

### MG-009: Interactive Checklist

- Each guide has 4–5 checklist steps, each with:
  - Primary text (always shown)
  - Detail text (shown only when unchecked, hidden when checked)
- Clicking a step toggles it checked/unchecked
- Checked steps: filled CheckSquare icon, strikethrough text, 60% opacity, tinted background
- Unchecked steps: empty Square icon, full opacity, transparent background
- Checklist state is local (`useState`) — resets when the flyout closes

### MG-010: All-Checked Celebration

- When all checklist items are checked, a centered message appears below the checklist:
  "All checked — your space is ready."
- Styled with brand `uiColor` tint (light) or warm gold (dark)
- Provides positive reinforcement for completing the measurement task

### MG-011: Pro Tip

- Each guide includes one "Pro Tip" — expert advice specific to the category
- Rendered in an amber-tinted callout box with Lightbulb icon
- Top border: 2px solid amber (`#f59e0b` light, `#d4a574` dark)
- Pro tips contain real, actionable WSI-quality advice (not generic filler)

### MG-012: Support Phone Number

- Footer text: "Need help? Call {phone}"
- Williams Sonoma: 877-812-6235
- All other brands: 877-812-4235

### MG-013: Dark Mode Support

- Full dark palette adaptation for Patina dark mode and all isDarkFirst Atelier patinas
- Page canvas: `#242120` (popup) / inherited (flyout)
- Card surface: `#2e2a27`
- Primary text: `#f5f0eb`
- Muted text: `#b8a99a`
- Subtle text: `#8a7b6b`
- Accent: `#d4a574` (warm gold)
- Checkbox unchecked: `#6b5c4f`
- All color values pass WCAG 2.1 AA against dark backgrounds

### MG-014: Atelier Patina Integration

- Title text respects `toneStyle.casing` (uppercase for patinas like Wasteland, Mainframe)
- Popup modal inherits `toneStyle.fontFamily`
- Brand CTA color via `getPatinaCtaColor(DS)` for accent elements
- Flyout header title adapts: "Make Sure It Fits" (Polished+Atelier) vs "Measure Guide" (Today)

### MG-015: Accessibility

- All checklist buttons are `<button>` elements with full keyboard access
- Close button has `aria-label="Close fit guide"`
- Checklist items use CheckSquare/Square icons as visual state indicators
- All text meets WCAG 2.1 AA contrast requirements (5:1 minimum for body text)
- Flyout mode uses `FlyoutContainer` focus trap

## Source Files

| File | Role |
|------|------|
| `src/components/cart-page/MeasureGuideFlyout.jsx` | Component — flyout/popup rendering, checklist state |
| `src/data/measurementGuides.js` | Data — guide content, eligible types, checklists, pro tips |
| `src/components/cart-page/CartItemRow.jsx` | Integration — "Make Sure It Fits" link in action row |
| `src/App.jsx` | State — `measureGuideItem` state, modal wiring |
| `src/components/controls/ControlPanel.jsx` | Setting — `measureGuide` toggle |
| `src/utils/configSchema.js` | Schema — `measureGuide` in CONFIG_META |

## Cross-References

- **Furniture Checkout** (`docs/features/furniture-checkout/`): Items that trigger the
  measure guide are the same items that route to furniture checkout in Patina mode.
  The guide helps pre-qualify the purchase before the confidence-first funnel begins.
- **Allstate Protection Plans** (`docs/reference/BUSINESS-RULES.md` §8): Furniture items
  eligible for measure guides are also eligible for protection plans. Both features
  reinforce buyer confidence for high-value items.
- **White Glove Delivery** (`docs/reference/BUSINESS-RULES.md` §6): The oversized item
  badge in the measure guide connects to the White Glove delivery promise — scheduled
  delivery, in-room placement, packaging removal.
