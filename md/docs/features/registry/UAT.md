# UAT — Gift Registry

> Generated from `tests/flows/` — do not edit flow IDs or step numbering by hand.
> To update this file: edit the source flow definitions, then run `node docs/tools/generate-uat.cjs registry`
> Last generated: 2026-04-04

**Summary:** 15 test cases (P1: 7, P2: 8, P3: 0, P4: 0)

---

## Registry Completion — Eligible State

### TC-REG-001 — Registry completion preset auto signs in as Nadia Graham

**Priority:** P1
**Tags:** `smoke`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart with "Complete the Registry" preset loaded | Masthead or page shows Nadia Graham as the signed-in user — auto sign-in worked |

**Notes:** The registryCompletion preset sets registrant: { email, firstName, lastName } on the preset definition. buildPresetCart() triggers onAutoSignIn in CartBuilder. The user is signed in before the cart loads.

---

### TC-REG-002 — Registry completion banner visible with 15% discount message

**Priority:** P1
**Tags:** `smoke`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the cart with the registry completion preset | Registry completion banner is visible with the 15% discount callout |

**Notes:** RegistryCompletionBanner only renders when DS?.isPatina is true and registryItems are present. It will not show in Today or Atelier modes. The 15% discount is pre-stamped on eligible items in buildPresetCart().

---

### TC-REG-003 — Registry banner shows completion window expiry date

**Priority:** P1
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the registry completion cart | Expiry date is visible in the registry completion banner |

**Notes:** completionWindowEnd is set on each registry item and read by RegistryCompletionBanner from firstItem.completionWindowEnd. The date is formatted as a human-readable string (e.g., "December 15, 2025").

---

### TC-REG-004 — Excluded item footnote names the specific item and category

**Priority:** P1
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"
- Cart includes the excluded lamp item (completionExcluded: true)

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load registry completion cart and look for the excluded-item footnote | Excluded item footnote is visible — names the specific excluded category (lamps) and explains it ships at standard pricing |

**Notes:** Copy pattern: "Your [item name] isn't covered by the 15% discount — lamps ship at standard pricing." Sourced from EXCLUDED_CATEGORY_NOUN in RegistryCompletionBanner.jsx. The lamp item has itemTypeId: "lamp" with attributes.completionExcluded: true.

---

### TC-REG-005 — "Why?" info button opens exclusion popover

**Priority:** P1
**Tags:** `regression`, `registry`, `cart`, `modal`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load registry completion cart | Info / "Why?" button visible near the excluded item footnote |
| 2 | Click the "Why?" or info button | Exclusion popover opens and explains which categories are excluded from the completion discount |

**Notes:** The Info icon (Lucide <Info />) toggles showExclusionsInfo state in RegistryCompletionBanner. The popover lists excluded categories. Clicking outside or pressing Escape should close it.

---

### TC-REG-006 — Exclusion popover lists excluded categories

**Priority:** P1
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"
- Exclusion popover is open (clicked "Why?" button)

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Open the exclusion popover | Popover lists at least one excluded category (lamps, lighting, or kitchen electrics) |

**Notes:** Excluded categories defined in EXCLUDED_CATEGORY_NOUN in RegistryCompletionBanner.jsx. The popover content describes the WSI completion discount policy exclusions.

---

### TC-REG-007 — Delayed registry item shows restock information (not "backordered")

**Priority:** P1
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"
- Cart includes the delayed rug item (attributes.backorder: true, backorderDate: "6–8 weeks")

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load registry completion cart and find the delayed item status | Delayed item shows restock/shipping estimate — never the word "backordered" |

**Notes:** Per the "Never Say Backordered" rule, customer-facing copy for delayed items uses "Ships around [date] when restocked" or similar. The word "backordered" never appears in the UI. The backorderDate "6–8 weeks" should be surfaced in a customer-appropriate framing.

---

## Registry Completion — Expired State

### TC-REG-008 — Expired completion window shows appropriate expired-state banner

**Priority:** P2
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Patina
- registryCompletion setting set to "expired"
- Registry items in cart

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Settings: `registryCompletion: "expired"`, `registryDisplay: "badge"`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Set registryCompletion to "expired" and navigate to cart | Expired completion window state is shown — the 15% discount is not active |

**Notes:** registryCompletion: "expired" renders the expired state in RegistryCompletionBanner. The eligible 15% copy is replaced with an expired message. Items may still be in the cart but at standard pricing.

---

### TC-REG-009 — Expired within 30 days — SignInBanner shows "window has closed" message

**Priority:** P2
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Patina
- registryCompletion: "recentlyExpired" (expired within last 30 days)
- User not signed in

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Settings: `registryCompletion: "recentlyExpired"`, `registryDisplay: "badge"`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Set registryCompletion to "recentlyExpired" and load the cart | SignInBanner or banner area reflects that the completion window recently closed — distinct from far-expired message |

