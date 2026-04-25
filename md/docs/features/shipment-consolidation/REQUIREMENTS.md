# Shipment Consolidation — Requirements


> Created: 2026-03-18 | Last updated: 2026-03-29 | v1.0.7.5

> Feature: Shipment Consolidation
> Status: Implemented
> Control Panel: `shipmentConsolidation` (default: off)

---

## Overview

When a delivery group contains 2+ items with delivery dates within 7 days of each other,
customers are offered a choice: **ship all items together** (single shipment, latest
delivery date) or **ship items as they become ready** (individual shipments, earliest
possible per item).

This feature reduces shipping costs by consolidating parcel and White Glove shipments
while giving customers transparent control over their delivery experience.

### Business Value

- Projected 30–50% reduction in multi-item shipments (125K–210K fewer shipments annually)
- $500K–$840K net shipping cost savings
- Customer satisfaction: 55% of users abandon carts over shipping costs (Baymard Institute)
- Competitive parity: Amazon, Article, Crate & Barrel all offer consolidation options

---

## Eligibility Rules

The consolidation option is displayed when **all** of the following are true:

| # | Rule | Detail |
|---|------|--------|
| 1 | 2+ items in same delivery group | Single items have nothing to consolidate |
| 2 | Items have distinct delivery dates | If all items share the same window, they already ship together |
| 3 | ECDDs within 7 days of each other | Configurable threshold — dates too far apart make consolidation impractical |
| 4 | Same ship-to address | Always true in single-ship mode; skip for multi-ship orders |

### Excluded Groups

Consolidation is **never** offered for these delivery group types:
- **Digital** — instant delivery, no shipment
- **Free Swatch** — no meaningful delivery window

### Included Groups

All other delivery types are eligible, including:
- Ship to Home (parcel)
- White Glove Delivery
- Doorstep Delivery
- BOPIS (if multiple pickup windows exist)
- Backorder (if ETAs are within threshold)

---

## Customer-Facing Options

Two mutually exclusive choices per delivery group, presented as radio buttons:

### Option 1: "Ship all together"
- **Label:** "Ship all together"
- **Description:** "All items arrive by [latest date]. Single delivery."
- **Behavior:** All items in the group display the widest consolidated delivery window
  (earliest start → latest end across all items)
- **Callout:** "Items will be held until all are ready to ship together"
- **Default:** Not selected

### Option 2: "Ship as they're ready"
- **Label:** "Ship as they're ready"
- **Description:** "Items ship individually as they become available"
- **Behavior:** Items display their individual delivery windows (current behavior)
- **Default:** Selected (preserves current behavior when feature is enabled)

---

## UI Specifications

### Location
Inside each eligible delivery group, between the group header and the first item row.

### Visual Treatment (by mode)

| Element | Today | Patina |
|---------|---------------|--------|--------|
| Container | `bg-gray-50`, `border border-gray-200`, sharp edges | `rounded-lg`, `shadow-sm`, subtle gradient | `bg-stone-50`, left accent border (brand), sharp edges |
| Label | `text-xs font-semibold uppercase tracking-wide text-gray-700` | Same + `text-gray-600` | Same + warm tone |
| Radio buttons | Native HTML radio, `accentColor: brand` | Same | Same |
| Option text | `text-sm text-gray-900` (selected), `text-sm text-gray-600` (unselected) | Same | Warm adaptation |
| Description | `text-xs text-gray-500` | Same | `text-[#b8a99a]` warm muted |

### Dark Mode

- Container: `bg-[#2e2a27]`, `border-[#4a4543]`
- Label: `text-[#d4ccc4]`
- Selected text: `text-[#f5f0eb]`
- Description: `text-[#b8a99a]`
- All colors per WCAG AA (4.5:1 minimum on `#1a1714` canvas)

### Icon
`Package` (Lucide) at 14px, brand accent color, left of label.

---

## State Management

### Setting
`shipmentConsolidation` (boolean, default `false`) in `DEFAULT_SETTINGS`.

### Consolidation Choices
```
consolidationChoices: { [groupType]: 'together' | 'asReady' }
```
- Managed in `App.jsx` as `useState({})`
- Passed as prop to CartPage, CheckoutPage, FurnitureCheckoutPage
- Snapshot into `orderData` on place order for confirmation display
- Reset when cart contents change significantly

---

## Flow Through Pages

| Page | Behavior |
|------|----------|
| **Cart** | Consolidation strip rendered in eligible delivery groups. Customer makes choice. |
| **Checkout** | If "together" selected, item delivery windows show consolidated dates. No re-selection on checkout (choice made on cart). |
| **Furniture Checkout** | Same as Checkout — consolidated delivery windows displayed. |
| **Confirmation** | Shows actual delivery window per the customer's choice. If consolidated: single window. If individual: per-item windows. |

---

## Edge Cases

| Case | Behavior |
|------|----------|
| Cart changes (add/remove item) | Re-evaluate eligibility. If group no longer qualifies, remove choice silently. |
| Single item in group | No consolidation strip — nothing to consolidate. |
| All items same delivery date | No consolidation strip — already shipping together. |
| Dates >7 days apart | No consolidation strip — consolidation impractical. |
| Multi-ship order | Consolidation only within items sharing the same ship-to address. |
| Rush shipping selected | Rush items excluded from consolidation (rush = immediate). |
| Feature toggled off | All consolidation UI disappears. Items display individual dates. |

---

## Competitive Reference

| Retailer | Approach |
|----------|----------|
| **Article** | Radio: "Ship all together" / "Deliver when available" at shipment level |
| **Amazon** | Auto-consolidates; offers "Amazon Day Delivery" as alternative |
| **Crate & Barrel** | "Ship as they become available" / "Wait until all items are available" |
| **Wayfair** | No consolidation — all items ship individually |
| **Overstock** | No consolidation — per-item shipping speeds |
| **Joybird** | No consolidation — per-shipment tracking |

---

## Acceptance Criteria

- [ ] Setting `shipmentConsolidation` toggles feature on/off in Control Panel
- [ ] Eligible groups show consolidation strip with two radio options
- [ ] Default selection is "Ship as they're ready"
- [ ] "Ship all together" overrides all item delivery windows to consolidated range
- [ ] Ineligible groups (single item, same dates, >7 day spread, Digital, Swatch) show no strip
- [ ] Choice persists through cart → checkout → confirmation flow
- [ ] Renders correctly in Today and Patina modes
- [ ] Dark mode passes WCAG AA contrast (verified for PB, WE, WS)
- [ ] Feature off = no UI changes from current behavior
