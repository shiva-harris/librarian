# Glossary — What People Mean When They Say...


> Created: 2026-03-10 | Last updated: 2026-04-05 | v1.0.8.66

> The checkout world runs on acronyms and tribal vocabulary. This is the cheat sheet.
> If you hear a term in a meeting and don't know what it means, it's probably here.
> For the actual rules behind these terms, see [BUSINESS-RULES.md](BUSINESS-RULES.md).

![Shopping cart with delivery groups, item details, and order summary — many glossary terms in action](../screenshots/cart-filled-pottery-barn.png)

---

## Inventory & Availability

| Term | What it means |
|------|---------------|
| **Backorder** | We have a purchase order, but it's going to be a while. Typical backorder is ~45 days; offshore furniture can be 12+ weeks. |
| **COV** | **Customer Order Visibility** — an initiative to give customers real-time order status instead of "your order is being processed" for two weeks. |
| **Inventory Reservation** | When a customer adds something to their cart, we hold it for 20 minutes. After that, it goes back on the shelf. |
| **NLA** | **No Longer Available** — gone, no restock coming, no purchase order. The customer has to remove it or swap for something else. (Not "Not Locally Available" — people get this wrong constantly.) |
| **OOS** | **Out of Stock** — the generic industry term. WSI uses NLA instead because it's more precise about the "no restock" part. |
| **Order Difficulty** | Something went wrong during the normal flow of an order — an item went NLA, hit extreme backorder, or is only partially available. Never the customer's fault. In Patina, ~1 in 100 checkout transitions randomly triggers one of these to simulate the real-world experience. |
| **Partial Availability** | Customer wants 4, we have 2. WSI auto-adjusts to what's available; the rest is not backordered. If they want the other 2, that's a new order. |
| **POS** | **Permanently Out of Stock** — basically NLA by another name, though operationally they're surfaced slightly differently. |
| **SKU** | **Stock Keeping Unit** — the unique product identifier (e.g., `PB-1815254`). |
| **XBO** | **Extreme Backorder** — there's a purchase order, but the earliest delivery is 60+ days past what was originally promised. That threshold is configurable. |

---

## Delivery & Fulfillment

