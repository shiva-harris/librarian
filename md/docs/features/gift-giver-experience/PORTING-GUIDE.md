# Gift Giver Experience — Engineering Blueprint

> Generated: 2026-04-03 | Epic: Gifting | Tickets: 31
> Source: Lab Patina prototype | For: Enterprise implementation

---

## What This Is

The Gift Giver Experience turns a registry cart into an occasion-aware editorial moment. When a shopper's cart contains items from someone's registry, the cart page surfaces who the gift is for, what the occasion is, a warm line of copy that pictures the moment of receiving, a progress bar showing how far along the registry is, and a CTA to write a personal note.
The note experience is redesigned from scratch: the textarea is the hero, suggestions are occasion-specific and shuffled fresh on every open, and all eligible items are auto-marked as gifts — no checkbox wrangling required.
**What it is not:** A generic "gift options" feature. The registry context drives everything — the copy, the suggestions, the scope of items affected.
---

---

## Tickets

| ID | Title | Priority | Status |
|----|-------|----------|--------|
| REQ-GGE-001 | Registry occasion field on cart items | P0 | Done |
| REQ-GGE-002 | Occasion-aware occasion copy | P0 | Done |
| REQ-GGE-003 | Occasion-aware progress copy | P0 | Done |
| REQ-GGE-004 | Occasion-aware message CTA | P0 | Done |
| REQ-GGE-005 | Multi-registry grouping | P1 | Done |
| REQ-GGE-006 | Per-registry progress tracking | P1 | Done |
| REQ-GGE-007 | 16 registrant personas | P0 | Done |
| REQ-GGE-008 | Random persona assignment on preset load | P0 | Done |
| REQ-GGE-009 | Warm Patina styling — no yellow, no emoji, no rounded corners | P0 | Done |
| REQ-GGE-010 | Dark mode support | P1 | Done |
| REQ-GGE-011 | `registryOccasion` field on items | P0 | Done |
| REQ-GGE-012 | `registryName` includes occasion word | P0 | Done |
| REQ-GGE-013 | All copy via `copy resolver` | P0 | Done |
| REQ-GGE-014 | Patina-mode exclusivity | P0 | Done |
| REQ-GGE-015 | Accessible editorial card (section, aria-label, progressbar) | P1 | Done |
| REQ-GGE-016 | Fallback copy for unknown occasions | P1 | Done |
| REQ-GGE-017 | Multi-registry grouping in card/grouped display modes | P1 | Done |
| REQ-GGE-018 | Occasion-aware delivery reassurance copy | P2 | Deferred |
| REQ-GGE-019 | Registry preset loads persona via `buildPresetCart` | P0 | Done |
| REQ-GGE-020 | No hardcoded "dream home" copy | P0 | Done |
| REQ-GGE-021 | Unified registry editorial card (replaces 3 banners) | P0 | Done |
| REQ-GGE-022 | Display name strips " Registry" suffix | P0 | Done |
| REQ-GGE-023 | GiftOptionsModal: note as hero, no checkbox soup | P0 | Done |
| REQ-GGE-024 | Single vs multi-item gift wrap UI | P0 | Done |
| REQ-GGE-025 | Note nudge: occasion-specific canned suggestions | P1 | Done |
| REQ-GGE-026 | Note nudge: Fisher-Yates shuffle on modal open | P1 | Done |
| REQ-GGE-027 | Occasion piped from registry card CTA to modal | P0 | Done |
| REQ-GGE-028 | Mixed cart scoping: modal filtered to one registry | P0 | Done |
| REQ-GGE-029 | `openGiftOptions` respects `modalDisplay` setting | P0 | Done |
| REQ-GGE-030 | `GiftOptionsModal` `renderMode="flyoutBody"` support | P1 | Done |
| REQ-GGE-031 | `openAsModal` abstraction for all popup/flyout routing | P1 | Done |

---

## Key Business Rules

