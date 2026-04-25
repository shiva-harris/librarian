# Concierge Card — Requirements

> Feature: High-value order concierge assignment on confirmation page
> Source: `src/components/checkout/ConfirmationPage.jsx`, `src/furniture/FurnitureConfirmationPage.jsx`

---

## Description

Orders totaling $20,000 or more receive a "Concierge Assigned" card on the order
confirmation page. This signals that a dedicated specialist will reach out within
24 hours to coordinate delivery and answer questions — a white-glove service touch
for high-value purchases.

The concierge card is not shown in Today mode. In Patina mode, the copy is warm
and personal. In Atelier patinas, the copy adapts via `getPatinaCopy()` — Wasteland
says "REPRESENTATIVE ASSIGNED TO YOUR ORDER," LoveShack says "You've got a personal
concierge on your order, babe," and each patina has its own voice.

---

## Requirements

### Display Logic

1. The concierge card appears on the order confirmation page when the order total is $20,000 or greater.
2. The card is controlled by the `concierge` setting (default: `true`).
3. The card is NOT shown in Today mode (`!DS.isCurrentDesign`).
4. The card renders in both standard ConfirmationPage and FurnitureConfirmationPage.

### Card Content

5. The card shows a star/diamond icon in the brand's accent color.
6. Heading: "A dedicated Concierge has been assigned to your order" (Patina), or "Concierge Assigned" (non-Patina). Overridden by `confirmation.conciergeHeading` patinaCopy.
7. Body: "They'll reach out within 24 hours to coordinate delivery and answer any questions." (Patina), or "A dedicated concierge will contact you within 24 hours to assist with your order." Overridden by `confirmation.conciergeMessage` patinaCopy.
8. In FurnitureConfirmationPage, the copy key is `furnitureConfirmation.conciergeAssigned`.

### Patina Copy Adaptation

9. All 38+ Atelier patinas define their own concierge copy via `furnitureConfirmation.conciergeAssigned` in `patinaCopy.js`.
10. Examples: Neon uses "AGENT_ASSIGNED to your delivery sequence," Mainframe uses "REPRESENTATIVE ASSIGNED TO YOUR ORDER," Meadow uses "A personal guide has been assigned to your order."

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `concierge` | boolean | `true` | Show "Concierge Assigned" card on orders >= $20,000 |

---

## Copy Keys

| Key | Context | Default (Patina) |
|-----|---------|------------------|
| `confirmation.conciergeHeading` | Standard confirmation page heading | "A dedicated Concierge has been assigned to your order" |
| `confirmation.conciergeMessage` | Standard confirmation page body | "They'll reach out within 24 hours to coordinate delivery and answer any questions." |
| `furnitureConfirmation.conciergeAssigned` | Furniture confirmation page | "A dedicated Concierge has been assigned to your order" |

---

## Screen IDs

No dedicated screen ID for the concierge card. It renders within `PAGE-CONFIRMATION` or `PAGE-FURNITURE-CONFIRMATION`.

---

## Dark Mode Notes

- Card background switches to `bg-[#2e2a27]` with `border-[#4a433d]` in dark mode.
- Text uses light colors: heading `#f5f0eb`, body `#b8a99a`.
- The star icon color adapts via the brand's dark CTA color.

---

## Mobile Notes

- The card stacks vertically within the confirmation page's single-column layout.
- Icon and text maintain readable sizing on 375px.
- The `fade-slide-up` animation plays on card appearance.

---

## Technical Notes

- The threshold is `totals.total >= 20000` where `totals` comes from the order data.
- In ConfirmationPage, the card is rendered conditionally: `settings?.concierge && !DS.isCurrentDesign && totals.total >= 20000`.
- The `fade-slide-up` CSS animation class is applied in Patina mode for a polished entrance effect.
- The chatFaq.js knowledge base includes entries explaining the concierge feature and how to test it (build a cart totaling $20K+ using Quick Start "The Maximalist" preset or several furniture pieces).
- The card uses flexbox layout (`flex items-start gap-4`) with the icon on the left and text on the right.
