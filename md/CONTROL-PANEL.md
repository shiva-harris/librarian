# CONTROL-PANEL.md — Patina Control Panel Settings Reference

> Created: 2026-03-18 | Last updated: 2026-03-31 | v1.0.8.23

---

> **Feature documentation:** [Requirements](docs/features/patina-control-panel/REQUIREMENTS.md) ·
> [UAT Test Plan](docs/features/patina-control-panel/UAT.md)
>
> This file is the settings reference — every toggle, radio, and slider with its key, default,
> and options. For architecture, design rationale, and test cases, see the feature docs above.

## How to Access

Click the draggable **FAB** in the active brand's color. Short click toggles the panel; press-and-drag repositions it.

**Two modes:**

- **Dev Mode** — 92 settings in page-aware accordion sections, plus design exploration experimental section. Cart settings only show on the cart page, checkout settings only on checkout, and so on.
- **Demo Mode** — Stripped-down panel for stakeholder presentations: scenario cards, a trigger button, and 4 key flyout settings.

The panel styles itself using the active brand's `uiColor` — headers, toggles, and the FAB all match.

---

## Context-Aware Sections

Sections appear only when relevant to the current page.

| Section | Visible On | Description |
|---------|-----------|-------------|
| **Your Cart** | All pages | Cart builder, item count, reset |
| **Patina View Modes** | All pages | Styling mode, device preview, modal display, flyout width |
| **Cart Display** | Cart | Sort order, details style, shipping display, saved items |
| **Cart Features** | Cart | Holiday/Sale mode, donation, promo viz, B2B, consolidation, chat |
| **Checkout Flow** | Checkout | Checkout Options, Paying, Shipping, Addresses — all checkout settings consolidated with sub-dividers |
| **Gifting** | Cart, Checkout | Gift options, registry display, gift card widget, gift giver persona — consolidated from 5 former sections |
| **Furniture Checkout** | Furniture Checkout | Coverage display, measure guides, split payment, financing, rush shipping, chat |
| **Confirmation** | Confirmation | Chat toggle |
| **NLA / XBO Flyout** | Checkout only | Scenarios, trigger, 15 flyout settings |
| **Error Simulation** | Checkout, Furniture Checkout | Server error, card declined, CVV, insufficient funds, session timeout |
| **design exploration** | All pages | 29 experimental styling modes: design mode, terminal design mode, boutique design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, editorial design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, design mode, adventure design mode, design mode, experimental design mode, seasonal design mode, Mother's Day |
| **Dev Tools** | All pages (Ctrl+Shift+D) | Demo/dev mode toggle, screen IDs, analytics, export/import, master card list |

**Dark Mode** is not in the Control Panel. It is toggled exclusively via the keyboard
shortcut **Ctrl+Shift+M** and takes effect in Patina, design mode, and all non-always-dark
design exploration modes. Nine patinas are always dark: experimental design mode, boutique design mode, design mode, design mode, design mode,
design mode, design mode, design mode, experimental design mode.

**design exploration** is a separate section from the main settings. It contains experimental
styling modes that use the design mode components architecture. These are not documented in
the main settings tables -- see `docs/features/design exploration/` for design mode details.

**design exploration Settings:**

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| Image Filter | `skinImageFilter` | `false` | Off / On | Apply CSS filter on product images to match the active design mode aesthetic. |
| Patina Intros | `showSkinIntros` | `true` | Off / On | Show the patina intro popup when an design mode is selected for the first time. |

---

## Your Cart (All Pages)

Actions, not settings. Always visible.

- **Build a Cart** -- Opens the Cart Builder (shown when no cart is loaded)
- **New Cart** -- Opens the Cart Builder to replace the current cart
- **Reset** -- Clears the current cart
- **Item count badge** -- Number of items in the active cart

---

## Patina View Modes (All Pages)

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| Styling Mode | `stylingMode` | `currentDesign` | `currentDesign` / `patina` (+ design exploration: `design mode` / `experimental design mode` / `niceCity`) | Today: production checkout as-is. Patina: flat but warm, polished, spacious. design exploration modes in design exploration section. |
| Device Preview | `devicePreview` | `desktop` | `desktop` / `mobile` / `tablet` | Simulate mobile (375x812) or tablet (768x1024) viewport inside a realistic device frame. |
| PB Link Color | `pbLinkColor` | `current` | `current` / `lilac` | Pottery Barn only: override action link color to lilac-purple. Legal links stay blue. Only visible when Pottery Barn is the active brand. |
| Modal Display | `modalDisplay` | `flyout` | `popup` / `flyout` | Popup shows modals centered on screen. Flyout slides panels in from the right side. |
| Flyout Width | `desktopWidth` | `28` | 25-50 (slider, %) | Width of all flyout panels as percentage of viewport on desktop. |

