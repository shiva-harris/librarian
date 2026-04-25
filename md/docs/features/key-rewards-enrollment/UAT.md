# UAT Script: Key Rewards Phone Enrollment at Checkout


> Created: 2026-03-18 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Key Rewards Phone Enrollment
**Requirements:** [REQUIREMENTS.md](REQUIREMENTS.md)

---

## In This Release

### Release Notes

- Non-member customers see a **pre-checked enrollment checkbox** in the payment card section during checkout, with their billing phone number pre-populated. Enrollment happens when the order is placed — not when the box is checked.
- Enrolled customers see a **status indicator** showing their tier and earning rate, with an option to "use a different number" that creates a new rewards account.
- Customers can **opt out** by unchecking the checkbox. The phone field hides and a low-pressure "You can enroll anytime" message appears. No guilt, no nagging.
- Customers paying with a **Key Rewards Visa (CBCC)** do not see the enrollment section — they are already Gold members by definition.
- The enrollment section is **integrated into the payment card** (not a separate colored box) and adapts to all three styling modes and dark mode.
- A **Control Panel toggle** (`keyRewardsEnrollment`) allows the feature to be turned on or off. Default: on.

### Where Does Enrollment Appear?

| Checkout Flow | Location |
|---------------|----------|
| **Standard Checkout** (`CheckoutPage.jsx`) | Inside the payment card, below the earn rate copy, above the promo/gift card section |
| **Furniture Checkout** (`FurnitureCheckoutPage.jsx`) | Same position within the payment card |

---

## User Scenarios: New Customer (Not Enrolled)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Pre-checked enrollment — place order** | 1. Sign in as a non-member (e.g., `none@rewards.com`) or continue as guest. <br> 2. Proceed to checkout. <br> 3. In the payment card, observe the "Key Rewards" section with a pre-checked checkbox: "Earn 2% back on this order." <br> 4. Observe the phone field is pre-populated with the billing address phone number. <br> 5. Click **Place Order**. <br> 6. On the confirmation page, verify: "You're now a Key Rewards member! Earning 2% on every purchase." and the enrolled phone number are displayed. | |
| **Pre-checked enrollment — edit phone before placing** | 1. Sign in as a non-member. <br> 2. Proceed to checkout. <br> 3. In the enrollment section, clear the pre-populated phone and enter a different number (e.g., `(650) 555-9876`). <br> 4. Click **Place Order**. <br> 5. On the confirmation page, verify the new phone number is shown as the rewards phone. | |
| **Unchecks enrollment — declined state** | 1. Sign in as a non-member. <br> 2. Proceed to checkout. <br> 3. Uncheck the "Earn 2% back on this order" checkbox. <br> 4. Observe: phone input field hides, helper text changes to "You can enroll anytime at checkout." <br> 5. Click **Place Order**. <br> 6. On the confirmation page, verify: no mention of Key Rewards enrollment (no guilt copy). | |
| **Re-checks after declining** | 1. Sign in as a non-member. <br> 2. Proceed to checkout. <br> 3. Uncheck the enrollment checkbox. <br> 4. Re-check the enrollment checkbox. <br> 5. Observe: phone field reappears with the billing phone pre-populated. <br> 6. Place order and verify enrollment is captured on confirmation. | |

---

## User Scenarios: Already Enrolled

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Enrolled customer sees status** | 1. Sign in as a Silver member (e.g., `silver@rewards.com`). <br> 2. Proceed to checkout. <br> 3. In the payment card, observe: "Enrolled — earning 2% back on this order" with the enrolled phone number shown read-only. <br> 4. Verify no checkbox is shown (already enrolled). | |
| **Use a different number** | 1. Sign in as a Silver member. <br> 2. Proceed to checkout. <br> 3. Click "Use a different number for this order." <br> 4. Observe: phone input field expands with helper text "A different number creates a new rewards account." <br> 5. Enter an alternative phone number. <br> 6. Place order. <br> 7. Verify confirmation page reflects the new enrollment. | |

---

## User Scenarios: CBCC / Key Rewards Visa

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **CBCC user — enrollment hidden** | 1. Sign in as a Gold member (e.g., `gold@rewards.com`) with Key Rewards Visa selected. <br> 2. Proceed to checkout. <br> 3. Verify: the Key Rewards enrollment section is **not shown** in the payment card. Gold members with CBCC are already at the highest tier — enrollment is irrelevant. | |
| **Gold with non-Visa card** | 1. Sign in as a Gold member. <br> 2. Change payment to a non-CBCC card (e.g., Mastercard). <br> 3. Verify: enrollment section is still hidden. Gold status is account-level, not card-dependent for enrollment purposes. | |

---

## User Scenarios: Control Panel Toggle

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Toggle off — no enrollment UI** | 1. Open Control Panel → Checkout Page. <br> 2. Set `keyRewardsEnrollment` to Off. <br> 3. Proceed to checkout as a non-member. <br> 4. Verify: no enrollment checkbox, no phone field, no "Key Rewards" section in the payment card. | |
| **Toggle on — enrollment appears** | 1. Set `keyRewardsEnrollment` to On (default). <br> 2. Proceed to checkout as a non-member. <br> 3. Verify: enrollment section appears in the payment card with pre-checked checkbox and pre-populated phone. | |

