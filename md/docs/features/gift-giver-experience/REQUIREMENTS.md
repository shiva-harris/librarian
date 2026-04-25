# Gift Giver Experience — Implementation Requirements

**Epic:** Occasion-Aware Registry Shopping
**Status:** Shipped (v1.0.8.32)
**Version:** 3.0.0
> Created: 2026-03-28 | Last updated: 2026-04-02

---

## What This Is

The Gift Giver Experience turns a registry cart into an occasion-aware editorial moment. When a shopper's cart contains items from someone's registry, the cart page surfaces who the gift is for, what the occasion is, a warm line of copy that pictures the moment of receiving, a progress bar showing how far along the registry is, and a CTA to write a personal note.

The note experience is redesigned from scratch: the textarea is the hero, suggestions are occasion-specific and shuffled fresh on every open, and all eligible items are auto-marked as gifts — no checkbox wrangling required.

**What it is not:** A generic "gift options" feature. The registry context drives everything — the copy, the suggestions, the scope of items affected.

---

## User Experience (end-to-end)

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
     occasion-specific suggestion with "Another" (cycles) and "Use this" (adopts + hides)
   - Gift wrap section (inline checkbox for 1 item; thumbnail rows for 2+)
   - "Notify recipient when the gift ships" email toggle
   - "Cancel" and "Done" buttons
6. All eligible items in the registry are auto-marked as gifts on modal open.
7. If the cart has personal items (no `registryName` match), they are excluded from the modal.
8. "Done" saves the gift message, wrap selections, and email preference.

---

## Architecture Overview

```
App.jsx
  ├── giftOccasion state          → passed to GiftOptionsModal as `occasion` prop
  ├── giftRegistryName state      → passed to GiftOptionsModal as `registryName` prop
  ├── openAsModal()               → central popup/flyout routing for all modals
  └── openGiftOptions(occasion, registryName) → calls openAsModal('giftOptions', ...)

CartPage.jsx
  ├── registryGroups (useMemo)    → groups registry items by registryName
  └── Registry Editorial Card     → renders once per group; CTA calls onOpenGiftOptions(occasion, name)

GiftOptionsModal.jsx
  ├── renderMode='popup'          → standard centered modal with backdrop + shell
  ├── renderMode='flyoutBody'     → content only, for rendering inside FlyoutContainer
  ├── scopedItems (useMemo)       → filters cartItems to registryName when set
  └── GIFT_NOTE_SUGGESTIONS       → imported from patinaCopy.js

Flyout.jsx → ModalFlyoutContent
  └── GiftOptionsModal renderMode="flyoutBody"  → replaces old GiftOptionsFlyoutBody
```

---

## Component Specifications

---

### 1. Registry Editorial Card

**Location:** `CartPage.jsx`, inside the cart's main content area, above delivery groups.

**Render condition:**
```js
DS?.isPatina
&& registryGroups.length > 0
&& (giftOccasionBanner || giftMessagePrompt || giftRegistryProgress)
```

All three flags must be available as props (`giftOccasionBanner`, `giftMessagePrompt`, `giftRegistryProgress`). The card renders if at least one flag is true.

**`registryGroups` computation:**

```js
const registryItems = useMemo(
  () => items.filter(i => i.isRegistry),
  [items]
);

const registryGroups = useMemo(() => {
  const groups = {};
  registryItems.forEach(item => {
    const key = item.registryName || 'Unknown Registry';
    if (!groups[key]) {
      groups[key] = {
        items: [],
        occasion: item.registryOccasion || null,
        name: item.registryName || null,
        totalItems: item.registryTotalItems || 24,
      };
    }
    groups[key].items.push(item);
  });
  return Object.values(groups);
}, [registryItems]);
```

Each `group` in the resulting array has: `{ items, occasion, name, totalItems }`.

**Per-group computed values:**

