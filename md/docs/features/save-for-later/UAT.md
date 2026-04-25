# Save for Later -- UAT Test Plan

> Source tickets: PATINA-056, PATINA-057, PATINA-058
> Components: `App.jsx`, `CartPage.jsx`, `CartItemRow.jsx`

## Prerequisites

- Cart loaded with at least 3 items via Cart Builder preset (e.g., "Living Room").
- User is signed out (guest mode).
- Styling mode: Patina (default).

---

## Happy Path

### TC-SFL-001: Save an item for later

1. Load a Cart Builder preset with 3+ items.
2. On a standard item row, click "Save for Later" action link.
3. **Verify**: item disappears from the active cart.
4. **Verify**: "Saved for Later" section appears below the cart with the item.
5. **Verify**: cart subtotal, tax, and quantity badge update (item excluded).

### TC-SFL-002: Move a saved item back to cart

1. With at least one item in SFL, click "Move to Cart" on a saved item.
2. **Verify**: item reappears in the active cart with correct price/attributes.
3. **Verify**: SFL count decrements. If SFL is now empty, the section hides.
4. **Verify**: cart totals recalculate to include the restored item.

### TC-SFL-003: Remove a saved item permanently

1. With at least one item in SFL, click "Remove" on a saved item.
2. **Verify**: item is permanently deleted from SFL.
3. **Verify**: item does NOT reappear in the active cart.

### TC-SFL-004: SFL on empty cart page

1. Save all items for later so the active cart is empty.
2. **Verify**: empty cart message displays ("Your cart is empty").
3. **Verify**: SFL section is visible below the empty cart message with all saved items.
4. **Verify**: "Move to Cart" and "Remove" actions work from the empty cart state.

### TC-SFL-005: SFL excluded from cart calculations

1. Note the cart subtotal with 3 items.
2. Save one item for later.
3. **Verify**: subtotal decreases by that item's line total (price x qty).
4. **Verify**: tax recalculates based on the new subtotal.
5. **Verify**: cart quantity badge in the masthead decreases.

---

## Display Modes

### TC-SFL-010: Rows mode (default)

1. Ensure `savedForLaterDisplay` is set to `'rows'` (default).
2. Save 2-3 items for later.
3. **Verify**: SFL items render as full-width list rows with image, name, price, and action links.

### TC-SFL-011: Cards mode

1. Change `savedForLaterDisplay` to `'cards'` in Control Panel.
2. Save 2-3 items for later.
3. **Verify**: SFL items render as a horizontal card carousel.
4. **Verify**: each card shows product image, name, and price.
5. **Verify**: carousel scrolls horizontally when more items than viewport width.

### TC-SFL-012: Toggle between modes

1. Save 3 items for later in rows mode.
2. Switch to cards mode via Control Panel.
3. **Verify**: display updates immediately without losing SFL items.
4. Switch back to rows mode.
5. **Verify**: same items, correct display.

---

## Sign-In Restore

### TC-SFL-020: Restore on cart page sign-in

1. Start with an empty SFL list (no saved items).
2. Sign in via the masthead "Sign In" link (not checkout gate).
3. **Verify**: 2-3 items appear in the SFL section.
4. **Verify**: restored items have product images, names, and prices from the current brand's catalog.

### TC-SFL-021: No restore when SFL already populated

1. Save 2 items for later manually.
2. Sign in via the masthead.
3. **Verify**: SFL still has exactly 2 items (no additional items restored).

### TC-SFL-022: No restore from checkout gate

1. Start with an empty SFL list. Load a cart with items.
2. Click "Proceed to Checkout" to trigger the checkout sign-in gate.
3. Sign in via the gate modal.
4. **Verify**: SFL remains empty. No items were restored.
5. **Verify**: cart items are unchanged (guest cart wins).

### TC-SFL-023: Brand-specific restore

1. Switch to Williams-Sonoma brand.
2. Sign in with empty SFL.
3. **Verify**: restored SFL items are WS products (kitchen, tabletop, etc.).
4. Sign out. Switch to West Elm.
5. Sign in again with empty SFL.
6. **Verify**: restored SFL items are WE products (furniture, modern decor, etc.).

---

## Edge Cases

### TC-SFL-030: Special items cannot be saved

1. Add a gift card, free swatch, or donation item to the cart.
2. **Verify**: "Save for Later" action link is NOT shown on these items.
3. **Verify**: only "Remove" is available.

### TC-SFL-031: SFL survives brand switch

1. Save 2 items for later in Pottery Barn.
2. Switch brand to West Elm via Control Panel.
3. **Verify**: SFL items persist (same items, same count).

### TC-SFL-032: SFL lost on page refresh

1. Save 3 items for later.
2. Refresh the browser page (F5).
3. **Verify**: SFL is empty (state is in-memory only, not persisted).

---

## Dark Mode

### TC-SFL-040: SFL section in dark mode

1. Enable dark mode (Ctrl+Shift+M) in Patina styling mode.
2. Save 2 items for later.
3. **Verify**: SFL section has dark card surfaces (`#242120` range).
4. **Verify**: text is light (`#f5f0eb` range) and readable.
5. **Verify**: action links use adapted dark-mode link color (not brand primary).
6. **Verify**: hover state brightens link color for interactive feedback.

### TC-SFL-041: Card mode in dark mode

1. Enable dark mode. Switch `savedForLaterDisplay` to `'cards'`.
2. Save 3 items for later.
3. **Verify**: card backgrounds are dark. Text and prices are legible.

---

## Mobile

### TC-SFL-050: SFL on mobile viewport

1. Enable Device Preview (mobile, 375px).
2. Save 2 items for later.
3. **Verify**: SFL items stack in a single column.
4. **Verify**: no horizontal overflow.
5. **Verify**: action links ("Move to Cart", "Remove") have adequate tap targets.

### TC-SFL-051: Card carousel on mobile

1. Enable Device Preview. Switch to cards mode.
2. Save 4+ items for later.
3. **Verify**: carousel scrolls horizontally on touch/swipe.
4. **Verify**: scrollbar is hidden (clean mobile experience).

---

## Brand Variants

### TC-SFL-060: SFL across all 8 active brands

For each brand (PB, WS, WE, PBK, PBT, MG, RJ, GR):

1. Switch to the brand.
2. Load a preset, save an item for later.
3. **Verify**: SFL section renders with correct brand colors on action links.
4. **Verify**: no visual regressions (text contrast, layout alignment).
