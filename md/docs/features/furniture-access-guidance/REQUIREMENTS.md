# Requirements: Furniture Access Guidance

**Epic:** Furniture & White Glove — GAPS-PLAN Phase 3
**Status:** In Progress
> Created: 2026-04-08 | v1.0.8.76

---

## Overview

Physical access is a binary, irreversible concern: a piece of furniture that cannot
enter the home is a catastrophic outcome. Standard doorways are 30–36" wide. A 93" sofa
can still fit through a 32" doorway — but only if the delivery team knows how to angle
and navigate it. That knowledge belongs in the checkout, not in a panicked post-purchase
phone call.

No production furniture checkout currently addresses doorway fit at the moment of
purchase. This feature surfaces item dimensions, category-specific access guidance,
and an access concern flag — across both the cart page (FurnitureFitBanner) and the
furniture checkout (DeliveryDetailCard).

---

## Ticket Summary

| Ticket | User Story | Priority |
|--------|-----------|----------|
| ACC-001 | Show item dimensions (W × D × H) on DeliveryDetailCard for WG furniture | P0 |
| ACC-002 | Show item dimensions inline on FurnitureFitBanner (cart page) | P0 |
| ACC-003 | Deterministic dimension randomization seeded from product name | P1 |
| ACC-004 | Category-specific access guidance copy on DeliveryDetailCard | P0 |
| ACC-005 | Access guidance linked from FurnitureFitBanner per-item rows | P1 |
| ACC-006 | Access concern checkbox on FurnitureFitBanner (cart level) | P1 |
| ACC-007 | Access concern checkbox on DeliveryDetailCard (per-item) | P1 |
| ACC-008 | Capture access concern flag in orderData | P1 |
| ACC-009 | Show access concern acknowledgment on confirmation page | P2 |
| ACC-010 | Control Panel toggle: `wgAccessGuidance` | P0 |

---

## ACC-001: Item Dimensions on DeliveryDetailCard

**As a** furniture buyer reviewing my delivery details,
**I want** to see the dimensions of each White Glove item,
**so that** I can assess whether it will fit through my doorways and into my space.

### Acceptance Criteria

- Dimensions display as `W 93" × D 40" × H 34"` format below the inventory status badge
- Shown for 7 furniture item types: sofa, sectional, diningTable, bedFrame, dresser, accentChair, bookcase
- NOT shown for: diningChair, rug, lamp, chandelier, or any non-furniture type
- Items without dimensions data render gracefully (no empty dimension line)
- Dimensions adapt to dark mode and patina tone styling

### Data

Type-level base dimensions with per-item randomization (see ACC-003):

| Item Type | W Range | D Range | H Range | Notes |
|-----------|---------|---------|---------|-------|
| sofa | 78–98" | 35–42" | 32–36" | Mid-size to large |
| sectional | 108–128" | 60–78" | 32–36" | L-shape |
| diningTable | 72–96" | 36–48" | 29–31" | Rectangular, seats 6–8 |
| bedFrame | 60–68" | 80–88" | 48–58" | Queen to King |
| dresser | 54–72" | 18–22" | 50–60" | 5–7 drawer |
| accentChair | 28–36" | 30–38" | 32–36" | Club/slipper |
| bookcase | 48–72" | 12–16" | 68–84" | 4–6 shelf |

---

## ACC-002: Item Dimensions on FurnitureFitBanner

**As a** shopper reviewing my cart,
**I want** to see furniture dimensions inline on the fit checklist banner,
**so that** I can quickly assess fit without clicking into each measure guide.

### Acceptance Criteria

- Each furniture item row in FurnitureFitBanner shows dimensions below the item name
- Dimensions are muted/secondary text, not competing with the item name
- Same data source as ACC-001 (consistent dimensions between cart and checkout)

---

## ACC-003: Deterministic Dimension Randomization

**As a** user revisiting my cart,
**I want** the same product to show the same dimensions every time,
**so that** the experience feels real and consistent.

### Acceptance Criteria

- Dimensions are seeded from a hash of the product name
- Same "York Slope Arm Sofa" always produces the same W × D × H
- Different products of the same type show different dimensions
- Variance is meaningful — not just ±1", but enough to feel like different products
- Pure function: `getDimensionsForItem(item)` → `{ width, depth, height }`

---

## ACC-004: Category-Specific Access Guidance Copy

**As a** furniture buyer concerned about getting my purchase into my home,
**I want** to see guidance specific to my item type about how the delivery team
handles tight access,
**so that** I feel confident placing the order.

### Acceptance Criteria

- Access copy is shown on DeliveryDetailCard below dimensions, for WG items only
- Copy is category-appropriate — sofa copy is not shown for a dresser
- Copy is reassuring, not alarming — positions delivery team as experienced
- Absent for item types without access guidance (diningChair, rug, lighting)

### Copy by Category

| Category | Guidance |
|----------|----------|
| **Sofa** | "Most standard doorways (30–36") can accommodate this piece with angled carry. Our delivery team is trained for tight hallways, staircases, and elevators — and will call ahead if your space has unusual access." |
| **Sectional** | "Sectionals are delivered in individual sections that are easier to navigate through doorways than the assembled piece. Your delivery team will stage and assemble in the room of your choice." |
| **Dining Table** | "Glass and marble tabletops are transported separately and assembled on-site. Legs are attached in-room. If you have a narrow entry, let your delivery specialist know at scheduling." |
| **Bed Frame** | "Bed frames are assembled inside your home — rails, headboard, and footboard are carried in separately. Your delivery team handles staircase navigation and tight corners as part of the service." |
| **Dresser** | "Tall casegoods are delivered upright and require at least 7' of vertical clearance for staircases. If you have a low ceiling or winding stair, note it when scheduling and your delivery team will plan accordingly." |
| **Accent Chair** | "At 28–36" wide, accent chairs fit through standard doorways without difficulty. Your delivery team will place it exactly where you want it." |
| **Bookcase** | "Tall bookcases (up to 84") require vertical clearance for staircases. Shelves are removable for transport when needed. Note any low ceilings or tight turns when scheduling." |