1. **Patina-mode only.** The entire Gift Giver Experience — editorial card, occasion copy, nudge — is gated behind `DS?.isPatina`. Today mode shows standard registry badges.
2. **Auto-mark, no confirmation.** All eligible items in scope are auto-marked as gifts on modal open. No per-item "This is a gift" checkbox. The shopper opened the modal; they're buying a gift.
3. **Eligibility exclusions.** Items are excluded from gift options if they are: gift cards (`giftCard`, `physicalGiftCard`), swatches (`freeSwatch`), donations (`donation`), or White Glove delivery items.
4. **Mixed cart scoping.** When the modal is opened from a registry editorial card, `registryName` is set. The modal filters `cartItems` to only that registry's items. Personal items in the same cart are invisible to the modal. When opened from a generic gift icon/link (no registry context), `registryName` is null and all cart items are in scope.
5. **Singular grammar.** When a registry has exactly 1 item in the cart, use the `.one` copy key variant for occasion copy if it exists. The fallback chain always tries `.one` first, then falls back to the base key, then to the hardcoded default.
6. **Progress simulation.** `fulfilledItems = Math.floor(totalRegistryItems * 0.45) + itemCount`. This simulates that 45% of the registry was already fulfilled by other shoppers, plus the items in the current cart. Capped at 100%.
7. **Popup/flyout routing.** `openGiftOptions(occasion, registryName)` routes to popup or flyout based on `settings.modalDisplay`. This decision happens in `openAsModal`. The CTA on the editorial card always calls `openGiftOptions(group.occasion, group.name)` — never directly manipulates flyout state.
8. **No rounded corners.** Not on the editorial card, the progress bar, the modal, the buttons, or any nested element. This is a hard Patina design rule.
9. **No emoji.** No emoji anywhere in the Gift Giver Experience UI.
10. **Gift wrap price.** $9.50 per item, sourced from `GIFT_WRAP_PRICE` constant. Not hardcoded inline.
11. **Character limit.** Gift note textarea: 250 characters. Count shown as `"{n} / 250"` below the textarea.
---

---

## Data Model

Three state additions in App.jsx:
```js
const [showGiftOptions, setShowGiftOptions] = useState(false);
const [giftOccasion, setGiftOccasion] = useState(null);
const [giftRegistryName, setGiftRegistryName] = useState(null);
```
**`openAsModal` — the central modal routing helper:**
All modals that support both popup and flyout rendering use this instead of each duplicating the `if (settings.modalDisplay === 'flyout')` check. Declare it **after** the `settings` state declaration (because it reads `settings.modalDisplay` in its deps array).
```js
const openAsModal = useCallback((flyoutTypeId, popupFn, setup = null) => {
closeAllFlyouts();
setup?.();
if (settings.modalDisplay === 'flyout') {
flyout.setFlyoutType(flyoutTypeId);
flyout.setShowFlyout(true);
} else {
popupFn();
}
}, [closeAllFlyouts, flyout, settings.modalDisplay]);
```
**Modal openers using `openAsModal`:**
```js
const openAddressBook = useCallback(
() => openAsModal('addressBook', () => setShowAddressBook(true)),
[openAsModal]
);
const openPaymentMethod = useCallback(
() => openAsModal('paymentMethod', () => setShowPaymentMethod(true)),
[openAsModal]
);
// occasion and registryName are passed as arguments at call time — not in deps
const openGiftOptions = useCallback(
(occasion = null, registryName = null) =>
openAsModal('giftOptions', () => setShowGiftOptions(true), () => {
setGiftOccasion(occasion);
setGiftRegistryName(registryName);
}),
[openAsModal]
);
```

---

## Implementation Notes

### REQ-GGE-001: Registry occasion field on cart items

**Requirements:**

**Cart item fields (registry items)**
**`registryGroup` object (computed in CartPage)**


### REQ-GGE-002: Occasion-aware occasion copy

**Requirements:**

**Occasion copy — `giftGiver.occasion.<occasion>`**
**Singular (`.one`) variants:** Used when `group.items.length === 1`. The fallback chain is:
1. Try `giftGiver.occasion.${occasion}.one`
2. Fall back to `giftGiver.occasion.${occasion}`
3. Fall back to hardcoded `"A gift for someone special."`
**Progress copy — `giftGiver.progress.<occasion>`**


### REQ-GGE-003: Occasion-aware progress copy

**Requirements:**

**Progress copy — `giftGiver.progress.<occasion>`**
**Occasion copy — `giftGiver.occasion.<occasion>`**


### REQ-GGE-004: Occasion-aware message CTA

