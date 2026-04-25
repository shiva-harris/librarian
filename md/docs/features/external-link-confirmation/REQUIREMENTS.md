# External Link Confirmation

## Description

Patina is a self-contained checkout simulator -- it doesn't navigate to real external sites.
When a user clicks a link that would, in production, leave checkout (credit card applications,
partner sites, etc.), an External Link Modal intercepts the navigation, explains where they
would go in a real environment, and keeps them inside the Patina experience.

This prevents demo audiences from accidentally leaving the prototype and reinforces the
simulation boundary.

## Requirements

### Modal Behavior

1. When a user clicks a link that would navigate to an external site in production, the
   External Link Modal opens instead of navigating away.
2. The modal displays the destination description (e.g., "Capital One's Key Rewards Visa
   application").
3. The modal shows a message: "In production, this would take you to {destination}."
4. A secondary message: "Patina keeps you in the checkout experience."
5. A single "Got it" CTA button closes the modal and returns to the previous state.

### Trigger Points

6. Credit card application links ("Learn More" / "Apply Now" for Key Rewards Visa) on:
   - Cart page Order Summary (CBCC promo banner).
   - Checkout page payment section (credit card offer).
   - Furniture Checkout payment section (credit card offer).
7. Any future external link trigger points follow the same pattern: call
   `setExternalLinkDest(description)` to open the modal.

### Accessibility

8. Focus trap: Tab/Shift+Tab cycles within the modal while it's open.
9. Escape key closes the modal.
10. Clicking the backdrop (outside the modal card) closes the modal.
11. `role="dialog"` and `aria-modal="true"` are set on the backdrop.
12. `aria-label` includes the destination description.
13. Close button has `aria-label="Close"`.

### Visual Design

14. Centered card with icon, message text, and CTA button.
15. External link icon (Lucide `ExternalLink`) displayed in a tinted square.
16. CTA button uses the brand's `uiColor` (light mode) or `DS.darkColors.brandCta`
    (dark mode), with text color computed via `getTextColor()`.
17. No rounded corners in production modes (Patina/Today).

### Dark Mode

18. Card background switches to `#242120` with `#f5f0eb` text.
19. Border uses `#3a3533`.
20. Icon tint uses `rgba(184, 169, 154, 0.12)` background with `#b8a99a` icon color.
21. Secondary text uses `#b8a99a`.
22. CTA button uses adapted dark brand color via `getPatinaCtaColor(DS)`.

### Patina Integration

23. CTA color uses `getPatinaCtaColor(DS)` for patina-aware button styling.
24. CTA text color uses `getTextColor(ctaColor)` for contrast-safe text.

## Setting Keys

No dedicated settings. The External Link Modal is always active when an external link is
clicked. There is no toggle to disable it (disabling would break the simulation boundary).

## Copy Keys

No patina-specific copy keys. The modal uses hardcoded English copy that describes the
simulation boundary. This is intentional -- the message is about Patina itself, not about
the brand or patina being demonstrated.

## Screen IDs

No dedicated screen ID. The modal is triggered contextually from multiple pages, not
navigable via `goToScreenId`.

## Mobile Notes

- Modal uses `max-w-md mx-4` for mobile-safe centering.
- All content is readable and tappable at 375px width.

## Technical Notes

- **Source file**: `src/components/shared/ExternalLinkModal.jsx`
- **Consumer pattern**: Each page that has external links maintains its own
  `externalLinkDest` state (useState). Setting it to a non-null string opens the modal.
  Setting it to `null` closes the modal.
- **Used in**: `CheckoutPage.jsx`, `FurnitureCheckoutPage.jsx`, `CartOrderSummary.jsx`
- **Focus trap**: Uses `useFocusTrap(modalRef)` hook from `src/hooks/useFocusTrap.js`.
- **Z-index**: `z-[9999]` to ensure it renders above all other overlays.
