# UAT Script: Gift Giver Experience

> Created: 2026-03-28 | Last updated: 2026-04-02 | v2.0.0

**Feature:** Occasion-Aware Registry Shopping (Gift Giver Experience)
**Mode:** Patina only (Today shows standard registry badges)

---

## In This Release

### What's New in v2.0.0

- Three separate registry UI blocks (occasion banner, progress banner, gift message prompt)
  merged into one unified Registry Editorial Card.
- Registrant name is now the hero — displayed in brand accent color at `text-2xl font-light`.
  "Registry" suffix stripped from the display name.
- Occasion copy rewritten from generic descriptions to anticipatory second-person voice
  ("They're going to love setting all of this up together.").
- GiftOptionsModal redesigned: note is the hero. Per-item "This is a gift" checkboxes removed.
  All eligible items auto-marked on open. Single vs multi-item gift wrap layout awareness.
- Note nudge: "Not sure what to say?" trigger reveals occasion-specific canned suggestions.
  8 per occasion, shuffled on open.
- Occasion piped from registry card CTA → App.jsx `giftOccasion` state → modal `occasion` prop.

### Prerequisites

- Patina mode enabled (Control Panel > General Layout > Patina)
- Gift Giver settings enabled: `giftOccasionBanner`, `giftMessagePrompt`, `giftRegistryProgress`
- Registry display mode set to `grouped` or `card` for grouped/card tests
- A registry Quick Start preset loaded (any preset tagged `isRegistry: true`)

---

## Test Suite 1: Occasion Copy

Tests that each of the 7 occasion types renders the correct copy in the editorial card.
Occasion copy is no longer a generic description — it pictures the moment of receiving.

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-001 | **Wedding occasion copy** | 1. Enable Patina mode and all Gift Giver settings. 2. Load a registry preset. 3. Reload until a wedding persona appears (e.g., "Nadia & Graham"). 4. Observe the occasion copy in the editorial card. | Occasion copy reads "They're going to love setting all of this up together." Display name reads "Nadia & Graham's Wedding" (no "Registry"). |
| TC-GGE-002 | **Baby occasion copy** | 1. Same setup. 2. Reload until a baby persona appears (e.g., "Jessica Nakamura"). | Occasion copy reads "Everything they need, ready before the little one arrives." Display name reads "Jessica Nakamura's Baby." |
| TC-GGE-003 | **Housewarming occasion copy** | 1. Same setup. 2. Reload until a housewarming persona appears (e.g., "Rohan Agarwal"). | Occasion copy reads "They're going to love coming home to these." Display name reads "Rohan Agarwal's Housewarming." |
| TC-GGE-004 | **Birthday occasion copy** | 1. Same setup. 2. Reload until a birthday persona appears (e.g., "Camille Desmond"). | Occasion copy reads "They had all of these in mind. They're going to love this." Display name reads "Camille Desmond's Birthday." |
| TC-GGE-005 | **Retirement occasion copy** | 1. Same setup. 2. Reload until a retirement persona appears (e.g., "Philip Calloway"). | Occasion copy reads "They're going to have all the time in the world to enjoy these." Display name reads "Philip Calloway's Retirement." |
| TC-GGE-006 | **Graduation occasion copy** | 1. Same setup. 2. Reload until a graduation persona appears (e.g., "Maya Reyes"). | Occasion copy reads "They're going to be ready for everything that comes next." Display name reads "Maya Reyes's Graduation." |
| TC-GGE-007 | **Anniversary occasion copy** | 1. Same setup. 2. Reload until an anniversary persona appears (e.g., "Catherine & Ben"). | Occasion copy reads "These are going to be part of the life they've built together." Display name reads "Catherine & Ben's Anniversary." |

---

## Test Suite 2: Gift Message Prompt

Tests the CTA text in the editorial card that opens GiftOptionsModal.

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-008 | **Wedding message prompt** | 1. Enable Patina mode + `giftMessagePrompt`. 2. Load a wedding registry preset. 3. Observe the CTA button in the editorial card. | CTA reads "Write a welcome note for the newlyweds" (or close variant from patinaCopy). Button is ghost-style: bordered, padded, uppercase tracking. |
| TC-GGE-009 | **Baby message prompt** | 1. Same setup with a baby persona. | CTA reads "Write a note for the new parents." |
| TC-GGE-010 | **Birthday message prompt** | 1. Same setup with a birthday persona. | CTA reads "Write a birthday message." or equivalent occasion-specific variant. |