```js
const itemCount = group.items.length;
const isOne = itemCount === 1;

// Singular grammar — "this" not "these" for 1-item carts
const occasionCopy = getPatinaCopy(DS, isOne
    ? `giftGiver.occasion.${group.occasion}.one`
    : `giftGiver.occasion.${group.occasion}`)
  || getPatinaCopy(DS, `giftGiver.occasion.${group.occasion}`)
  || "A gift for someone special.";

const messageCopy = getPatinaCopy(DS, `giftGiver.message.${group.occasion}`)
  || 'Write a personal note';

const totalRegistryItems = group.totalItems;
const fulfilledItems = Math.floor(totalRegistryItems * 0.45) + itemCount;
const progressPct = Math.min(100, Math.round((fulfilledItems / totalRegistryItems) * 100));

// Strip " Registry" suffix from the display name only — preserve full name on data
// "Rohan Agarwal's Housewarming Registry" → "Rohan Agarwal's Housewarming"
const displayName = (group.name || '')
  .replace(/\s+Registry\s*$/i, '')
  .trim() || group.name || 'Their Registry';
```

**Card layout (top to bottom, all centered):**

```jsx
<section
  key={`registry-context-${gi}`}
  aria-label={group.name || 'Registry'}
  className="mb-8 py-8 text-center"
  style={{
    borderTop: `1px solid ${isDark ? '#3a3530' : '#e8e5e1'}`,
    borderBottom: `1px solid ${isDark ? '#3a3530' : '#e8e5e1'}`,
  }}
>
  {/* Hero name — brand color, light weight */}
  {giftOccasionBanner && (
    <p className="text-2xl font-light leading-snug mb-3" style={{ color: brandAccent }}>
      {displayName}
    </p>
  )}

  {/* Occasion copy — warm, muted */}
  {giftOccasionBanner && (
    <p className={`text-sm leading-relaxed mb-6 ${isDark ? 'text-[#b8a99a]' : 'text-gray-600'}`}>
      {occasionCopy}
    </p>
  )}

  {/* Progress bar */}
  {giftRegistryProgress && (
    <div className="flex flex-col items-center mb-6">
      <div className="w-full max-w-[200px] h-[3px] rounded-none overflow-hidden mb-2"
        style={{ backgroundColor: isDark ? '#3a3530' : '#e8e5e1' }}>
        <div className="h-full transition-all duration-500"
          style={{ width: `${progressPct}%`, backgroundColor: brandAccent }} />
      </div>
      <p className={`text-xs tracking-wide ${isDark ? 'text-[#8a827b]' : 'text-gray-400'}`}>
        {fulfilledItems} of {totalRegistryItems} gifts fulfilled
      </p>
    </div>
  )}

  {/* Note CTA — ghost button */}
  {giftMessagePrompt && (
    <button
      onClick={() => onOpenGiftOptions?.(group.occasion, group.name)}
      className={`text-xs uppercase tracking-[0.12em] px-5 py-2.5 transition-opacity hover:opacity-70`}
      style={{
        border: `1px solid ${isDark ? '#6b6560' : (brand?.uiColor || '#6b6560')}`,
        color: isDark ? '#b8a99a' : (brand?.uiColor || '#6b6560'),
      }}
    >
      {messageCopy}
    </button>
  )}
</section>
```

**Critical:** `brandAccent = brand?.uiColor || '#6b6560'`. No rounded corners on any element.

**CTA wiring:** `onOpenGiftOptions(group.occasion, group.name)` — passes BOTH occasion and the full registry name (with "Registry" in it — the display stripping is visual-only).

---

### 2. GiftOptionsModal

**File:** `src/components/checkout/GiftOptionsModal.jsx`

**Props:**

| Prop | Type | Default | Description |
|------|------|---------|-------------|
| `cartItems` | array | `[]` | All cart items (the modal filters by `registryName`) |
| `brand` | object | — | Brand object from brands.js |
| `occasion` | string | `null` | Occasion ID: `'wedding'`, `'housewarming'`, etc. |
| `registryName` | string | `null` | Full registry name; scopes modal to that registry's items |
| `renderMode` | string | `'popup'` | `'popup'` or `'flyoutBody'` |
| `onToggleGift` | function | — | `(itemKey, isGift) => void` — marks item as gift |
| `onClose` | function | — | Closes the modal |
| `onSave` | function | — | `(data) => void` — receives `{ giftMessage, sendEmail, emailAddress, giftWrap }` |
| `DS` | object | — | Design system tokens |
| `demoMode` | bool | `false` | — |
| `showScreenIds` | bool | `false` | — |

**Item scoping (`scopedItems`):**

```js
const scopedItems = useMemo(() => {
  if (!registryName) return cartItems;
  return cartItems.filter(item => item.registryName === registryName);
}, [cartItems, registryName]);
```

When `registryName` is set (opened from a registry card), only that registry's items are shown and auto-marked. When null (opened from a generic "Add Gift Options" link), all cart items are in scope.

