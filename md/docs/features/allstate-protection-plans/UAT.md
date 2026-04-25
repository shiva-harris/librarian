# Allstate Protection Plans — UAT Test Cases

**Feature:** AllstateModal (two-panel Allstate Protection Plan detail modal)
**Key Files:** `src/components/cart-page/AllstateModal.jsx`, `src/data/protectionPlanData.js`
**Screen ID:** `MODAL-ALLSTATE`

## Overview

The AllstateModal is a two-panel modal that presents Allstate Protection Plan details for eligible cart items. Panel 1 (Overview) shows a category-specific hero image, feature highlights, plan price with monthly breakdown, and action CTAs. Panel 2 (Details) provides full coverage lists (covered / not covered), a "Good to Know" section, claim filing process, and legal terms. The modal is category-aware with 5 categories (upholstered, hardSurface, lighting, rug, electric), each with unique hero images, headlines, feature bullets, and coverage specifics. Plans are 3-year with pricing at ~11% of item price.

---

## Test Cases

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-APL-001** | Open AllstateModal for upholstered item | Cart has a sofa or accent chair. | 1. Click "What's Covered?" or protection plan link on the item. | AllstateModal opens. Panel 1 visible. Hero image shows sofa lifestyle photo (sofa.jpg). Headline: "Protect Your Sofa". Subtitle about stains, rips, and wear. 4 feature bullets specific to upholstered coverage. |
| **TC-APL-002** | Open AllstateModal for hard surface item | Cart has a dining table, bed frame, dresser, or bookcase. | 1. Open AllstateModal for the item. | Hero image: diningTable.jpg. Headline: "Protect Your Furniture". Features include chips, scratches, heat marks, hardware failures. |
| **TC-APL-003** | Open AllstateModal for lighting item | Cart has a lamp or chandelier. | 1. Open AllstateModal. | Hero image: chandelier.jpg. Headline: "Protect Your Lighting". Features: electrical defects, switch failures, accidental breakage, finish defects. |
| **TC-APL-004** | Open AllstateModal for rug item | Cart has a rug. | 1. Open AllstateModal. | Hero image: sofa.jpg (reused for rugs). Headline: "Protect Your Rug". Features: stains, tears, color run, fraying. |
| **TC-APL-005** | Open AllstateModal for electric item | Cart has a stand mixer, blender, espresso machine, food processor, or outdoor grill. | 1. Open AllstateModal. | Hero image: lamp.jpg (best appliance-adjacent). Headline: "Protect Your Appliance". Features: motor failures, electrical defects, drops, power surges. |
| **TC-APL-006** | Panel 1 — plan price display | AllstateModal open, item price $500. | 1. Observe the plan info card. | Shows "3-Year Allstate Protection Plan", item name ("For: [item name]"), price (e.g., "$55" at ~11%), and monthly breakdown ("~$1.53/mo" = price / 36 months). |
| **TC-APL-007** | Panel 1 — Allstate shield logo | Panel 1 visible. | 1. Observe the plan info card. | Blue Allstate shield SVG logo (24x24) displayed alongside the plan name. Shield has a star icon inside. |
| **TC-APL-008** | Panel 1 — brand accent strip | Modal open. | 1. Observe the top of the modal. | A thin 3px horizontal strip in the brand's UI color appears at the very top of the modal card. |
| **TC-APL-009** | Panel 1 — "See full plan details" link | Panel 1 visible. | 1. Click "See full plan details" link (brand-colored, with right arrow icon). | Smooth slide transition to Panel 2. Container scrolls back to top. |
| **TC-APL-010** | Panel 1 — "Add Protection" CTA | Panel 1 visible. | 1. Click "Add Protection" button. | `onAddPlan()` callback fires (adds protection plan to item). Modal closes immediately. Button shows ShieldCheck icon + text. |
| **TC-APL-011** | Panel 1 — "No Thanks" button | Panel 1 visible. | 1. Click "No Thanks" button. | Modal closes without adding the plan. `onClose()` fires. |
| **TC-APL-012** | Panel 2 — slide transition | Panel 1 visible. | 1. Click "See full plan details". | Panels slide left with a 300ms ease-in-out CSS transition. Panel 2 slides into view from the right. The sliding wrapper transforms translateX from 0 to -50%. |
| **TC-APL-013** | Panel 2 — back navigation | Panel 2 visible. | 1. Click the ChevronLeft back arrow in the header. | Slides back to Panel 1 with reverse transition. |
| **TC-APL-014** | Panel 2 — What's Covered list (upholstered) | Panel 2 for a sofa. | 1. Review the "What's Covered" section. | Shows 8 covered items including: accidental stains, rips/tears, seam separation, fabric pilling, structural defects, mechanism failure, cushion loss, cracking/peeling of leather. Each item has a sky-colored checkmark. |
| **TC-APL-015** | Panel 2 — What's Not Covered list (upholstered) | Panel 2 for a sofa. | 1. Review "What's Not Covered" section. | Shows 7 exclusions: accumulation of stains (30-day rule), normal wear, pet damage, commercial use, pre-existing damage, intentional damage, moving damage. Each has a gray X mark. |
| **TC-APL-016** | Panel 2 — Good to Know tips (upholstered) | Panel 2 for upholstered item. | 1. Review "Good to Know" section. | Blue-tinted info card with 3 tips: 30-day stain reporting, transferable plan, no deductibles. Sky-colored bullet points. |
| **TC-APL-017** | Panel 2 — Good to Know tips (lighting) | Panel 2 for a lamp. | 1. Review tips. | Lighting-specific tips: bulbs not covered, use surge protector, indoor and outdoor fixtures covered. |
| **TC-APL-018** | Panel 2 — Good to Know tips (electric) | Panel 2 for a stand mixer. | 1. Review tips. | Electric-specific: consumable parts excluded, extends beyond manufacturer warranty, software issues excluded. |
| **TC-APL-019** | Panel 2 — How to File a Claim | Panel 2 visible. | 1. Review "How to File a Claim" section. | 3 numbered steps with brand-colored circle badges: (1) Report the Incident — file online or call 1-800-927-8420 within 30 days, (2) Describe the Damage — provide description and photos, (3) Resolution — repair, replacement, or reimbursement. |
| **TC-APL-020** | Panel 2 — Legal terms | Panel 2 scrolled to bottom. | 1. Read fine print section. | Terms text covers: administered by Allstate, coverage from delivery date, one claim per incident, replacement/reimbursement, transferable, 30-day full refund, pro-rated after. Small muted text with external link to "Full terms & conditions" at allstate.com. |
| **TC-APL-021** | Panel 2 — action buttons | Panel 2 visible. | 1. Observe footer buttons. | Same "Add Protection" and "No Thanks" CTAs as Panel 1. Sticky footer with border-top separator. Clicking either closes the modal. |
| **TC-APL-022** | Close via X button — Panel 1 | Panel 1, X button on hero overlay. | 1. Click the X button (top-right of hero image area). | Modal closes. Styled as a white circle with shadow on the hero image. |
| **TC-APL-023** | Close via X button — Panel 2 | Panel 2, X button in header. | 1. Click the X button (right side of header bar). | Modal closes. |
| **TC-APL-024** | Close via backdrop | Modal open. | 1. Click the dark overlay behind the modal. | Modal closes. |
| **TC-APL-025** | Close via Escape key | Modal open. | 1. Press Escape. | Modal closes. Event listener registered on mount, cleaned up on unmount. |
| **TC-APL-026** | Category mapping — all item types | Various items in cart. | 1. Verify category mapping for each eligible itemTypeId. | sofa/accentChair/deskChair -> upholstered. diningTable/bedFrame/dresser/bookcase/desk/fileCabinet/cookwareSet/knifeSet -> hardSurface. lamp/chandelier -> lighting. rug -> rug. standMixer/blender/espressoMachine/foodProcessor/outdoorGrill -> electric. |
| **TC-APL-027** | Non-eligible item — no modal | Cart has a non-eligible item (e.g., candle, pillow, towel). | 1. Look for protection plan option on the item row. | No "What's Covered" link or protection plan checkbox. `getCoverageDetails()` returns null for non-eligible itemTypeIds. |
| **TC-APL-028** | Coverage details — hard surface specific | Panel 2 for a dining table. | 1. Review covered list. | 8 items: stains, chips/scratches, breakage of components, heat marks, structural defects, finish defects, hardware failure, warping/splitting. |
| **TC-APL-029** | Coverage details — rug specific | Panel 2 for a rug. | 1. Review covered list. | 7 items: stains, tears/burns, fiber loss, color run, backing separation, weave defects, seam splitting. |
| **TC-APL-030** | Coverage details — electric specific | Panel 2 for an espresso machine. | 1. Review covered list. | 8 items: motor failures, electrical defects, heating element issues, control panel failures, internal breakage, drops/impacts, power surge, seal/gasket failures. |
| **TC-APL-031** | Dark mode — hero image visibility | Dark mode active. | 1. Open AllstateModal. | Hero image remains vivid (not darkened by dark mode CSS). Gradient overlay (`bg-gradient-to-t from-black/60`) ensures headline text is readable on the photo. |
| **TC-APL-032** | Dark mode — panel backgrounds | Dark mode active. | 1. Observe Panel 1 feature highlights and plan card. | Feature checkmarks use adapted brand color on dark tint. Plan info card: #2e2a27 background, #4a4543 border. Text uses warm off-white hierarchy. |
| **TC-APL-033** | Dark mode — Panel 2 | Dark mode active, Panel 2. | 1. Observe coverage lists and tips. | Covered items: warm text (#c4bcb4). Not covered items: muted text (#8a827b). "Good to Know" card: sky-900/20 background with sky-800/40 border. Legal text: very muted (#5a534d). |
| **TC-APL-034** | Dark mode — brand color adaptation | Dark mode, PB brand (near-black). | 1. Observe brand-colored elements. | Brand accent strip, CTA buttons, "See full plan details" link all use `adaptedUiColor` (warm visible tone, not invisible near-black). |
| **TC-APL-035** | Patina skin — CTA copy override | Active skin with patina copy for `modal.allstate.addProtection`. | 1. Open AllstateModal. | "Add Protection" button text uses the skin's custom copy from `getPatinaCopy(DS, 'modal.allstate.addProtection')`. |
| **TC-APL-036** | Patina skin — font and casing | Skin with uppercase casing. | 1. Open AllstateModal, navigate to Panel 2. | Section headers ("Plan Details", "What's Covered", "What's Not Covered", "Good to Know", "How to File a Claim") render in uppercase per the skin's tone casing. |
| **TC-APL-037** | Screen ID badge | Dev mode (showScreenIds=true). | 1. Open AllstateModal. | "MODAL-ALLSTATE" badge visible on the modal. |
| **TC-APL-038** | Modal dimensions | Large desktop viewport (1440px+). | 1. Open AllstateModal. | Modal maxWidth is 520px. MaxHeight is calc(100vh - 60px). Content scrollable within these bounds. |
| **TC-APL-039** | Panel scroll reset | Panel 1, scrolled down. | 1. Click "See full plan details" to go to Panel 2. | Panel 2 starts scrolled to the top (containerRef.scrollTop = 0 on panel switch). Going back to Panel 1 also resets scroll. |
| **TC-APL-040** | Monthly cost calculation | Item price $299, protection cost ~$33. | 1. Open AllstateModal. | Monthly display shows "$0.92/mo" (33 / 36 = 0.916, formatted to 2 decimal places). Accurate even for edge-case prices. |

---

## Additional Test Cases -- Inline Cart Row Integration (REQ-APL-010)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-APL-041** | Protection plan row visible for eligible item | Cart has a sofa | 1. Observe sofa's cart item row. | Protection plan row appears below the item's price. Shows Allstate shield icon, brand copy, plan price, and checkbox. |
| **TC-APL-042** | Toggle checkbox on | Protection plan row, checkbox unchecked | 1. Click the protection plan checkbox. | Checkbox toggles on. Protection plan cost added to order summary totals. |
| **TC-APL-043** | Toggle checkbox off | Checkbox is checked | 1. Click the checkbox again. | Checkbox toggles off. Protection plan cost removed from order summary totals. |
| **TC-APL-044** | "What's Covered" link opens ProtectionPlanModal | Protection plan row | 1. Click "What's Covered" link on the row. | ProtectionPlanModal opens with category-appropriate accident imagery and coverage details. |
| **TC-APL-045** | Protection plan cost in totals | 2 items with plans toggled on | 1. Toggle plan on for both items. 2. Observe order summary. | Both plan costs included in the cart total. |
| **TC-APL-046** | No plan row for ineligible item | Cart has candle + sofa | 1. Observe both item rows. | Sofa shows protection plan row. Candle does not. |

---

## Additional Test Cases -- Pricing Edge Cases (REQ-APL-002)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-APL-047** | Sale price used over regular | Sofa: regular $1200, sale $899 | 1. Add on-sale sofa. 2. Observe plan price. | Plan price = $99 (Math.round(899 * 0.11) = 99), not $132. |
| **TC-APL-048** | Promo discount excluded from calculation | Sofa $500, SAVE20 applied | 1. Add sofa. 2. Apply SAVE20. 3. Observe plan price. | Plan price = $55 (based on $500), not $44 (promo-discounted $400 is ignored). |
| **TC-APL-049** | Low-price item ($49) | Eligible item at $49 | 1. Observe plan price. | Plan price = $5 (Math.round(49 * 0.11) = 5.39, rounded to 5). |
| **TC-APL-050** | High-price item ($6,999) | Eligible item at $6,999 | 1. Observe plan price. | Plan price = $770 (Math.round(6999 * 0.11) = 769.89, rounded to 770). |
| **TC-APL-051** | Plan price with qty > 1 | Eligible item at qty 3, $500 each | 1. Set qty to 3. 2. Observe plan row. | Plan price displayed is per-unit ($55). Total protection cost in order summary reflects qty (3 x $55 = $165). |

---

## Additional Test Cases -- Brand-Specific CTA Copy (REQ-APL-007)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-APL-052** | PB CTA copy | Brand = Pottery Barn | 1. Observe protection plan row. | CTA says "Protect It". |
| **TC-APL-053** | WS CTA copy | Brand = Williams Sonoma | 1. Switch to WS. 2. Observe row. | CTA says "Safeguard It". |
| **TC-APL-054** | PBK CTA copy | Brand = PB Kids | 1. Switch to PBK. 2. Observe row. | CTA says "Kid-Proof It". |
| **TC-APL-055** | WE CTA copy | Brand = West Elm | 1. Switch to WE. 2. Observe row. | CTA says "Keep It Flawless". |
| **TC-APL-056** | RJ CTA copy | Brand = Rejuvenation | 1. Switch to RJ. 2. Observe row. | CTA says "Preserve It". |
| **TC-APL-057** | GR CTA copy | Brand = Green Row | 1. Switch to GR. 2. Observe row. | CTA says "Sustain It". |
| **TC-APL-058** | DM CTA copy | Brand = Dormify | 1. Switch to DM. 2. Observe row. | CTA says "Dorm-Proof It". |

---

## Additional Test Cases -- ProtectionPlanModal Imagery (REQ-APL-006)

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-APL-059** | Upholstered accident image | PB brand, sofa | 1. Click "What's Covered". | Shows wine glass tipping imagery with "oh no" moment headline. |
| **TC-APL-060** | Hard surface accident image | PB brand, dining table | 1. Click "What's Covered". | Shows coffee spill on table imagery. |
| **TC-APL-061** | Rug accident image | PB brand, rug | 1. Click "What's Covered". | Shows coffee spill on floor imagery. |
| **TC-APL-062** | Lighting accident image | PB brand, lamp | 1. Click "What's Covered". | Shows broken glass imagery. |
| **TC-APL-063** | Electric accident image | WS brand, stand mixer | 1. Click "What's Covered". | Shows kitchen mess imagery. |
| **TC-APL-064** | PBK uses kid-specific imagery | Brand = PB Kids, any eligible item | 1. `window.__PATINA.setBrand('pottery-barn-kids')`. 2. Click "What's Covered". | Shows messy paint hands (kids) imagery regardless of item category. |
| **TC-APL-065** | PBT uses kid-specific imagery | Brand = PB Teen | 1. Switch to PBT. 2. Click "What's Covered". | Shows kid-specific imagery. |
| **TC-APL-066** | DM uses kid-specific imagery | Brand = Dormify | 1. Switch to DM. 2. Click "What's Covered". | Shows kid-specific imagery. |

---

## Additional Test Cases -- Edge Cases

| TC | Description | Precondition | Steps | Expected Result |
|----|-------------|--------------|-------|-----------------|
| **TC-APL-067** | Remove item with plan active | Plan toggled on, then remove item | 1. Toggle plan on. 2. Remove item from cart. | Plan cost also removed from totals. No orphaned plan state. |
| **TC-APL-068** | Brand switch preserves plan state | Plan toggled on, switch brand | 1. Toggle plan on for PB item. 2. Switch to WS. | Plan state persists. CTA copy updates to WS voice ("Safeguard It"). |
| **TC-APL-069** | Mobile AllstateModal | Mobile viewport (375px) | 1. Open AllstateModal on mobile. | Modal adapts to mobile width. Both panels scrollable. All content accessible. Buttons tappable. |
| **TC-APL-070** | Mobile protection plan row | Mobile viewport | 1. Observe eligible item's cart row on mobile. | Plan row renders correctly. Checkbox and "What's Covered" link tappable. |
| **TC-APL-071** | Allstate modals with Trendy mode | `stylingMode = 'trendy'` | 1. Open AllstateModal in Trendy mode. | Rounded corners on modal and buttons per Trendy DS. |
| **TC-APL-072** | Allstate modals with Current Design | `stylingMode = 'currentDesign'` | 1. Open AllstateModal in Current Design. | Flat styling, no rounded corners, no shadows. |
