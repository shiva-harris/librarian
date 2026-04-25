# UAT Script: Address Verification System (AVS)


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Address Verification System simulation
**Initial Pilot Brand:** TBD (single brand rollout, then expansion to remaining brands)

---

## In This Release

### Release Notes

- When a customer submits a shipping or billing address (via guest inline form, address book selection, or furniture checkout), the address is validated against a simulated Address Verification System (AVS).
- **Close match:** AVS found a likely correction (proper casing, corrected ZIP, standardized street suffix). A modal presents the entered address alongside the suggested correction, and the customer chooses which to use.
- **Not found:** AVS could not verify the address at all. The customer can proceed with the entered address or go back and edit.
- **Match (silent):** Address verified successfully. No modal, no interruption.
- Front-end validation (empty fields, bad ZIP, short phone) fires BEFORE AVS is invoked. Only valid forms reach the AVS check.
- The feature is controlled by the `addressVerification` toggle in the Control Panel (default: on).
- Both modals follow the global `modalDisplay` setting (popup or flyout) and adapt to both styling modes + dark mode.

---

## User Scenarios: Close Match Modal

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Close match — Use suggested address** | 1. Enable `addressVerification` in the Control Panel (default: on). <br> 2. Enter a shipping address with an all-lowercase city name (e.g., "san francisco" instead of "San Francisco") or an incorrect ZIP for the city/state. <br> 3. Click Continue / Save to submit the address form. <br> 4. Observe a modal appears with headline "Verify Your Address" and body text indicating a close match was found. <br> 5. Verify two address cards are shown side by side: "As entered" (left) and "Suggested" (right). <br> 6. Verify the differences between the two addresses are visually highlighted (bold or emphasized text on the corrected portions). <br> 7. Click "Use suggested" (primary CTA button in brand color). <br> 8. Verify the modal closes and the suggested/corrected address is now populated in the address section. <br> 9. Verify checkout proceeds normally. | |
| **Close match — Use as entered** | 1. Trigger a close match modal (same as above — lowercase city or wrong ZIP). <br> 2. Observe the two address cards displayed side by side. <br> 3. Click "Use as entered" (secondary/outlined button). <br> 4. Verify the modal closes and the original entered address (uncorrected) is retained. <br> 5. Verify checkout proceeds normally with the original address. | |
| **Close match — Corrections displayed correctly** | 1. Enter an address with multiple correctable issues: all-lowercase street and city, missing street suffix (e.g., "123 main" instead of "123 Main Street"), and a slightly wrong ZIP. <br> 2. Submit the form. <br> 3. In the close match modal, verify the "Suggested" card shows: proper casing on city and street, standardized street suffix added, corrected ZIP code. <br> 4. Verify only ONE suggested address is shown (never multiple suggestions). | |

---

## User Scenarios: Not Found Modal

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Not found — Use as entered** | 1. Enable `addressVerification` in the Control Panel. <br> 2. Enter a shipping address with a city name that does not match any known city in the simulation dictionary (e.g., "Xhixville"). <br> 3. Click Continue / Save. <br> 4. Observe a modal appears with headline "Verify Your Address" and body: "We were not able to verify your address. You may edit your address or continue with your originally entered address." <br> 5. Verify the entered address is displayed in the modal. <br> 6. Click "Use as entered" (secondary button). <br> 7. Verify the modal closes and the unverified address is accepted. <br> 8. Verify checkout proceeds normally. | |
| **Not found — Edit** | 1. Trigger a not-found modal (same as above — unrecognized city name). <br> 2. Click "Edit" (primary CTA button in brand color). <br> 3. Verify the modal closes and focus returns to the address form. <br> 4. Verify the address fields still contain the previously entered values (not cleared). <br> 5. Correct the city name to a recognized city. <br> 6. Resubmit the form. <br> 7. Verify the address passes verification (silent match) or triggers the appropriate modal if still problematic. | |

---

## User Scenarios: Silent Match (Happy Path)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Valid address — No modal** | 1. Enable `addressVerification` in the Control Panel. <br> 2. Enter a well-formed address with proper casing, a recognized city, and a correct ZIP (e.g., "123 Main Street, San Francisco, CA 94110"). <br> 3. Click Continue / Save. <br> 4. Verify NO modal appears — the address is accepted silently. <br> 5. Verify checkout proceeds to the next step without interruption. | |

---

