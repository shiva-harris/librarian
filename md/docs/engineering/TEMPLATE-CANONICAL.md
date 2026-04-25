# Template Canonical — How Patinas Are Built


> Created: 2026-03-27 | Last updated: 2026-03-29 | v1.0.7.5

> The architectural DNA of every Atelier patina. One template system, 38 unique expressions.

The template canonical is a set of 10 reference components in `src/layouts/_template/` that
define the **prop contracts, business logic, and rendering structure** shared by all 38
Atelier patinas. Every patina — from Zen's contemplative minimalism to Slab's brutalist
concrete — is scaffolded from these templates. The templates are the skeleton; the patina
is the expression.

---

## How It Works

```
  ┌───────────────────────────────────────────────────────┐
  │              Consumer Component                       │
  │   CartItemRow.jsx  ·  CartOrderSummary.jsx  ·  ...    │
  ├───────────────────────────────────────────────────────┤
  │                                                       │
  │   ATELIER_PATINA_MAP = {                              │
  │     isSlab:    SlabCartItemRow,                       │
  │     isZen:     ZenCartItemRow,                        │
  │     isLeather: LeatherCartItemRow,                    │
  │     ...38 entries                                     │
  │   }                                                   │
  │                                                       │
  │   for (const [flag, Comp] of entries(MAP))            │
  │     if (DS?.[flag])                                   │
  │       → <Suspense><Comp {...props} /></Suspense>      │
  │                                                       │
  └───────────────────────┬───────────────────────────────┘
                          │ lazy import on first render
             ┌────────────┴────────────┐
             ▼                         ▼
      ┌──────────────┐         ┌──────────────┐
      │  Zen Patina  │         │ Slab Patina  │    ...×38
      │              │         │              │
      │  Noto Sans   │         │  Courier New │
      │  #fafafa bg  │         │  #ffffff bg  │
      │  Hairline    │         │  3px black   │
      │  borders     │         │  borders     │
      ├──────────────┤         ├──────────────┤
      │  ══ LOCKED ══│         │  ══ LOCKED ══│
      │  Props API   │         │  Props API   │
      │  Price calc  │         │  Price calc  │
      │  Protection  │         │  Protection  │
      │  Item types  │         │  Item types  │
      │  Callbacks   │         │  Callbacks   │
      └──────────────┘         └──────────────┘
             ▲                         ▲
             └────────────┬────────────┘
                          │ scaffolded from
                 ┌────────┴─────────┐
                 │   _Template*     │
                 │   (canonical)    │
                 │                  │
                 │  10 files        │
                 │  ~2,300 lines    │
                 │  1 source of     │
                 │  truth           │
                 └──────────────────┘
```

**The key insight:** Every patina receives the **exact same props** from its consumer. The
consumer doesn't know or care which patina is active — it just looks up the DS flag, lazy-loads
the matching component, and passes the standard prop bundle. The patina decides how to
*render* those props, but it cannot change *what* props it receives or *what* business logic
governs them.

---

## The 10 Template Files

| # | Template | Type | Lines | Consumer | Purpose |
|---|----------|------|-------|----------|---------|
| 1 | `_TemplateCartItemRow.jsx` | **Required** | ~476 | `CartItemRow.jsx` | Product row: image, name, price, qty, actions |
| 2 | `_TemplateOrderSummary.jsx` | **Required** | ~466 | `CartOrderSummary.jsx` | Sidebar: totals, promo, CTA, rewards banner |
| 3 | `_TemplateDeliveryGroup.jsx` | **Required** | ~122 | `DeliveryGroup.jsx` | Section header per delivery type |
| 4 | `_TemplateProductCarousel.jsx` | **Required** | ~251 | `ProductCarousel.jsx` | Horizontal product card strip |
| 5 | `_TemplateDeliveryDetailCard.jsx` | **Required** | ~304 | `DeliveryDetailCard.jsx` | White Glove vs Doorstep radio selector |
| 6 | `_TemplateCheckoutHeader.jsx` | Optional | ~150 | `CheckoutPage.jsx` | Checkout page masthead bar |
| 7 | `_TemplateConfirmationHeader.jsx` | Optional | ~174 | `ConfirmationPage.jsx` | Order confirmation header |
| 8 | `_TemplateCheckoutSections.jsx` | Optional | ~256 | `CheckoutPage.jsx` | Headings, cards, dividers, buttons, trust badges |
| 9 | `_TemplateFurnitureOverrides.jsx` | Optional | ~143 | `FurnitureCheckoutPage.jsx` | Furniture checkout wrapper + labels |
| 10 | `_TemplateModalOverrides.jsx` | Optional | ~197 | Multiple modals | Modal wrapper, heading, buttons |