---

## ACC-005: Access Guidance on FurnitureFitBanner

**As a** cart-page shopper,
**I want** the fit banner to link me to the access guidance for each furniture item,
**so that** I can review fit concerns before proceeding to checkout.

### Acceptance Criteria

- Each item row in FurnitureFitBanner retains the "Check fit →" link to MeasureGuideFlyout
- Access guidance copy is NOT duplicated on the banner (too much text) — the banner shows dimensions and links
- The general banner copy references access: "Doorways, staircases, and elevators — confirm your pieces will make it home."

---

## ACC-006: Access Concern Checkbox — FurnitureFitBanner

**As a** shopper with narrow doorways or stairs,
**I want** to flag my access concern from the cart page,
**so that** the delivery team is aware before scheduling.

### Acceptance Criteria

- Checkbox at the bottom of FurnitureFitBanner: "I have a narrow doorway, staircase, or elevator on the delivery path"
- When checked, shows expanded reassurance copy: "Our delivery team handles these situations regularly. When you schedule your window, tell your specialist and they'll plan the right approach."
- Checking persists across cart → checkout transition (stored in state)
- Checkbox state captured in orderData (see ACC-008)

---

## ACC-007: Access Concern Checkbox — DeliveryDetailCard

**As a** buyer in the furniture checkout reviewing a specific item,
**I want** to flag access concerns per-item,
**so that** guidance is contextual to the piece I'm worried about.

### Acceptance Criteria

- Checkbox below access guidance copy on DeliveryDetailCard (WG items only)
- Same label and expanded copy as ACC-006
- State is shared with the cart-level checkbox (if checked on cart, shows as checked in checkout)
- Only shown when `wgAccessGuidance` toggle is on

---

## ACC-008: Capture Access Concern in Order Data

**As a** system,
**I want** to capture the access concern flag in the order snapshot,
**so that** it can be displayed on confirmation and (in production) passed to the delivery team.

### Acceptance Criteria

- `orderData.accessConcern` boolean flag set when Place Order is clicked
- True if the checkbox was checked on either FurnitureFitBanner or DeliveryDetailCard
- Persists through to ConfirmationPage / FurnitureConfirmationPage

---

## ACC-009: Access Concern on Confirmation Page

**As a** buyer who flagged an access concern,
**I want** to see acknowledgment on the order confirmation,
**so that** I know the delivery team has been notified.

### Acceptance Criteria

- When `orderData.accessConcern` is true, show a note in the delivery section:
  "You noted access concerns — your delivery team has been notified and will plan accordingly."
- Styled as a subtle informational note, not a warning
- Shown on both ConfirmationPage and FurnitureConfirmationPage

---

## ACC-010: Control Panel Toggle

**As a** demo presenter,
**I want** a single toggle to control all access guidance features,
**so that** I can compare checkout with and without this information.

### Acceptance Criteria

- `wgAccessGuidance` toggle (default: `true`) in Cart Features section
- Controls: dimensions display, access guidance copy, access concern checkboxes
- When off, DeliveryDetailCard and FurnitureFitBanner render without any access-related content
- FurnitureFitBanner still shows if it has items (the "Check fit" links remain) — only the dimensions and access checkbox hide

---

## Data Files

| File | Purpose |
|------|---------|
| `src/data/furnitureAccessCopy.js` | **New** — access guidance copy by itemTypeId, dimension ranges, `getDimensionsForItem()` |
| `src/data/itemTypes.js` | Add `dimensions` base values to furniture item types |

## UI Files

| File | Change |
|------|--------|
| `src/furniture/DeliveryDetailCard.jsx` | Add dimensions + access guidance + checkbox |
| `src/components/cart-page/FurnitureFitBanner.jsx` | Add dimensions + access checkbox |
| `src/furniture/FurnitureCheckoutPage.jsx` | Pass access state + toggle prop |
| `src/furniture/FurnitureConfirmationPage.jsx` | Show access concern acknowledgment |
| `src/components/checkout/ConfirmationPage.jsx` | Show access concern acknowledgment |
| `src/App.jsx` | Add setting + access concern state + orderData flag |
| `src/components/controls/ControlPanel.jsx` | Add toggle |

---

## Open Questions

1. **Dimension variance ranges** — the ranges above (e.g., sofa 78–98" wide) are estimates.
   Do these feel right, or should some types be tighter (less variance) or wider?

2. **Per-item vs cart-level checkbox** — the plan says both. Should checking the cart-level
   checkbox auto-check all per-item checkboxes, or are they independent?

---

## Related Documents

- [GAPS-PLAN.md](../../../.claude/private/GAPS-PLAN.md) — Phase 3 of 4
- [Furniture Checkout REQUIREMENTS.md](../furniture-checkout/REQUIREMENTS.md) — Parent feature
- [FURNITURE-BUYERS-DILEMMA.md](../../why-patina/FURNITURE-BUYERS-DILEMMA.md) — Strategic case
