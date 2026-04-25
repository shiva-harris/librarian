# PATINAS-TEST-DATA.md — Test Reference for All 22 Styling Modes


> Created: 2026-03-22 | Last updated: 2026-03-29 | v1.0.7.5

Test any patina in under 2 minutes. Set the mode, load a preset, verify the copy.

---

## How Patinas Work

Every patina changes two things: **visual tokens** (fonts, colors, spacing, dark mode) and
**copy tone** (every user-facing string adapts to the patina's voice). The `stylingMode`
setting in the Control Panel switches both at once. Patinas fall into two groups:

- **Production modes** (3): Today, Patina. Ship-ready. No custom copy
  overrides — they use the app's default strings.
- **Atelier modes** (19): Experimental patinas in ATELIER section of the Control Panel. Each
  has a full set of custom copy in `src/data/patinaCopy.js`.

### Dark Mode Behavior

- **Dark-first patinas** start in dark mode with no toggle needed: Shadows, Cast Iron, Mainframe, and others.
- **Dark-optional patinas** support dark mode via `Ctrl+Shift+M`: Patina, Galleria, Slab,
  Meadow, Zen, Bubblegum, Bauhaus, Solarpunk, Millennium, Broadsheet, Leather, Carbon Steel.
- **No dark mode**: Today.

### Quick Setup (applies to every patina below)

Open the browser console on any Patina page and run:

```js
__PATINA.setSetting('stylingMode', '<modeId>')   // Set the patina
__PATINA.setBrand('pottery-barn')                 // Set a brand
__PATINA.goTo('cart')                             // Navigate to cart
```

To load a cart with items:
```js
__PATINA.loadPreset('livingRoom')   // Furniture + decor (triggers furniture checkout)
__PATINA.loadPreset('kitchenEssentials')  // Tabletop + appliances
__PATINA.loadPreset('dormRoom')     // Teen/dorm items
```

To toggle dark mode at any time: `Ctrl+Shift+M` or:
```js
__PATINA.setSetting('darkMode', true)   // On
__PATINA.setSetting('darkMode', false)  // Off
```

---

## Master Checklist

All 22 patinas at a glance. **Key Copy** = the string that confirms the patinais active
(shown on the cart-to-checkout CTA button).

| # | Patina | Mode ID | Dark Default | Font | Cart CTA | Place Order CTA | Recommended Brand |
|---|------|---------|:---:|------|----------|-----------------|-------------------|
| 1 | Today | `currentDesign` | No | system-ui | CHECKOUT | PLACE YOUR ORDER | PB |
| 2 | Patina | `patina` | No | system-ui | CHECKOUT | PLACE YOUR ORDER | PB |
| 4 | Galleria | `galleria` | No | Inter | Checkout | Place Order | WE |
| 7 | Slab | `slab` | No | system-ui | CHECKOUT | CONFIRM ORDER | WS |
| 8 | Meadow | `meadow` | No | Lora | Gather & Go | Place Your Order | PB |
| 9 | Zen | `zen` | No | Noto Sans JP | Continue | Complete | WE |
| 10 | Bubblegum | `bubblegum` | No | Fredoka | Let's Checkout! | Place My Order! | PBK |
| 11 | Shadows | `shadows` | Yes | Libre Baskerville | Seal the Deal | Finalize Order | PB |
| 12 | Mainframe | `mainframe` | Yes | IBM Plex Mono | (default) | SUBMIT ORDER | WS |
| 13 | Bauhaus | `bauhaus` | No | Source Sans 3 | (default) | Order | WE |
| 14 | Solarpunk | `solarpunk` | No | Nunito | (default) | Place Your Order | WE |
| 15 | Millennium | `millennium` | No | system-ui | (default) | Submit Order | PBT |
| 16 | Broadsheet | `broadsheet` | No | Cinzel | (default) | Confirm Purchase | PB |
| 20 | Leather | `leather` | No | Georgia / Playfair Display | (default) | Service | WS |
| 21 | Carbon Steel | `carbonSteel` | No | DM Sans / Inter | Fire the Order | Bring It Home | WS |
| 22 | Cast Iron | `castIron` | Yes | Libre Franklin | Complete Your Order | Settle In | PB |

*"(default)" = patina does not override the cart CTA; it falls back to "CHECKOUT".*

---

## Per-Patina Test Reference

---

### 1. Today

**Mode ID:** `currentDesign`
**Dark default:** No (dark mode not available)
**Font family:** system-ui, sans-serif
**Copy tone:** Neutral, corporate, functional. No personality.
**Visual identity:** Flat, no shadows, no rounded corners. Matches production WSI checkout.

**Key copy to verify:**
- Cart CTA: "CHECKOUT"
- Place Order: "PLACE YOUR ORDER"
- Order confirmed: "Order Confirmed" (default)
- Empty cart: default messaging

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'currentDesign')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** Pottery Barn — near-black palette shows the flat aesthetic clearly.
**Known issues:** None. This is the baseline.