---

## Test Suite 3: Progress Bar

Tests progress copy and bar rendering within the unified editorial card.

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-011 | **Wedding progress copy** | 1. Enable Patina mode + `giftRegistryProgress`. 2. Load a wedding registry preset with 3 items. 3. Observe the count line in the editorial card. | Count line reads "{count} of {totalRegistryItems} gifts fulfilled." Progress bar fill reflects `(3 / persona.totalItems) * 100` percentage. |
| TC-GGE-012 | **Baby progress copy** | 1. Same setup with a baby persona and 2 items. | Count line adapts for baby occasion. Progress bar reflects baby persona's total. |
| TC-GGE-013 | **Graduation progress copy** | 1. Same setup with a graduation persona. | Count line reads "{count} of {totalRegistryItems} gifts fulfilled." Progress copy reads "{count} gifts to start the next adventure." |
| TC-GGE-014 | **Progress percentage accuracy** | 1. Load a wedding persona with `totalItems: 24`. 2. Observe progress bar with 3 registry items in cart. | Progress bar shows approximately 12.5% fill (3/24). Percentage is visually reflected in bar width, not exceeding the `max-w-[200px]` container. |
| TC-GGE-015 | **Progress bar styling** | 1. Load any registry preset. 2. Observe the progress bar in the editorial card. | Bar height is 3px. Fill color matches `brand.uiColor`. Bar is horizontally centered. Max width is 200px. Track is a warm gray. |

---

## Test Suite 4: Registry Editorial Card Design

Tests the unified card design: layout, typography, styling, name format.

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-016 | **Unified card replaces three blocks** | 1. Enable Patina mode + all Gift Giver settings. 2. Load a registry preset. 3. Inspect the cart page registry UI. | A single `<section>` element renders. No three separate banners. No stacked background boxes. |
| TC-GGE-017 | **Full-width divider style** | 1. Same setup. 2. Inspect the section visually. | Section has `borderTop` and `borderBottom` lines. No background fill. No box shadow. No rounded corners. Spans full cart width. |
| TC-GGE-018 | **Name is the hero element** | 1. Same setup. 2. Inspect the registrant name. | Name renders at `text-2xl font-light` in brand accent color (`brand.uiColor`). It is visually the largest element in the section. |
| TC-GGE-019 | **Registry suffix stripped** | 1. Load a wedding registry with persona "Nadia & Graham." | Display name shows "Nadia & Graham's Wedding" — not "Nadia & Graham's Wedding Registry." |
| TC-GGE-020 | **Occasion copy below name** | 1. Same setup. 2. Observe layout order. | Occasion copy appears directly below the name at `text-sm` in muted text. Layout order: name → occasion copy → progress bar → count → CTA. |
| TC-GGE-021 | **CTA is a ghost button** | 1. Observe the CTA element. | CTA is a `<button>` element styled as a ghost button: visible border, internal padding, uppercase text, standard tracking. Not a plain text link. |
| TC-GGE-022 | **Individual feature flags respected** | 1. Disable only `giftRegistryProgress`. 2. Load a registry preset. | Progress bar and count line do not render. Name, occasion copy, and CTA still render. Section remains visible. |

---

## Test Suite 5: GiftOptionsModal Redesign

Tests the redesigned modal structure: note as hero, no gift checkboxes, auto-mark, single/multi wrap.

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-023 | **Modal opens with note section as hero** | 1. Open GiftOptionsModal from the registry editorial card CTA. | Modal header reads "Gift Message." The "Your note" textarea is the first and visually dominant element. No "This is a gift" per-item checkboxes visible anywhere. |
| TC-GGE-024 | **All eligible items auto-marked as gifts** | 1. Open GiftOptionsModal with a 3-item registry cart. 2. Inspect state — do not look for checkboxes to check. | All 3 items are auto-marked as gifts on open. No user action required to mark them. The modal proceeds directly to note and wrap. |
| TC-GGE-025 | **Note textarea: 6 rows, char count** | 1. Open modal. 2. Observe the textarea. | Textarea has 6 visible rows. A character count renders below it (e.g., "0 characters" or the count of any pre-filled text). |
| TC-GGE-026 | **Single-item gift wrap: inline checkbox** | 1. Load a preset with exactly 1 gift-eligible item. 2. Open GiftOptionsModal. | Gift wrap section shows a single inline checkbox with label "Add gift wrap +$9.50." No thumbnail. No row layout. |
| TC-GGE-027 | **Multi-item gift wrap: per-row layout** | 1. Load a preset with 2+ gift-eligible items. 2. Open GiftOptionsModal. | Gift wrap section shows label "Gift wrap · $9.50 per item" followed by per-item rows. Each row: thumbnail (48×48) + item name + toggle button ("+ Wrap" / "Added"). |
| TC-GGE-028 | **Wrap toggle state per item** | 1. Multi-item cart: open modal. 2. Click "+ Wrap" on one item. 3. Leave others unchanged. | Clicked item button changes to "Added" (with checkmark indicator). Other items remain at "+ Wrap." States are independent. |
| TC-GGE-029 | **Email notification checkbox** | 1. Open modal. 2. Observe below gift wrap section. | A single quiet checkbox line reads "Notify recipient when the gift ships." No bold header. No prominent visual treatment. |
| TC-GGE-030 | **Footer: Cancel and Done** | 1. Open modal. 2. Observe footer. | Footer has "Cancel" button (left) and "Done" button (right, CTA style). Cancel closes without saving. Done saves and closes. |
| TC-GGE-031 | **No icon in Patina header** | 1. Open modal in Patina mode. | Modal header reads "Gift Message" with no icon. Header is text only. |

