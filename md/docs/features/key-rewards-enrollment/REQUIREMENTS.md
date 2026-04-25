# Key Rewards Phone Enrollment — Requirements


> Created: 2026-03-18 | Last updated: 2026-03-29 | v1.0.7.5

> Feature: Key Rewards Phone Enrollment
> Status: Implemented
> Control Panel: `keyRewardsEnrollment` (default: on)
> Location: Integrated into payment card (both Patina Checkout + Patina Furniture Checkout)

---

## Overview

Key Rewards enrollment is WSI's most important loyalty acquisition mechanism — **99.5% of
all loyalty enrollments come through this passive, phone-based checkout flow**. The customer's
billing phone number is pre-populated and opt-in is checked by default. The current production
implementation is a jarring black box that visually interrupts the checkout flow.

The Patina redesign integrates enrollment seamlessly into the payment card — a quiet,
warm section that feels like part of checkout, not an upsell. Phone number pre-filled,
checkbox pre-checked, customer barely has to think about it.

### Business Value

- 99.5% of all Key Rewards enrollments come through this single touchpoint
- Current production design is visually jarring (dark block in a light page)
- Patina treatment: effortless, warm, integrated — enrollment as a natural checkout step
- Phone number serves as primary key for the loyalty account

---

## Three States

The enrollment section has three distinct states based on the customer's phone number
and enrollment status:

### State 1: New Customer (Not Enrolled)

The customer's billing phone number is not associated with any Key Rewards account.

**Display:**
- Checkbox: ☑ "Earn 2% back on this order" (pre-checked by default)
- Phone field: Pre-populated with billing phone number
- Helper text: "We'll use your phone number to set up your free rewards account."
- Enrollment happens when the order is placed (not before)

**Opt-out:** Customer can uncheck the checkbox to decline enrollment.

### State 2: Already Enrolled

The customer's billing phone number matches an existing Key Rewards account.

**Display:**
- Status: "✓ Enrolled — earning [tier]% back on this order"
- Phone field: Shows enrolled number (read-only)
- Option: "Use a different number for this order" link
  - Clicking expands the phone input field for a different number
  - A different number creates a NEW loyalty account (cannot change phone on existing account)
- Helper text: "Your phone number is your rewards account."

### State 3: Declined

The customer has explicitly unchecked the enrollment checkbox.

**Display:**
- Checkbox: ☐ "Earn 2% back on this order" (unchecked)
- Phone field: Hidden (no input needed if declining)
- Helper text: "You can enroll anytime at checkout."
- Subtle: no guilt, no pressure, just a reminder it's always available

---

## UI Specifications

### Location

Integrated into the payment card, below the earn rate copy and above the promo/gift card
section. Separated by a subtle divider. Part of the payment card, not a separate component.

### Visual Treatment

The enrollment section should feel like a natural extension of the payment card — same
background, same padding, same typography hierarchy. NOT a separate colored box.

```
┌─ Payment Card ───────────────────────────────────────────┐
│  Paying With Visa ***6839                  Change Payment │
│  You'll earn 5% ($167) back...                           │
│                                                          │
│  ──── Key Rewards ─────────────────────────────────────  │
│  🏠  Key Rewards                                         │
│  ☑ Earn 2% back on this order                           │
│  Phone: [(415) 555-1234    ]                            │
│  We'll use your phone to set up your free account.       │
│                                                          │
│  + Add Gift Cards, Reward Certificates, or Promo Code    │
└──────────────────────────────────────────────────────────┘
```

### Mode Adaptations

| Element | Today | Patina |
|---------|---------------|--------|--------|
| Section divider | `border-t border-gray-200` | `border-t border-gray-200` | `border-t` with brand tint |
| Label | `text-xs font-semibold uppercase tracking-wide` | Same | Same, warm tone |
| Checkbox | Square, brand accent fill | Rounded, brand accent | Square, brand accent |
| Phone input | `border border-gray-300` | `rounded border-gray-300` | Sharp edges, warm border |
| Helper text | `text-xs text-gray-500` | Same | `text-xs` warm muted |
| Icon | KeyHouseIcon, brand color | Same | Same |