---

### 2. Patina

**Mode ID:** `patina`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** system-ui, sans-serif
**Copy tone:** Warm, polished, confident. No copy overrides — warmth comes from layout and spacing.
**Visual identity:** Flat but warm. Extra whitespace, polished typography, no rounded corners. Dark mode uses warm `#1a1714` canvas.

**Key copy to verify:**
- Same defaults as Today
- Visual difference: warmer spacing, trust badges below Place Order
- Dark mode: warm brown-black canvas, adapted brand colors

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'patina')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** Pottery Barn — the warm palette was designed around PB's near-black.
**Known issues:** None.

---

### 4. Galleria

**Mode ID:** `galleria`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `'Inter', system-ui, sans-serif`
**Copy tone:** Cool, minimal, editorial. Fewer words. Precise.
**Visual identity:** Ultra-minimal luxury. Vast whitespace, hairline borders, uppercase micro-labels, no shadows, no rounded corners. The anti-Patina.

**Key copy to verify:**
- Cart heading: "Cart"
- Cart CTA: "Checkout"
- Place Order: "Place Order"
- Empty cart: "Nothing here yet."
- Confirmation: "Order Confirmed" / "Thank you for your order."

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'galleria')
__PATINA.setBrand('west-elm')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** West Elm — cool minimalism pairs with WE's modern identity.
**Known issues:** Uses layout slots (`src/layouts/galleria/`) — some components render entirely different markup.

---

### 7. Slab

**Mode ID:** `slab`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `system-ui, sans-serif`
**Copy tone:** Brutalist, blunt, industrial. Uppercase. No fluff.
**Visual identity:** Heavy, raw, industrial. Bold type, stark contrast.

**Key copy to verify:**
- Cart heading: "CART"
- Cart CTA: "CHECKOUT"
- Place Order: "CONFIRM ORDER"
- Empty cart: "Cart is empty. Add items to proceed."
- Confirmation: "ORDER CONFIRMED" / "Your order has been placed."
- Remove button: "REMOVE"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'slab')
__PATINA.setBrand('williams-sonoma')
__PATINA.loadPreset('kitchenEssentials')
```

**Recommended brand:** Williams-Sonoma — red brand color + brutalist typography = powerful.
**Known issues:** Uppercase casing on everything can feel aggressive. That is intentional.

---

### 8. Meadow

**Mode ID:** `meadow`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `'Lora', serif`
**Copy tone:** Pastoral, gentle, nature metaphors. "Gather", "Bloom", "Uproot".
**Visual identity:** Warm serif typography, soft natural tones, organic feel.

**Key copy to verify:**
- Cart heading: "Your Basket"
- Cart CTA: "Gather & Go"
- Place Order: "Place Your Order"
- Empty cart: "Your basket is empty -- time to gather something lovely."
- Confirmation: "Order Placed"
- Remove button: "Uproot"
- Start shopping: "Explore"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'meadow')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** Pottery Barn — pastoral tone fits PB's home-and-hearth identity.
**Known issues:** None.

---

### 9. Zen

**Mode ID:** `zen`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `'Noto Sans JP', sans-serif`
**Copy tone:** Contemplative, ultra-sparse. Fewest words possible.
**Visual identity:** Extreme minimalism, generous whitespace, deliberate restraint.

**Key copy to verify:**
- Cart heading: "Cart"
- Cart CTA: "Continue"
- Place Order: "Complete"
- Empty cart: "Empty. A fresh beginning."
- Confirmation: "Complete" / "Your order has been placed. Rest easy."
- Remove button: "Remove"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'zen')
__PATINA.setBrand('west-elm')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** West Elm — modern minimalism aligns with Zen's restraint.
**Known issues:** Copy is intentionally terse. If a string feels too short, that is by design.

---

### 10. Bubblegum

**Mode ID:** `bubblegum`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `'Fredoka', sans-serif`
**Copy tone:** Playful, exclamatory, candy. Exclamation marks everywhere.
**Visual identity:** Rounded, bouncy, colorful. Fun and energetic.

**Key copy to verify:**
- Cart heading: "Your Cart!"
- Cart CTA: "Let's Checkout!"
- Place Order: "Place My Order!"
- Empty cart: "Your cart is sooo empty! Let's fix that!"
- Confirmation: "Yay! Order Placed!"
- Remove button: "Bye Bye!"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'bubblegum')
__PATINA.setBrand('pottery-barn-kids')
__PATINA.loadPreset('dormRoom')
```