**Item eligibility partition:**

```js
function isItemSpecial(item) {
  const typeId = item.itemTypeId;
  return typeId === 'giftCard' || typeId === 'physicalGiftCard'
    || typeId === 'freeSwatch' || typeId === 'donation';
}

function isItemWhiteGlove(item) {
  return item.deliveryType === 'White Glove Delivery'
    || !!item.attributes?.whiteGlove
    || item.deliveryGroupType === 'whiteGlove';
}

function isGiftEligible(item) {
  return !isItemSpecial(item) && !isItemWhiteGlove(item);
}

const { eligible, ineligible } = useMemo(() => {
  const elig = [], inelig = [];
  scopedItems.forEach(item => {
    if (isGiftEligible(item)) elig.push(item);
    else inelig.push(item);
  });
  return { eligible: elig, ineligible: inelig };
}, [scopedItems]);
```

**Auto-mark on open:**

```js
const getItemKey = (item) => item.itemNum || item.productSku || item.id;

useEffect(() => {
  eligible.forEach(item => {
    if (!item.attributes?.isGift) {
      onToggleGift?.(getItemKey(item), true);
    }
  });
  // eslint-disable-next-line react-hooks/exhaustive-deps
}, []); // Runs once on mount only
```

**Note nudge — shuffle on open:**

```js
const suggestions = useMemo(() => {
  const pool = GIFT_NOTE_SUGGESTIONS[occasion] || GIFT_NOTE_SUGGESTIONS.default;
  // Fisher-Yates shuffle — fresh order each open
  const arr = [...pool];
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}, [occasion]); // Recalculates when occasion changes (i.e., on open)

const [nudgeVisible, setNudgeVisible] = useState(false);
const [nudgeIdx, setNudgeIdx] = useState(0);
const currentSuggestion = suggestions[nudgeIdx % suggestions.length];

const handleNudge = () => setNudgeVisible(true);
const handleNextSuggestion = () => setNudgeIdx(i => i + 1);
const handleUseSuggestion = () => {
  setGiftMessage(currentSuggestion);
  setNudgeVisible(false);
};
```

**Save handler:**

```js
const handleSave = () => {
  if (sendEmail && !emailAddress) {
    setEmailError('Email address is required');
    return;
  }
  if (sendEmail && emailAddress) {
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailAddress)) {
      setEmailError('Please enter a valid email address');
      return;
    }
  }
  onSave?.({ giftMessage, sendEmail, emailAddress, giftWrap });
  onClose();
};
```

**Gift wrap state:**

```js
const [giftWrap, setGiftWrap] = useState(() => {
  const map = {};
  eligible.forEach(item => {
    map[getItemKey(item)] = item.attributes?.giftWrap || false;
  });
  return map;
});
```

**Inner content — extracted for reuse in both render modes:**

All note/wrap/email JSX is extracted into a `const innerContent = (...)` variable. Both the popup and flyoutBody modes consume this variable. No duplication.

**Gift wrap layout — single vs. multiple:**
- `eligible.length === 1`: Inline `<label>` with a square checkbox + "Add gift wrap +$9.50". No thumbnail, no row.
- `eligible.length > 1`: Section header "Gift wrap · $9.50 per item" + per-item rows, each with a 44×44 thumbnail, truncated name, and a toggle button ("+ Wrap" / "Added").

**Ineligible items note:** Renders quietly at the bottom if any items are ineligible: `"{n} item(s) not eligible for gift options ({reasons})"`. No alarm styling.

**Email toggle:** Single checkbox line: "Notify recipient when the gift ships." Expands to show an email input if checked.

**renderMode="popup" rendering:**
- Backdrop (`DS.modal.overlay`)
- Centered dialog (`DS.modal.container`) with focus trap, ESC handler, max-w-560px
- Header with title ("Gift Message") and X button
- `<div className="flex-1 overflow-y-auto">{innerContent}</div>`
- Footer with "Cancel" + "Done" buttons

**renderMode="flyoutBody" rendering:**
- No backdrop, no dialog shell, no header (FlyoutContainer provides those)
- `{innerContent}` directly
- Sticky footer: `position: sticky; bottom: 0` with "Cancel" + "Done" buttons
- Background on sticky footer: `#242120` dark / `#ffffff` light (matches FlyoutContainer surface)