**Required** = every patina must implement these 5 components.
**Optional** = patinas can override these for deeper customization; defaults are used if not.

---

## Component Anatomy — Cart Item Row

The cart item row is the most complex template. Here's what each region does:

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│   ┌───────────┐   Product Name                    $249   ◄── LINE TOTAL
│   │           │   #PB-1090001                            │    (effectivePrice × qty)
│   │   IMAGE   │                                          │
│   │           │   ┌───┬─────┬───┐                        │
│   │  palette: │   │ - │  1  │ + │   Remove  |  Save      │◄── ACTIONS
│   │  border,  │   └───┴─────┴───┘   (onRemove) (onSFL)   │    (callbacks)
│   │  filter   │        ▲                                  │
│   └───────────┘        │ QTY STEPPER                      │
│                        │ (onUpdateQty)                    │
│   ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─  │
│   ☐ Add: 3-year Allstate Protection Plan for $27   ◄──── PROTECTION
│     What's covered                                       │ (11% of price)
│   ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─  │
│   ☐ Send as a gift — add a message or wrap   ◄────────── GIFT TOGGLE
│   ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─  │
│   Get it by Mar 12 – Mar 18 to: 94110   ◄─────────────── DELIVERY
│   ✓ In Stock & Ready to Ship                             │ WINDOW
│                                                           │
└───────────────────────────────────────────────────────────┘

  PALETTE controls ──→  All colors, backgrounds, borders
  FONT controls ────→  All typography (heading + body)
  BUSINESS LOGIC ──→  Price calc, protection eligibility, item types
  CALLBACKS ────────→  onRemove, onUpdateQty, onSaveForLater, etc.
```

### Special Item Types

The template handles 5 item types with distinct rendering:

| Type | Image | Price | Qty | Gift | Protection |
|------|-------|-------|-----|------|------------|
| Regular product | Product photo | ✓ | ✓ | ✓ | If eligible |
| Gift card (eGift) | Branded SVG faceplate | ✓ | ✓ | ✗ | ✗ |
| Physical gift card | Branded SVG faceplate | ✓ | ✓ | ✗ | ✗ |
| Free swatch | Color swatch | ✗ (free) | ✓ | ✗ | ✗ |
| Donation | Charity logo SVG | ✓ | ✗ | ✗ | ✗ |

---

## What You CAN Change vs What You CANNOT

```
  ┌─────────────────────────┐     ┌─────────────────────────┐
  │    CUSTOMIZABLE         │     │    LOCKED               │
  │    (the "patina")        │     │    (the "skeleton")     │
  ├─────────────────────────┤     ├─────────────────────────┤
  │                         │     │                         │
  │  PALETTE                │     │  Prop signatures        │
  │  · light + dark tokens  │     │  · item, brand, DS      │
  │  · 12+ color keys       │     │  · All 6 callbacks      │
  │                         │     │  · All 6 settings       │
  │  TYPOGRAPHY             │     │                         │
  │  · Heading font         │     │  Price calculations     │
  │  · Body font            │     │  · effectivePrice       │
  │  · Font weights         │     │  · lineTotal            │
  │  · Letter spacing       │     │  · protectionCost (11%) │
  │                         │     │  · personalizationPrice │
  │  SPACING                │     │                         │
  │  · Padding / margins    │     │  Item type detection    │
  │  · Row height           │     │  · isGiftCard           │
  │  · Section gaps         │     │  · isDonation           │
  │                         │     │  · isFreeSwatch         │
  │  BORDERS                │     │                         │
  │  · Style (solid/dashed) │     │  Protection eligibility │
  │  · Width (1px – 4px)    │     │  · WARRANTY_ELIGIBLE    │
  │  · Color                │     │  · !isSpecialItem       │
  │                         │     │  · !isB2B               │
  │  COPY VOICE             │     │                         │
  │  · patinaCopy.js keys   │     │  Gift eligibility       │
  │  · Bilingual text       │     │  · !isSpecialItem       │
  │                         │     │  · !isWhiteGlove        │
  │  AMBIENT EFFECTS        │     │                         │
  │  · Sakura blossoms      │     │  Rendering order        │
  │  · Vinyl grooves        │     │  · Image → Name → Price │
  │  · Step sequencers      │     │  · Qty → Actions        │
  │                         │     │  · Protection → Gift    │
  │  IMAGE FILTERS          │     │  · Delivery window      │
  │  · Sepia, brightness    │     │                         │
  │  · Custom backgrounds   │     │  Shipping calculation   │
  │                         │     │  · calculateShipping()  │
  └─────────────────────────┘     └─────────────────────────┘