**Recommended brand:** Pottery Barn Kids — playful tone is a natural fit.
**Known issues:** None. The exclamation marks are intentional.

---

### 11. Shadows

**Mode ID:** `shadows`
**Dark default:** Yes (always dark)
**Font family:** `'Libre Baskerville', serif`
**Copy tone:** Film noir, dramatic, moody. Formal punctuation.
**Visual identity:** Dark, atmospheric, dramatic serif typography. High contrast.

**Key copy to verify:**
- Cart heading: "Your Cart"
- Cart CTA: "Seal the Deal"
- Place Order: "Finalize Order"
- Empty cart: "Nothing here. The shelves are bare."
- Confirmation: "Order Confirmed" / "The details are settled. Your order is underway."
- Remove button: "Discard"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'shadows')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** Pottery Barn — noir drama against PB's dark palette is atmospheric.
**Known issues:** None.

---

### 12. Mainframe

**Mode ID:** `mainframe`
**Dark default:** Yes (always dark)
**Font family:** `'IBM Plex Mono', monospace`
**Copy tone:** Retro terminal, procedural. COBOL vibes, formal, uppercase.
**Visual identity:** Green-on-black terminal aesthetic (but not green — uses brand colors). Monospace, rigid grid.

**Key copy to verify:**
- Cart heading: "SHOPPING CART"
- Place Order: "SUBMIT ORDER"
- Empty cart: "NO ITEMS IN CART. READY FOR INPUT."
- Confirmation: "ORDER PROCESSED SUCCESSFULLY" / "YOUR ORDER HAS BEEN ENTERED INTO THE SYSTEM."
- Sign-in gate: "CHECKOUT_AUTHORIZATION"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'mainframe')
__PATINA.setBrand('williams-sonoma')
__PATINA.loadPreset('kitchenEssentials')
```

**Recommended brand:** Williams-Sonoma — red accents on dark terminal = retro-futuristic.
**Known issues:** Monospace text runs wider than proportional fonts — watch for overflow.

---

### 13. Bauhaus

**Mode ID:** `bauhaus`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `'Source Sans 3', sans-serif`
**Copy tone:** Functional, geometric, direct. Form follows function.
**Visual identity:** Clean, geometric, precise. Influenced by the Bauhaus design school.

**Key copy to verify:**
- Cart heading: "Cart"
- Place Order: "Order"
- Empty cart: "Empty cart. Begin selecting."
- Confirmation: "Confirmed" / "Order placed successfully."
- Start shopping: "Shop"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'bauhaus')
__PATINA.setBrand('west-elm')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** West Elm — geometric modernism pairs with WE's design ethos.
**Known issues:** None.

---

### 14. Solarpunk

**Mode ID:** `solarpunk`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `'Nunito', sans-serif`
**Copy tone:** Optimistic, sustainable, community-minded.
**Visual identity:** Warm, green-adjacent (but not green — see brand rules), community-oriented.

**Key copy to verify:**
- Cart heading: "Your Cart"
- Place Order: "Place Your Order"
- Empty cart: "Your cart is empty -- let's find something sustainable and beautiful."
- Confirmation: "Order Confirmed" / "Thank you for your thoughtful purchase."
- Start shopping: "Explore"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'solarpunk')
__PATINA.setBrand('west-elm')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** West Elm — sustainability messaging fits WE's brand positioning.
**Known issues:** None.

---

### 15. Millennium

**Mode ID:** `millennium`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `system-ui, sans-serif`
**Copy tone:** Y2K nostalgia, digital optimism. Connected, new era.
**Visual identity:** Late-90s/early-2000s digital aesthetic.

**Key copy to verify:**
- Cart heading: "Shopping Cart"
- Place Order: "Submit Order"
- Empty cart: "Cart empty. Start adding items."
- Confirmation: "Order Submitted!"
- Start shopping: "Start Shopping"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'millennium')
__PATINA.setBrand('pottery-barn-teen')
__PATINA.loadPreset('dormRoom')
```

