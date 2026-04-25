# Gift Registry — Requirements

> Feature: Gift registry display modes for cart items
> Source: `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/CartItemRow.jsx`
> Data: `src/data/roomPresets.js` (Gift Registry preset)

---

## Description

Gift Registry is a visual treatment system for cart items that originate from a wedding,
baby, or housewarming registry. When a customer purchases items from a registry, the cart
can display those items with special visual cues — a ribbon badge, a grouped section, or
dedicated registry cards — depending on the `registryDisplay` setting.

Registry items are created by the Cart Builder's "Gift Registry" preset, which stamps
`isRegistry: true` and a `registryName` on each item. The feature is purely presentational
in Patina (no backend registry system).

Patina mode also supports a **Registry Completion Discount** (15% off unfulfilled items)
via the `registryCompletion` setting, simulating the post-event discount that WSI offers
registrants who are signed in and have passed their event date. The full implementation —
including the `RegistryCompletionBanner`, the auto sign-in behavior, the backorder 60-day
gate, and the excluded items footnote — is documented in
[registry-completion/REQUIREMENTS.md](../registry-completion/REQUIREMENTS.md) and
[registry-completion-discount/REQUIREMENTS.md](../registry-completion-discount/REQUIREMENTS.md).

---

## Requirements

### Registry Display Modes

1. **Off** (`registryDisplay: 'off'`): No visual distinction. Registry items render as normal cart items.
2. **Badge** (`registryDisplay: 'badge'`): A gift bow icon in a lilac circle renders at the top-right corner of each registry item's product image. The registrant's name appears below the image.
3. **Grouped** (`registryDisplay: 'grouped'`): Registry items are pulled out of the normal delivery-grouped flow and rendered in a dedicated "Registry Items" section at the top of the cart, above non-registry items.
4. **Card** (`registryDisplay: 'card'`): Registry items render in a styled card section with a distinct visual treatment, separate from non-registry items.
5. In Grouped and Card modes, non-registry items are filtered out of the registry section and rendered normally below.
6. In Badge mode, registry items remain in their normal delivery group position (not separated).

### Registry Completion Discount

7. When `registryCompletion` is `'eligible'`, the `RegistryCompletionBanner` renders above the cart. It shows the occasion-aware section label ("YOUR WEDDING REGISTRY"), the discount confirmation ("15% registry discount applied"), and the expiry date.
8. The banner surfaces per-item availability issues: NLA items ("No longer available — this item won't ship with your order") and backorder items (60-day gate, with date and discount carry-through reassurance). Excluded items are shown as a footnote with an info popover.
9. When `registryCompletion` is `'expired'`, the banner shows "Your completion discount window has closed." The `SignInBanner` also shows an expired greeting for 30 days after the window closes.
10. The completion discount is only visible in Patina mode (`DS.isPatina`).
11. Registry completion discount is 15%, applied as a system promo `_REGCOMP15`.
12. The "Complete the Registry" Cart Builder preset auto signs in as Nadia Graham (`nadia.graham@example.com`) when it loads — registry completion requires authentication.

### Group Gifting Nudge

12. In Patina mode, registry items priced over $500 show a "Group Gifting" nudge suggesting the purchaser invite others to contribute.
13. The group gifting nudge is controlled by the `giftGroupGifting` setting.

---

## Setting Keys

| Key | Type | Default | Options | Description |
|-----|------|---------|---------|-------------|
| `registryDisplay` | string | `'off'` | `'off'`, `'badge'`, `'grouped'`, `'card'` | Visual treatment for registry items |
| `registryCompletion` | string | `'off'` | `'off'`, `'eligible'`, `'expired'` | Registry completion discount state |
| `giftGroupGifting` | boolean | — | — | Show group gifting nudge for high-value registry items |

---

## Copy Keys

No dedicated patinaCopy keys for registry display. The feature uses hardcoded English copy for the banner and badge. Atelier patinas inherit the default treatment.

---

## Screen IDs

No dedicated screen ID for registry display modes. Registry items render within the cart page (`PAGE-CART`).

---

## Dark Mode Notes

- Badge mode: The lilac circle and gift bow icon adapt to dark backgrounds with adjusted opacity.
- Grouped/Card sections: Use the same dark mode treatment as standard delivery groups (dark card backgrounds, light text, adapted borders).
- Completion discount banner: Uses amber/warm tones that remain visible on dark backgrounds.

---

## Mobile Notes

- All four display modes render correctly on 375px viewports.
- Grouped and Card modes stack naturally in the single-column mobile layout.
- Badge icon scales proportionally with the product image container.

---

## Technical Notes

- Registry items are identified by `item.isRegistry === true`, set during cart building by the Gift Registry preset in `roomPresets.js`.
- `registryName` is stored on each item (e.g., "Sarah & James") and displayed in badge mode below the product image.
- In Grouped and Card modes, `CartPage.jsx` splits items into two arrays: `registryItems` (filtered by `isRegistry`) and `nonRegistryItems` (the rest). Badge and Off modes render all items in the normal flow.
- The `registryCompletion` setting is a 3-state enum: `'off'` (normal), `'eligible'` (show discount banner with percentage), `'expired'` (show window-closed message).
- The completion discount percentage comes from `registryItems[0].completionDiscount` and the window end from `registryItems[0].completionWindowEnd`.