**Requirements:**

**Message CTA copy — `giftGiver.message.<occasion>`**
**Occasion copy — `giftGiver.occasion.<occasion>`**


### REQ-GGE-005: Multi-registry grouping

**Requirements:**

**1. Registry Editorial Card**
**Location:** `CartPage.jsx`, inside the cart's main content area, above delivery groups.
**Render condition:**
**`registryGroups` computation:**
**Cart item fields (registry items)**


### REQ-GGE-006: Per-registry progress tracking

**Requirements:**

**1. Registry Editorial Card**
**Location:** `CartPage.jsx`, inside the cart's main content area, above delivery groups.
**Render condition:**
**`registryGroups` computation:**
**Cart item fields (registry items)**


### REQ-GGE-007: 16 registrant personas

**Requirements:**

**User Experience (end-to-end)**
1. Shopper loads a cart containing registry items (items with `isRegistry: true`).
2. On the cart page, above the delivery groups, a centered editorial card appears per registry.
3. The card shows:
- Registrant's name + occasion ("Rohan Agarwal's Housewarming") in brand color
- Occasion copy: "They're going to love coming home to this." (singular) or "...these." (plural)
- Progress bar: 3px, brand-colored fill, capped at max-w-[200px]
- Progress count: "7 of 15 gifts fulfilled"
- Ghost button CTA: "{occasion-specific message copy}"
4. Shopper clicks the CTA → GiftOptionsModal opens in flyout or popup mode (per setting).
5. Modal shows:
- "Your note" textarea (6 rows, the hero element)
- "Not sure what to say?" trigger (top-right of note section) → reveals a shuffled
- Gift wrap section (inline checkbox for 1 item; thumbnail rows for 2+)
- "Notify recipient when the gift ships" email toggle


### REQ-GGE-008: Random persona assignment on preset load

**Requirements:**

**Persona object (in `roomPresets.js`)**


### REQ-GGE-009: Warm Patina styling — no yellow, no emoji, no rounded corners

**Requirements:**

**copy system.js keys**
**1. Registry Editorial Card**
**Location:** `CartPage.jsx`, inside the cart's main content area, above delivery groups.
**Render condition:**
**`registryGroups` computation:**


### REQ-GGE-011: `registryOccasion` field on items

**Requirements:**

**Cart item fields (registry items)**


### REQ-GGE-012: `registryName` includes occasion word

**Requirements:**

**`registryName` format**
**7 Occasion Types**
---


### REQ-GGE-013: All copy via `copy resolver`

**Requirements:**

**copy system.js keys**
**Occasion copy — `giftGiver.occasion.<occasion>`**


### REQ-GGE-014: Patina-mode exclusivity

**Requirements:**

**copy system.js keys**
**Data Model**


### REQ-GGE-015: Accessible editorial card (section, aria-label, progressbar)

**Requirements:**

**1. Registry Editorial Card**
**Location:** `CartPage.jsx`, inside the cart's main content area, above delivery groups.
**Render condition:**
**`registryGroups` computation:**
**Business Rules**
1. **Patina-mode only.** The entire Gift Giver Experience — editorial card, occasion copy, nudge — is gated behind `DS?.isPatina`. Today mode shows standard registry badges.
2. **Auto-mark, no confirmation.** All eligible items in scope are auto-marked as gifts on modal open. No per-item "This is a gift" checkbox. The shopper opened the modal; they're buying a gift.
3. **Eligibility exclusions.** Items are excluded from gift options if they are: gift cards (`giftCard`, `physicalGiftCard`), swatches (`freeSwatch`), donations (`donation`), or White Glove delivery items.
4. **Mixed cart scoping.** When the modal is opened from a registry editorial card, `registryName` is set. The modal filters `cartItems` to only that registry's items. Personal items in the same cart are invisible to the modal. When opened from a generic gift icon/link (no registry context), `registryName` is null and all cart items are in scope.
5. **Singular grammar.** When a registry has exactly 1 item in the cart, use the `.one` copy key variant for occasion copy if it exists. The fallback chain always tries `.one` first, then falls back to the base key, then to the hardcoded default.
6. **Progress simulation.** `fulfilledItems = Math.floor(totalRegistryItems * 0.45) + itemCount`. This simulates that 45% of the registry was already fulfilled by other shoppers, plus the items in the current cart. Capped at 100%.
7. **Popup/flyout routing.** `openGiftOptions(occasion, registryName)` routes to popup or flyout based on `settings.modalDisplay`. This decision happens in `openAsModal`. The CTA on the editorial card always calls `openGiftOptions(group.occasion, group.name)` — never directly manipulates flyout state.
8. **No rounded corners.** Not on the editorial card, the progress bar, the modal, the buttons, or any nested element. This is a hard Patina design rule.
9. **No emoji.** No emoji anywhere in the Gift Giver Experience UI.
10. **Gift wrap price.** $9.50 per item, sourced from `GIFT_WRAP_PRICE` constant. Not hardcoded inline.


