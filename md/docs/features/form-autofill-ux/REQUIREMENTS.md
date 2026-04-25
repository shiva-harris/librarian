# Form Autofill UX — Smart Field Management

> Created: 2026-03-29 | Feature Owner: Shiva Harris

## Problem

When the browser autofills the guest checkout address form with a saved address,
there's no fast way to change it. Users must manually backspace through every
field — street, city, state, ZIP, name — one at a time. This is friction at the
exact moment a guest is deciding whether to push through checkout or abandon.

Production checkout has the same problem. Patina should solve it.

## Solution

Two complementary behaviors that work together:

### 1. Select-All on Focus

Every text input in InlineAddressForm and InlinePaymentForm auto-selects its
entire content when the user clicks or tabs into it. One keystroke replaces
the pre-filled value. No extra UI, no buttons, no visual overhead.

This is the primary interaction. It should feel invisible — the form just
does what you expect when you focus a pre-filled field.

**Behavior:**
- On `focus`, select the full content of the input (`input.select()`)
- Applies to all `<input type="text">`, `<input type="tel">`, and
  `<input type="password">` fields in both form components
- Does NOT apply to `<select>` dropdowns (State picker) — native behavior
  is already correct
- Does NOT apply to empty fields — nothing to select, no behavior change
- Works with browser autofill, manual entry, and pre-populated values

**Edge cases:**
- If the user clicks to position their cursor mid-word (mousedown → mouseup
  at different positions), the selection should NOT override their intent.
  Only select-all when the click is a simple focus-gaining click (no drag).
- Tab-focusing always selects all (no ambiguity about cursor positioning).

### 2. "Use a Different Address" Link

A contextual action link that clears all address fields at once. Only appears
when the form has meaningful content (at least one field with 2+ characters).

**Behavior:**
- Renders below the form heading, right-aligned (matches "Change Payment"
  placement pattern)
- Copy: "Use a different address" (address form) / "Use a different card"
  (payment form)
- Uses `actionLinkColor` (blue `#11618c` / `#7db8d4` dark) — same as all
  other action links in checkout
- One click clears: street, street2, city, state, ZIP, phone, and
  fullName/firstName/lastName (all address fields)
- For payment form: clears cardNumber, expiry, cvv, cardholderName
- After clearing, focus moves to the first field (street address or
  card number) so the user can immediately start typing
- The link disappears when all fields are empty (no reason to show it)
- Respects patina copy: `getPatinaCopy(DS, 'checkout.useDifferentAddress')`
  with fallback "Use a different address"

**Placement:**
- Address form: right-aligned in the heading row, same pattern as
  Change Payment in the payment form
- Payment form: below the "Change Payment" link, or integrated into the
  same column if Change Payment is present

### 3. Scope

| Component | Select-All on Focus | Clear Link |
|-----------|-------------------|------------|
| InlineAddressForm | Yes | Yes — "Use a different address" |
| InlinePaymentForm | Yes (card fields only) | Yes — "Use a different card" |
| Billing address (inside InlinePaymentForm) | Yes | Cleared by unchecking/rechecking "Billing same as shipping" |

Both components are shared between CheckoutPage and FurnitureCheckoutPage,
so changes apply to both checkout flows automatically.

## Requirements

### FAF-001: Select-All on Focus — Text Inputs
All text inputs in InlineAddressForm and InlinePaymentForm select their full
content on focus, enabling single-keystroke replacement of autofilled values.

**Acceptance Criteria:**
- [ ] Click on a pre-filled input → all text is selected
- [ ] Tab into a pre-filled input → all text is selected
- [ ] Click-and-drag within a field → normal selection behavior (not overridden)
- [ ] Focus an empty field → no visible change (nothing to select)
- [ ] Works in all browsers (Chrome, Safari, Firefox autofill)

### FAF-002: "Use a Different Address" Clear Link
A contextual link appears when address fields have content, clearing all
fields on click.

**Acceptance Criteria:**
- [ ] Link appears when any address field has 2+ characters
- [ ] Link hidden when all fields are empty
- [ ] Click clears all address fields (name, street, street2, city, state, ZIP, phone)
- [ ] After clear, focus moves to first field
- [ ] Uses blue action link color (`#11618c` light / `#7db8d4` dark)
- [ ] Respects `getPatinaCopy()` for copy customization
- [ ] Renders in heading row, right-aligned

### FAF-003: "Use a Different Card" Clear Link
Same pattern for payment fields.

**Acceptance Criteria:**
- [ ] Link appears when any payment field has content
- [ ] Link hidden when all fields are empty
- [ ] Click clears cardNumber, expiry, cvv, cardholderName
- [ ] After clear, focus moves to card number field
- [ ] Does not conflict with "Change Payment" link (different purpose:
      Change Payment opens the modal, Use a Different Card clears the inline form)

### FAF-004: Dark Mode
Both behaviors work correctly in dark mode across all patinas.

**Acceptance Criteria:**
- [ ] Clear link uses `#7db8d4` in dark mode
- [ ] Select-all highlight respects OS/browser selection color
- [ ] No invisible text or contrast issues after clearing

### FAF-005: Mobile (375px)
Clean layout on narrow viewports.

**Acceptance Criteria:**
- [ ] Clear link doesn't cause horizontal overflow
- [ ] Heading + clear link row stacks or wraps gracefully
- [ ] Select-all works with mobile tap-to-focus

## Settings

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `selectAllOnFocus` | boolean | `true` | Select-all on focus for pre-filled form fields |
| `useDifferentAddress` | boolean | `true` | "Use a different address/card" clear links |

Both toggles are independent. Either can be on while the other is off.
Both live in the Control Panel under the Checkout section.

## Non-Requirements
- This does NOT add address autocomplete/typeahead (Google Places, etc.)
- This does NOT persist cleared state — refreshing restores browser autofill
