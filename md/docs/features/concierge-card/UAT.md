# Concierge Card — UAT Test Cases

> Feature: High-value order concierge assignment on confirmation page
> Source: `src/components/checkout/ConfirmationPage.jsx`, `src/furniture/FurnitureConfirmationPage.jsx`

---

## Prerequisites

- Build a cart totaling $20,000+ (use Quick Start "The Maximalist" or add several furniture pieces)
- Or use `window.__PATINA.goToConfirmation()` with appropriate order data
- Ensure `concierge` setting is enabled (default: true)

---

## Test Cases

### 1. Display Conditions

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | Order >= $20,000 | Build cart totaling $20K+. Complete checkout. | Concierge Assigned card appears on the confirmation page with icon, heading, and body text. |
| 1.2 | Order < $20,000 | Build cart totaling under $20K. Complete checkout. | No concierge card visible. |
| 1.3 | Exactly $20,000 | Build cart totaling exactly $20,000. Complete checkout. | Concierge card appears (threshold is >=). |
| 1.4 | Concierge setting off | Disable `concierge` in Control Panel. Place $20K+ order. | No concierge card despite order value. |
| 1.5 | Concierge setting on (default) | Verify `concierge` is true. Place $20K+ order. | Concierge card appears. |

### 2. Mode Restrictions

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | Not in Today mode | Switch to Today. Place $20K+ order. | No concierge card (Today suppresses it). |
| 2.2 | Visible in Patina mode | Switch to Patina. Place $20K+ order. | Concierge card appears with warm Patina copy. |
| 2.3 | Visible in Atelier patinas | Switch to Galleria. Place $20K+ order. | Concierge card appears with Galleria-specific copy. |

### 3. Copy Adaptation

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | Patina copy | Patina mode, standard confirmation. | Heading: "A dedicated Concierge has been assigned to your order." Body: "They'll reach out within 24 hours..." |
| 3.2 | Neon copy | Switch to Neon patina. | Copy reads "AGENT_ASSIGNED to your delivery sequence." |
| 3.3 | Wasteland copy | Switch to Wasteland patina. | Copy reads "REPRESENTATIVE ASSIGNED TO YOUR ORDER." |
| 3.4 | LoveShack copy | Switch to LoveShack patina. | Copy reads "You've got a personal concierge on your order, babe." |
| 3.5 | Meadow copy | Switch to Meadow patina. | Copy reads "A personal guide has been assigned to your order." |
| 3.6 | Furniture confirmation copy | Patina mode with White Glove items (furniture checkout). | Uses `furnitureConfirmation.conciergeAssigned` copy key. |

### 4. Standard vs Furniture Confirmation

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | Standard confirmation | Place $20K+ order without White Glove items. | Concierge card on standard ConfirmationPage. |
| 4.2 | Furniture confirmation | Place $20K+ order with White Glove items in Patina mode. | Concierge card on FurnitureConfirmationPage. |

### 5. Visual Design

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | Card styling (light) | Patina mode, light theme. | Card has `bg-stone-50 border-stone-200` styling. Star icon in brand accent color. Entrance animation (`fade-slide-up`). |
| 5.2 | Icon and layout | Inspect the card layout. | Star/diamond icon on the left. Heading (semibold) and body text (regular) on the right. `flex items-start gap-4` layout. |

### 6. Dark Mode

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 6.1 | Dark mode card | Enable dark mode, place $20K+ order. | Card background: `#2e2a27`. Border: `#4a433d`. Heading text: `#f5f0eb`. Body text: `#b8a99a`. All readable. |
| 6.2 | Dark mode icon | Dark mode, inspect icon. | Star icon uses adapted brand color (visible on dark background). |

### 7. Mobile

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 7.1 | Mobile card | 375px viewport, $20K+ order. | Card renders full-width. Text wraps cleanly. Icon and text maintain readable sizing. |

### 8. Edge Cases

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 8.1 | Cart at $19,999.99 | Build cart just under $20K. Complete checkout. | No concierge card. |
| 8.2 | Cart at $20,000.01 | Build cart just over $20K. | Concierge card appears. |
| 8.3 | Toggle mid-confirmation | On confirmation page with concierge card visible, toggle `concierge` off. | Card disappears (setting is reactive). |