### REQ-GGE-016: Fallback copy for unknown occasions

**Requirements:**

**Occasion copy — `giftGiver.occasion.<occasion>`**
**Singular (`.one`) variants:** Used when `group.items.length === 1`. The fallback chain is:
1. Try `giftGiver.occasion.${occasion}.one`
2. Fall back to `giftGiver.occasion.${occasion}`
3. Fall back to hardcoded `"A gift for someone special."`
**Message CTA copy — `giftGiver.message.<occasion>`**


### REQ-GGE-017: Multi-registry grouping in card/grouped display modes

**Requirements:**

**1. Registry Editorial Card**
**Location:** `CartPage.jsx`, inside the cart's main content area, above delivery groups.
**Render condition:**
**`registryGroups` computation:**
**`registryName` format**


### REQ-GGE-018: Occasion-aware delivery reassurance copy

**Requirements:**

**Occasion copy — `giftGiver.occasion.<occasion>`**
**Singular (`.one`) variants:** Used when `group.items.length === 1`. The fallback chain is:
1. Try `giftGiver.occasion.${occasion}.one`
2. Fall back to `giftGiver.occasion.${occasion}`
3. Fall back to hardcoded `"A gift for someone special."`
**Progress copy — `giftGiver.progress.<occasion>`**


### REQ-GGE-019: Registry preset loads persona via `buildPresetCart`

**Requirements:**

**Persona object (in `roomPresets.js`)**
**Cart item fields (registry items)**


### REQ-GGE-020: No hardcoded "dream home" copy

**Requirements:**

**Occasion copy — `giftGiver.occasion.<occasion>`**
**Singular (`.one`) variants:** Used when `group.items.length === 1`. The fallback chain is:
1. Try `giftGiver.occasion.${occasion}.one`
2. Fall back to `giftGiver.occasion.${occasion}`
3. Fall back to hardcoded `"A gift for someone special."`
**copy system.js keys**


### REQ-GGE-021: Unified registry editorial card (replaces 3 banners)

**Requirements:**

**1. Registry Editorial Card**
**Location:** `CartPage.jsx`, inside the cart's main content area, above delivery groups.
**Render condition:**
**`registryGroups` computation:**
**`registryName` format**


### REQ-GGE-022: Display name strips " Registry" suffix

**Requirements:**

**`registryName` format**
**1. Registry Editorial Card**
**Location:** `CartPage.jsx`, inside the cart's main content area, above delivery groups.
**Render condition:**
**`registryGroups` computation:**


### REQ-GGE-023: GiftOptionsModal: note as hero, no checkbox soup

**Requirements:**

**`GIFT_NOTE_SUGGESTIONS` (complete)**
**What This Is**
**What it is not:** A generic "gift options" feature. The registry context drives everything — the copy, the suggestions, the scope of items affected.
---


### REQ-GGE-024: Single vs multi-item gift wrap UI

**Requirements:**

**2. GiftOptionsModal**
**File:** `src/components/checkout/GiftOptionsModal.jsx`
**Props:**
**Item scoping (`scopedItems`):**
**`giftData` (saved in App.jsx)**


### REQ-GGE-025: Note nudge: occasion-specific canned suggestions

**Requirements:**

**`GIFT_NOTE_SUGGESTIONS` (complete)**
**Occasion copy — `giftGiver.occasion.<occasion>`**


### REQ-GGE-026: Note nudge: Fisher-Yates shuffle on modal open

**Requirements:**