**Recommended brand:** Pottery Barn Teen — Y2K nostalgia aligns with PBT's demographic.
**Known issues:** None.

---

### 16. Broadsheet

**Mode ID:** `broadsheet`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `'Cinzel', serif`
**Copy tone:** Newspaper editorial, formal, authoritative, print-inspired.
**Visual identity:** Serif headlines, column-style layout feel, editorial gravitas.

**Key copy to verify:**
- Cart heading: "Shopping Cart"
- Place Order: "Confirm Purchase"
- Empty cart: "Your cart contains no items at this time."
- Confirmation: "Purchase Confirmed" / "Your order has been received and will be dispatched in due course."
- Sign-in gate: "Proceed to Checkout"
- Start shopping: "Browse Collection"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'broadsheet')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** Pottery Barn — editorial authority fits PB's established brand.
**Known issues:** Cinzel is a display serif — verify readability at `text-sm` sizes.

---

### 20. Leather

**Mode ID:** `leather`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `Georgia, 'Playfair Display', serif`
**Copy tone:** Lived-in, warm, trusted. Professional service language.
**Visual identity:** Rich, warm, leather-bound book aesthetic. Classic serifs.

**Key copy to verify:**
- Cart heading: "The Pass"
- Cart CTA: "Fire the Order"
- Place Order: "Service"
- Empty cart: "The pass is clear. Nothing on the rail."
- Confirmation: "Order Plated" / "The ticket is closed. Your order is on the way."
- Sign-in gate: "Clock In"
- Start shopping: "Start Ordering"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'leather')
__PATINA.setBrand('williams-sonoma')
__PATINA.loadPreset('kitchenEssentials')
```

**Recommended brand:** Williams-Sonoma — restaurant/kitchen service language fits WS perfectly.
**Known issues:** None.

---

### 21. Carbon Steel

**Mode ID:** `carbonSteel`
**Dark default:** No (toggle with `Ctrl+Shift+M`)
**Font family:** `'DM Sans', 'Inter', sans-serif`
**Copy tone:** Professional kitchen, precise, earned. Chef shorthand.
**Visual identity:** Clean, professional, precise. Inspired by professional kitchenware.

**Key copy to verify:**
- Cart heading: "Your Haul"
- Cart CTA: "Settle Up"
- Place Order: "Bring It Home"
- Empty cart: "Nothing in the skillet yet."
- Confirmation: "Done Deal" / "Your order is placed. We're on it."
- Sign-in gate: "Come On In"
- Remove item: "Toss Out"
- Start shopping: "Start Cooking"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'carbonSteel')
__PATINA.setBrand('williams-sonoma')
__PATINA.loadPreset('kitchenEssentials')
```

**Recommended brand:** Williams-Sonoma — professional kitchen tone is WS's core identity.
**Known issues:** None.

---

### 22. Cast Iron

**Mode ID:** `castIron`
**Dark default:** Yes (always dark)
**Font family:** `'Libre Franklin', system-ui, sans-serif`
**Copy tone:** Generational, heavy, trustworthy, homey. Warm and casual.
**Visual identity:** Dark, sturdy, reliable. Heirloom quality.

**Key copy to verify:**
- Cart heading: "Your Collection"
- Cart CTA: "Complete Your Order"
- Place Order: "Settle In"
- Empty cart: "Your collection is waiting to begin."
- Confirmation: "All Done" / "Order placed. Everything is on its way home."
- Sign-in gate: "Welcome Home"
- Remove item: "Let Go"
- Start shopping: "Browse the Shop"

**Quick setup:**
```js
__PATINA.setSetting('stylingMode', 'castIron')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
```

**Recommended brand:** Pottery Barn — homey, generational tone fits PB's family-and-home identity.
**Known issues:** None.

---

## URL Deep Links

Jump directly to any patina by URL. The parameter is `mode` (not `stylingMode`):