```jsx
if (renderMode === 'flyoutBody') {
  return (
    <>
      {innerContent}
      <div
        className="sticky bottom-0 px-6 py-4 flex gap-3"
        style={{
          borderTop: `1px solid ${borderColor}`,
          backgroundColor: isDark ? '#242120' : '#ffffff',
        }}
      >
        <button onClick={onClose} className={DS.button.secondary(true)}>Cancel</button>
        <button onClick={handleSave} className={`${DS.button.dark()} flex-1`}
          style={getPatinaCtaColor(DS)
            ? { backgroundColor: getPatinaCtaColor(DS), color: '#ffffff' }
            : undefined}>
          Done
        </button>
      </div>
    </>
  );
}
```

---

### 3. Flyout Integration

**`ModalFlyoutContent` in Flyout.jsx** handles `flyoutType === 'giftOptions'` by rendering `GiftOptionsModal` with `renderMode="flyoutBody"`:

```jsx
} else if (flyoutType === 'giftOptions') {
  modalBody = (
    <GiftOptionsModal
      renderMode="flyoutBody"
      cartItems={giftCartItems || []}
      brand={giftBrand}
      occasion={giftOccasion}
      registryName={giftRegistryName}
      onToggleGift={onToggleGift}
      onClose={onClose}
      onSave={onSaveGift}
      DS={DS}
    />
  );
}
```

**Footer for gift options flyout:** `null`. The `GiftOptionsModal` flyoutBody renders its own sticky Done/Cancel. `FlyoutContainer` renders no footer when `footer={null}` is passed.

**Modal titles map:**

```js
const modalTitles = {
  addressBook: 'Select Delivery Address',
  paymentMethod: 'Change Payment Method',
  giftOptions: 'Add Gift Options',
  protectionPlan: 'Protection Plan Details',
  shareCart: 'Share Your Cart',
};
```

**Props that must be threaded from App.jsx → Flyout → ModalFlyoutContent → GiftOptionsModal:**

| Prop name at App.jsx | Prop name in Flyout/ModalFlyoutContent | Passed to GiftOptionsModal as |
|---|---|---|
| `giftCartItems` (= activeCartItems) | `giftCartItems` | `cartItems` |
| `brand` | `giftBrand` | `brand` |
| `giftOccasion` | `giftOccasion` | `occasion` |
| `giftRegistryName` | `giftRegistryName` | `registryName` |
| `handleToggleGift` | `onToggleGift` | `onToggleGift` |
| `(data) => setGiftData(data)` | `onSaveGift` | `onSave` |
| `onCloseFlyoutSimple` | `onClose` (via ModalFlyoutContent) | `onClose` |

---

## State Management (App.jsx)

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

**Why after `settings`:** `openAsModal` includes `settings.modalDisplay` in its `useCallback` deps array. In JavaScript, referencing a `const` before its declaration throws a TDZ error. The `settings` state declaration must come first.

**Why this matters for inline handlers:** Once the openers handle popup/flyout routing internally, the CheckoutPage inline callbacks become simple one-liners:

```js
// Before (6 lines of repeated branching):
onOpenGiftOptions={() => {
  setActiveSection('gifting');
  if (settings.modalDisplay === 'flyout') {
    flyout.setFlyoutType('giftOptions');
    flyout.setShowFlyout(true);
  } else {
    openGiftOptions();
  }
}}

// After (1 line):
onOpenGiftOptions={() => { setActiveSection('gifting'); openGiftOptions(); }}
```

**Popup GiftOptionsModal render (when `showGiftOptions` is true and `modalDisplay !== 'flyout'`):**

```jsx
{showGiftOptions && (
  <Suspense fallback={null}>
    <GiftOptionsModal
      cartItems={activeCartItems}
      brand={brand}
      occasion={giftOccasion}
      registryName={giftRegistryName}
      onToggleGift={handleToggleGift}
      onClose={() => setShowGiftOptions(false)}
      onSave={(data) => { setGiftData(data); setShowGiftOptions(false); }}
      DS={DS}
      demoMode={settings.demoMode}
      showScreenIds={settings.showScreenIds}
    />
  </Suspense>
)}
```

---

## Data Model

### Cart item fields (registry items)

