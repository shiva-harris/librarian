# Donation Widget — UAT Test Cases

> Feature: Brand-specific charitable donation widget
> Source: `src/components/cart-page/CartPage.jsx`, `src/data/charities.jsx`

---

## Prerequisites

- Patina running locally or on GitHub Pages
- Enable `donationWidget` in Control Panel

---

## Test Cases

### 1. Widget Display

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | Widget appears when enabled | Enable `donationWidget` in Control Panel. Navigate to cart. | Donation widget banner visible with charity name, tagline, description, and donation amount buttons. |
| 1.2 | Widget hidden when disabled | Verify `donationWidget` is off (default). | No donation widget visible on any page. |
| 1.3 | Center placement | Set `donationPlacement` to 'center'. | Widget renders inline in the cart content area, above the order summary. |
| 1.4 | Sidebar placement | Set `donationPlacement` to 'sidebar'. | Widget renders in the order summary sidebar. |
| 1.5 | Checkout placement | Set `donationPlacement` to 'checkout'. | Widget renders on the checkout page. |

### 2. Brand-Charity Mapping

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | PB charity | Set brand to Pottery Barn. | Widget shows "Habitat for Humanity" with matching tagline, description, and house logo. |
| 2.2 | WS charity | Set brand to Williams Sonoma. | Widget shows "No Kid Hungry" with matching tagline, description, and logo. |
| 2.3 | WE charity | Set brand to West Elm. | Widget shows "One Tree Planted" with matching tagline and tree logo. |
| 2.4 | PBK charity | Set brand to Pottery Barn Kids. | Widget shows "St. Jude Children's Research Hospital." |
| 2.5 | PBT charity | Set brand to Pottery Barn Teen. | Widget shows "DoSomething.org." |
| 2.6 | MG charity | Set brand to Mark and Graham. | Widget shows "Dress for Success." |
| 2.7 | RJ charity | Set brand to Rejuvenation. | Widget shows "Rebuilding Together." |
| 2.8 | GR charity | Set brand to Green Row. | Widget shows "World Wildlife Fund." |
| 2.9 | Brand switch updates charity | Switch from PB to WS while widget is visible. | Charity name, description, tagline, and logo all update to No Kid Hungry. |

### 3. Donation Amounts

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | Preset amounts displayed | View the widget. | Five buttons: $1, $5, $10, $25, $100. |
| 3.2 | Select $5 donation | Click the $5 button. | A donation item is added to the cart. Thank-you message appears. |
| 3.3 | Select $100 donation | Click the $100 button. | $100 donation item added. Cart total increases by $100. |

### 4. Cart Integration

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | Donation as cart item | Add a donation, inspect cart. | Donation appears as a line item with Heart icon (no product photo). Shows "Tax Deductible" note. |
| 4.2 | Digital delivery group | Add a donation with other items. | Donation appears in the "Digital" delivery group. |
| 4.3 | No quantity controls | Inspect the donation cart item row. | Quantity stepper is hidden. |
| 4.4 | No protection plan | Inspect the donation cart item row. | No Allstate protection plan row appears. |
| 4.5 | Remove donation | Click "Remove" on the donation item. | Donation removed. Undo notification appears. Cart total decreases. |

### 5. Order Summary

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | Separate donation line | Add a donation and other items. Check order summary. | "Charitable Donation" line appears below savings, showing the donation amount. |
| 5.2 | Not counted in item count | Cart has 3 products + 1 donation. | Order summary header says "3 items" (donation excluded from count). |
| 5.3 | Included in grand total | $500 subtotal + $10 donation + tax. | Grand total = $500 + tax + $10 (donation not taxed, but included in total). |
| 5.4 | Donation not taxed | Verify tax calculation. | Tax applies only to product subtotal, not to the donation amount. |

### 6. Thank You Message

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 6.1 | Thank-you with amount | Add a $10 donation in center placement. | Message: "Thank you for your $10 donation!" (or patina-specific copy). |
| 6.2 | Patina copy adaptation | Switch to an Atelier patina with `cart.donationThank` defined. | Thank-you message uses the patina-specific copy with `{amount}` replaced. |

### 7. Dark Mode

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 7.1 | Widget in dark mode | Enable dark mode, view donation widget. | Banner renders with dark background. Charity logo SVG is visible. Amount buttons have dark-adapted styling. |
| 7.2 | Thank-you in dark mode | Add donation in dark mode. | Thank-you message text is readable on dark background. |

### 8. Mobile

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 8.1 | Widget on mobile | View donation widget at 375px. | Amount buttons wrap cleanly. Description text wraps without overflow. Logo fits container. |