```

---

## The Delegation Pattern

Every consumer follows the same 5-step pattern:

### Step 1: Lazy imports at file top
```js
const ZenCartItemRow = lazyRetry(() =>
  import('../../layouts/zen/ZenCartItemRow.jsx'));
const SlabCartItemRow = lazyRetry(() =>
  import('../../layouts/slab/SlabCartItemRow.jsx'));
// ...38 total
```

### Step 2: Map DS flags to components
```js
const ATELIER_PATINA_MAP = {
  isZen:     ZenCartItemRow,
  isSlab:    SlabCartItemRow,
  isLeather: LeatherCartItemRow,
  // ...38 entries
};
```

### Step 3: Loop and check
```js
for (const [flag, Component] of Object.entries(ATELIER_PATINA_MAP)) {
  if (DS?.[flag]) {
    // This patina is active — render its component
  }
}
```

### Step 4: Lazy render with Suspense
```js
return (
  <Suspense fallback={<div className="py-8" />}>
    <Component
      item={item}
      brand={brand}
      DS={DS}
      onUpdateQty={onUpdateQty}
      onRemove={onRemove}
      // ...unified prop bundle
    />
  </Suspense>
);
```

### Step 5: Fall through to default
If no patina matches, the consumer renders its own default implementation (Today /
Patina styling via DS tokens).

---

## The 10 Consumer Files

### Required Slots (every patina implements these)

| Consumer | Template | Delegates via |
|----------|----------|---------------|
| `src/components/cart-page/CartItemRow.jsx` | `_TemplateCartItemRow` | `ATELIER_PATINA_MAP` |
| `src/components/cart-page/CartOrderSummary.jsx` | `_TemplateOrderSummary` | `ATELIER_SUMMARY_MAP` |
| `src/components/cart-page/DeliveryGroup.jsx` | `_TemplateDeliveryGroup` | `ATELIER_GROUP_MAP` |
| `src/components/layout/ProductCarousel.jsx` | `_TemplateProductCarousel` | `ATELIER_CAROUSEL_MAP` |
| `src/furniture/DeliveryDetailCard.jsx` | `_TemplateDeliveryDetailCard` | Ternary chain |

### Optional Slots (patinas override these for deeper customization)

| Consumer | Template | Default behavior |
|----------|----------|-----------------|
| `src/components/checkout/CheckoutPage.jsx` | `_TemplateCheckoutHeader` | Standard brand masthead |
| `src/components/checkout/ConfirmationPage.jsx` | `_TemplateConfirmationHeader` | Standard confirmation banner |
| `src/components/checkout/CheckoutPage.jsx` | `_TemplateCheckoutSections` | DS-token styled sections |
| `src/furniture/FurnitureCheckoutPage.jsx` | `_TemplateFurnitureOverrides` | DS-token styled furniture UI |
| Multiple modals | `_TemplateModalOverrides` | DS-token styled modal chrome |

---

## How to Create a New Patina

### Checklist

1. **Create layout directory:** `src/layouts/your-patina/`

2. **Copy the 5 required templates:**
   ```
   _TemplateCartItemRow.jsx      → YourPatinaCartItemRow.jsx
   _TemplateOrderSummary.jsx     → YourPatinaOrderSummary.jsx
   _TemplateDeliveryGroup.jsx    → YourPatinaDeliveryGroup.jsx
   _TemplateProductCarousel.jsx  → YourPatinaProductCarousel.jsx
   _TemplateDeliveryDetailCard.jsx → YourPatinaDeliveryDetailCard.jsx
   ```

3. **In each file, customize ONLY:**
   - `PATINA_NAME` → `'yourPatina'`
   - `HEADING_FONT` → your font stack
   - `BODY_FONT` → your font stack
   - `PALETTE.light` → your light mode colors
   - `PALETTE.dark` → your dark mode colors
   - Border styles, spacing, image filters

4. **Register in `ds.js`:**
   - Add `const isYourPatina = mode === 'yourPatina';`
   - Add early return block with `isYourPatina: true` flag
   - Add to exclusion list in `isPatina` calculation

5. **Wire into consumers** (add to all 5 maps):
   - `CartItemRow.jsx` → lazy import + `ATELIER_PATINA_MAP` entry
   - `CartOrderSummary.jsx` → lazy import + `ATELIER_SUMMARY_MAP` entry
   - `DeliveryGroup.jsx` → lazy import + `ATELIER_GROUP_MAP` entry
   - `ProductCarousel.jsx` → lazy import + `ATELIER_CAROUSEL_MAP` entry
   - `DeliveryDetailCard.jsx` → lazy import + ternary chain entry

6. **Add Control Panel entry** in `ControlPanel.jsx`:
   - Add to `ATELIER_PATINA_IDS` array
   - Add label + tone description

7. **Add copy voice** in `patinaCopy.js`:
   - Add `yourPatina: { ... }` block with all keys
   - Add tone metadata entry

8. **Update test harness** in `tests/helpers/patina.js`:
   - Add to `ALL_PATINAS` array
   - Add Atelier persona entry

9. **Build and verify:** `npm run build`

---

## Example: Leather vs Template

What Leather changed (the patina):

| Aspect | Template | Leather |
|--------|----------|---------|
| Heading font | `system-ui` | `'Playfair Display', Georgia, serif` |
| Body font | `system-ui` | `system-ui` (kept default) |
| Light background | `#fafafa` | `#f5f0e8` (warm tan) |
| Light accent | `#374151` (gray) | `#8b5e3c` (saddle brown) |
| Dark accent | `#e5e7eb` | `#b8943e` (aged brass) |
| Border style | `solid` | `dashed` (leather stitching) |
| Image filter | none | `sepia(0.1) brightness(0.95)` |
| "Remove" copy | "Remove" | "Let Go" |
| "Save for Later" | "Save for Later" | "Set Aside" |
| "Protection Plan" | "Add Protection" | "Care & Protection" |