| Term | What it means |
|------|---------------|
| **AODD** | **Accurate Order Delivery Date** — the delivery estimate on the PIP and Cart page. Better than generic "5-10 business days" but not a hard commitment. |
| **BOPIS** | **Buy Online, Pickup In Store** — customer orders online, picks up at a local store. Inventory reserved the moment the order is placed. In Patina, the `StorePickerFlyout` handles store selection. |
| **BOSFS** | **Buy Online, Ship From Store** — the order gets fulfilled from store inventory instead of a DC. Customer never knows. |
| **Campus Pickup** | Informal alias for PUNC (Pick Up Near Campus). See PUNC entry. |
| **CMO** | **Conveyable Mail Order** — small items that fit on a carrier conveyor belt. The simplest, cheapest ship mode. |
| **Corky's** | A drop ship vendor for perishable food items. You'll see this name around CYODD delivery scheduling. |
| **CYODD** | **Choose Your Own Delivery Date** — the inline calendar picker for WS perishable items. Shows available dates filtered by ZIP code and delivery route. |
| **DC** | **Distribution Center** — the warehouses. Bigger brands have more of them, which means faster delivery coverage. |
| **Delivery Consolidation** | Behind-the-scenes: items in the same delivery group shipping within a 14-day window get merged into one shipment. |
| **Shipment Consolidation** | Customer-facing: when 2+ items have delivery dates within 7 days, the customer can choose to wait and receive them together, or get each one as it's ready. `shipmentConsolidation` setting. |
| **Delivery Group** | How items are organized visually — grouped by delivery type (Ship to Home, White Glove, BOPIS, etc.). 9 types, always displayed in the same fixed order. |
| **Delivery Zone** | Where you're shipping determines what you pay. Metro, suburban, rural, remote — mapped from the first 3 digits of the ZIP code. |
| **Digital** | Email delivery for eGift cards. Instant, free, no box involved. |
| **Doorstep** | The carrier drops it at your door. No in-home service, no assembly. Flat rate per order by zone. |
| **DS (Delivery)** | **Drop Ship** — the vendor ships directly to the customer from their own warehouse. Don't confuse this with the Design System (DS) in the Technical section. |
| **ECDD** | **Estimated Customer Delivery Date** — the delivery estimate shown at the payment step. This is the most accurate promise we make. |
| **FN** | **Furniture** — the shipment mode for large items that travel on WSI's own furniture delivery trucks. Basically the code name for White Glove service. |
| **Free Swatch** | A complimentary fabric or material sample. $0, free delivery, no purchase required. |
| **Neesvigs** | Another drop ship vendor for perishable food items. Shows up in CYODD delivery scheduling alongside Corky's. |
| **Perishable** | Temperature-sensitive food delivery — a Williams Sonoma specialty. These items get their own CYODD calendar. |
| **PO** | **Purchase Order** — an internal order to replenish inventory. The key distinction: if there's a PO, it's a backorder. No PO? It's NLA. |
| **PUNC** | **Pick Up Near Campus** — PBT-exclusive campus pickup. Students ship dorm items to a WSI store near their college. Requires sign-in, college search via typeahead, store selection by proximity, and a pickup date (3-90 days). Items held for 30 days. Uses `PuncPickerFlyout` and extends the CYODD calendar. |
| **Quick Ship** | Upholstered items where the frame and materials are in stock, so they can be manufactured and shipped faster than typical made-to-order. Still custom-built, just quicker. |
| **SFS** | **Ship From Store** — a store fulfills the order instead of a DC. Completely invisible to the customer. |
| **Ship to Home** | Standard parcel shipping via UPS/FedEx. Cost based on order-total tiers (see BUSINESS-RULES.md for the rate table). |
| **Ship to Store** | The order ships to a retail store for free pickup. Not the same as BOPIS — this one involves actual shipping. |
| **SS** | **Separate Ship** — too big for a conveyor belt but still shippable by parcel carrier. Think rugs. Weight and girth restrictions apply. |
| **White Glove (WG)** | The premium experience: in-home delivery, assembly, placement, packaging removal. Flat rate per order by zone. The delivery team calls the customer to schedule after the item reaches the local hub. |

---

## Pricing & Promotions

| Term | What it means |
|------|---------------|
| **Clearance** | The deep-discount endgame. Prices always end in $.97 (e.g., $149.97) — that's how you know it's clearance, not a regular sale. Final sale, no returns. Mutually exclusive with sale/outlet. |
| **Effective Unit Price** | The price we actually use for calculations. If the item is on sale, it's the sale price. Otherwise, regular price. Promo codes don't touch this number — they're applied separately at the order level. |
| **Holiday Mode** | A Patina setting that activates seasonal banners and shipping deadline urgency copy. |
| **Promo Code** | A discount code the customer types in at checkout. One per order (customer-entered), but system-applied promos can stack on top. |
| **Protection Plan** | Allstate warranty coverage for eligible items. Priced at ~11% of the effective unit price, rounded to the nearest dollar. |
| **Regular Price** (`regularPrice`) | The full sticker price. When an item goes on sale, this becomes the strikethrough number. |
| **Sale Mode** | A Patina setting that activates sitewide promotional banners. Individual items can also carry their own `onSale` attribute. |
| **Selling Price** (`sellingPrice`) | What the customer actually pays — regular price minus any item-level discount (sale, clearance, outlet). Promo codes are separate and don't change this. When nothing is discounted, selling price = regular price. |
| **SPIFF** | Products at a special or closeout price — deep discounts on end-of-line inventory. You'll hear this in merchandising conversations. |
| **Surcharge** | An extra per-item fee for things like oversize shipping or remote delivery. Stacks on top of the group shipping rate. |

---

## Payment & Loyalty

