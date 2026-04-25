# Perishable Delivery Consolidation — Requirements

> Created: 2026-04-06 | Last updated: 2026-04-06 | v1.0.8.71
> Feature: perishable-delivery-consolidation | Status: Proposed

---

## Problem Statement

Williams-Sonoma sells perishable food items with delivery routes that run on fixed day-of-week
schedules. Different perishables can have incompatible route schedules — a customer who
wants fresh seafood (route: Mon/Wed/Fri) alongside specialty dairy (route: Tue/Thu) has no
single day that works for both. Today, Patina treats each perishable independently: each
item gets its own CYODD calendar, and the customer is left to figure out on their own that
they've booked two separate delivery appointments for a single order.

This creates three bad outcomes:

1. **Friction without explanation.** The customer doesn't understand why their items have
   different calendars. It reads as a bug, not a logistics reality.
2. **Missed consolidation opportunities.** When items DO share a common day, there's
   nothing to surface that to the customer — they may accidentally schedule two deliveries
   when one was possible.
3. **No graceful handling of true conflicts.** When items are genuinely incompatible
   (no overlapping route days whatsoever), the customer has no decision support. They can
   only discover the conflict at checkout, item by item.

### Concrete Examples

**Example 1 — Partial overlap, consolidation possible**

| Item | Route | Available days |
|------|-------|----------------|
| Wild King Salmon (frozen) | `mwf` | Mon, Wed, Fri |
| Marin Sun Farms Butter | `daily` | Mon–Sat |
| Sourdough Country Loaf | `daily` | Mon–Sat |

Salmon is the constraint here. Mondays, Wednesdays, and Fridays satisfy all three items.
The system should surface this and recommend scheduling everything on one of those days.

**Example 2 — No overlap, split delivery required**

| Item | Route | Available days |
|------|-------|----------------|
| Wild King Salmon (frozen) | `mwf` | Mon, Wed, Fri |
| Heritage Cheese Assortment | `tts` | Tue, Thu, Sat |

Zero overlap. These items cannot arrive on the same day. The system must communicate this
clearly, offer a split-delivery path, and help the customer pick the best day for each.

**Example 3 — Mixed cart (perishable + non-perishable)**

A cart with salmon (mwf route), a stand mixer (ships to home), and a set of wine glasses
(ships to home). The non-perishables don't have route constraints. Only the salmon needs
a scheduled delivery day. The consolidation UI should only engage the perishable items —
the standard ship-to-home items proceed normally.

**Example 4 — All perishables on the same route**

A customer orders salmon and halibut, both mwf. They already share all available days.
The consolidation UI shouldn't appear — there's nothing to reconcile. The standard CYODD
calendar handles each item identically.

---

## User Stories

### US-1 — Detecting conflict before checkout

> As a customer with multiple perishable items in my cart, I want to know upfront if my
> items can be delivered together — so I'm not surprised at checkout by two separate
> delivery calendars.

**Acceptance criteria:**
- On the cart page, the perishable delivery group shows a consolidation status strip
  when 2+ perishable items are present
- Strip indicates: "These items can be delivered together" (full overlap) or
  "These items require separate delivery days" (no overlap) or
  "Some items can be delivered together" (partial overlap)
- Status is computed from the intersection of route schedules, not just item count

### US-2 — Choosing a consolidation day

> As a customer whose perishables share overlapping delivery days, I want to pick one
> delivery day for everything — so I only have to be home once.

**Acceptance criteria:**
- A single unified CYODD calendar shows only the days that work for ALL items in the group
- Selecting a date applies it to every perishable in the group
- Items that share the same scheduled date are visually grouped under "Arriving together"
- Customer can still override individual items if they want different dates

### US-3 — Understanding a split delivery

> As a customer whose perishables can't all arrive on the same day, I want to see clearly
> which items conflict and what my best options are — so I can make a deliberate choice
> instead of stumbling through it.

**Acceptance criteria:**
- Conflict callout names the specific items that can't consolidate
- Two separate calendars appear: one for each compatibility group
- Calendars are labeled by their item group, not just "Delivery 1 / Delivery 2"
- Recommended days for each group are pre-highlighted (first available after 2-day lead)

### US-4 — Handling a zero-overlap conflict

> As a customer with two fully incompatible perishables, I want an honest explanation of
> why I'm scheduling two deliveries — so I don't feel like something is broken.