## User Scenarios: Front-End Validation (Pre-AVS)

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Empty required fields** | 1. Navigate to guest checkout (don't sign in). <br> 2. Leave all address fields empty. <br> 3. Click Continue / Save. <br> 4. Verify inline validation errors appear on required fields (Full Name, Address, City, State, ZIP, Phone). <br> 5. Verify the AVS modal does NOT fire — front-end validation blocks submission before AVS runs. | |
| **Invalid ZIP code — letters** | 1. Enter a complete address but type "ABCDE" in the ZIP field. <br> 2. Click Continue / Save. <br> 3. Verify an inline error appears on the ZIP field indicating the format is invalid. <br> 4. Verify AVS does NOT fire. | |
| **Invalid ZIP code — wrong length** | 1. Enter a complete address but type "123" (3 digits) in the ZIP field. <br> 2. Click Continue / Save. <br> 3. Verify an inline error appears on the ZIP field. <br> 4. Correct the ZIP to 5 digits (e.g., "94110"). <br> 5. Resubmit and verify AVS now runs (no inline error, modal may or may not appear depending on address content). | |
| **Valid ZIP+4 format** | 1. Enter a complete address with a 9-digit ZIP+4 code (e.g., "94110-1234"). <br> 2. Click Continue / Save. <br> 3. Verify the ZIP is accepted — no inline validation error for the ZIP field. <br> 4. Verify AVS runs normally. | |
| **Invalid phone number — too short** | 1. Enter a complete address but type "555" in the phone field. <br> 2. Click Continue / Save. <br> 3. Verify an inline error appears on the phone field indicating a 10-digit number is required. <br> 4. Verify AVS does NOT fire. | |
| **Apt/Suite field is optional** | 1. Enter a complete address with all required fields filled but leave "Apt, Suite, Building" empty. <br> 2. Click Continue / Save. <br> 3. Verify no validation error appears for the Apt field. <br> 4. Verify the form submits and AVS runs normally. | |

---

## User Scenarios: Patina Progressive Validation vs Today Simultaneous Errors

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Today — All errors shown simultaneously** | 1. Set styling mode to "Today" in the Control Panel. <br> 2. Navigate to guest checkout. <br> 3. Leave multiple required fields empty (Name, City, ZIP, Phone). <br> 4. Click Continue / Save. <br> 5. Verify ALL invalid fields are highlighted simultaneously with red borders, red error text above each field, and pink/red background tints. <br> 6. Verify error messages use direct copy (e.g., "Please enter your Full Name", "Please enter a valid ZIP code"). | |
| **Patina — Progressive validation (one at a time)** | 1. Set styling mode to "Patina" in the Control Panel. <br> 2. Navigate to guest checkout. <br> 3. Leave multiple required fields empty. <br> 4. Click Continue / Save. <br> 5. Verify only the FIRST invalid field is highlighted with a warm amber border (not red). <br> 6. Verify the page scrolls to and focuses the first invalid field. <br> 7. Verify the error copy is conversational (e.g., "We need your full name to continue."). <br> 8. Fill in the first field correctly. <br> 9. Click Continue / Save again. <br> 10. Verify the NEXT invalid field is now highlighted — progressive disclosure, not a wall of errors. <br> 11. Repeat until all fields are valid. | |


---

## User Scenarios: Styling Modes

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Today — Close match modal** | 1. Set styling mode to "Today". <br> 2. Trigger a close match modal. <br> 3. Verify the modal renders with flat styling: no rounded corners, no shadows, no decorative elements. <br> 4. Verify "Use suggested" button uses brand CTA color. <br> 5. Verify "Use as entered" uses secondary/outlined style. | |
| **Patina — Close match modal** | 1. Set styling mode to "Patina". <br> 2. Trigger a close match modal. <br> 3. Verify the modal renders with Patina conventions: warm tones, sharp edges (no rounded corners), polished and spacious layout. <br> 4. Verify the brand CTA color is used for "Use suggested". | |
| **Dark mode — Close match modal (Patina only)** | 1. Set styling mode to "Patina" and enable dark mode. <br> 2. Trigger a close match modal. <br> 3. Verify the modal renders with the dark palette: dark background, warm text colors. <br> 4. Verify all text passes WCAG AA contrast (4.5:1 minimum). <br> 5. Verify the address card differences are still clearly visible in dark mode. | |
| **Dark mode — Not found modal (Patina only)** | 1. Set styling mode to "Patina" and enable dark mode. <br> 2. Trigger a not-found modal. <br> 3. Verify dark palette rendering, contrast compliance, and readability. | |

---

## User Scenarios: Integration Points

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Guest checkout — inline address form** | 1. Navigate to checkout without signing in. <br> 2. Fill in the inline address form. <br> 3. Submit and verify AVS fires (close match, not found, or silent pass depending on the address entered). <br> 4. Verify the modal integrates correctly with the inline form layout. | |
| **Signed-in — address book selection** | 1. Sign in with any persona (e.g., `sarah.mitchell@example.com`). <br> 2. Navigate to checkout. <br> 3. Select an address from the address book and submit. <br> 4. Verify AVS fires on the selected address (re-verified on every submission). <br> 5. Verify the modal works correctly when the address source is the address book (not manually entered). | |
| **Furniture checkout — address section** | 1. Set styling mode to "Patina". <br> 2. Load a cart with White Glove delivery items (triggers furniture checkout routing). <br> 3. Enter or select an address in the furniture checkout. <br> 4. Verify AVS fires and the modal renders correctly within the furniture checkout layout. | |
| **Billing address** | 1. During checkout, enter a billing address that differs from the shipping address. <br> 2. Submit the billing address. <br> 3. Verify AVS fires on the billing address (same modal behavior as shipping). | |

---

## User Scenarios: Escape Key and Dismiss Behavior

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **Escape key dismisses modal** | 1. Trigger a close match or not-found modal. <br> 2. Press the Escape key. <br> 3. Verify the modal closes. <br> 4. Verify the address form retains its values (not cleared). <br> 5. Verify behavior is equivalent to clicking "Use as entered" (close match) or "Edit" (not found). | |
| **Backdrop click behavior** | 1. Trigger a close match or not-found modal. <br> 2. Click outside the modal (on the backdrop overlay). <br> 3. Verify the modal's dismiss behavior is consistent with other modals in the app (either closes or stays open, depending on modal convention). | |

---

## User Scenarios: Toggle Off

| Use Case | Steps / Notes | Notes / Screenshot |
|----------|---------------|--------------------|
| **AVS toggle disabled** | 1. Open the Control Panel. <br> 2. Set `addressVerification` to OFF (disabled). <br> 3. Enter an address that would normally trigger a close match (e.g., all-lowercase city). <br> 4. Click Continue / Save. <br> 5. Verify NO AVS modal appears — the address is accepted as-is. <br> 6. Verify checkout proceeds normally. <br> 7. Verify front-end validation (empty fields, bad ZIP) still fires even with AVS off — these are separate from AVS. | |