---

## Test Suite 6: Note Nudge

Tests the "Not sure what to say?" canned suggestion feature.

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-032 | **Nudge trigger visible when block is hidden** | 1. Open GiftOptionsModal. 2. Observe the note section header area. | "Not sure what to say?" appears top-right of the note section. The nudge block itself is not visible. |
| TC-GGE-033 | **Clicking trigger reveals nudge block** | 1. Click "Not sure what to say?" | Nudge block appears below the textarea. It has a warm background tint and shows an italic suggestion message. "Not sure what to say?" trigger text disappears. |
| TC-GGE-034 | **"Another" cycles to next suggestion** | 1. Reveal nudge block. 2. Note the current suggestion. 3. Click the "Another" link (with RotateCcw icon). | A different suggestion appears in the nudge block. The previous suggestion is gone. |
| TC-GGE-035 | **"Use this" populates textarea and hides block** | 1. Reveal nudge block. 2. Click "Use this." | The suggestion text is copied into the textarea. The nudge block disappears. "Not sure what to say?" trigger reappears (or is permanently hidden — confirm behavior). |
| TC-GGE-036 | **Occasion-specific suggestions for wedding** | 1. Open modal from a wedding registry card. 2. Reveal nudge block. | Suggestion is wedding-specific in tone and vocabulary (e.g., references the couple, new life together, congratulations). Not a generic "great choice" message. |
| TC-GGE-037 | **Occasion-specific suggestions for baby** | 1. Open modal from a baby registry card. 2. Reveal nudge block. | Suggestion is baby-specific (references the new arrival, parents, wishing them joy and sleep). Not a wedding or generic message. |
| TC-GGE-038 | **Shuffle on open: different first suggestion** | 1. Open modal, reveal nudge, note the first suggestion. 2. Close modal. 3. Open modal again, reveal nudge. | The first suggestion differs from the previous session's first suggestion at least 3 out of 4 reopens (probabilistic, 7/8 chance). |
| TC-GGE-039 | **"Another" wraps at end of pool** | 1. Open modal. 2. Click "Another" 8 times (full pool cycle). | After 8 clicks, suggestions cycle back to the beginning. No JavaScript errors. No "undefined" or empty suggestion shown. |
| TC-GGE-040 | **Default fallback nudge without occasion** | 1. Open GiftOptionsModal via a path that does not pass an `occasion` prop (e.g., directly from a non-registry gift icon). 2. Reveal nudge block. | Nudge block shows a generic warm suggestion (not occasion-specific). No errors. No empty text. |

---

## Test Suite 7: Multi-Registry Cart

Tests that multiple registries in the cart each render their own editorial card.

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-041 | **Two registries, different occasions** | 1. Enable Patina mode + all Gift Giver settings. 2. Load a registry preset (first registry). 3. Manually add items with a different `registryName` and `registryOccasion`. 4. Observe the cart page. | Two separate editorial cards render, each with its own name, occasion copy, progress bar, and CTA. |
| TC-GGE-042 | **Each card uses its own occasion copy** | 1. Same setup with a wedding registry and a baby registry. | Wedding card shows wedding occasion copy. Baby card shows baby occasion copy. No cross-contamination. |
| TC-GGE-043 | **Multi-registry grouped mode** | 1. Set `registryDisplay` to `grouped`. 2. Load a cart with items from two different registries. | Two separate group sections render, each with its own header showing the full registry name. |
| TC-GGE-044 | **Multi-registry card mode** | 1. Set `registryDisplay` to `card`. 2. Load a cart with items from two different registries. | Two separate card containers render, each with its own heading and delivery reassurance copy. |

