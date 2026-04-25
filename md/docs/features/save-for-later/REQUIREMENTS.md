# Save for Later

> Source tickets: PATINA-056, PATINA-057, PATINA-058

## Description

Move items between the active cart and a Save for Later (SFL) list. SFL items are
excluded from all cart calculations (subtotal, tax, shipping, quantity count). The
SFL list displays in two modes -- horizontal card carousel or full-width list rows --
and appears on both the filled cart page and the empty cart page. On sign-in from the
cart page (not the checkout gate), 2-3 items are restored from the user's account if
the SFL list is empty.

This is a simulation -- SFL state lives in React memory (`useState` in App.jsx) and
is lost on page refresh. There is no localStorage or server-side persistence.

## Requirements

1. **REQ-SFL-001** -- "Save for Later" action link on each cart item row (hidden for
   special items: gift cards, swatches, donations).
2. **REQ-SFL-002** -- Moving an item to SFL removes it from the cart and preserves
   all attributes (price, quantity, personalization, protection plan, delivery type).
3. **REQ-SFL-003** -- "Move to Cart" action on each SFL item restores it to the active
   cart with all original attributes.
4. **REQ-SFL-004** -- "Remove" action on each SFL item permanently deletes it from
   the SFL list.
5. **REQ-SFL-005** -- SFL items excluded from subtotal, tax, shipping calculations,
   and the cart quantity badge count.
6. **REQ-SFL-006** -- Two display modes controlled by `savedForLaterDisplay` setting:
   - `'rows'` (default): full-width list rows matching the cart item row layout.
   - `'cards'`: horizontal card carousel with product image, name, and price.
7. **REQ-SFL-007** -- SFL section visible on the empty cart page when saved items exist.
8. **REQ-SFL-008** -- On sign-in from cart page (banner or masthead), restore 2-3
   random products from the current brand's catalog if the SFL list is empty. Products
   are selected from common furniture/decor types (sofa, lamp, rug, dining table,
   accent chair, duvet cover, throw pillow, vase).
9. **REQ-SFL-009** -- On sign-in from checkout gate, SFL restore is suppressed. This
   prevents surprise cart inflation at the point of purchase.
10. **REQ-SFL-010** -- SFL state survives brand switches (React state persists across
    brand changes within the same session).

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `savedForLaterDisplay` | string | `'rows'` | SFL display mode: `'rows'` (list) or `'cards'` (carousel) |
| `darkMode` | boolean | `false` | Dark mode toggle for Patina and Galleria |

## Copy Keys

| Key | Used In |
|-----|---------|
| `cart.savedForLaterHeading` | Section heading ("Saved for Later" / "Save For Later") |
| `cart.moveToCart` | Action link text on SFL items |
| `cart.removeItem` | Remove action text on SFL items |

## Screen IDs

| Screen ID | Description |
|-----------|-------------|
| `CART-EMPTY` | Empty cart landing page (SFL section visible when items exist) |
| `CART-FILLED` | Filled cart page (SFL section below delivery groups) |

## Dark Mode Notes

- SFL action link uses `isDark ? darkLinkColor : brand.primaryColor` for text color.
- Hover state brightens to `#a0d4ec` in dark mode.
- SFL section inherits dark card surfaces (`#242120`) and warm text (`#f5f0eb`) from
  the parent CartPage's `.patina-dark` wrapper.
- Card mode backgrounds adapt via `isDark` conditional styling.

## Mobile Notes

- SFL section uses full-width layout on mobile; items stack in a single column.
- Card carousel scrolls horizontally with hidden scrollbar (`.hide-scrollbar`).
- "Save for Later" action link wraps to a new line in narrow viewports.
- Touch targets on action links meet the 44px minimum tap area.

## Technical Notes

- **State location**: `useState` array in `App.jsx` (`savedItems` / `setSavedItems`).
- **Move to SFL**: `onSaveForLater(itemKey)` removes from cart, pushes to SFL array.
- **Move to cart**: `onMoveToCart(item)` removes from SFL, adds back to cart.
- **Sign-in restore**: `handleSignIn()` in App.jsx checks `savedItems.length === 0`
  before restoring. Uses `getRandomProduct(brandId, typeId)` from the catalog index.
- **Checkout gate bypass**: `handleCheckoutGateComplete()` sets auth state directly
  without calling the SFL restore logic.
- **Not persisted**: SFL is in-memory only. Lost on page refresh.
- **Display rendering**: Inline in `CartPage.jsx` (not a standalone component).
  The `savedForLaterDisplay` setting switches between card and row rendering paths.