| Field | Type | Example | Source |
|-------|------|---------|--------|
| `isRegistry` | boolean | `true` | `buildPresetCart()` |
| `registryName` | string | `"Rohan Agarwal's Housewarming Registry"` | `buildPresetCart()` via persona |
| `registryOccasion` | string | `"housewarming"` | `buildPresetCart()` via persona |
| `registryTotalItems` | number | `15` | `buildPresetCart()` via persona |
| `attributes.isGift` | boolean | `true` | Set by `openGiftOptions` auto-mark on modal open |

### Persona object (in `roomPresets.js`)

```js
{
  name: 'Rohan Agarwal',        // Display name (no possessive — added at stamp time)
  occasion: 'housewarming', // One of 7 occasion IDs
  totalItems: 15            // Simulated total registry item count for progress bar
}
```

### `registryName` format

```
"<persona.name>'s <OccasionWord> Registry"
```

Examples: `"Rohan Agarwal's Housewarming Registry"`, `"Nadia & Graham's Wedding Registry"`.

The " Registry" suffix exists on item data. It is stripped **only for display** in the editorial card (`displayName`). The full value is passed to `onOpenGiftOptions` and stored in `giftRegistryName` for modal scoping.

### `registryGroup` object (computed in CartPage)

```js
{
  items: [...],            // Cart items belonging to this registry
  occasion: 'housewarming', // Occasion ID, from items[0].registryOccasion
  name: "Rohan Agarwal's Housewarming Registry", // Full registryName with "Registry"
  totalItems: 15           // From items[0].registryTotalItems, fallback 24
}
```

### `giftData` (saved in App.jsx)

```js
{
  giftMessage: string,     // The note text
  sendEmail: boolean,      // Whether to send recipient notification
  emailAddress: string,    // Recipient email (empty if sendEmail false)
  giftWrap: {              // Per-item wrap state, keyed by itemKey
    [itemKey]: boolean
  }
}
```

---

## Copy System

### patinaCopy.js keys

All keys live under the `'patina'` block in `PATINA_COPY`. All fall back gracefully to hardcoded defaults when `getPatinaCopy` returns null (non-Patina modes or missing keys).

#### Occasion copy — `giftGiver.occasion.<occasion>`

Pictures the moment of receiving. Focused on the registrant, not the shopper. Written in anticipatory second person.

| Key | Copy |
|-----|------|
| `giftGiver.occasion.housewarming` | "They're going to love coming home to these." |
| `giftGiver.occasion.housewarming.one` | "They're going to love coming home to this." |
| `giftGiver.occasion.wedding` | "They're going to love setting all of this up together." |
| `giftGiver.occasion.baby` | "Everything they need, ready before the little one arrives." |
| `giftGiver.occasion.birthday` | "They had all of these in mind. They're going to love this." |
| `giftGiver.occasion.retirement` | "They're going to have all the time in the world to enjoy these." |
| `giftGiver.occasion.graduation` | "They're going to be ready for everything that comes next." |
| `giftGiver.occasion.anniversary` | "These are going to be part of the life they've built together." |
| `giftGiver.occasion.anniversary.one` | "This is going to be part of the life they've built together." |

**Singular (`.one`) variants:** Used when `group.items.length === 1`. The fallback chain is:
1. Try `giftGiver.occasion.${occasion}.one`
2. Fall back to `giftGiver.occasion.${occasion}`
3. Fall back to hardcoded `"A gift for someone special."`

The 5 occasions with `.one` variants: `housewarming`, `anniversary`. The others (`wedding`, `baby`, `birthday`, `retirement`, `graduation`) work grammatically for both singular and plural.

#### Progress copy — `giftGiver.progress.<occasion>`

For the "N of M gifts fulfilled" label. If adding richer per-occasion copy, the `{count}` token is replaced by the fulfilled count.

#### Message CTA copy — `giftGiver.message.<occasion>`

The ghost button label on the editorial card.

| Key | Copy |
|-----|------|
| `giftGiver.message.housewarming` | "Write a welcome note" |
| `giftGiver.message.wedding` | "Write a note for the newlyweds" |
| `giftGiver.message.baby` | "Write a note for the new parents" |
| `giftGiver.message.birthday` | "Write a birthday note" |
| `giftGiver.message.retirement` | "Write a congratulations note" |
| `giftGiver.message.graduation` | "Write a graduation note" |
| `giftGiver.message.anniversary` | "Write an anniversary note" |

Fallback: `'Write a personal note'`

#### Nudge UI copy