---

## Test Suite 8: Dark Mode

Tests all new v2 UI elements in dark mode.

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-045 | **Editorial card in dark mode** | 1. Enable Patina mode + dark mode. 2. Enable all Gift Giver settings. 3. Load a registry preset. | Section border lines are `#3a3530`. No background fill. Registrant name is still in brand accent color (verify it's readable against dark canvas). Occasion copy text is `#b8a99a` or `#8a827b`. |
| TC-GGE-046 | **Progress bar dark mode** | 1. Same setup. 2. Observe progress bar. | Track color is `#3a3530`. Fill is brand-colored. Count text is muted warm gray. All readable against dark canvas. |
| TC-GGE-047 | **GiftOptionsModal dark mode** | 1. Enable dark mode. 2. Open GiftOptionsModal. | Modal background is dark (`#242120` or similar). Textarea has dark background with light text. Nudge block uses dark surface tint. No white boxes on dark canvas. |

---

## Test Suite 9: Mode Switching

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-048 | **Switch from Patina to Today** | 1. Enable Patina mode + all Gift Giver settings. 2. Load a registry preset and observe the editorial card. 3. Switch to Today mode. | Editorial card disappears entirely. Standard registry badges/groups/cards render based on `registryDisplay` setting. No occasion-specific copy visible. |
| TC-GGE-049 | **Today mode: no editorial card** | 1. Start in Today mode with a registry preset loaded. | No editorial card renders. No occasion copy. No gift message CTA from the card. Standard registry display behavior intact. |

---

## Test Suite 10: Mobile Layout

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-050 | **Editorial card: mobile viewport** | 1. Enable device preview (mobile 375px). 2. Enable Patina mode + all Gift Giver settings. 3. Load a registry preset. | Editorial card renders full-width within the mobile viewport. Registrant name does not overflow or truncate. Occasion copy wraps cleanly. Progress bar fits within max-w constraint. No horizontal overflow. |
| TC-GGE-051 | **GiftOptionsModal: mobile viewport** | 1. Same mobile setup. 2. Open GiftOptionsModal. | Modal fills the viewport appropriately. Textarea and per-item rows are readable. No layout breaks. CTA button is full-width or appropriately sized. |

---

## Test Suite 11: Registry Display Modes and Edge Cases

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| TC-GGE-052 | **Registry display: off** | 1. Set `registryDisplay` to `off`. 2. Enable Patina mode + Gift Giver settings. 3. Load a registry preset. | Registry items render inline with regular items. Editorial card still renders (it is independent of `registryDisplay`). |
| TC-GGE-053 | **Registry display: badge** | 1. Set `registryDisplay` to `badge`. 2. Same setup. | Registry items render inline with badge indicator. Editorial card renders above the item list. |
| TC-GGE-054 | **Persona randomization** | 1. Load a registry preset 5 times, noting the persona name each time. | At least 2 different persona names appear across 5 loads. Names match the REGISTRY_PERSONAS pool exactly (no typos, no old names). |
| TC-GGE-055 | **Empty cart after removing all registry items** | 1. Load a registry preset. 2. Remove all items from the cart. | Editorial card disappears. Empty cart landing page renders normally. |
| TC-GGE-056 | **Single registry item** | 1. Load a registry preset with only 1 item. | Editorial card renders. Progress bar shows a small but visible fill. Count line reads "1 of {totalRegistryItems} gifts fulfilled." No layout issues. |
| TC-GGE-057 | **Unknown occasion fallback** | 1. Using dev tools, manually set `registryOccasion` to `"unknown"` on a registry item. 2. Observe the editorial card. | Fallback copy renders without errors. No "undefined" text. No console errors. |

---

## Related Documentation

| Doc | Covers |
|-----|--------|
| [Gift Giver Experience — Requirements](REQUIREMENTS.md) | 27 requirements for occasion-aware registry shopping |
| [Gifting Experience — UAT](../gifting-experience/UAT.md) | Gift options modal, wrap, message, confirmation page tests |
| [Gift Card Quick Add — UAT](../gift-card-quick-add/UAT.md) | Gift card widget and GiftCardModal tests |