| Term | What it means |
|------|---------------|
| **Affirm** | Buy Now, Pay Later. The customer applies within a modal on the checkout page (no redirect). Available across all brands, still rolling out for RJ and Dormify. |
| **BORA** | **Bill On Receipt Acknowledgement** — customers are charged when the order ships, not when they click Place Order. An auth hold is placed at order time and renewed for long-lead items. |
| **CBCC** | **Co-Branded Credit Card** — the Key Rewards Visa. Works everywhere (not just WSI stores). If you have this card, you're Gold tier, period. The future of WSI payment. |
| **EPS** | **Enterprise Payment Service** — WSI's centralized payment processing system. |
| **Express Checkout** | Apple Pay, PayPal, and Affirm buttons. Skips the form-filling for signed-in customers. |
| **Gold / Silver Tier** | Key Rewards levels. Gold earns 5% back (requires Key Rewards Visa), Silver earns 2% (just needs a phone number). Non-members earn 0%. |
| **Key Rewards** | The WSI loyalty program. Same name across all brands. US only. Earned in dollars, not points — issued as $10 certificates. |
| **Key Rewards Enrollment** | The most effortless enrollment you'll ever see. Non-members get a pre-checked checkbox at checkout with their billing phone pre-populated. Hit Place Order, you're enrolled. 99.5% of all Key Rewards enrollments happen through this one touchpoint. `keyRewardsEnrollment` setting. |
| **Key Rewards Visa** | The co-branded credit card. Having this card = Gold membership automatically. 5% earn rate. Triggers system-applied free shipping at WS. See CBCC. |
| **PLCC** | **Private Label Credit Card** — the old store-branded cards (WS, PB, WE). Being phased out in favor of the CBCC/Key Rewards Visa. |
| **Split Tender** | Paying with two credit cards on one order. Customer specifies how much goes on the second card; the first card covers the rest. If either card is a CBCC, the whole order gets Gold benefits. Mutually exclusive with financing. |
| **Financing** | 0% APR for 12 months on orders $750+ using the Key Rewards Visa. The catch: you forfeit all rewards earnings on that order. Can't be combined with split payment. |

---

## Product & Merchandising

| Term | What it means |
|------|---------------|
| **AITC** | **Also In This Collection** — the merchandising module on a PIP that shows other items in the same style collection. |
| **Attribute** | Any property you can toggle on an item in the Cart Builder — color, size, qty, sale, warranty, gift wrap, monogram, delivery preference, etc. |
| **Donation** | A charitable contribution added as a cart line item. Each brand has its own charity partner (PB = Habitat for Humanity, WS = No Kid Hungry, etc.). |
| **Dream PIP** | The rich version of a PIP — sticky nav, extra carousels, selling points, full-width content blocks. Brand-configurable. |
| **eGift Card** | Digital gift card delivered by email. Instant, no shipping. $25 min, $500 max. |
| **Flags** | On/off badges at the SKU level — "Eco-Friendly", "New Colors", "Limited Time", "Handmade", etc. Displayed as text labels or icons. |
| **Gift Indicator** | The "This is a Gift" checkbox on each item. Checking it enables gift messaging and disables the protection plan for that item. |
| **Group** | Technical WCM term for a PIP. A "simple group" is one product with variations (colors/sizes). A "complex group" is multiple products on one page (the Multi-Buy template). |
| **Item Type** | One of 40 product categories: furniture, lighting, bedding, kitchen, decor, personalized items, gift cards, donations, etc. Each type carries its own delivery eligibility, pricing rules, and display treatment. |
| **Personalization** | Monogramming or embroidery on eligible items. Patina has a 3-step editor modal: pick a design, enter text + choose a thread color, review. $17 surcharge, adds 3-5 days to delivery. |
| **Physical Gift Card** | A gift card that ships as a real product. Fixed denominations ($25-$500). Ship-to-home and BOPIS eligible. |
| **PIP** | **Product Information Page** — what WSI calls the PDP. If someone says "PDP" in a WSI meeting, they mean PIP. |
| **PZ / MonoPZ** | Shorthand for personalization (full name/text) and monogramming (initials). You'll hear these in merchandising conversations. |
| **Quick Look** | The mini-PIP overlay that pops up from category pages. Simple products are buyable right from the overlay; complex ones get a "View More Details" link. |
| **RAC** | **Rich Add to Cart** — the overlay confirmation that appears after adding to cart from the PIP. Can show product recommendations ("goes great with..."). |
| **RAR** | **Rich Add to Registry** — like RAC but for adding to a gift registry. Requires sign-in and an active registry. |
| **SFL** | **Save for Later** — moves an item out of the active cart into a saved list. Not counted in cart totals. |
| **Subset** | A single product on a PIP with its variations, quantity picker, and fulfillment options. Simple PIPs have one subset; Multi-Buy PIPs have multiple. |
| **Variant** | A specific color/size/finish of a product. Currently each variant is its own SKU (the Product Configurator will change this). |
| **YMAL / YMAN** | **You May Also Like / You May Also Need** — recommendation modules. WSI uses a mix of in-house algorithm and merchant-curated picks. |