**Notes:**
- PB Link Color only appears in the panel when Pottery Barn is the active brand.
- Styling Mode also determines copy tone: Today = Functional, Patina = Warm.

---

## Cart Display (Cart Page Only)

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| Sort Order | `cartSortOrder` | `added` | `added` / `delivery` | Item order within delivery groups: Added (chronological) or Delivery (soonest first). |
| Details Style | `detailsStyle` | `current` | `current` / `styled` | Personalization and gift card detail boxes: Standard (plain bordered) or Styled (brand-accented). |
| Shipping Display | `cartShippingDisplay` | `checkout` | `checkout` / `calculated` | How shipping costs display in the cart sidebar: At Checkout (deferred) or Calculated (actual WSI rate). |
| Saved for Later | `savedForLaterDisplay` | `rows` | `rows` / `cards` | How saved-for-later items render on the empty cart page: Rows or Cards (carousel). |

**Notes:**
- Saved for Later only renders when items have been saved — the setting is hidden when the saved list is empty.

---

## Cart Features (Cart Page Only)

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| Holiday Mode | `holidayMode` | `false` | Off / On | Holiday urgency messaging with delivery cutoff deadlines and a hard last-date. |
| > Holiday | `holidayName` | `''` (auto-detect) | Free text | Which holiday the deadline messaging references. Empty = auto-detect from calendar. **Conditional: only visible when Holiday Mode is on.** |
| > Deadline | `holidayDeadline` | `''` (auto-compute) | Free text | The "Order by" deadline date for the banner. Empty = auto-compute from holiday. **Conditional: only visible when Holiday Mode is on.** |
| Sale Mode | `saleMode` | `false` | Off / On | Promotional sale banners and sale-specific delivery messaging. No hard deadline. |
| > Discount | `salePercent` | `40` | 5-75 (slider, step 5) | Controls the "Up to X% Off" number in the sale banner. **Conditional: only visible when Sale Mode is on.** |
| > Event Name | `saleEventName` | `Premiere Event` | Free text | Event name after the percentage in the banner. **Conditional: only visible when Sale Mode is on.** |
| > Promo Code | `salePromoCode` | (empty) | Free text | Optional promo code displayed in the sale banner. **Conditional: only visible when Sale Mode is on.** |
| > Description | `saleDescription` | (empty) | Free text | Custom description below the headline. Auto-generates when empty. **Conditional: only visible when Sale Mode is on.** |
| Donation Widget | `donationWidget` | `false` | Off / On | Charity donation banner with brand-specific charities and selectable donation amounts. |
| > Donation Placement | `donationPlacement` | `center` | `center` / `sidebar` / `checkout` | Where the donation widget appears. **Conditional: only visible when Donation Widget is on.** |
| Promo Viz | `promoViz` | `false` | Off / On | Inline per-item promo awareness: eligible items show the best available promo code (e.g., "Use SAVE20 to save 20%"). When a promo is already applied, shows confirmation instead. |
| B2B Selective Checkout | `b2bSelectiveCheckout` | `false` | Off / On | Per-item checkboxes for B2B users to select which items proceed to checkout. |
| Shipment Consolidation | `shipmentConsolidation` | `false` | Off / On | Delivery groups with overlapping windows offer ship-together or ship-individually choice. |
| Remove Action | `removeAction` | `remove` | `remove` / `saveForLater` | What happens when a user removes a cart item: Remove (delete from cart) or Save for Later (move to saved items). |
| Chat: Cart | `chatCart` | `true` | Off / On | Show the Design Specialist chat widget on the cart page. |

**Notes:**
- Holiday Mode and Sale Mode are mutually exclusive in practice -- enabling both produces
 overlapping banners. Use one at a time.
- Sub-settings (indented with >) are conditional -- they only appear when their parent
 toggle is enabled. They render indented with a left border in the UI.
- B2B Selective Checkout checkboxes only render when a B2B account is active AND the
 setting is on.
- Gift Card Widget and Gift Card Placement moved to the Gifting section.
- Measure Guides moved to the Furniture Checkout section.

---

## Checkout Flow (Checkout Page Only)