| Key | Copy |
|-----|------|
| `giftGiver.nudge.label` | "Not sure what to say?" |
| `giftGiver.nudge.another` | "Another" |
| `giftGiver.nudge.use` | "Use this" |

### `GIFT_NOTE_SUGGESTIONS` (complete)

Exported from `patinaCopy.js`. 8 messages per occasion + default pool. Shuffled on modal open via Fisher-Yates. Tone: warm, genuine, written like a real thoughtful person — not greeting card language.

```js
export const GIFT_NOTE_SUGGESTIONS = {
  housewarming: [
    "Wishing you a home that feels exactly like you.",
    "May every room become exactly what you hoped it would be.",
    "Here's to the first of many mornings that feel exactly right.",
    "So happy to be part of this new chapter.",
    "A new home deserves beautiful things. Hope this is one of them.",
    "Thinking of you with so much warmth as you settle in.",
    "Here's to the home you've always pictured.",
    "May it feel like home from the very first day.",
  ],
  wedding: [
    "Wishing you a lifetime of beautiful mornings together.",
    "To everything you're about to build — and everything still ahead.",
    "With so much love for the life you're starting together.",
    "Here's to all the dinners, the slow weekends, the long years ahead.",
    "May the home you build together be everything you've imagined.",
    "Cheering you on from over here. With so much love.",
    "To the two of you — now and always.",
    "Wishing you every happiness this new life has to offer.",
  ],
  baby: [
    "Can't wait to meet them.",
    "Wishing your family all the wonder that's coming.",
    "The best is just beginning.",
    "So excited for this next chapter for your family.",
    "With love for the little one and the people welcoming them.",
    "Wishing you all the sleep, joy, and magic ahead.",
    "Sending so much love to your growing family.",
    "Here's to the one who's about to change everything — in the best way.",
  ],
  birthday: [
    "Hope this year brings everything you've been waiting for.",
    "Wishing you exactly the kind of birthday you deserve.",
    "To another year of being wonderfully yourself.",
    "Here's to you — today and always.",
    "May this be the year everything clicks.",
    "Celebrating you today with so much genuine warmth.",
    "You deserve all of it. Happy birthday.",
    "Wishing you the kind of day that feels like a gift in itself.",
  ],
  anniversary: [
    "To many more years of choosing each other.",
    "Here's to everything you've built, and everything still ahead.",
    "With so much love for what you've created together.",
    "Some things only get better with time. So do you two.",
    "Wishing you another year of all the things that matter most.",
    "To the life you've built — here's to many more years of it.",
    "Cheering you on, this year and every year.",
    "With admiration for everything you are to each other.",
  ],
  retirement: [
    "The best part is just beginning.",
    "Wishing you all the time in the world to enjoy what you love.",
    "To the chapter everyone works their whole life for.",
    "Here's to sleeping in and doing exactly what you want.",
    "With admiration for everything you've accomplished — and excitement for what's next.",
    "You've more than earned this. Enjoy every moment.",
    "Wishing you years of mornings with nowhere to be.",
    "To whatever comes next — may it be everything you've imagined.",
  ],
  graduation: [
    "So proud of everything you've worked for.",
    "The hard part is done. The best part starts now.",
    "Wishing you everything you've been working toward.",
    "Here's to what comes next — you're more than ready.",
    "With so much pride for how far you've come.",
    "Everything ahead of you is worth the work it took to get here.",
    "Cheering you on, today and in everything that follows.",
    "You did it. Now go do everything else.",
  ],
  default: [
    "Wishing you so much joy with this.",
    "Thinking of you with so much warmth.",
    "Hoping this brings a little extra happiness.",
    "With love, and hoping this is exactly right.",
    "To you — with all the good things.",
    "With genuine excitement for what's ahead for you.",
    "Here's to you. Well deserved.",
    "Sending this with a lot of thought and even more affection.",
  ],
};
```

---

## Business Rules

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

## 7 Occasion Types

| ID | Occasion Word | Use for copy keys |
|----|---------------|------------------|
| `housewarming` | Housewarming | Has `.one` singular variant |
| `wedding` | Wedding | — |
| `baby` | Baby | — |
| `birthday` | Birthday | — |
| `retirement` | Retirement | — |
| `graduation` | Graduation | — |
| `anniversary` | Anniversary | Has `.one` singular variant |

---

## Ticket Summary