What Leather kept identical (the skeleton):

| Aspect | Same? |
|--------|-------|
| Prop signature (14 props) | ✓ Identical |
| `effectivePrice = hasDiscount ? salePrice : price` | ✓ Identical |
| `lineTotal = (effectivePrice + personalizationPrice) * qty` | ✓ Identical |
| `protectionCost = Math.round(effectivePrice * 0.11)` | ✓ Identical |
| `WARRANTY_ELIGIBLE_TYPES` set | ✓ Identical |
| Item type detection (5 types) | ✓ Identical |
| Gift eligibility logic | ✓ Identical |
| All 6 callback signatures | ✓ Identical |
| Rendering order of sections | ✓ Identical |

**The pattern is clear:** Leather changed *how things look*. It didn't change *what things do*.
That's the template canonical contract — visual freedom, behavioral consistency.

---

## Why This Matters

The template canonical makes three things possible:

1. **New patinas in hours, not days.** Copy 5 files, change colors and fonts, wire into
   consumers. The business logic, accessibility, and feature parity come free.

2. **Bug fixes propagate.** When we added confirm-before-delete to the template, we could
   backport it to all 38 patinas mechanically. Without the template, that's 38 manual edits
   with 38 chances to miss a step.

3. **Behavioral consistency across designs.** A customer switching from Zen to Leather to
   Galleria sees different aesthetics but identical behavior — same price calculations, same
   protection plans, same checkout flow. The template guarantees this.

The template canonical isn't boilerplate. It's the immune system.
