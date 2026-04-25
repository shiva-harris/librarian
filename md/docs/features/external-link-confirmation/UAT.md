# External Link Confirmation -- UAT Test Plan

## Prerequisites

- Patina running at `localhost:5173`
- A cart preset loaded with items (for checkout access)
- Signed in (for payment section visibility on checkout)

---

## 1. Trigger from Cart Order Summary

1. Load a cart preset. Navigate to the cart page.
2. Locate the CBCC (Key Rewards Visa) promotional banner in the Order Summary sidebar.
3. Click the "Learn More" or "Apply Now" link.
4. Verify the External Link Modal opens.
5. Verify the message reads: "In production, this would take you to Capital One's Key
   Rewards Visa application."
6. Verify the secondary message: "Patina keeps you in the checkout experience."
7. Click "Got it". Verify the modal closes and you remain on the cart page.

## 2. Trigger from Checkout Payment Section

8. Navigate to the checkout page.
9. Scroll to the payment section. Locate the credit card offer/promo area.
10. Click the "Learn More" or promotional link.
11. Verify the External Link Modal opens with the correct destination description.
12. Click "Got it". Verify the modal closes.

## 3. Trigger from Furniture Checkout

13. Load a cart with White Glove items (use a "Living Room" or "Primary Bedroom" preset).
14. Set styling mode to "Patina" to enable furniture checkout routing.
15. Proceed to checkout. Verify the furniture checkout page loads.
16. Scroll to the payment section. Click the credit card promotional link.
17. Verify the External Link Modal opens.
18. Click "Got it". Verify the modal closes.

## 4. Escape Key Dismissal

19. Trigger the External Link Modal from any page.
20. Press Escape.
21. Verify the modal closes.

## 5. Backdrop Click Dismissal

22. Trigger the External Link Modal.
23. Click the semi-transparent backdrop area (outside the white card).
24. Verify the modal closes.

## 6. Close Button

25. Trigger the External Link Modal.
26. Click the X close button in the top-right corner of the card.
27. Verify the modal closes.

## 7. Focus Trap

28. Trigger the External Link Modal.
29. Press Tab repeatedly. Verify focus cycles within the modal (close button > "Got it"
    button > close button).
30. Press Shift+Tab. Verify focus cycles in reverse.
31. Verify focus does not escape to elements behind the modal.

## 8. Accessibility Attributes

32. Trigger the External Link Modal. Open DevTools and inspect the backdrop element.
33. Verify `role="dialog"` is present.
34. Verify `aria-modal="true"` is present.
35. Verify `aria-label` includes the destination description.
36. Inspect the close button. Verify `aria-label="Close"` is present.

## 9. Dark Mode

37. Enable dark mode (Ctrl+Shift+M in Patina mode).
38. Trigger the External Link Modal.
39. Verify the card background is dark (`#242120`).
40. Verify text is light (`#f5f0eb`).
41. Verify the card border is visible (`#3a3533`).
42. Verify the external link icon uses a muted warm tone (`#b8a99a`).
43. Verify the secondary text uses muted warm tone.
44. Verify the CTA button uses the adapted dark brand color (not invisible near-black).

## 10. Brand Color Adaptation

45. In light mode, trigger the External Link Modal with PB active.
46. Verify the CTA button uses PB's `uiColor`.
47. Switch to WS. Trigger the modal. Verify the CTA uses WS's red.
48. Switch to WE. Trigger the modal. Verify the CTA uses WE's color.

## 11. Patina / Atelier CTA Color

49. Set styling mode to "Galleria". Trigger the External Link Modal.
50. Verify the CTA button uses Galleria's patina CTA color (from `getPatinaCtaColor(DS)`).
51. Set styling mode to "Neon". Trigger the modal.
52. Verify the CTA uses Neon's adapted CTA color.

## 12. Mobile Layout

53. Set Device Preview to "Mobile".
54. Trigger the External Link Modal.
55. Verify the modal renders cleanly at 375px width.
56. Verify all text is readable without overflow.
57. Verify the "Got it" button is tappable.

## 13. No Navigation Occurs

58. Trigger the External Link Modal from any link.
59. While the modal is open, verify the browser URL has NOT changed.
60. After closing the modal, verify you are still on the same page.
61. Verify no new browser tab has opened.
