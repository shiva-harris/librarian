# Chat Widget — Requirements

> Feature: Simulated Design Specialist chat agent
> Source: `src/components/checkout/ChatWidget.jsx`, `src/data/chatFaq.js`

---

## Description

A simulated customer support chat widget modeled after the production PB chat experience.
Renders as a floating action button (FAB) in the bottom-right corner, expanding to a
slide-up panel on click. Powered by a 120+ entry FAQ knowledge base covering two layers:
checkout questions (shipping, returns, payments, protection plans, promo codes) and Patina
meta-questions (features, settings, modes, keyboard shortcuts, tech stack).

No LLM is used. Matching is keyword-based with priority-weighted scoring and rotating
fallback responses for a natural feel. The widget is brand-aware (header color, agent name)
and patina-aware (dark mode, CTA color inheritance).

---

## Requirements

### FAB (Floating Action Button)

1. When closed, a circular FAB with a chat icon renders in the bottom-right corner of the viewport.
2. The FAB position adjusts via `bottomOffset` to clear sticky bars (e.g., cart checkout bar on mobile).
3. When no `bottomOffset` is set, the FAB accounts for `safe-area-inset-bottom` (notched devices).
4. Clicking the FAB opens the chat panel via `onOpen`.

### Chat Panel

5. The panel slides up from the bottom-right with a branded header bar.
6. The header background uses `getPatinaCtaColor(DS)` if available, falling back to `brand.uiColor` or dark brand color in dark mode.
7. Header text is always white.
8. The panel includes a close button (X icon) in the header.
9. Clicking outside the panel closes it (with a 50ms delay to avoid the opening click from immediately closing).
10. Pressing Escape closes the panel.
11. The text input auto-focuses when the panel opens (150ms delay for animation).

### Messaging

12. On open, the agent sends an initial greeting that includes the brand name and lists topics it can help with.
13. User messages appear right-aligned in a brand-colored bubble.
14. Bot responses appear left-aligned in a neutral bubble.
15. Each message displays a timestamp formatted as `h:mm AM/PM`.
16. After the user sends a message, a "typing" indicator shows for 1-2 seconds (randomized) before the bot responds.
17. The message list auto-scrolls to the bottom when new messages arrive.
18. Pressing Enter sends the message. Shift+Enter does not send (reserved for multiline, though not currently supported).

### Knowledge Base

19. The FAQ knowledge base (`chatFaq.js`) contains 120+ entries across two layers: checkout FAQ and Patina FAQ.
20. Each entry has `keywords` (array of match strings), `answer` (response text), and `priority` (higher = checked first).
21. Matching is case-insensitive keyword scoring. First match at the highest priority wins.
22. When no match is found, `getFallback()` returns a rotating fallback response to avoid repetition.
23. Checkout FAQ topics include: shipping/delivery types, returns, payments, protection plans, promo codes, gift options, tax, B2B/associate pricing, inventory, BOPIS, rush shipping, and more.
24. Patina FAQ topics include: what Patina is, how to use the Control Panel, brand/mode switching, keyboard shortcuts, how to test specific flows, and combination scenarios.

### Per-Page Toggles

25. The chat widget has independent toggles for each page: `chatCart`, `chatCheckout`, `chatFurnitureCheckout`, `chatConfirmation`.
26. Each toggle controls whether the FAB appears on that specific page.
27. Default state: `chatCart: true`, `chatCheckout: false`, `chatFurnitureCheckout: true`, `chatConfirmation: false`.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `chatCart` | boolean | `true` | Show chat FAB on cart page |
| `chatCheckout` | boolean | `false` | Show chat FAB on standard checkout |
| `chatFurnitureCheckout` | boolean | `true` | Show chat FAB on furniture checkout |
| `chatConfirmation` | boolean | `false` | Show chat FAB on confirmation pages |

---

## Copy Keys

No patinaCopy keys. The chat widget uses hardcoded English copy. The FAQ knowledge base in `chatFaq.js` is not patina-aware — responses are the same regardless of active patina.

---

## Screen IDs

No dedicated screen ID. The chat widget is an overlay that appears on top of existing pages.

---

## Dark Mode Notes

- Header background switches to `darkBrand.cta` color in dark mode.
- Message bubbles and input area adapt to dark backgrounds.
- The FAB maintains brand color with luminance-appropriate icon color.

---

## Mobile Notes

- The `bottomOffset` prop lifts the FAB above sticky bottom bars on mobile.
- The chat panel renders at full width on narrow viewports.
- Safe-area-inset-bottom is respected for notched devices when no sticky bar is present.

---

## Technical Notes

- Messages are stored in component state — no persistence across page refreshes or panel close/reopen cycles. Closing and reopening the panel preserves the conversation (state lives in App.jsx via `isOpen`/`onClose`/`onOpen`).
- The widget is rendered at the App level, not per-page, with conditional visibility based on `currentPage` and the per-page toggle settings.
- `matchFaq(input)` is the core matching function exported from `chatFaq.js`. It normalizes the input, scores against all entries grouped by priority tier, and returns the best match or `null`.
- `getFallback()` cycles through a pool of friendly deflection responses to avoid repeating the same "I don't know" message.