---

## Flyout System

| Term | What it means |
|------|---------------|
| **Alternatives** | The replacement products we suggest when an item isn't available. Displayed as a carousel, stacked list, or grid — configurable in the Control Panel. |
| **Flyout** | The side panel that slides in when inventory problems need resolving. Walks the customer through each problem item one at a time. |
| **Group Summary** | The first screen the flyout shows — all the affected items at a glance before diving into individual resolution. |
| **Item Detail** | The per-item screen where the customer sees what happened and gets alternatives to choose from. |
| **Keep & Wait** | "I'll wait." The customer accepts a backordered item and its delayed delivery window. |
| **Remove** | "Forget it." Delete the unavailable item from the cart. |
| **Reserve Partial** | "I'll take what you have." Accept the reduced quantity that's actually in stock. |
| **Scenario** | A pre-built cart that demonstrates a specific inventory problem. Five of them: NLA, Backorder, Partial, Worst Case (all three at once), and BOPIS Order. |
| **Swap** | "Give me something else." Replace the unavailable item with one of the suggested alternatives. |

---

## Gift Giver Persona (Gifting Section)

| Term | What it means |
|------|---------------|
| **Concierge Resolution** | The Patina-mode variant of inventory resolution. Uses warm, personal-shopper language ("This one got away") instead of the standard clinical flyout ("No longer available"). Same business logic, different presentation. |
| **ConciergePanel** | The React component that replaces the standard Flyout shell in Patina mode. Shares `useFlyoutState` and `useFlyoutLogic` hooks — presentation-layer replacement only. |
| **Gift Giver** | A person shopping from someone else's registry. They see occasion-aware banners, personalized progress messaging, and contextual gift message prompts. Four test personas available. |
| **Multi-Registry Cart** | A cart containing items from more than one registrant's registry. Each registry group gets its own occasion banner and independent progress tracking. |
| **Occasion** | The event type a registry is associated with. Seven types: Wedding, Baby, Housewarming, Birthday, Retirement, Graduation, Anniversary. Each has its own copy flavor and progress message pattern. |
| **Occasion Banner** | The warm, occasion-specific banner that appears above registry items in the cart. Shows the registrant name, occasion type, and contextual copy (e.g., "Shopping for Nadia & Graham's wedding"). Patina mode only. |
| **Progress Message** | Per-registry text showing how many items from the registry are in the cart vs total items. Example: "3 of 24 items closer to their new home." |
| **Registrant** | The person who created the registry. Sixteen named personas with occasions, total item counts, and fulfillment progress. Used for demo and testing. When shopping the registry for themselves at the completion discount rate (distinct from a gift buyer), the registrant must be signed in. In Patina demos, Nadia Graham (`nadia.graham@example.com`) is the registrant persona for the registry completion flow — the only registrant who is also a sign-in persona. |
| **Registry Completion Discount** | After an event passes, registrants can buy remaining unfulfilled items at 15% off within a 180-day eligibility window. Built as of v1.0.8.48. Requires the registrant to be signed in. The 15% discount is uniform across all registry brands; certain categories (lighting, electrics, perishables, clearance, gift cards) are excluded. See §40 in BUSINESS-RULES.md. |
| **completionWindowEnd** | ISO date string on completion registry items indicating when the 15% discount window closes. Passed from CartPage to SignInBanner to drive the completion-aware greeting. After 30 days past this date, the SignInBanner reverts to the standard signed-in greeting. |
| **60-day backorder gate** | Backorder availability status is only surfaced in the cart (CartItemRow amber ◷ row and RegistryCompletionBanner backorder rows) when the item's restock date is 60 or more days from today. Items restocking sooner display as available. Also called "XBO threshold for completion." |

