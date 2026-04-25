# Gift Registry — UAT Test Cases

> Feature: Gift registry display modes for cart items
> Source: `src/components/cart-page/CartPage.jsx`, `src/components/cart-page/CartItemRow.jsx`

---

## Prerequisites

- Load the "Gift Registry" preset via Quick Start in Cart Builder
- Registry items will have `isRegistry: true` and a registrant name

---

## Test Cases

### 1. Display Mode: Off

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | Default (off) | Load Gift Registry preset. Verify `registryDisplay` is 'off'. | Registry items render as normal cart items. No visual distinction. No badges, no separate section. |

### 2. Display Mode: Badge

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | Badge appears | Set `registryDisplay` to 'badge'. | Each registry item shows a gift bow icon in a lilac circle at the top-right corner of the product image. |
| 2.2 | Registrant name | Inspect a registry item in badge mode. | Registrant name (e.g., "Sarah & James") appears below the product image. |
| 2.3 | Badge on first item only | Verify badge rendering on the first vs subsequent registry items. | All registry items show the badge (not just the first). |
| 2.4 | Non-registry items unaffected | Add non-registry items alongside registry items. | Non-registry items show no badge or registrant name. |
| 2.5 | Items remain in delivery groups | Badge mode with mixed delivery types. | Registry items stay in their normal delivery group positions (Ship to Home, White Glove, etc.). |

### 3. Display Mode: Grouped

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | Separate registry section | Set `registryDisplay` to 'grouped'. | A "Registry Items" section appears at the top of the cart, above delivery groups. |
| 3.2 | Registry items in section | Verify items in the grouped section. | All registry items are in the grouped section. Non-registry items are in their normal delivery groups below. |
| 3.3 | No duplication | Count total items. | Each item appears exactly once — either in the registry section or in a delivery group, never both. |

### 4. Display Mode: Card

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | Card section appears | Set `registryDisplay` to 'card'. | Registry items render in a styled card section with distinct visual treatment. |
| 4.2 | Card layout | Inspect the card section. | Items display with card-style layout (distinct from the grouped list view). |
| 4.3 | Non-registry items separate | Verify non-registry items below the card section. | Non-registry items render normally in delivery groups. |

### 5. Registry Completion Discount

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | Eligible state | Set `registryCompletion` to 'eligible' in Patina mode. | A discount banner appears above the cart showing the 15% discount and number of qualifying items. |
| 5.2 | Discount window date | Verify banner content when items have `completionWindowEnd`. | Banner shows "Valid through {date}" below the discount message. |
| 5.3 | Expired state | Set `registryCompletion` to 'expired'. | Banner changes to indicate the discount window has closed. |
| 5.4 | Off state | Set `registryCompletion` to 'off'. | No completion discount banner visible. |
| 5.5 | Only in Patina mode | Switch to Today mode with `registryCompletion` set to 'eligible'. | No completion discount banner visible (Polished-only feature). |

### 6. Group Gifting Nudge

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 6.1 | Nudge on expensive items | In Patina mode, load registry items including one priced over $500. Enable `giftGroupGifting`. | An amber "Group Gifting" nudge appears below the $500+ item suggesting inviting others to contribute. |
| 6.2 | No nudge under $500 | Registry item under $500. | No group gifting nudge visible. |
| 6.3 | Nudge only for registry items | Non-registry item over $500. | No group gifting nudge (only applies to registry items). |

### 7. Mode Switching

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 7.1 | Switch between modes | Toggle through all four modes: off, badge, grouped, card. | Each mode renders correctly. No stale UI from previous mode. Items reflow without errors. |
| 7.2 | No registry items loaded | Set `registryDisplay` to 'grouped' with no registry items in cart. | No registry section appears. Normal items render in delivery groups as usual. |

### 8. Dark Mode

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 8.1 | Badge in dark mode | Enable dark mode, set badge display. | Lilac badge circle and bow icon remain visible on dark backgrounds. |
| 8.2 | Grouped section in dark mode | Dark mode with grouped display. | Registry section uses dark card backgrounds, light text, adapted borders. |
| 8.3 | Completion banner in dark mode | Dark mode with completion discount eligible. | Banner renders with warm tones on dark background. Text readable. |

### 9. Mobile

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 9.1 | Badge on mobile | 375px viewport, badge mode. | Badge icon renders correctly on the smaller product image. No overflow. |
| 9.2 | Grouped on mobile | 375px viewport, grouped mode. | Registry section stacks cleanly. No horizontal overflow. |