All checkout settings in a single section, organized with sub-dividers (Checkout Options, Paying, Shipping, Addresses). Sub-dividers appear as lightweight labels in the panel — visual grouping only, no accordion nesting.

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| **Checkout Options** | | | | |
| A/B Address Book | `abAddressBook` | `false` | Off / On | Replaces inline address carousel with a single default-address card + "Change >" link. Falls back to inline form for guests. |
| Inline for Signed-In | `inlineForSignedIn` | `false` | Off / On | Allow signed-in users to use inline address and payment forms instead of selecting from saved entries. |
| CVN Field | `showCVN` | `false` | Hide / Show | Show the CVN verification input in the payment card section. |
| 3rd-Party Payments | `expressCheckout` | `false` | Off / On | Show Apple Pay and PayPal buttons in the order summary sidebar. |
| Magic Link Sign-In | `magicLink` | `true` | Off / On | Show the "Email me a sign-in link" passwordless option on sign-in screens. |
| Address Verification | `addressVerification` | `true` | Off / On | Simulate AVS on address submit. Shows close-match or not-found modals for problematic addresses. |
| Key Rewards Enrollment | `keyRewardsEnrollment` | `true` | Off / On | Show Key Rewards phone enrollment in the payment section. Hidden for CBCC/Key Rewards Visa users. |
| Memphis DC Pickup | `memphisDcPickup` | `false` | Off / On | Memphis DC pickup option for eligible associates. |
| Chat: Checkout | `chatCheckout` | `false` | Off / On | Show the Design Specialist chat widget on the standard checkout page. |
| **Paying** | | | | |
| Split Tender | `splitPaymentToggle` | `true` | Off / On | Allow splitting payment across 2 cards. When off, the link is hidden. |
| Financing Choice | `financingChoiceToggle` | `true` | Off / On | Show earn-rewards vs interest-free financing choice card for orders $750+. |
| **Shipping** | | | | |
| Rush Shipping | `rushShippingToggle` | `true` | Off / On | Show rush/next-day shipping option. When off, shipping speed section is hidden entirely. |
| CYODD Picker | `cyoddDisplay` | `on` | `on` / `off` | Choose Your Own Delivery Date: perishable food items show an inline calendar for delivery scheduling. |
| Delivery Groups | `deliveryGroupStyle` | `['spacing']` | `spacing` / `border` / `indent` (multi-select) | Toggle visual separation between delivery date groups. Multiple styles can be combined. |
| **Addresses** | | | | |
| Address Entry | `addressEntryMode` | `inline` | `inline` / `autocomplete` | Guest checkout address form: Inline (full form) or Autocomplete (search that expands). |
| Select All on Focus | `selectAllOnFocus` | `true` | Off / On | When on, all text in an address or payment input is selected when the user clicks or tabs into it. Eliminates triple-clicking before re-entry. |
| Use Different Address / Card | `useDifferentAddress` | `true` | Off / On | When on, a "Use a different address" link appears below the filled address form and a "Use a different card" link appears below the card fields. Clears the section for fresh entry. |
| Name Field | `splitName` | `false` | Full Name / Split Name | Full Name = single field (WSI default). Split Name = separate First and Last. |
| Layout | `addressLayout` | `rows` | `rows` / `tiles` | Address book layout: Rows (traditional list) or Tiles (visual card grid). |
| A-Z Index | `showAddressAlphaIndex` | `false` | Hide / Show | Show the A-Z letter bar for quick jumping in long address lists. |
| Last Used | `showLastUsed` | `false` | Hide / Show | Surface recently-shipped-to addresses at the top of the list. |

---

## Gifting (Cart + Checkout)