**2. GiftOptionsModal**
**File:** `src/components/checkout/GiftOptionsModal.jsx`
**Props:**
**Item scoping (`scopedItems`):**
**`GIFT_NOTE_SUGGESTIONS` (complete)**


### REQ-GGE-027: Occasion piped from registry card CTA to modal

**Requirements:**

**1. Registry Editorial Card**
**Location:** `CartPage.jsx`, inside the cart's main content area, above delivery groups.
**Render condition:**
**`registryGroups` computation:**
**2. GiftOptionsModal**
**File:** `src/components/checkout/GiftOptionsModal.jsx`
**Props:**


### REQ-GGE-028: Mixed cart scoping: modal filtered to one registry

**Requirements:**

**Cart item fields (registry items)**
**`registryGroup` object (computed in CartPage)**


### REQ-GGE-029: `openGiftOptions` respects `modalDisplay` setting

**Requirements:**

**State Management (App.jsx)**
**`openAsModal` — the central modal routing helper:**
**Business Rules**
1. **Patina-mode only.** The entire Gift Giver Experience — editorial card, occasion copy, nudge — is gated behind `DS?.isPatina`. Today mode shows standard registry badges.
2. **Auto-mark, no confirmation.** All eligible items in scope are auto-marked as gifts on modal open. No per-item "This is a gift" checkbox. The shopper opened the modal; they're buying a gift.
3. **Eligibility exclusions.** Items are excluded from gift options if they are: gift cards (`giftCard`, `physicalGiftCard`), swatches (`freeSwatch`), donations (`donation`), or White Glove delivery items.
4. **Mixed cart scoping.** When the modal is opened from a registry editorial card, `registryName` is set. The modal filters `cartItems` to only that registry's items. Personal items in the same cart are invisible to the modal. When opened from a generic gift icon/link (no registry context), `registryName` is null and all cart items are in scope.
5. **Singular grammar.** When a registry has exactly 1 item in the cart, use the `.one` copy key variant for occasion copy if it exists. The fallback chain always tries `.one` first, then falls back to the base key, then to the hardcoded default.
6. **Progress simulation.** `fulfilledItems = Math.floor(totalRegistryItems * 0.45) + itemCount`. This simulates that 45% of the registry was already fulfilled by other shoppers, plus the items in the current cart. Capped at 100%.
7. **Popup/flyout routing.** `openGiftOptions(occasion, registryName)` routes to popup or flyout based on `settings.modalDisplay`. This decision happens in `openAsModal`. The CTA on the editorial card always calls `openGiftOptions(group.occasion, group.name)` — never directly manipulates flyout state.
8. **No rounded corners.** Not on the editorial card, the progress bar, the modal, the buttons, or any nested element. This is a hard Patina design rule.
9. **No emoji.** No emoji anywhere in the Gift Giver Experience UI.
10. **Gift wrap price.** $9.50 per item, sourced from `GIFT_WRAP_PRICE` constant. Not hardcoded inline.


### REQ-GGE-030: `GiftOptionsModal` `renderMode="flyoutBody"` support

**Requirements:**

**2. GiftOptionsModal**
**File:** `src/components/checkout/GiftOptionsModal.jsx`
**Props:**
**Item scoping (`scopedItems`):**


### REQ-GGE-031: `openAsModal` abstraction for all popup/flyout routing

**Requirements:**

**3. Flyout Integration**
**`ModalFlyoutContent` in Flyout.jsx** handles `flyoutType === 'giftOptions'` by rendering `GiftOptionsModal` with `renderMode="flyoutBody"`:
**Footer for gift options flyout:** `null`. The `GiftOptionsModal` flyoutBody renders its own sticky Done/Cancel. `FlyoutContainer` renders no footer when `footer={null}` is passed.
**Modal titles map:**
**Architecture Overview**


---

## Out of Scope

- Checkout page occasion banners
- Confirmation page occasion-aware messaging
- design mode customization of occasion copy (Patina only)
- Note nudge per-design exploration-patina overrides
- Registry API integration (all data is client-side simulation)
- Occasion filtering in the Cart Builder (personas are randomly assigned on preset load)
---

---

*Blueprint generated from lab prototype. For questions about intent or edge cases, refer to the source REQUIREMENTS.md in the lab repo.*