**Notes:** The recently-expired state (within 30 days) gets warmer copy that acknowledges the timing and offers alternatives. Far-expired state (>30 days) shows generic or standard greeting copy.

---

### TC-REG-010 — Expired more than 30 days ago — generic greeting in SignInBanner

**Priority:** P2
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Styling mode: Patina
- Registry completion window ended more than 30 days ago
- registryCompletion setting: "off" or no registry context active

**Setup:**
- Mode: `patina`
- Starting page: `cart`
- Settings: `registryCompletion: "off"`, `registryDisplay: "off"`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to cart with no active registry completion context | SignInBanner shows standard guest greeting — no registry-specific copy when completion window is far past |

**Notes:** When registryCompletion is "off" or there is no active registry context, the cart shows the default SignInBanner with generic sign-in / create account copy rather than registry-specific messaging.

---

## Registry Completion — Checkout

### TC-REG-011 — Registry 15% discount carries through to checkout order summary

**Priority:** P2
**Tags:** `regression`, `registry`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"
- User proceeds to checkout from registry completion cart

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout with registry completion cart | Checkout order summary reflects the 15% registry completion discount on eligible items |

**Notes:** The completionDiscount attribute is stamped on items in buildPresetCart. The checkout order summary should reflect the discounted line-item prices, not the original prices.

---

### TC-REG-012 — Excluded item shows standard pricing in order summary (no 15% applied)

**Priority:** P2
**Tags:** `regression`, `registry`, `checkout`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"
- Cart includes the excluded lamp item
- User is at checkout

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `checkout`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Navigate to checkout and inspect the excluded lamp line item | Lamp item appears in order summary at standard (non-discounted) pricing — the 15% exclusion is respected at checkout
    > *Note: The lamp has completionExcluded: true and does not receive the completionDiscount attribute. Its price in the summary must match its original price, not a 15%-reduced price.* |

**Notes:** This is a pricing correctness check. The excluded lamp item must never have the 15% applied, even if it is in the same cart as discounted registry items.

---

### TC-REG-013 — NLA registry item shows "no longer available" (not a generic error)

**Priority:** P2
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- "Complete the Registry" preset loaded (signs in as Nadia Graham automatically)
- Styling mode: Patina (RegistryCompletionBanner only renders in Patina mode)
- Brand: Pottery Barn (default; preset is relevant for PB, WS, WE, PBK, PBT)
- registryCompletion setting: "eligible"
- Cart includes the NLA picture frame item (attributes.nla: true)

**Setup:**
- Mode: `patina`
- Cart preset: "Complete the Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the registry completion cart and find the NLA item status | NLA registry item shows "no longer available" status — not a generic error banner |

**Notes:** The picture frame item has attributes.nla: true. This surfaces the NLA flyout trigger path from the cart. The RegistryCompletionBanner also lists NLA items separately from excluded items — they are availability issues, not policy exclusions.

---

## Gift Registry — Gift Buyer View

### TC-REG-014 — Gift giver sees registry items with badge in cart (registryDisplay: badge)

**Priority:** P2
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Gift Registry" preset
- registryDisplay setting: "badge"
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Cart preset: "Gift Registry"
- Starting page: `cart`
- Settings: `registryDisplay: "badge"`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Load the Gift Registry preset and check for registry badge indicators | Registry badge or indicator visible on cart items — gift-giver can see which items are from the registry |

**Notes:** The "Gift Registry" preset (different from "Complete the Registry") creates a gift-buyer cart. registryDisplay: "badge" stamps each item row with a registry ribbon indicator.

---

### TC-REG-015 — Registry display modes render correctly: badge, grouped, card, off

**Priority:** P2
**Tags:** `regression`, `registry`, `cart`
**Brands:** All 8 active brands
**Modes:** Production modes (patina, currentDesign)

**Preconditions:**
- Cart loaded with "Gift Registry" preset
- Styling mode: Patina

**Setup:**
- Mode: `patina`
- Cart preset: "Gift Registry"
- Starting page: `cart`

| Step | Action | Expected Result |
|------|--------|----------------|
| 1 | Set registryDisplay to "badge" and verify badge indicator renders | Registry badge shows on items when display mode is "badge" |
| 2 | Set registryDisplay to "off" and verify no registry indicators | No registry badges when display mode is "off" |

**Notes:** registryDisplay controls badge/ribbon visibility per CartItemRow. Options: "off" (no indicator), "badge" (ribbon on item), "grouped" (items grouped by registry), "card" (registry card above items). Test badge and off as the most common states.

---