---

## WSI Brands & Organization

| Abbr | Brand / Term | What you need to know |
|------|--------------|----------------------|
| **B2B** | Business to Business | Corporate buyers (think Starbucks furnishing lobbies, Hilton ordering for rooms) and trade professionals (interior designers, chefs). They get tiered discounts and dedicated customer care, but they can't buy protection plans. |
| **B2B Selective Checkout** | Per-item checkout for B2B | B2B users can check/uncheck which cart items go to checkout — unchecked items stay in the cart for future orders. `b2bSelectiveCheckout` setting. |
| **Concept Code** | Two-letter brand abbreviation | MG, PB, PK, PT, RJ, WE, WS — used in internal systems and SKU prefixes. |
| **Design Crew** | Free design consultation | Virtual, chat, in-home, store, or phone. Offered across brands. |
| **DM** | Dormify | College dorm brand. Data is defined but the brand isn't fully active yet. |
| **DTC** | Direct to Consumer | The online/catalog channel. Counterpart to RTC (stores). |
| **GR** | GreenRow | The sustainable/eco-conscious brand. |
| **MG** | Mark and Graham | Gifts and accessories. Monogramming defaults ON. Core customer is 60+, which is why MG gets fontScale 1.22. |
| **PB** | Pottery Barn | Near-black brand color (`#000000`). Largest product catalog across all brands. |
| **PBK** | Pottery Barn Kids | Children's furniture and decor. Slate blue brand color. |
| **PBT** | Pottery Barn Teen | Teen/dorm furniture and decor. Forest green brand color. |
| **RJ** | Rejuvenation | Lighting, hardware, and furniture. No gift wrap, no holiday-themed content (wrong assortment), but fully participates in company-wide sales. |
| **RTC** | Retail to Consumer | The stores channel. Includes orders placed in-store via the website. Counterpart to DTC. |
| **WE** | West Elm | Modern/design-forward. Dark gray brand color (`#212121`). |
| **WS** | Williams Sonoma | Kitchen/cooking specialty, perishable foods. The brand color is near-black (`#111827`) — the red (`#af1a31`) is only the CTA button color, not the brand color. People get this wrong. |
| **WSI** | Williams-Sonoma Inc. | The parent company. Also used to refer to shared infrastructure and cross-brand systems. |

---

## Systems & Tools

| Term | What it means |
|------|---------------|
| **CCUI** | **Care Center User Interface** — what customer service agents use to look up and manage orders. |
| **CDW** | **Customer Data Warehouse** — where shopping habits, preferences, and transaction data accumulate. Managed by Marketing IT. |
| **ECM** | **eCommerce Content Management** — the Adobe AEM-based system for homepages, banners, and landing pages. Deploys faster than WCM. |
| **MDM** | **Master Data Management** — the centralized repository for SKUs, stores, and pricing data. Being replaced by PIM. |
| **MFE** | **Micro Front End** — Vue.js-based component architecture. This is how the actual sites are built. |
| **OMS / OMSD** | **Order Management System** — the Sterling/IBM platform that manages an order from placement to delivery. |
| **PIM** | **Product Information Management** — the new centralized product source of truth, replacing RMS and MDM. |
| **PriMA** | **Pricing Management Application** — part of PIM. Where regular and promotional pricing gets managed. |
| **WCM** | **Web Content Management** — the Adobe AEM-based system for product pages, merchandising hierarchy, and images. Heavier deployment process than ECM. |
| **WISMO** | **Where Is My Order** — customer-facing order tracking. What customers use when they're wondering why their sofa hasn't arrived. |

---

## Design & Technical