---

## User Scenarios: Styling Modes

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Today mode** | 1. Set Styling Mode to Today. <br> 2. Proceed to checkout as a non-member. <br> 3. Verify: enrollment section renders with square checkbox, `border-gray-300` phone input, `text-xs text-gray-500` helper text. Section divider is `border-t border-gray-200`. | |
| **Patina mode** | 1. Set Styling Mode to Patina. <br> 2. Proceed to checkout as a non-member. <br> 3. Verify: enrollment section renders with square checkbox, sharp-edged phone input with warm border tint. Helper text uses warm muted tone. Section divider has brand tint. Copy tone is warm throughout. | |

---

## User Scenarios: Dark Mode

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Dark mode contrast** | 1. Set Styling Mode to Patina, enable Dark Mode. <br> 2. Proceed to checkout as a non-member. <br> 3. Verify WCAG AA contrast on all enrollment elements: <br> &nbsp;&nbsp;&nbsp;&nbsp;a. Section divider: `border-[#4a4543]` visible against `#242120` card. <br> &nbsp;&nbsp;&nbsp;&nbsp;b. "Key Rewards" label: `text-[#d4ccc4]` readable. <br> &nbsp;&nbsp;&nbsp;&nbsp;c. Checkbox label: `text-[#f5f0eb]` high contrast. <br> &nbsp;&nbsp;&nbsp;&nbsp;d. Phone input: dark background (`#1a1714`), light text (`#f5f0eb`), visible border (`#4a4543`). <br> &nbsp;&nbsp;&nbsp;&nbsp;e. Helper text: `text-[#b8a99a]` meets AA on `#242120`. <br> 4. Verify enrolled status text uses the brand accent via `getDarkBrandColor()`. | |
| **Dark mode — declined state** | 1. Patina + Dark Mode active. <br> 2. Uncheck enrollment. <br> 3. Verify: "You can enroll anytime at checkout" text is readable (`text-[#b8a99a]` on dark surface). Phone input is hidden. No broken layouts or orphaned borders. | |

---

## User Scenarios: Phone Validation

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Valid phone formats** | 1. In the enrollment phone field, enter each format: <br> &nbsp;&nbsp;&nbsp;&nbsp;- `(415) 555-1234` <br> &nbsp;&nbsp;&nbsp;&nbsp;- `415-555-1234` <br> &nbsp;&nbsp;&nbsp;&nbsp;- `4155551234` <br> 2. Verify all are accepted without error. | |
| **Invalid phone — too short** | 1. Enter a phone number with fewer than 10 digits (e.g., `415-555`). <br> 2. Verify: inline validation message appears. Place Order is not blocked (format validation is advisory, not blocking). | |
| **Empty phone — checkbox checked** | 1. Check the enrollment checkbox but clear the phone field entirely. <br> 2. Verify: a subtle prompt appears asking for a phone number. Enrollment intent is still captured but the phone field cannot be empty if opted in. | |

---

## User Scenarios: Integration with Other Features

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Split payment + enrollment** | 1. Sign in as a non-member. <br> 2. Enable split payment (2 cards). <br> 3. Verify: enrollment section still appears in the payment card, below both card displays. <br> 4. If either split card is a Key Rewards Visa: verify enrollment section hides (CBCC = Gold). | |
| **Financing choice + enrollment** | 1. Sign in as a non-member with a Key Rewards Visa and cart total ≥$750. <br> 2. Note: Key Rewards Visa means the user is Gold — enrollment should be hidden. <br> 3. Switch to a non-CBCC card. <br> 4. Verify: financing choice card hides (requires CBCC), enrollment section appears (non-Gold with non-CBCC). | |
| **Furniture checkout** | 1. Set Styling Mode to Patina. <br> 2. Load a cart with White Glove items (auto-routes to furniture checkout). <br> 3. Sign in as a non-member. <br> 4. Verify: enrollment section appears in the furniture checkout payment card with the same behavior as standard checkout. | |
| **Guest checkout** | 1. Continue as guest. <br> 2. Fill in the inline address form (including phone). <br> 3. Verify: enrollment phone is pre-populated from the billing address phone entered in the form. <br> 4. Place order and verify enrollment on confirmation. | |

---

## User Scenarios: Confirmation Page

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Enrolled on confirmation** | 1. Place an order with enrollment opted in. <br> 2. On the confirmation page, verify: enrollment success message appears (e.g., "You're now a Key Rewards member! Earning 2% on every purchase.") with the enrolled phone number. | |
| **Existing member on confirmation** | 1. Place an order as a Silver member. <br> 2. On the confirmation page, verify: "Earning 2% back as a Key Rewards member." | |
| **Declined on confirmation** | 1. Place an order with enrollment unchecked. <br> 2. On the confirmation page, verify: no mention of Key Rewards enrollment. No guilt copy, no "you missed out" messaging. | |
