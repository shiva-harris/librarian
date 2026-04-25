# Chat Widget — UAT Test Cases

> Feature: Simulated Design Specialist chat agent
> Source: `src/components/checkout/ChatWidget.jsx`, `src/data/chatFaq.js`

---

## Prerequisites

- Patina running locally or on GitHub Pages
- Chat toggle enabled for the page being tested (check Control Panel settings)

---

## Test Cases

### 1. FAB Visibility and Per-Page Toggles

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | FAB on cart page (default on) | Navigate to cart page. | Chat FAB visible in bottom-right corner. |
| 1.2 | FAB on checkout (default off) | Navigate to standard checkout. | No chat FAB visible. |
| 1.3 | Enable chat on checkout | Set `chatCheckout` to on in Control Panel. Navigate to checkout. | Chat FAB appears. |
| 1.4 | FAB on furniture checkout (default on) | Load a cart with White Glove items in Patina mode, proceed to checkout. | Chat FAB visible on the furniture checkout page. |
| 1.5 | FAB on confirmation (default off) | Place an order. | No chat FAB on confirmation page. |
| 1.6 | Toggle mid-session | On cart page, toggle `chatCart` off in Control Panel. | FAB disappears immediately. Toggle back on — FAB reappears. |
| 1.7 | All toggles off | Disable all four chat toggles. | No FAB visible on any page. |

### 2. Opening and Closing

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | Open via FAB click | Click the chat FAB. | Chat panel slides up. Input field auto-focuses. Initial greeting message visible from bot. |
| 2.2 | Close via X button | Open chat, click X in the header. | Panel closes. FAB reappears. |
| 2.3 | Close via Escape | Open chat, press Escape. | Panel closes. |
| 2.4 | Close via click outside | Open chat, click anywhere outside the panel. | Panel closes after 50ms debounce (opening click does not trigger close). |
| 2.5 | Reopen preserves history | Open chat, send a message, close, reopen. | Previous messages are still visible. |

### 3. Messaging Flow

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | Initial greeting | Open chat panel. | Bot message: "Hi there! I'm your {brand} design assistant..." with topic list. |
| 3.2 | Send a message | Type "hello" and press Enter. | User message appears right-aligned. Typing indicator shows for 1-2 seconds. Bot responds. |
| 3.3 | Typing indicator | Send any message. | Three-dot typing animation appears before the bot response. Disappears when response arrives. |
| 3.4 | Timestamp display | Send a message. | Both user and bot messages show timestamps in "h:mm AM/PM" format. |
| 3.5 | Auto-scroll | Send multiple messages to fill the panel. | Panel auto-scrolls to show the latest message. |
| 3.6 | Empty message prevention | Press Enter with an empty input. | Nothing happens. No empty message sent. |
| 3.7 | Shift+Enter does not send | Type text, press Shift+Enter. | Message is not sent. Only Enter without Shift triggers send. |

### 4. Knowledge Base — Checkout Layer

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | White Glove question | Ask "how does white glove delivery work?" | Bot responds with in-room placement, assembly, scheduling, 2-4 week timeline. |
| 4.2 | WG vs Doorstep comparison | Ask "difference between white glove and doorstep." | Returns the high-priority (3) comparison answer with pricing for both. |
| 4.3 | Returns question | Ask "what is the return policy?" | Bot responds with 30-day returns, furniture pickup, clearance=final sale. |
| 4.4 | Protection plans | Ask "what does Allstate cover?" | Bot responds with coverage details: 3-year plan, ~11% of item price. |
| 4.5 | Promo codes | Ask "promo code" | Bot lists available codes: SAVE10, SAVE20, WELCOME15, SHIP4FREE, etc. |
| 4.6 | Split payment | Ask "split payment two cards" | Bot explains dual-card split, second card amount, KR Visa benefits. |
| 4.7 | Rush shipping | Ask "next-day rush" | Bot explains $27.50 surcharge, WG/doorstep/backorder exclusions. |
| 4.8 | BOPIS | Ask "pickup in-store" | Bot explains 1-2 business day pickup, ZIP search, inventory reservation. |

### 5. Knowledge Base — Patina Meta Layer

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | What is Patina | Ask "what is Patina" | Bot explains it is an interactive checkout prototype for WSI brands. |
| 5.2 | How to switch brands | Ask "how do I switch brands?" | Bot explains the Control Panel brand selector. |
| 5.3 | Keyboard shortcuts | Ask "keyboard shortcuts" | Bot lists Ctrl+Shift+P, Ctrl+Shift+L, Ctrl+Shift+M. |
| 5.4 | How to test concierge | Ask "how do I test concierge?" | Bot provides step-by-step instructions for testing the $20K+ concierge badge. |
| 5.5 | Easter eggs | Ask "easter egg" | Bot lists all three easter eggs. |

### 6. Fallback and Priority

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 6.1 | Unmatched query | Ask "quantum entanglement." | Bot returns a warm fallback suggesting calling customer service. |
| 6.2 | Fallback rotation | Send 4+ unmatched queries in sequence. | Bot cycles through different fallback responses, no immediate repeats. |
| 6.3 | Priority matching | Ask "difference between white glove and doorstep." | Returns comparison answer (priority 3), not generic shipping info. |

### 7. Brand Awareness

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 7.1 | Header color matches brand | Open chat with each brand. | Header background is the brand's `uiColor`. PB = near-black, WS = red, WE = dark gray. |
| 7.2 | Brand name in greeting | Switch to West Elm, open chat. | Greeting says "I'm your West Elm design assistant." |

### 8. Dark Mode

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 8.1 | Dark patina panel | Switch to Neon, open chat. | Header uses `darkBrand.cta` color. Panel background is dark. Messages use dark-adapted colors. |
| 8.2 | Dark FAB | In a dark patina, verify FAB. | FAB color is adapted. Icon remains visible against the dark background. |

### 9. Mobile

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 9.1 | FAB offset with sticky bar | On mobile cart page with sticky checkout bar. | FAB is lifted above the sticky bar (no overlap). |
| 9.2 | Panel on mobile | Open chat at 375px viewport. | Panel renders at appropriate width. Input is usable. Messages are readable. |