| Ticket | Description | Priority | Status |
|--------|-------------|----------|--------|
| REQ-GGE-001 | Registry occasion field on cart items | P0 | ✓ Done |
| REQ-GGE-002 | Occasion-aware occasion copy | P0 | ✓ Done |
| REQ-GGE-003 | Occasion-aware progress copy | P0 | ✓ Done |
| REQ-GGE-004 | Occasion-aware message CTA | P0 | ✓ Done |
| REQ-GGE-005 | Multi-registry grouping | P1 | ✓ Done |
| REQ-GGE-006 | Per-registry progress tracking | P1 | ✓ Done |
| REQ-GGE-007 | 16 registrant personas | P0 | ✓ Done |
| REQ-GGE-008 | Random persona assignment on preset load | P0 | ✓ Done |
| REQ-GGE-009 | Warm Patina styling — no yellow, no emoji, no rounded corners | P0 | ✓ Done |
| REQ-GGE-010 | Dark mode support | P1 | ✓ Done |
| REQ-GGE-011 | `registryOccasion` field on items | P0 | ✓ Done |
| REQ-GGE-012 | `registryName` includes occasion word | P0 | ✓ Done |
| REQ-GGE-013 | All copy via `getPatinaCopy` | P0 | ✓ Done |
| REQ-GGE-014 | Patina-mode exclusivity | P0 | ✓ Done |
| REQ-GGE-015 | Accessible editorial card (section, aria-label, progressbar) | P1 | ✓ Done |
| REQ-GGE-016 | Fallback copy for unknown occasions | P1 | ✓ Done |
| REQ-GGE-017 | Multi-registry grouping in card/grouped display modes | P1 | ✓ Done |
| REQ-GGE-018 | Occasion-aware delivery reassurance copy | P2 | Deferred |
| REQ-GGE-019 | Registry preset loads persona via `buildPresetCart` | P0 | ✓ Done |
| REQ-GGE-020 | No hardcoded "dream home" copy | P0 | ✓ Done |
| REQ-GGE-021 | Unified registry editorial card (replaces 3 banners) | P0 | ✓ Done |
| REQ-GGE-022 | Display name strips " Registry" suffix | P0 | ✓ Done |
| REQ-GGE-023 | GiftOptionsModal: note as hero, no checkbox soup | P0 | ✓ Done |
| REQ-GGE-024 | Single vs multi-item gift wrap UI | P0 | ✓ Done |
| REQ-GGE-025 | Note nudge: occasion-specific canned suggestions | P1 | ✓ Done |
| REQ-GGE-026 | Note nudge: Fisher-Yates shuffle on modal open | P1 | ✓ Done |
| REQ-GGE-027 | Occasion piped from registry card CTA to modal | P0 | ✓ Done |
| REQ-GGE-028 | Mixed cart scoping: modal filtered to one registry | P0 | ✓ Done |
| REQ-GGE-029 | `openGiftOptions` respects `modalDisplay` setting | P0 | ✓ Done |
| REQ-GGE-030 | `GiftOptionsModal` `renderMode="flyoutBody"` support | P1 | ✓ Done |
| REQ-GGE-031 | `openAsModal` abstraction for all popup/flyout routing | P1 | ✓ Done |

---

## Out of Scope

- Checkout page occasion banners
- Confirmation page occasion-aware messaging
- Atelier patina customization of occasion copy (Patina only)
- Note nudge per-Atelier-patina overrides
- Registry API integration (all data is client-side simulation)
- Occasion filtering in the Cart Builder (personas are randomly assigned on preset load)

---

## Related Documentation

| Doc | Covers |
|-----|--------|
| `docs/features/gifting-experience/REQUIREMENTS.md` | End-to-end gift flow: mark items, wrap, message, order summary, confirmation |
| `docs/features/gift-giver-experience/UAT.md` | 57 test cases across 11 suites |
| `src/data/patinaCopy.js` | All `giftGiver.*` copy keys + `GIFT_NOTE_SUGGESTIONS` export |
| `src/components/cart-page/CartPage.jsx` | `registryGroups` computation, editorial card JSX |
| `src/components/checkout/GiftOptionsModal.jsx` | Full modal implementation |
| `src/components/flyout/Flyout.jsx` | `ModalFlyoutContent`, gift flyout body wiring |
| `src/App.jsx` | `openAsModal`, `openGiftOptions`, `giftOccasion`, `giftRegistryName` state |