**Acceptance criteria:**
- Clear explainer copy: not "your items have different schedules" (vague) but
  "Salmon ships Mon/Wed/Fri. Cheese ships Tue/Thu/Sat. There's no day that works for both."
- Option to remove one item surfaced inline (link to cart, not buried in settings)
- Option to proceed with two separate delivery days made explicit and easy to confirm

### US-5 — BOPIS as an escape hatch

> As a customer who can't find a convenient delivery day for a perishable item, I want to
> know if store pickup is available as an alternative — so I'm not forced into a delivery
> window that doesn't work for me.

**Acceptance criteria:**
- When a perishable item has no available delivery days in the customer's window (or when
  customer rejects all delivery days), a "Pick up in store instead?" prompt appears
- Prompt links to the BOPIS store picker for that item
- BOPIS-eligible items are surfaced contextually — not for items that can't be stored
  (e.g., frozen items requiring commercial cold storage)

### US-6 — Cart visibility without checkout commitment

> As a customer in the cart reviewing my order, I want to understand my perishable delivery
> situation before I get to checkout — so I'm not making delivery decisions under pressure.

**Acceptance criteria:**
- Consolidation analysis visible on cart page, not only at checkout
- Cart page shows consolidation status (can consolidate / split required / partial)
- Consolidation day selection deferred to checkout; cart only shows the status
- If customer has already scheduled dates, cart shows "Perishables scheduled: [dates]"

---

## Proposed Solution

### Consolidation Analysis

Before rendering any perishable delivery UI, compute a **compatibility matrix** across all
perishable items in the cart:

1. For each perishable item, look up its route schedule (from `deliveryRoutes.js`)
2. Compute the day-of-week intersection across all items:
   `intersectDays = routes.reduce((acc, r) => acc.filter(d => r.days.includes(d)), allDays)`
3. Classify the result:
   - `full` — all items share at least 1 common day
   - `partial` — a subset of items share common days, but not all
   - `none` — no day satisfies all items simultaneously

For `partial` overlap, also identify compatibility groups: which clusters of items can
consolidate together. This is an intersection graph problem; in practice, WS perishable
assortments won't have more than 3–4 items, so a brute-force approach is fine for v1.

### Delivery Group UI Changes

The existing perishable delivery group gains a **Consolidation Header** between the group
title and the first item row:

```
┌─────────────────────────────────────────────────────────────┐
│  ❄  Perishable Items — Scheduled Delivery               [?] │
│                                                             │
│  ✓ These items can be delivered together.                   │
│    Pick one day and we'll schedule them together.           │
│                                                             │
│  [ Schedule for Mon, Apr 14 ▾ ]                             │
└─────────────────────────────────────────────────────────────┘
  Item 1 ............................ [arriving together]
  Item 2 ............................ [arriving together]
```

For split-required scenarios:

```
┌─────────────────────────────────────────────────────────────┐
│  ❄  Perishable Items                                    [?] │
│                                                             │
│  ⚠  These items require separate deliveries.               │
│     Wild Salmon ships Mon/Wed/Fri.                          │
│     Heritage Cheese ships Tue/Thu/Sat.                      │
│     Pick a day for each below.                              │
└─────────────────────────────────────────────────────────────┘
  Group A — Salmon + Butter                                   │
  [ Schedule for ▾ ]  ← calendar restricted to mwf           │
  ─────────────────────────────────────────────────────────── │
  Group B — Heritage Cheese                                   │
  [ Schedule for ▾ ]  ← calendar restricted to tts           │
```

### Unified Calendar vs. Per-Item Calendar

| Scenario | Calendar Mode |
|----------|---------------|
| Full overlap (all items same route) | Single unified calendar, date applies to all |
| Partial overlap (2 groups) | Two calendars, one per compatibility group |
| No overlap | Two calendars, each showing its own route's available days |

Each calendar continues to use `getAvailableDeliveryDates()` from `deliveryRoutes.js`,
restricted to the intersection of days for that group.

### Cart-Page Status Badge

On the cart page (before checkout), a compact status row in the perishable delivery group
shows consolidation status without requiring date selection:

- Full overlap: `✓ Deliverable together` (sky-blue tint)
- Partial overlap: `~ Split delivery required for some items` (amber tint)
- No overlap: `⚠ Requires 2 separate deliveries` (amber tint)

Date selection happens at checkout; the cart badge is informational only.

### Recommendation Logic

When opening the checkout CYODD UI, pre-select the **first available consolidated day**:
- For unified calendars: earliest available date after 2-day lead time on the intersection schedule
- For split-group calendars: earliest available date per group, independent of each other

