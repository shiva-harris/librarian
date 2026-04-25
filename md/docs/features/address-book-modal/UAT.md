# Address Book Modal — UAT Test Cases

> Feature: address-book-modal | Source: PATINA-068 | Status: Done

---

## Prerequisites

- Sign in (address book is for signed-in users only).
- Load a cart and navigate to checkout.
- Click on the shipping address section to open the address book modal.

---

## Test Cases

### Modal Display

### TC-001: Modal Opens

1. Click the shipping address "Change" link or address card on checkout.
2. **Expected:** Address book modal opens as a centered overlay (desktop) or full-screen
   sheet (mobile). Focus is trapped inside the modal. 100 addresses are listed.

### TC-002: Address Count

1. Observe the modal header.
2. **Expected:** Header shows the address count (e.g., "100 Addresses"). Count excludes
   the virtual registrant entry.

### TC-003: Registrant Entry Pinned

1. Observe the address list.
2. **Expected:** Registrant (virtual) entry is always at position 0, with a gift icon
   and "Registry Address" label. It remains pinned even when searching or reordering.

### TC-004: Close via Escape

1. Press the Escape key.
2. **Expected:** Modal closes. Focus returns to the triggering element.

### TC-005: Close via Backdrop

1. Click the backdrop overlay outside the modal.
2. **Expected:** Modal closes.

### TC-006: Focus Trap

1. With the modal open, press Tab repeatedly.
2. **Expected:** Focus cycles within the modal (search input, address rows, buttons).
   Focus never escapes to elements behind the modal (WCAG 2.1 SS2.1.1).

### TC-007: Shift+Tab Focus Cycle

1. Press Shift+Tab repeatedly.
2. **Expected:** Focus cycles backward within the modal. Wraps from the first to the
   last focusable element.

### Search

### TC-008: Search by Name

1. Type a recipient name (e.g., "Smith") in the search field.
2. **Expected:** List filters to show only addresses with "Smith" in the name. Registrant
   entry remains visible (immune to search).

### TC-009: Search by City

1. Type a city name (e.g., "San Francisco").
2. **Expected:** List filters to matching cities.

### TC-010: Search by State

1. Type a state abbreviation (e.g., "CA").
2. **Expected:** List filters to California addresses.

### TC-011: Search by ZIP

1. Type a ZIP code (e.g., "94102").
2. **Expected:** List filters to matching ZIP codes.

### TC-012: Search by Phone

1. Type a phone number fragment.
2. **Expected:** List filters to matching phone numbers.

### TC-013: Search — Case Insensitive

1. Type "smith" (lowercase).
2. **Expected:** Same results as searching "Smith." Search is case-insensitive.

### TC-014: Search — Empty Query

1. Clear the search field.
2. **Expected:** All 100 addresses display (plus registrant at top).

### TC-015: Search — No Results

1. Type a string that matches no addresses (e.g., "XYZNOADDRESS").
2. **Expected:** Empty list with no addresses shown (except the registrant entry which
   is always visible).

### Recently Used

### TC-016: Recently Used — Enabled

1. Set `showLastUsed` to `true` in the Control Panel.
2. Open the address book with no search query.
3. **Expected:** Up to 3 recently-used addresses (those with `isDefault` flag) appear
   at the top of the list, above the alphabetically sorted addresses.

### TC-017: Recently Used — Disabled

1. Set `showLastUsed` to `false`.
2. Open the address book.
3. **Expected:** Addresses appear in their default order without recently-used pinning.

### TC-018: Recently Used — Not Applied During Search

1. Set `showLastUsed` to `true`.
2. Type a search query.
3. **Expected:** Recently-used reordering is suppressed during search. Results are
   filtered by relevance only.

### A-Z Quick Navigation

### TC-019: Alpha Index Visible

1. Set `showAlphaIndex` to `true` (default).
2. Open the address book.
3. **Expected:** An A-Z alphabetical index is visible alongside the address list.

### TC-020: Alpha Index Click

1. Click the letter "M" in the alpha index.
2. **Expected:** Address list scrolls to the first address whose name starts with "M."

### TC-021: Alpha Index Hidden

1. Set `showAlphaIndex` to `false`.
2. Open the address book.
3. **Expected:** No alpha index visible.

### Address Selection

### TC-022: Select an Address

1. Click on any address in the list.
2. **Expected:** Address is selected (radio button or highlight). The selected address
   populates the checkout shipping section.

### TC-023: Selected Address Indicator