All gift-related settings consolidated from across the panel, organized with sub-groups: Gift Options, Registry, Gift Giver Persona. Sub-dividers appear as lightweight labels in the panel.

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| **Gift Options** | | | | |
| Gift Options | `giftOptionsDisplay` | `button` | `button` / `card` | How gift options appear on checkout: Button (inline) or Card (dedicated gifting card). |
| Gift Wrap Qty | `giftWrapStyle` | `selector` | `selector` / `segmented` / `dropdown` | How the multi-quantity gift wrap selector is displayed. |
| Gift Card Widget | `giftCardWidget` | `false` | Off / On | Gift card promotion widget in the cart. |
| > Gift Card Placement | `giftCardPlacement` | `center` | `center` / `sidebar` | Where the gift card widget appears. **Conditional: only visible when Gift Card Widget is on.** |
| **Registry** | | | | |
| Registry Display | `registryDisplay` | `off` | `off` / `badge` / `grouped` / `card` | Visual treatment for registry items: Off, Ribbon, Grouped, or Card. |
| Registry Progress | `giftRegistryProgress` | `false` | Off / On | Registry completion progress indicator showing how much of a registry has been fulfilled. |
| **Gift Giver Persona** | | | | |
| Occasion Banner | `giftOccasionBanner` | `false` | Off / On | Occasion-specific gift banner (e.g., Mother's Day, Birthday) on the cart page. |
| Gift Message Prompt | `giftMessagePrompt` | `false` | Off / On | Prompt to add a gift message during checkout. |
| Delivery Reassurance | `giftDeliveryReassurance` | `false` | Off / On | Delivery reassurance messaging for gift orders (e.g., "Arrives before Mother's Day"). |
| Celebration Animation | `giftConfirmationCelebration` | `false` | Off / On | Celebration animation on the order confirmation page for gift orders. |
| Group Gifting | `giftGroupGifting` | `false` | Off / On | Group gifting contribution flow allowing multiple people to contribute to a single gift. |

---

## Furniture Checkout (Furniture Checkout Page Only)

Patina mode + White Glove items. Some settings overlap with standard checkout but appear here for convenience.

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| Coverage Display | `coverageDisplay` | `inline` | `inline` / `modal` | How "What's covered" on protection plans surfaces. Inline expands in-card. Modal opens the Allstate coverage modal. |
| Measure Guides | `measureGuide` | `true` | Off / On | Show "Measure Guide" links on furniture, rug, and chandelier items. |
| Split Tender | `splitPaymentToggle` | `true` | Off / On | Allow splitting payment across 2 cards. |
| Financing Choice | `financingChoiceToggle` | `true` | Off / On | Show earn-rewards vs interest-free financing choice card for orders $750+. |
| Rush Shipping | `rushShippingToggle` | `true` | Off / On | Show rush/next-day shipping option. |
| Chat: Furniture Checkout | `chatFurnitureCheckout` | `true` | Off / On | Show the Design Specialist chat widget on the furniture checkout page. |

---

## Confirmation (Confirmation Pages Only)

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| Chat: Confirmation | `chatConfirmation` | `false` | Off / On | Show the Design Specialist chat widget on order confirmation pages. |
| Concierge Banner | `concierge` | `true` | Off / On | Post-purchase concierge banner on confirmation pages. |

This section appears on both the standard confirmation page and the furniture confirmation page.

---

## NLA / XBO Flyout (Checkout Pages Only)

**Scenario & Trigger Controls** (action buttons, not settings):
- **Scenario Grid** -- NLA, Backorder, Partial, Worst Case
- **Trigger Flyout** -- Starts the demo (requires a loaded scenario)
- **Reset & Try Again** -- Resets for re-triggering

**Flyout Settings:**

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| Flow Mode | `isGroupedMode` | `true` | Grouped / Ungrouped | Grouped presents all NLA items together first, then backorders. Ungrouped shows items one-by-one. Disabled while flyout is running. |
| Carousel Expand | `carouselExpand` | `false` | Off / On | Auto-widen flyout to 50vw on alternative item screens. |
| Suggestion Layout | `suggestionLayout` | `stacked` | `carousel` / `stacked` / `wrap` (Grid) | Carousel: horizontal scroll. Stacked: vertical list. Grid: responsive wrap grid. |
| Card Style | `cardStyle` | `original` | `original` / `border` / `background` / `minimal` | Visual treatment for unavailable item cards. |
| Alert Style | `alertStyle` | `regular` | `regular` / `styled` | Regular: plain text. Styled: pill badge with emoji. |
| CTA Priority | `ctaPriority` | `current` | `current` / `reversed` | Current keeps original button order. Reversed promotes the fastest-exit action. |
| Back Button | `showBackButton` | `false` | Hide / Show | Show adds a Back button to navigate to previous screens. |
| Back Shape | `backButtonShape` | `circle` | `circle` / `pill` | Circle: chevron icon only. Pill: wider button with text label. |
| Backorder Tone | `backorderTone` | `positive` | `positive` / `standard` | Positive: "revised delivery estimate". Standard: "backordered". |
| Partial Alert | `partialAlertStyle` | `banner` | `banner` / `callout` / `inline` | How the limited-quantity message appears on partial-availability items. |
| Selection Mode | `selectionMode` | `replace` | `replace` / `checkmark` | Replace: each card has a Select button. Checkmark: tap card to select, then confirm. |
| Carousel Overflow | `carouselOverflow` | `arrows` | `arrows` / `smart` / `wrap` | Arrows: always show navigation arrows. Smart: auto-hide when all fit. Wrap: reflow as grid. |
| Onboarding+ | `onboardingPlus` | `false` | Off / On | Show contextual coach marks inside the flyout explaining each step to the viewer. |
| Onboarding Style | `onboardingStyle` | `classic` | `classic` / `sticky` | Classic: clean white card. Sticky: yellow post-it note with slight tilt. |

**Notes:**
- Back Shape only takes effect when Back Button is set to Show.
- Carousel Expand and Carousel Overflow are most relevant when Suggestion Layout is set to Carousel.
- Onboarding Style only takes effect when Onboarding+ is enabled.
- Flow Mode is disabled while the flyout demo is running -- reset first to change it.
- Settings are organized with sub-dividers (Layout, Interaction, Onboarding) as lightweight labels in the panel.

---

## Error Simulation (Checkout + Furniture Checkout)

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| Server Error (500) | `simulateServerError` | `false` | Off / On | Place Order triggers a 500 crash recovery screen instead of completing the order. |
| Card Declined | `simulateDecline` | `false` | Off / On | Simulate a card declined error on Place Order. Shows payment error banner with recovery actions. |
| CVV Mismatch | `simulateCvvError` | `false` | Off / On | Simulate a CVV/security code mismatch error on Place Order. |
| Insufficient Funds | `simulateInsufficientFunds` | `false` | Off / On | Simulate an insufficient funds error on Place Order. |
| Session Timeout | `simulateSessionTimeout` | `false` | Off / On | Show a session timeout overlay on checkout. Demonstrates expired session recovery. |

---

## Dev Tools (All Pages, Ctrl+Shift+D to Reveal)

Hidden by default. Pinned to the sidebar footer, accessible on any page.

| Setting | Key | Default | Options | Description |
|---------|-----|---------|---------|-------------|
| Demo Mode | `demoMode` | `false` | Off / On | Simplified panel for presentations. Hides most settings, shows scenario cards with descriptions. |
| Screen IDs | `showScreenIds` | `false` | Hide / Show | Show screen ID debug badges on every screen for cross-referencing with docs/reference/SCREEN-IDS.md. |
| Analytics | `showAnalytics` | `false` | Off / On | Simulated digitalData analytics object and event log. Also toggled with Ctrl+Shift+A. |
| Split Screen | `splitScreen` | `false` | Off / On | Side-by-side brand comparison view for comparing two brands simultaneously. |

**Action Buttons** (dev mode only):
- **Export Config** -- Downloads all current settings as a JSON file for sharing or bug reports.
- **Import Config** -- Loads a previously exported JSON config file, restoring brand, settings, and cart.
- **Copy Link** -- Copies the current shareable URL (includes all non-default state) to clipboard.
- **Master Card List** -- Opens the visual catalog of all CartItemRow variations.
- **Replay Intro** -- Replays the cinematic intro overlay.
- **Reset Session** -- Clears all localStorage and reloads with defaults.

---

## Keyboard Shortcuts

All shortcuts use **Ctrl+Shift** (Windows/Linux) or **Ctrl+Shift** (Mac).

| Shortcut | Action |
|----------|--------|
| Ctrl+Shift+D | Toggle Dev Tools section visibility |
| Ctrl+Shift+E | Toggle NLA Controls panel (Demo Mode only) |
| Ctrl+Shift+M | Toggle Dark Mode (Patina styling only) |
| Ctrl+Shift+A | Toggle Analytics Panel |
| Ctrl+Shift+P | Pineapple Explosion (easter egg) |
| Ctrl+Shift+L | Reticulating Splines (easter egg) |

---

## Demo Mode

Simplified interface for presentations. Active on the **checkout page** only — other pages show just the always-visible sections plus Dev Tools.

**What you get:**
1. **Start Here** button -- Opens the onboarding walkthrough
2. **Begin** button -- Triggers the flyout demo (requires a loaded scenario)
3. **Scenario cards** -- Vertical list with emoji, label, and plain-English description
4. **4 Key Settings** -- Backorder Copy, CTA Priority, Selection Mode, Back Button
5. **Hidden NLA Controls** (Ctrl+Shift+E) -- 6 additional flyout settings for live A/B comparisons