### Dark Mode

- Section divider: `border-[#4a4543]`
- Label: `text-[#d4ccc4]`
- Checkbox text: `text-[#f5f0eb]`
- Phone input: `bg-[#1a1714] border-[#4a4543] text-[#f5f0eb] placeholder-[#8a827b]`
- Helper text: `text-[#b8a99a]`
- Status text (enrolled): brand accent via `getDarkBrandColor()`

---

## Control Panel

### Setting

| Key | Default | Section | Description |
|-----|---------|---------|-------------|
| `keyRewardsEnrollment` | `true` | Checkout Page | Show Key Rewards phone enrollment in payment section. When off, the enrollment strip is hidden entirely. |

### Interaction with Existing Settings

- When `showCVN` is true, enrollment appears below the CVN field
- Respects `modalDisplay` for the "Use a different number" expansion (inline vs flyout)
- Does NOT appear when a Key Rewards Visa (CBCC) is selected — those users are already Gold members

---

## State Management

### Local State (in CheckoutPage / FurnitureCheckoutPage)

```js
const [rewardsEnrollment, setRewardsEnrollment] = useState({
  optedIn: true,           // Pre-checked by default
  phone: billingPhone,     // Pre-populated from billing address
  isEnrolled: false,       // True if phone matches existing account
  showChangePhone: false,  // Expanded state for "use different number"
  altPhone: '',            // Alternative phone number if changing
});
```

### Enrollment Timing

Enrollment does NOT happen when the checkbox is checked — it happens when the **order
is placed**. The checkout page captures the enrollment intent and phone number, which
gets snapshot into `orderData` for the confirmation page.

### Confirmation Page

When enrollment was opted-in:
> "🎉 You're now a Key Rewards member! Earning 2% on every purchase."
> "Your rewards phone: (415) 555-1234"

When enrollment was declined:
> No mention of rewards (don't guilt the customer post-purchase).

---

## Copy (Patina Tone)

All copy should be warm, brief, and pressure-free:

| Context | Copy |
|---------|------|
| New customer label | "Key Rewards" |
| Checkbox label (new) | "Earn 2% back on this order" |
| Helper text (new) | "We'll use your phone number to set up your free rewards account." |
| Enrolled status | "✓ Enrolled — earning [tier]% back on this order" |
| Enrolled helper | "Your phone number is your rewards account." |
| Change link | "Use a different number for this order" |
| Change helper | "A different number creates a new rewards account." |
| Declined helper | "You can enroll anytime at checkout." |
| Confirmation (enrolled) | "You're now a Key Rewards member! Earning 2% on every purchase." |
| Confirmation (existing) | "Earning [tier]% back as a Key Rewards member." |

---

## Scope

### In Scope
- Patina Checkout (`CheckoutPage.jsx`)
- Patina Furniture Checkout (`FurnitureCheckoutPage.jsx`)
- Both styling modes + dark mode
- All brands (enrollment is brand-agnostic)
- Pre-populated billing phone
- Opt-in by default
- 3 states: new, enrolled, declined
- Confirmation page display
- Control Panel toggle

### Out of Scope
- Actual backend enrollment (simulated — captured in orderData)
- SMS verification step
- Phone number validation beyond format
- Changing phone on existing account (intentionally not supported — phone is PK)
- Cart page enrollment (checkout only)

---

## Acceptance Criteria

- [ ] Setting `keyRewardsEnrollment` toggles feature on/off
- [ ] New customers see pre-checked checkbox + pre-populated phone
- [ ] Enrolled customers see status + "use different number" option
- [ ] Declined state hides phone input, shows re-enrollment hint
- [ ] Enrollment intent captured in orderData on place order
- [ ] Confirmation page reflects enrollment outcome
- [ ] Integrated into payment card (not a separate box)
- [ ] CBCC/Key Rewards Visa users don't see enrollment (already Gold)
- [ ] All 3 modes render correctly
- [ ] Dark mode passes WCAG AA contrast
- [ ] Respects modalDisplay for phone change expansion
- [ ] Copy is warm, pressure-free Patina tone