Pre-selected dates can be overridden by the customer. The recommendation is a suggestion,
not a commitment.

---

## Edge Cases

### No Overlapping Day

When the route intersection is empty (`intersectDays.length === 0`):

1. Do not show a unified calendar. Show two independent calendars, one per compatibility group.
2. Show an explicit conflict banner (see US-4 criteria above).
3. Surface a "Remove one item" affordance inline — link to cart, opens the item's remove
   confirmation. Do not auto-remove anything.
4. If the customer proceeds with split calendars, treat each group's date as independent.
5. Order summary shows two delivery lines for perishables: "Perishable Delivery 1" and
   "Perishable Delivery 2" with respective dates.

### Three or More Incompatibility Groups

When 3+ distinct route schedules produce 3+ compatibility groups:

- v1 cap: if there are more than 2 compatibility groups, show per-item calendars (fall back to
  current behavior) with a banner: "These items each need their own delivery day."
- This is an extreme edge case unlikely in real WS perishable assortments. Log it for product
  review rather than building a complex multi-group UI in v1.

### Mixed Cart: Perishable + Non-Perishable

- Perishable consolidation UI affects only perishable items. Non-perishables (ship-to-home,
  BOPIS, White Glove) are unaffected.
- Standard `shipmentConsolidation` (the parcel shipment-consolidation feature) and perishable
  consolidation are independent features. They can both be active simultaneously without
  interfering.
- On the cart page, perishable consolidation status appears inside the perishable delivery
  group only. Other delivery groups are visually separate.

### BOPIS as Alternative

- If an item's route has no available days in the customer's 56-day window (extremely rare
  edge case — would require a route with zero coverage near the customer), surface a
  "Pick up in store?" prompt.
- Not all perishables are BOPIS-eligible. Items requiring cold chain handling below commercial
  freezer temperatures should not be offered as BOPIS options. In v1, gate BOPIS availability
  on the item's `bopisEligible` attribute; if that attribute isn't set, do not surface BOPIS.
- BOPIS prompt links to the existing `StorePickerFlyout` for that item.

### Customer Changes Delivery Address Post-Scheduling

If the customer changes their shipping address at checkout after having scheduled perishable
deliveries:

1. Recompute the route schedule for the new ZIP code.
2. If any previously selected dates are no longer available on the new route, clear those
   selections and flag them with: "Your perishable delivery date needs to be rescheduled for
   this address."
3. Do not silently carry over dates that may not work for the new route.

### Rush Shipping

Rush shipping (next-day) is not compatible with perishable route scheduling. Perishable
items should be excluded from the rush-shipping eligibility check, and any existing rush
selection should not affect the perishable consolidation UI.

### Holiday Mode

When `holidayMode` is active, urgency copy in the consolidation header should reflect holiday
timing constraints: "Holiday orders for perishables must be scheduled by [date]." This is a
copy-level adaptation — the routing logic does not change.

### Single Perishable Item

One perishable item in the cart: no consolidation UI. The standard CYODD calendar applies
as-is. Consolidation only activates when 2+ perishable items are present.

### All Perishables on Identical Route

If all perishables share the same route (e.g., three `mwf` items), they're already
implicitly consolidated. Show the standard unified CYODD calendar with no conflict UI.
Add a subtle "Scheduling together" label in each item row.

---

## Acceptance Criteria

### Core Functionality

- [ ] Compatibility analysis runs on every cart load/update containing 2+ perishable items
- [ ] `full` overlap: single unified CYODD calendar, date applies to all perishable items
- [ ] `none` overlap: two separate calendars, conflict banner shown, each calendar
      restricted to its group's route schedule
- [ ] `partial` overlap: two calendars for the two compatibility groups; any item in both
      groups uses the narrower intersection schedule
- [ ] 3+ incompatibility groups: per-item calendars with explanatory banner (v1 fallback)
- [ ] Pre-selects the earliest available consolidated date on calendar open
- [ ] Customer can override any pre-selected date

### Cart Page

- [ ] Perishable delivery group shows consolidation status badge (informational only)
- [ ] Badge accurately reflects `full` / `partial` / `none` conflict state
- [ ] No date-selection UI on cart page — status only

### Checkout Page

