# Address Book Layout — Requirements

> Feature: A/B test for address book display (rows vs tiles)
> Source: `src/components/checkout/AddressBookModal.jsx`, `src/components/checkout/CheckoutPage.jsx`

---

## Description

The Address Book supports two layout modes for displaying saved addresses: traditional
**rows** (list view) and visual **tiles** (card grid). This A/B-testable toggle lets
stakeholders compare which layout converts better for returning customers with many
saved addresses.

The rows layout is a vertical list with address details stacked inline — familiar,
scannable, and compact. The tiles layout renders each address as a visual card with
more whitespace and a grid arrangement — easier to compare at a glance but takes more
vertical space.

Both layouts support the same interactions: select an address, open multi-ship, add a
new address, and alphabetical index navigation.

---

## Requirements

### Layout Modes

1. **Rows** (`addressLayout: 'rows'`): Addresses render as a vertical list. Each row shows recipient name, street, city/state/ZIP, and a radio selector. Default mode.
2. **Tiles** (`addressLayout: 'tiles'`): Addresses render as a card grid. Each card shows the same information but with more whitespace and visual separation.
3. The layout mode is toggled via Control Panel under "Checkout Page > Change Address."
4. Both layouts display all 100 saved addresses from the address book.
5. Both layouts support selecting an address via click/tap.
6. Both layouts show the selected address with a visual indicator (radio button fill or card highlight).

### Address Book Modal

7. The Address Book Modal opens when the user clicks "Change" on the shipping address section of checkout.
8. The modal renders at full height with scrollable content.
9. An alphabetical index sidebar enables quick navigation to addresses by last name initial.
10. A "Last Used" indicator highlights the most recently selected address.
11. The "Add New Address" button opens the inline address form.
12. The "Ship to Multiple Addresses" link opens the MultiShipPanel.

### Interaction Parity

13. Selecting an address in either layout closes the modal and updates the checkout shipping address.
14. The alphabetical index works in both layouts (scrolls to the section).
15. Search/filter behavior (if any) works identically in both layouts.

---

## Setting Keys

| Key | Type | Default | Options | Description |
|-----|------|---------|---------|-------------|
| `addressLayout` | string | `'rows'` | `'rows'`, `'tiles'` | Address book display layout |

---

## Copy Keys

No patinaCopy keys specific to address layout mode. The address book uses standard checkout copy.

---

## Screen IDs

| ID | Description |
|----|-------------|
| `MODAL-ADDRESS-BOOK` | The address book modal overlay |

---

## Dark Mode Notes

- Both layouts adapt to dark mode: dark card backgrounds, light text, adapted borders.
- Selected address highlight uses brand color with appropriate contrast.
- Alphabetical index sidebar adapts to dark backgrounds.

---

## Mobile Notes

- On 375px, tiles mode should not cause horizontal overflow — cards stack vertically or use a single-column grid.
- Rows mode renders naturally in a single column.
- The alphabetical index may be hidden or collapsed on very narrow viewports.

---

## Technical Notes

- The `addressLayout` prop is passed from App.jsx through CheckoutPage to AddressBookModal.
- Address data comes from `src/data/addresses.js` which generates 100 random addresses via `generateRandomAddresses(100)`.
- The modal renders conditionally based on `addressLayout === 'rows'` vs `'tiles'` in `AddressBookModal.jsx` (line 292+).
- Both layouts receive the same props: `addresses`, `selectedId`, `onSelect`, `onClose`, `DS`, `brand`, `showAlphaIndex`, `showLastUsed`.