```
/patina/?mode=carbonSteel
/patina/?mode=galleria
```

Combine with brand and dark mode:

```
/patina/?mode=meadow&brand=west-elm
/patina/?mode=shadows&brand=williams-sonoma
```

Key mode IDs for URLs: `currentDesign`, `patina`, `galleria`,
`slab`, `meadow`, `zen`, `bubblegum`, `shadows`, `mainframe`, `bauhaus`,
`solarpunk`, `millennium`, `broadsheet`, `leather`,
`carbonSteel`, `castIron`, and others.

---

## Common Test Flows

### 1. Patina Smoke Test

Verify the patinaloads and renders correctly end-to-end.

```js
__PATINA.setSetting('stylingMode', '<modeId>')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
```

1. Verify the cart page renders with the correct font
2. Check the cart CTA button text matches the patina's copy
3. Click through to checkout
4. Verify Place Order button text matches
5. Place the order, verify confirmation page heading

### 2. Dark Mode Toggle

Test dark mode rendering on patinas that support it.

```js
__PATINA.setSetting('stylingMode', '<modeId>')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
```

1. Press `Ctrl+Shift+M` to toggle dark mode
2. Verify page canvas changes (warm brown-black for Patina, cool dark for Galleria)
3. Check all text is readable — no invisible text on dark backgrounds
4. Check brand-colored buttons are visible (near-black brands like PB/WE use adapted colors)
5. Open a modal (Address Book) — verify dark background applies inside

**Skip this flow for:** Today (no dark mode support).
**Skip the toggle for:** Shadows, Mainframe, Cast Iron, and other always-dark patinas.

### 3. Copy Verification

Confirm the patina's copy overrides are active.

```js
__PATINA.setSetting('stylingMode', '<modeId>')
__PATINA.loadPreset('kitchenEssentials')
```

Check these 5 locations:
1. **Cart heading** — top of cart page
2. **Cart CTA** — button in order summary sidebar
3. **Checkout heading** — top of checkout page
4. **Place Order** — button on checkout page
5. **Confirmation heading** — after placing the order

If any string shows the default ("CHECKOUT", "PLACE YOUR ORDER") when the patinashould
override it, the copy lookup is broken for that key.

### 4. Modal Check

Verify modals inherit the patina's visual tokens.

```js
__PATINA.setSetting('stylingMode', '<modeId>')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
__PATINA.goTo('checkout')
```

1. Click "Change" on the shipping address to open the Address Book modal
2. Verify the modal uses the patina's font family
3. In dark mode: verify the modal background is dark, text is readable
4. Close the modal, open Payment Method modal — repeat checks

### 5. Furniture Checkout Routing

Verify furniture items route to the Patina Furniture Checkout in Atelier modes.

```js
__PATINA.setSetting('stylingMode', '<modeId>')
__PATINA.setBrand('pottery-barn')
__PATINA.loadPreset('livingRoom')
```

1. Click through to checkout
2. Verify you land on the Furniture Checkout (wider layout, delivery detail cards, inline protection plans) — NOT the standard checkout
3. Verify the patina's copy appears on the furniture checkout Place Order button
4. Verify the support banner at the bottom uses the patina's tone

**Note:** Furniture checkout routing activates for Patina, Galleria, and all Atelier patinas. Today always use the standard checkout.

### 6. Brand Rotation

Test the same patina across three different brands to catch color/contrast issues.

```js
__PATINA.setSetting('stylingMode', '<modeId>')
```

Then cycle through:
```js
__PATINA.setBrand('pottery-barn')     // Near-black primary
__PATINA.setBrand('west-elm')          // Dark gray primary
__PATINA.setBrand('williams-sonoma')   // Red primary
```

At each brand, check:
- CTA button text is readable against the brand color background
- Section headings use the brand's font
- Brand logo renders correctly in the masthead

---

## Dark-First Patinas — Quick Reference

Several patinas start in dark mode. No toggle needed — they are always dark.

| Patina | Mode ID | Font | Signature Feel |
|------|---------|------|---------------|
| Shadows | `shadows` | Libre Baskerville | Film noir |
| Mainframe | `mainframe` | IBM Plex Mono | Retro terminal |
| Cast Iron | `castIron` | Libre Franklin | Heirloom homey |
| (and additional dark-first Atelier patinas) | — | — | — |