- [ ] Unified or split calendars render in the perishable delivery group
- [ ] Conflict banner renders for `none` overlap with item-level route explanation
- [ ] "Remove item" affordance links to cart (no inline removal from checkout)
- [ ] BOPIS fallback prompt surfaces when applicable (see edge cases)
- [ ] Address change re-evaluates route and clears invalid date selections

### Visual and Accessibility

- [ ] Consolidation header does not introduce nested bordered containers (No Boxes Inside Boxes rule)
- [ ] All text uses `text-sm` (14px) minimum
- [ ] Renders correctly in Today and Patina modes
- [ ] Dark mode passes WCAG AA contrast (PB, WE, WS verified)
- [ ] Mobile (375px): consolidation header stacks cleanly, no overflow
- [ ] Calendar touch targets remain 44px minimum on mobile

### State and Persistence

- [ ] Consolidation date selections survive page navigation within the SPA
- [ ] Order summary on confirmation shows correct per-group delivery dates
- [ ] Feature off (`perishableConsolidation: false`) restores current CYODD per-item behavior

---

## Out of Scope for v1

| Item | Notes |
|------|-------|
| 3+ compatibility group UI | v1 falls back to per-item calendars with a banner |
| Cross-brand perishable consolidation | Only WS sells perishables — not relevant now |
| "Deliver later" preference for freshness | Customer wanting items closer to an event, not earliest available |
| Perishable delivery fee splitting | Consolidation pricing implications deferred |
| Push notifications for delivery day reminders | Post-order experience, separate feature |
| Route-based delivery window estimation | Exact delivery time windows (morning vs. afternoon) within a route day |
| Logistics API integration | This is a simulation — real route data requires backend work |

---

## Dependencies and Technical Considerations

### Existing Infrastructure to Leverage

| System | Role in This Feature |
|--------|----------------------|
| `deliveryRoutes.js` | Route schedule definitions, `getRouteForZip()`, `getAvailableDeliveryDates()` |
| `DeliveryDatePicker.jsx` | Existing per-item CYODD calendar — extend to accept a `restrictToDays` prop |
| `CheckoutPage.jsx` | Where per-item CYODD state lives (`scheduledDates`, `openCYODDPicker`) |
| `deliveryTypes.js` | Identifies perishable delivery group |
| `shipmentConsolidation` state | Pattern for per-group choice state in `App.jsx` |
| `StorePickerFlyout.jsx` | BOPIS fallback — already accepts per-item wiring |

### New State Required

```js
// In App.jsx, alongside scheduledDates
perishableConsolidation: {
  // Analysis result for the current cart's perishable items
  status: 'full' | 'partial' | 'none' | 'single' | 'inactive',
  groups: [
    {
      groupId: 'A',
      itemKeys: ['item-1', 'item-2'],
      availableDays: [1, 3, 5],  // day-of-week intersection for this group
      label: 'Salmon + Butter',
    },
    // ...
  ],
}
```

### New Setting

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `perishableConsolidation` | boolean | `true` | Enable perishable consolidation analysis and UI |

### DeliveryDatePicker Changes

`DeliveryDatePicker.jsx` needs a `restrictToDays` prop (array of weekday integers) to
override the ZIP-derived route with a pre-computed intersection. When `restrictToDays` is
provided, skip the ZIP route lookup and use those days directly.

This keeps the calendar component dumb about consolidation logic — the analysis happens
upstream, the calendar just renders what it's told is available.

### Performance

The compatibility analysis is pure arithmetic (set intersection on at most 7 integers,
across at most ~5 items). No API calls. Run it on every cart change via `useMemo` in
`App.jsx`. The result is stable as long as the perishable item list and shipping ZIP don't
change.

### Copy Considerations

New strings needed in `patinaCopy.js`:

| Key | Default |
|-----|---------|
| `delivery.perishableConsolidateFull` | "These items can be delivered together." |
| `delivery.perishableConsolidateNone` | "These items require separate deliveries." |
| `delivery.perishableConsolidatePartial` | "Some of these items require a separate delivery." |
| `delivery.perishableConflictExplainer` | "[Item A] ships [days]. [Item B] ships [days]. There's no day that works for both." |
| `delivery.perishableScheduleTogether` | "Schedule for the same day" |
| `delivery.perishableSplitRequired` | "Requires 2 separate delivery days" |

### Screen ID

`CHECKOUT-PERISHABLE-CONSOLIDATION` — registers the consolidation UI state in
`src/data/screenIds.js`. Reachable via `window.__PATINA.goToScreenId()` using a WS cart
containing at least two perishable items with conflicting route schedules.
