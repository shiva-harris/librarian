# Visual Regression Guide


> Created: 2026-03-22 | Last updated: 2026-03-29 | v1.0.7.5

Capture every page, modal, and flyout across all 33 modes in both desktop and mobile
viewports. The output is a browsable HTML grid that makes it trivial to spot patinas
where pages look identical to the default (missing font, wrong colors, broken contrast).

---

## Quick Start

```bash
# Prerequisites
npm install playwright
npm run dev # Dev server on localhost:5173

# Full capture (660 screenshots, ~15-20 min)
node docs/tools/visual-regression.cjs

# Open the comparison grid
open docs/screenshots/visual-regression/index.html
```

---

## Cheat Sheet

| Command | What it does | Screenshots | Time |
|---------|-------------|:-----------:|:----:|
| `node docs/tools/visual-regression.cjs` | All patinas, all screens, desktop + mobile | ~660 | ~20 min |
| `--patinas design mode,design mode` | Specific patinas only | ~60 | ~3 min |
| `--screens cart-filled,checkout` | Specific screens only | ~88 | ~5 min |
| `--desktop-only` | Skip mobile viewport | ~330 | ~10 min |
| `--mobile-only` | Skip desktop viewport | ~330 | ~10 min |
| `--dark` | Include dark mode variants | ~1,000+ | ~30 min |
| `--skip-existing` | Don't recapture existing files | varies | fast |
| `--patinas experimental design mode --screens modal-address --mobile-only` | One patina, one modal, mobile | 1 | ~10s |

### Combine flags for targeted captures:

```bash
# Just the 4 newest patinas, desktop only
node docs/tools/visual-regression.cjs --patinas design mode,design mode,carbonSteel,castIron --desktop-only

# All modals for experimental design mode, both viewports
node docs/tools/visual-regression.cjs --patinas experimental design mode --screens modal-address,modal-payment,modal-gift,modal-legal,modal-signin,gate,modal-protection,modal-allstate,modal-share

# Dark mode comparison for dark-first patinas
node docs/tools/visual-regression.cjs --patinas experimental design mode,design mode,design mode,design mode,design mode,castIron --dark

# Quick smoke test — one patina, one page
node docs/tools/visual-regression.cjs --patinas design mode --screens empty-cart --desktop-only
```

---

## What It Captures

### Pages (6)

| Screen ID | What | Setup |
|-----------|------|-------|
| `empty-cart` | Empty cart page — rotating headlines, sign-in banner, carousels | No preset loaded |
| `cart-filled` | Cart with items — delivery groups, order summary, item rows | `livingRoom` preset |
| `checkout` | Checkout page — signed in, address + payment + items | Signed in as Sarah Mitchell |
| `checkout-guest` | Checkout page — guest mode, inline address/payment forms | Not signed in |
| `confirmation` | Order confirmation — order number, delivery details, payment | Via `goToConfirmation()` |
| `furniture-checkout` | Furniture checkout — delivery detail cards, WG items | Non-Today patinas only |

### Modals (9)

| Screen ID | What | How it opens |
|-----------|------|-------------|
| `modal-address` | Address book modal — 100 addresses (or 72 DC characters in design mode) | `goToScreenId('MODAL-ADDR-LIST')` |
| `modal-payment` | Payment method modal — saved cards, split payment | `goToScreenId('MODAL-PAY-DEFAULT')` |
| `modal-gift` | Gift options modal — message + wrap | `goToScreenId('MODAL-GIFT-ITEMS')` |
| `modal-legal` | Terms & Conditions modal | `goToScreenId('MODAL-LEGAL-TERMS')` |
| `modal-signin` | Sign-in modal — email entry screen | `goToScreenId('MODAL-SIGNIN-EMAIL')` |
| `gate` | Checkout sign-in gate — email + social sign-in | `goToScreenId('MODAL-CHECKOUT-GATE')` |
| `modal-protection` | Protection plan coverage modal | `goToScreenId('MODAL-PROTECTION-PLAN')` |
| `modal-allstate` | Allstate detail modal — two-panel coverage | `goToScreenId('MODAL-ALLSTATE')` |
| `modal-share` | Share cart modal — link + email tabs | `goToScreenId('MODAL-SHARE-CART')` |

### Viewports (2)

| Viewport | Size | Use |
|----------|------|-----|
| Desktop | 1440×900 | Standard layout |
| Mobile | 375×812 | iPhone-sized, stacked layout |

---

## Output Structure

```
docs/screenshots/visual-regression/
├── index.html ← Browsable comparison grid (open this)
├── desktop/
│ ├── currentDesign-empty-cart.png
│ ├── currentDesign-cart-filled.png
│ ├── currentDesign-checkout.png
│ ├── ...
│ ├── design mode-modal-address.png
│ ├── design mode-modal-address-dark.png (with --dark flag)
│ └── ...
└── mobile/
 ├── currentDesign-empty-cart.png
 ├── ...
 └── castIron-modal-share.png
```

---

## Reading the HTML Grid

The comparison grid (`index.html`) has:

- **Rows** = patinas (22 rows)
- **Columns** = screens (15 columns)
- **Tabs** = Desktop / Mobile
- **Click** any thumbnail to enlarge (lightbox with arrow keys)
- **Tags** on each patina row: `dark-first`, `dark-capable`, or `light-only`

### What to look for:

1. **Identical to Today** — If an design mode's checkout page looks the same as
 the Today row, it's missing patina identity (wrong font, no dark mode, etc.)

2. **Invisible text** — Dark text on dark background. Usually means `isDark` isn't
 being checked in that component.

3. **Generic modals** — White modals with system fonts in a dark patina. Means
 `getToneStyle()` isn't applied to that modal.

4. **Missing font** — If the heading font looks like Times New Roman or system default,
 the Google Font isn't loaded or the CSS class isn't applied.

5. **Flush-left content** — Carousels or sections touching the left edge with no
 padding. Missing `padding: '0 2rem'` on the container.

6. **Broken layout on mobile** — Horizontal overflow, overlapping elements, text
 truncation. Check the mobile tab.

---

## When to Run

- After adding a new patina
- After modifying any modal, flyout, or overlay
- After changing dark mode behavior
- After updating font stacks or CSS classes
- Before every CTO demo
- After any copysweep, patinasweep, or bugsweep

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `P.signIn is not a function` | Pull latest — `signIn` was added to `__PATINA` API |
| `goToScreenId` not working | The screen ID might not be registered. Check `src/data/screenIds.js` |
| Screenshots show loading spinner | Increase wait time. Lazy-loaded components need time. |
| All screenshots identical | The patina CSS class isn't being applied. Check `VALID_MODES` in `urlParams.js` |
| Script hangs | A modal might not be closing properly. Kill with Ctrl+C and use `--skip-existing` to resume |

---

## Related Tools

| Tool | Purpose |
|------|---------|
| `docs/tools/patina-matrix-tests.cjs` | Automated E2E test harness (pass/fail) |
| `docs/tools/patina-matrix-screenshots.cjs` | Marketing screenshots (persona × patina) |
| `docs/tools/visual-regression.cjs` | Visual QA grid (every screen × every patina) |
| `docs/tools/take-screenshots.cjs` | Documentation screenshots (annotated) |

All standalone. All idempotent. Zero Claude tokens.