1. Open the modal with an address already selected.
2. **Expected:** The currently selected address has a visual indicator (radio selected,
   highlight, or checkmark).

### TC-024: Select Different Address

1. Select address A, then select address B.
2. **Expected:** Address B becomes selected. Address A loses its selection indicator.
   Checkout shipping updates to address B.

### Add New Address

### TC-025: Add New Address Button

1. Click "Add New Address" at the top of the modal.
2. **Expected:** `InlineAddressForm` renders within the modal (lazy-loaded). Form fields:
   Full Name, Street, Apt/Suite, City, State, ZIP, Phone.

### TC-026: Escape Closes Add Form First

1. Open the Add New Address form.
2. Press Escape.
3. **Expected:** The form closes, returning to the address list. The modal itself stays
   open. A second Escape closes the modal.

### TC-027: Add New Address — Form Fields

1. Open the Add New Address form.
2. **Expected:** Form shows all required fields: Full Name, Street Address, Apt/Suite
   (optional), City, State, ZIP, Phone.

### Multi-Ship Entry Point

### TC-028: Ship to Multiple Addresses Link

1. With `holidayMode` enabled, observe the address book modal.
2. **Expected:** "Ship to Multiple Addresses" link is visible.

### TC-029: Multi-Ship Link Opens Panel

1. Click "Ship to Multiple Addresses" in the address book modal.
2. **Expected:** Address book modal closes. MultiShipPanel opens.

### Layout Modes

### TC-030: Rows Layout

1. Set `addressLayout` to `'rows'`.
2. Open the address book.
3. **Expected:** Addresses render in a compact list format with name, street, city/state/ZIP
   on separate lines per row.

### Dark Mode

### TC-031: Dark Mode — Modal Container

1. Enable dark mode in Patina mode.
2. Open the address book.
3. **Expected:** Modal container uses dark surface colors via `DS.modal.container`.
   Background is dark, text is light.

### TC-032: Dark Mode — Link Color

1. Dark mode, observe any links in the modal.
2. **Expected:** Link color is `#7db8d4` (warm sky) instead of standard link blue.

### TC-033: Dark Mode — Search Input

1. Dark mode, observe the search input.
2. **Expected:** Input has dark background (`#1e1b18`), warm border (`#3a3533`),
   light text (`#f5f0eb`), muted placeholder (`#7a726b`).

### Mobile

### TC-034: Mobile — Full-Screen Sheet

1. Enable Device Preview (mobile, 375px).
2. Open the address book.
3. **Expected:** Modal renders full-screen with sheet-up animation. No centered overlay.

### TC-035: Mobile — Search Usable

1. On mobile, type in the search field.
2. **Expected:** Search filters correctly. Keyboard doesn't obscure the results.
   List is scrollable.

### TC-036: Mobile — Add New Address Stacking

1. On mobile, open the Add New Address form.
2. **Expected:** All form fields stack vertically (full-width). City/State/ZIP row
   stacks instead of side-by-side. Input padding is `p-3` (compact).

### Atelier Patina

### TC-037: Patina — Copy Adaptation

1. Set styling mode to an Atelier patina (e.g., Neon, Meadow).
2. Open the address book.
3. **Expected:** Modal heading uses patina-specific copy from `getPatinaCopy()`.
   Font family and casing match the patina's tone style.

### TC-038: Galleria — Modal Overrides

1. Set styling mode to Galleria.
2. Open the address book.
3. **Expected:** Heading and buttons use Galleria-specific override components
   (`GalleriaModalHeading`, `GalleriaModalButton`) with distinct visual styling.

### Screen ID

### TC-039: Screen ID Badge

1. Enable Screen IDs in the Control Panel.
2. Open the address book.
3. **Expected:** `MODAL-ADDR-LIST` badge is visible on the modal.

### Edge Cases

### TC-040: Guest Checkout — No Address Book

1. Proceed as guest (not signed in).
2. **Expected:** No address book modal. Guest users see the inline address form
   directly. The address book is for signed-in users only.

### TC-041: Rapid Search Typing

1. Type quickly in the search field (e.g., paste a long string).
2. **Expected:** Filtering is responsive without lag. No flicker or partial results.
   `useMemo` ensures efficient re-filtering.

### TC-042: 100+ Addresses — Scroll Performance

1. Open the modal with 100 addresses loaded.
2. Scroll through the entire list rapidly.
3. **Expected:** Smooth scrolling. No jank or dropped frames. Addresses render
   correctly throughout the list.
