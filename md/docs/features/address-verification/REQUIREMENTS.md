# Address Verification (AVS) — Requirements


> Created: 2026-03-20 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Address Verification System simulation
**Status:** Implemented
**Date:** Mar 20, 2026

---

## Overview

After a customer submits a shipping or billing address (guest inline form or
address book selection), the address is validated against an Address Verification
System (AVS). Two outcomes require user interaction:

1. **Close match found** — AVS couldn't verify the exact address but found a
   likely correction (proper casing, corrected zip, standardized street suffix).
   Customer chooses between their entered address and the suggested correction.

2. **Not found** — AVS couldn't verify the address at all. Customer can proceed
   with the entered address anyway or go back and edit.

Both outcomes surface via a modal dialog that pauses the checkout flow until the
customer makes a choice. This is a simulation — no real AVS API is called.

## Business Rules

### When AVS fires
- On **submit** of the address form (clicking "Continue", "Save", or equivalent)
- Only after front-end validation passes (no empty fields, valid zip format,
  10-digit phone)
- Applies to **both shipping and billing** addresses
- Applies to **newly entered addresses** and **addresses selected from the
  address book** (re-verified on every submission)
- Does NOT fire on blur or keystroke — only on explicit form submission

### Front-end validation (pre-AVS)
- Required fields cannot be empty (name, street, city, state, zip)
- ZIP must be numeric (no letters), 5 or 9 digits (ZIP+4 with hyphen)
- Phone must be 10 digits
- These errors show inline on the form fields before AVS is invoked

### AVS outcomes

**Match found (no modal):** Address verified successfully. Proceed silently.

**Close match (modal — flavor 1):**
- Headline: "Verify Your Address"
- Body: "We were not able to verify your address, but found a close match."
- Shows two cards side by side:
  - Left: "As entered" — the customer's original input
  - Right: "Suggested" — the AVS-corrected version
- Corrections typically include: proper casing, corrected zip code,
  standardized street suffix (St → Street), city spelling
- Buttons: "Use as entered" (secondary) / "Use suggested" (primary, brand CTA)
- Only ever ONE suggested address (no multiple suggestions)

**Not found (modal — flavor 2):**
- Headline: "Verify Your Address"
- Body: "We were not able to verify your address. You may edit your address
  or continue with your originally entered address."
- Shows the entered address
- Buttons: "Use as entered" (secondary) / "Edit" (primary, brand CTA)
- "Edit" dismisses the modal and returns focus to the address form
- "Use as entered" accepts the unverified address and proceeds

### Simulation logic
Since no real AVS API exists, the simulation should:
- **Trigger "close match"** when the address has obvious issues that can be
  auto-corrected: all-lowercase city/street, wrong zip for the city/state,
  missing street suffix
- **Trigger "not found"** when the city name doesn't match any known city
  (use a small dictionary of ~20 major US cities)
- **Pass silently** for all other addresses (the happy path)
- A Control Panel toggle (`addressVerification: true`) enables/disables the
  simulation. Default: on.

## Modal Design

### Close Match (side-by-side)
```
┌─────────────────────────────────────────────────────┐
│  Verify Your Address                                │
│                                                     │
│  We were not able to verify your address, but       │
│  found a close match.                               │
│                                                     │
│  ┌──────────────────┐  ┌──────────────────┐        │
│  │ 109 tingley st   │  │ 109 Tingley St   │        │
│  │ san francisco,   │  │ San Francisco,   │        │
│  │ CA 94133         │  │ CA 94112         │        │
│  │                  │  │                  │        │
│  │ [Use as entered] │  │ [Use suggested]  │        │
│  └──────────────────┘  └──────────────────┘        │
└─────────────────────────────────────────────────────┘
```

### Not Found
```
┌─────────────────────────────────────────────────────┐
│  Verify Your Address                                │
│                                                     │
│  We were not able to verify your address. You may   │
│  edit your address or continue with your originally │
│  entered address.                                   │
│                                                     │
│           109 Tingley St                            │
│           Xhix, CA 23652                            │
│                                                     │
│       [Use as entered]    [Edit]                    │
└─────────────────────────────────────────────────────┘
```

## Styling

- Modal follows the global `modalDisplay` setting (popup or flyout)
- Both styling modes: Today (flat),  Patina (warm)
- Dark mode support (Patina only)
- "Use suggested" / "Edit" uses brand CTA color (primary action)
- "Use as entered" uses secondary/outlined style
- Address cards in the "close match" variant should clearly highlight
  the DIFFERENCES between entered and suggested (bold the changed parts)

## Settings

| Key | Type | Default | Section |
|-----|------|---------|---------|
| `addressVerification` | boolean | true | Checkout Page |

## Integration points

- Guest checkout inline address form (InlineAddressForm.jsx)
- Signed-in address book selection (when submitting/continuing)
- Furniture checkout address section
- Multi-ship per-item address assignment