| Term | What it means |
|------|---------------|
| **Today Mode** | Mirrors production checkout styling — no rounded corners, no design mode. `'classic'` is accepted as a legacy alias. |
| **Chat Widget** | Simulated Design Specialist chat FAB and slide-up panel. FAQ knowledge base with 50+ topics via `chatFaq.js`. Per-page toggles (`chatCart`, `chatCheckout`, `chatFurnitureCheckout`, `chatConfirmation`). |
| **Cinematic Intro** | First-visit cinematic keynote overlay (12 slides, ~60s). localStorage-gated so it only plays once. Lazy-loaded via `CinematicIntro.jsx`. |
| **Coach Mark** | Flyout overlay tooltip used during onboarding to highlight UI elements. |
| **Content Transition** | Animated crossfade between UI states (e.g., filled cart ↔ empty cart). Uses `content-fade-out` / `content-fade-in` CSS classes. |
| **CTA** | **Call to Action** — primary action button (e.g., "Place Order", "Continue to Checkout"). |
| **design exploration** | The design mode components framework that makes multi-patina rendering possible. 38 modes total: 29 core patinas, 8 Brand Expression patinas (per-brand styling overrides), and Mother's Day. Four layers: DS tokens, design mode components, copy system, and CSS identity. Named after an artist's workshop — the place where different visual identities are crafted from shared materials. See [design exploration.md](../features/design exploration/design exploration.md). |
| **DS** | **Design System** — `createDS(mode)` returns an object of Tailwind class strings and boolean patina flags. 41 modes: 2 production (Today, Patina) + 39 design exploration patinas (29 core + 8 brand expression + Mother's Day). Patina flags: `DS.isDesignMode`, `DS.isDesignMode`, `DS.isSlab`, etc. |
| **copy resolver()** | Copy lookup function from `src/data/copy system.js`. `copy resolver(DS, key)` returns a patina-specific string or `null` for default fallback. ~200 keys across 38 patinas (30 design exploration + 8 Brand Expression). Every user-facing string in an design mode should go through this function. |
| **5-Zone Layout** | The canonical CartItemRow zone structure for design exploration patinas: (1) product info, (2) actions (QTY + Remove/Save), (3) gift checkbox, (4) delivery bar, (5) utility zone (Measure Guide → Protection Plan → What's Covered). Groups elements by purpose — cart actions vs product tools vs delivery. All 40 design exploration CartItemRow files follow this pattern; production modes are unaffected. |
| **design mode components** | Architectural pattern where a host component (e.g., CartItemRow) checks a DS patina flag and early-returns with a lazy-loaded patina-specific component from `src/layouts/{patina}/`. Each patina has 5 design mode components: CartItemRow, OrderSummary, DeliveryGroup, ProductCarousel, DeliveryDetailCard. |
| **copy tone** | The voice and personality of a patina's user-facing copy. Each design mode has a distinct copy tone that governs every label, heading, button, error message, and description. Examples: design mode = survival/military ("DISCARD", "DISPATCH_CONVOY"), design mode = ultra-sparse ("Remove", "Total", "Terms apply."), boutique design mode = warm/flirtatious ("Toss it, babe", "Got a code?"). copy tone is enforced via `copy resolver()` for shared components and hardcoded in design mode components components. The rule: if a user can read it, it must match the copy tone. |
| **ErrorBoundary** | React class component (`src/components/shared/ErrorBoundary.jsx`, v1.0.8.58) that catches render errors in child component trees. Wraps Flyout, SignInModal, and CartBuilder in App.jsx with context-appropriate fallback UI and retry. |
| **Email Preview** | Simulated confirmation email modal on the order confirmation page. Brand-styled inbox mockup — no real email is sent. |
| **FAB** | **Floating Action Button** — the toggle button that opens/closes the Control Panel sidebar. |
| **HMR** | **Hot Module Replacement** — Vite's live-reload during development. |
| **isCurrentDesign** | DS boolean (`DS.isCurrentDesign`) that is `true` when Today mode is active. Used to conditionally apply flat, shadow-free styling. Counterparts: mode check, `DS.isPatina`. |
| **Measure Guide** | Product-specific measurement checklist flyout for furniture, rugs, and chandeliers (Patina mode only). 10 categories supported. `MeasureGuideFlyout.jsx` with data from `measurementGuides.js`. Gated by `measureGuide` setting. |
| **normalizeItemBase** | Function in `normalizeItem.js` (v1.0.8.64). Shared base layer for item normalization -- detects builder vs scenario item format and maps common fields (name, SKU, image, price, qty, attributes). Page-specific enrichments remain in each consuming component. Used by CartPage, CheckoutPage, ConfirmationPage, FurnitureCheckoutPage. |
| **Mobile Layout** | CSS-first responsive layout system. `MobileLayoutContext.jsx` provides `useMobileLayout()` hook for JS-level mobile awareness. Layout overrides use `@container (max-width: 767px)` queries (v0.9.99.67+) on a container-type element, replacing the earlier `.mobile-layout` CSS descendant selectors and `isMobilePreview` prop-drilling pattern. |
| **PB Lilac** | A Patina-originated link color (`#9B7EB4`) for Pottery Barn action links. Not a production color — chosen because it complements PB's palette. Applied when `pbLinkColor` is set to `'lilac'`. |
| **Screen ID** | Debug badge showing component name and key props. Dev tool only. See [SCREEN-IDS.md](SCREEN-IDS.md) for the full registry. |
| **Share Cart** | Feature for sharing the current cart via a copyable URL (SKU params or unique cart ID) or simulated email send. |
| **Sign-In Gate** | Auth checkpoint at checkout requiring email identification before proceeding. Offers sign-in, account creation, or guest checkout. Separate from the banner sign-in modal. |
| **Site Chrome** | The navigation and footer wrapping the page content (UtilityBar, Masthead, PrimaryNav, CategoryNav, SiteFooter). |
| **Trendy** | 3rd-class design mode. Rounded corners, design mode, hover effects, gradients. Not a production mode. |
| **Vitest** | Unit test runner (v1.0.8.57). 95 tests across 4 files covering pure utility functions: pricing, eligibility, delivery, URL params. Run via `npm run test:unit`. Config at `vitest.config.js`. |
| **WSI Blue** | Shared legal/informational link color (`#11618c`). Used for Terms & Privacy links across all brands. |
| **AVS** | **Address Verification Service** — validates billing/shipping addresses against card issuer records. In Patina, simulated via `addressVerification` setting: close-match addresses trigger a "Did you mean?" correction prompt; unrecognizable addresses show a "not found" modal. |
| **Dark Mode** | Dark color scheme available in Patina, design mode, and all design exploration patinas. Always-on for experimental design mode, boutique design mode, design mode, design mode, design mode, design mode, design mode, design mode, and experimental design mode (9 total). Runtime CSS injection via wrapper classes (`.patina-dark`, `.design mode-dark`, `.experimental design mode`, etc.). Dark palette: canvas `#1a1714`, cards `#242120`, text `#f5f0eb`, muted `#b8a99a`. Toggle: Ctrl+Shift+M or Control Panel. |
| **digitalData** | Simulated analytics data layer object exposed on `window.digitalData`. Built by `buildDigitalData()` in `src/utils/digitalData.js`. Contains page, cart, transaction, and user data mirroring a real analytics implementation. Viewable in the Analytics Panel (`showAnalytics` setting). |
| **Server Error Simulation** | Simulated 500/error states on Place Order. Controlled by `simulateServerError`, `simulateDecline`, `simulateCvvError`, `simulateInsufficientFunds`, and `simulateSessionTimeout` settings. Tests error recovery flows without a backend. |
| **fontScale** | Brand-level text scaling multiplier (e.g., MG = 1.22). Applied at `<html>` root via `document.documentElement.style.fontSize`, causing all rem-based Tailwind classes to scale proportionally. |
| **adaptedBrandColor** | Dark-mode-adapted version of a brand's UI color. Near-black brand colors (PB, WE) are replaced with warm alternatives that remain visible on dark surfaces. Resolved via `getDarkBrandColor()` in `ds.js`, which returns an object with `ui`, `cta`, and `ctaText` keys — feeding `adaptedUiColor` and `adaptedCtaColor` in components. |
| **Rush Shipping** | Order-level next-day delivery option (+$27.50). All-or-nothing eligibility: blocked by White Glove, doorstep, perishable, digital, BOPIS, backorder items. Section hidden when ineligible. |
| **Split Tender** | Paying for a single order with two credit cards. Each card is authorized separately. If either card is a CBCC, the order earns Gold-tier benefits. |
| **Brand Expression** | Eight per-brand design exploration patinas that apply brand-specific styling overrides: PB, WS, WE, PBK, PBT, MG, RJ, GR. Each has design mode components in `src/layouts/` and a matching `createDS()` mode. |
| **Cart Builder** | Full-screen modal overlay for constructing demo carts. Two modes: Quick Start (42 presets across 4 sections) and Custom Cart (per-item attribute control). Primary tool for presenters and QA. |
| **Control Panel** | Sidebar (80+ settings) for live brand/layout/behavior switching. Toggles between Dev Mode (full settings) and Demo Mode (simplified). Opened via FAB button or Ctrl+Shift+C. |
| **demoMode** | Runtime toggle that switches the Control Panel from full dev mode to a simplified presenter-friendly view with scenario cards and 4 key settings. |
| **Device Preview** | Setting (`devicePreview`) that renders the app inside a simulated device frame: mobile (375x812) or tablet (768x1024). Used for responsive testing and stakeholder demos. |
| **generateDeliveryWindow** | Function in `delivery.js` (v1.0.8.61). Generates formatted delivery date windows for all delivery types. Consolidated from inline implementations across CheckoutPage, ConfirmationPage, and CartPage. |
| **groupByDelivery** | Function in `delivery.js` (v1.0.8.63). Groups normalized cart items by delivery type with sort order, store map, consolidation choices, and PUNC state support. Unified options API replaced 2 divergent inline implementations. |
| **Furniture Checkout** | Confidence-first checkout funnel (`FurnitureCheckoutPage.jsx`) that auto-routes when carts contain White Glove items in Patina/design mode/experimental design mode/boutique design mode modes. Wider spacing, rich delivery cards, inline protection plans. |
| **getDarkBrandColor()** | Utility in `ds.js` that returns warm complementary colors for brands on dark surfaces. Returns `{ ui, cta, ctaText }`. Prevents near-black brand colors (PB, WE) from being invisible on dark canvas. |
| **getToneStyle()** | Function in `copy system.js` that returns a tone descriptor object for a patina (font family, text casing, voice rules). Used alongside `copy resolver()` for full tone immersion. |
| **always-dark design mode** | DS flag indicating a patina defaults to dark mode. Nine patinas are always-dark design mode: experimental design mode, boutique design mode, design mode, design mode, design mode, design mode, design mode, design mode, experimental design mode. Drives CSS injection, contrast rules, and layout component palette selection. |
| **advanced design exploration** | Hidden section of the Control Panel (Ctrl+Shift+`) containing 9 pop-culture-homage patinas: experimental design mode, boutique design mode, design mode, design mode, design mode, design mode, adventure design mode, design mode, experimental design mode. Confidential — never appears in the Doc Portal. |
| **Quick Start** | First-choice screen in Cart Builder offering pre-built room/event presets. 42 presets in 4 sections: Quick Builds, Rooms, Unique Rooms, Events. |

---

## Compliance & Operations

| Term | What it means |
|------|---------------|
| **CASS** | **Coding Accuracy Support System** — the USPS standard for postal address validation. What powers the "Did you mean...?" address correction flow. |
| **Guest Checkout** | One-time address and payment entry without creating an account. No address book, no saved cards, no rewards — just get through checkout. |
| **Multi-Ship** | Sending different items in one order to different addresses. Common during holidays ("ship the cookware to Mom, the pillows to my place"). |
| **RMA** | **Return Merchandise Authorization** — the tracking identifier for product returns. |
| **Vertex** | The third-party tax engine. Handles all the complexity of state-by-state tax rules, tax holidays, ZIP+4 rate differences, and category-level exemptions. |

---

*See also: [BUSINESS-RULES.md](BUSINESS-RULES.md) for detailed rules and constraints,
[DEV-GUIDE.md](../engineering/DEV-GUIDE.md) for architecture and component reference,
[USER-GUIDE.md](../../USER-GUIDE.md) for end-user feature guide.*
