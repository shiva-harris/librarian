# Address Book Layout — UAT Test Cases

> Feature: A/B test for address book display (rows vs tiles)
> Source: `src/components/checkout/AddressBookModal.jsx`

---

## Prerequisites

- Patina running with a signed-in user (address book requires saved addresses)
- Navigate to checkout page
- Control Panel accessible for toggling `addressLayout`

---

## Test Cases

### 1. Rows Layout (Default)

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | Default layout is rows | Verify `addressLayout` is 'rows'. Navigate to checkout, click "Change" on shipping address. | Address Book modal opens with vertical list layout. Each address is a row with name, street, city/state/ZIP. |
| 1.2 | Select an address | Click on an address row. | Radio button fills. Modal closes. Checkout shipping section updates to selected address. |
| 1.3 | Scroll through 100 addresses | Scroll the address list. | All 100 addresses are accessible. List scrolls smoothly. |
| 1.4 | Alphabetical index | Click a letter in the alphabetical sidebar. | List scrolls to addresses starting with that letter's last name. |
| 1.5 | Last Used indicator | Open address book after previously selecting an address. | The most recently used address shows a "Last Used" indicator. |

### 2. Tiles Layout

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | Switch to tiles | Set `addressLayout` to 'tiles' in Control Panel. Open address book. | Addresses render as a card grid instead of a list. Each card shows address details with more whitespace. |
| 2.2 | Select from tiles | Click on an address card. | Card highlights with brand color. Modal closes. Checkout shipping section updates. |
| 2.3 | Visual comparison | Compare tiles vs rows. | Tiles have distinct card borders, more padding, grid arrangement. Rows are compact, stacked vertically. |
| 2.4 | Alphabetical index in tiles | Click a letter in the sidebar. | Grid scrolls to the section with matching last name initial. |
| 2.5 | Scroll through 100 addresses | Scroll the address grid. | All 100 addresses accessible. Grid scrolls smoothly. |

### 3. Mode Switching

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | Switch rows to tiles | Start in rows mode. Open address book, close it. Switch to tiles. Reopen. | Layout changes to tiles. Previously selected address remains selected. |
| 3.2 | Switch tiles to rows | Start in tiles mode. Open address book, close it. Switch to rows. Reopen. | Layout changes to rows. Selected address preserved. |

### 4. Shared Interactions

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | Add New Address | Open address book in either layout. Click "Add New Address." | Inline address form opens (same behavior in both layouts). |
| 4.2 | Multi-Ship link | Open address book. Click "Ship to Multiple Addresses." | MultiShipPanel opens (same in both layouts). |
| 4.3 | Close via X | Open address book. Click X close button. | Modal closes without changing the selected address. |
| 4.4 | Close via Escape | Open address book. Press Escape. | Modal closes. |

### 5. Dark Mode

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | Rows in dark mode | Enable dark mode, open address book in rows layout. | List items have dark backgrounds, light text, adapted borders. Selected item highlight visible. |
| 5.2 | Tiles in dark mode | Enable dark mode, open address book in tiles layout. | Cards have dark backgrounds (#242120), light text (#f5f0eb), adapted borders. |

### 6. Mobile

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 6.1 | Rows on mobile | 375px viewport, rows layout. | List renders in single column. No horizontal overflow. |
| 6.2 | Tiles on mobile | 375px viewport, tiles layout. | Cards stack in single column (no multi-column grid at 375px). No horizontal overflow. |

### 7. Brand Interaction

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 7.1 | Brand color on selection | Select an address with PB (dark), WS (red), WE (dark). | Selected address highlight uses the brand's `uiColor` in both layouts. |
