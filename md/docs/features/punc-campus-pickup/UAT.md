# PUNC (Pick Up Near Campus) — UAT Test Cases

## Prerequisites
- Brand: Pottery Barn Teen
- Setting: puncEnabled = true (default)

---

## TC-1: PUNC Banner — Not Signed In
1. Switch to PBT brand
2. Ensure not signed in
3. Open cart page with items
4. **Expected**: PUNC sign-up banner appears instead of standard SignInBanner
5. **Expected**: Banner shows GraduationCap icon + "SIGN UP TO PICK UP NEAR CAMPUS"
6. **Expected**: Three bullet points about campus pickup benefits

## TC-2: PUNC Banner — Sign-In Flow
1. From TC-1, click the PUNC banner
2. **Expected**: Sign-in modal opens
3. Complete sign-in
4. **Expected**: PUNC flyout opens after successful authentication

## TC-3: PUNC Flyout — College Search
1. Open the PUNC flyout (signed in)
2. Type "Stan" in the college search
3. **Expected**: Typeahead shows "Stanford University" (and any other matches)
4. Select Stanford University
5. **Expected**: Advances to Step 2 (store selection)

## TC-4: PUNC Flyout — Store Selection
1. From TC-3 with Stanford selected
2. **Expected**: Nearby WSI stores shown sorted by distance
3. **Expected**: Radius filter available (10/25/50 miles)
4. Change radius to 50 miles
5. **Expected**: More stores appear
6. Click "Free Campus Pickup" on a store
7. **Expected**: Advances to Step 3 (pickup date)

## TC-5: PUNC Flyout — Date Selection
1. From TC-4 with store selected
2. **Expected**: Calendar shows next 3 months
3. **Expected**: Dates within 3 days are disabled
4. Select a valid date
5. Click "Submit & Start Shopping"
6. **Expected**: Flyout closes, item shows PUNC delivery group

## TC-6: PUNC Delivery Group
1. After completing TC-5
2. **Expected**: Item appears under "Pick Up Near Campus" delivery group
3. **Expected**: GraduationCap icon in group header
4. **Expected**: Group label includes college name and store name

## TC-7: PUNC Delivery Bar
1. View a PUNC item in the cart
2. **Expected**: Shows college name, store name, pickup date
3. **Expected**: "Held in-store for up to 30 days" disclaimer
4. **Expected**: "Change Campus / Store" action link
5. **Expected**: "Switch to Shipping" action link

## TC-8: Switch to Shipping
1. Click "Switch to Shipping" on a PUNC item
2. **Expected**: Item moves to Ship to Home delivery group
3. **Expected**: Standard delivery window shown

## TC-9: PUNC Enrolled Banner
1. Complete campus selection for at least one item
2. **Expected**: Banner changes to enrolled state
3. **Expected**: Shows "You're enrolled in Pick Up Near Campus at [College]"
4. **Expected**: "Ship all eligible items" underlined action link with store info

## TC-10: Non-PBT Brand
1. Switch to any non-PBT brand (e.g., Pottery Barn)
2. **Expected**: No PUNC banner visible
3. **Expected**: Standard SignInBanner shown instead
4. **Expected**: No "Pick Up Near Campus" option on items

## TC-11: puncEnabled = false
1. Switch to PBT brand
2. Set puncEnabled to false in Control Panel
3. **Expected**: Standard SignInBanner shown (no PUNC banner)
4. **Expected**: No PUNC opt-in links on items

## TC-12: Campus Move-In Preset
1. Open Cart Builder > Events section
2. **Expected**: "Campus Move-In" preset visible (PBT only)
3. Load the preset
4. **Expected**: 11 items with punc attribute, 1 eGift card (digital), 1 free swatch
5. **Expected**: PUNC items in "Pick Up Near Campus" group, others in their normal groups

## TC-13: Cart Builder Attribute
1. Open Cart Builder in custom mode
2. Add any item for PBT
3. Open Delivery / Fulfillment section
4. **Expected**: "Pick Up Near Campus" toggle available
5. Enable it
6. **Expected**: Other delivery methods (BOPIS, White Glove, etc.) become disabled (mutual exclusivity)

## TC-14: Checkout PUNC Date Picker
1. Proceed to checkout with PUNC items
2. **Expected**: PUNC items grouped under "Pick Up Near Campus"
3. Click "Choose Campus Pickup Date"
4. **Expected**: Calendar with GraduationCap icon and forest green styling
5. **Expected**: "Adjust Your Campus Pickup Date" header
6. Select a date
7. **Expected**: "Campus pickup scheduled for [date]" confirmation
8. **Expected**: "Items will be held in-store for up to 30 days" disclaimer
