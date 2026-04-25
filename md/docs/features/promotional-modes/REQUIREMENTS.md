# Promotional Modes — Requirements


> Created: 2026-03-20 | Last updated: 2026-03-29 | v1.0.7.5

**Feature:** Sale Mode & Holiday Mode (combined)
**Status:** Implemented
**Date:** Mar 20, 2026

---

## Overview

Sale Mode and Holiday Mode are two expressions of the same underlying feature:
promotional urgency messaging with configurable content. Both display banners on
the cart and checkout pages that communicate time-sensitive offers or deadlines.

Currently both modes use hardcoded banner content. This enhancement makes the
content configurable via the Control Panel so presenters can demo realistic sale
scenarios ("40% off Presidents Day Sale" vs "20% Flash Sale") without code changes.

## Current State

### Sale Mode (`saleMode: true`)
- Hardcoded: "Up to 40% Off — Premiere Event"
- Hardcoded: "Save on select regular-priced furniture, bedding, and decor."
- Shows amber-tinted banner with percent icon
- Hidden in Today mode
- No promo code association
- No configurable percentage or event name

### Holiday Mode (`holidayMode: true`)
- Hardcoded: holiday-themed delivery deadline messaging
- Shows per-delivery-group deadline copy ("Order by Dec. 20 for delivery by Christmas")
- Brand-specific exclusions (Rejuvenation excluded)
- No configurable holiday name or deadline dates

## Requirements

### R1: Configurable Sale Banner Content

**R1.1** Add `salePercent` setting (number, default: 40)
- Controls the "Up to X% Off" number in the banner
- Range: 5–75 in increments of 5
- Displayed as a slider or number input in Control Panel

**R1.2** Add `saleEventName` setting (string, default: "Premiere Event")
- Controls the event name after the percentage
- Text input in Control Panel
- Examples: "Premiere Event", "Presidents Day Sale", "Flash Sale",
  "Spring Refresh", "Memorial Day Weekend"

**R1.3** Add `salePromoCode` setting (string, default: empty)
- Optional promo code displayed in the banner
- When set, banner shows: "Use code FREESHIP99 at checkout"
- When empty, no promo code line appears
- The code should auto-apply when entered in the promo field
  (i.e., it's pre-registered in the PROMO_CODES dictionary)

**R1.4** Add `saleDescription` setting (string, default: auto-generated)
- Controls the description line below the headline
- When empty, auto-generates: "Save on select regular-priced [brand-category] items."
- Brand-category adapts: WS = "kitchen and entertaining", PB = "furniture, bedding, and decor",
  WE = "modern furniture and home decor", etc.

**R1.5** Banner headline format: "Up to {salePercent}% Off — {saleEventName}"
- Both variables pull from Control Panel settings

### R2: Configurable Holiday Mode Content

**R2.1** Add `holidayName` setting (string, default: "Christmas")
- Controls which holiday deadline is referenced
- Options or free text: "Christmas", "Valentine's Day", "Mother's Day",
  "Father's Day", "Thanksgiving", "New Year's"

**R2.2** Add `holidayDeadline` setting (string, default: "Dec. 20")
- Controls the "Order by" deadline date
- Free text input (e.g., "Dec. 20", "Feb. 10", "May 8")

**R2.3** Holiday banner format: "Order by {holidayDeadline} for delivery by {holidayName}"
- Both variables pull from Control Panel settings

### R3: Control Panel UI

**R3.1** Sale Mode settings appear in a sub-group below the Sale Mode toggle
- Only visible when `saleMode` is enabled
- Collapse/hide when Sale Mode is off
- Settings: salePercent (slider), saleEventName (text), salePromoCode (text),
  saleDescription (text)

**R3.2** Holiday Mode settings appear in a sub-group below the Holiday Mode toggle
- Only visible when `holidayMode` is enabled
- Settings: holidayName (text or dropdown), holidayDeadline (text)

### R4: Banner Styling

**R4.1** Sale banner adapts to all 3 styling modes:
- Today: flat, minimal, no decorative elements
- 
- Patina: warm tones, sharp edges, brand-tinted, elegant

**R4.2** Sale banner adapts to dark mode (Patina only):
- Dark warm background, WCAG-compliant text contrast
- Amber accents remain visible

**R4.3** Holiday banner follows same mode/dark-mode rules

### R5: Integration

**R5.1** When `salePromoCode` is set and matches a code in the PROMO_CODES
dictionary, the banner displays a "Use code {code}" callout

**R5.2** Sale and Holiday modes can be active simultaneously
- Sale banner appears above the items
- Holiday deadline appears in the delivery group headers

**R5.3** Both modes work on cart page, standard checkout, and furniture checkout

### R6: Cart Builder Presets

**R6.1** The "Sale Event" Quick Start preset should set `salePercent`,
`saleEventName`, and `salePromoCode` to realistic demo values

**R6.2** The "Holiday Rush" Quick Start preset should set `holidayName`
and `holidayDeadline` to realistic demo values

---

## Settings Summary

| Key | Type | Default | Section |
|-----|------|---------|---------|
| `saleMode` | boolean | false | Cart Features (existing) |
| `salePercent` | number | 40 | Cart Features (new, conditional) |
| `saleEventName` | string | "Premiere Event" | Cart Features (new, conditional) |
| `salePromoCode` | string | "" | Cart Features (new, conditional) |
| `saleDescription` | string | "" | Cart Features (new, conditional) |
| `holidayMode` | boolean | false | Cart Features (existing) |
| `holidayName` | string | "Christmas" | Cart Features (new, conditional) |
| `holidayDeadline` | string | "Dec. 20" | Cart Features (new, conditional) |
