# Cart Builder Guide


> Created: 2026-03-13 | Last updated: 2026-04-04 | v1.0.8.52

---

## What It Does

Load a preset cart in one click, or build one item by item. 59 presets (rooms, events, registries), 51 item types, ~16,000 real product images across all 9 brands. Switch brands and the same preset pulls different products from that brand's catalog.

---

## Opening It

- **Sidebar:** Click **Build Cart** in the Control Panel
- **Empty cart page:** Click **Build a Cart**

Two modes:

| Option | Best For |
|--------|----------|
| **Quick Start** | Loading a preset cart in one click — rooms, registries, events |
| **Custom Cart** | Building item by item with full control over every detail |

![Cart Builder choice screen showing Quick Start and Custom Cart options](docs/screenshots/cart-builder-choice.png)

---

## Quick Start Mode

59 presets in 4 sections. Click to load, click again to remove. Combine them freely — Living Room + Main Bedroom + Dining Room makes a multi-room order.

Right panel shows a live preview. Click **Load Shopping Cart** when ready.

![Quick Start preset grid showing room, event, and quick build presets](docs/screenshots/cart-builder-quickstart.png)

![Animated walkthrough showing the cart builder flow from preset selection to loaded cart](docs/screenshots/animated/flow-cart-builder.gif)

*Cart builder in action — select presets, preview items, and load the shopping cart.*

### Quick Carts

| Preset | What It Loads | Notes |
|--------|---------------|-------|
| **Quick Cart** | 3-8 random items | Totally random types, quantities, and attributes. Different every time. Great for quick testing. |
| **Gift Registry** | 5-8 curated items | Varies by brand: baby items at PBK, kitchen at WS, dorm at PBT/Dormify, home goods elsewhere. Adds a registry badge with a random registrant name. Always under $1,000 total. |
| **Furniture Only** | 6 items | One of each: sofa, dining table, bed frame, dresser, accent chair, and bookcase. Tries to pull from the same collection line for a coordinated look. Checking out routes to the standalone Furniture Checkout at `/patina/furniture/` with a confidence-first layout. |
| **Gift Card + Gift** | 3-5 items | A physical gift card plus curated gifts. Youth-themed at PBK/PBT, home-themed at PB/WE/WS, occasion-themed at Mark and Graham. Includes a gift message. |
| **eGift Card + Gift** | 3-4 items | A digital gift card plus gift items. Same brand-aware theming as the physical version but with a delivery date for the eGift. |
| **Sale Event** | 5-8 items (random selection) | Mix of sale and regular-price items. Automatically turns on Sale Mode so you see strikethrough pricing and sale banners. About 60% of items get a 20-35% discount. |
| **Holiday Event** | 4-7 items | Dynamically themed to the next upcoming US holiday — could be Easter, 4th of July, Thanksgiving, Christmas, etc. Automatically turns on Holiday Mode. Different product mix per holiday. |
| **Perishable Order** | 5 items | Williams-Sonoma only. Three perishable food items plus two regular items. Triggers the Choose Your Own Delivery Date (CYODD) calendar picker at checkout. |
| **BOPIS Order** | 3-6 items | Buy Online, Pick Up In Store. Hand-curated items per brand with realistic names and pricing. All items are flagged for in-store pickup. Available at PB, WS, WE, PBK, PBT, and Rejuvenation. |
| **Under $500** | 5 items | Budget-friendly essentials — pillow, candle, frame, throw, and bath towel set. All under $500 combined. |
| **Gift Basket** | 5 items | A thoughtful mix of home gifts — candle, throw, vase, frame, and bath towel set. Perfect for any occasion. |
| **Free Swatches** | 5 items | Swatch-only checkout — five free fabric swatches, no payment required, address only. PB, WE, PBK, PBT, and Rejuvenation only. |

### Rooms

Furniture, lighting, textiles, and accents for each room.

| Preset | Items | What's Included |
|--------|-------|-----------------|
| **Living Room** | 13 | Sofa, accent chair, rug, 2 lamps, bookcase, 3 pillows, throw, vase, frame, candle |
| **Main Bedroom** | 11 | Bed frame, dresser, 2 lamps, rug, 3 pillows, throw, frame, candle |
| **Dining Room** | 8 | Dining table, chandelier, dinnerware, glassware, 2 candles, vase, rug |
| **Cozy Kitchen** | 6 | Dinnerware, glassware, 2 candles, vase, rug |
| **Bathroom** | 6 | 2 towel sets, rug, candle, vase, frame |
| **Home Office** | 8 | Desk, desk chair, bookcase, file cabinet, 2 lamps, rug, frame |
| **Guest Bedroom** | 9 | Bed frame, 2 lamps, rug, 2 pillows, throw, candle, frame |
| **Study** | 9 | Desk, 2 bookcases, 2 lamps, rug, 2 frames, candle |
| **Den / Media Room** | 10 | Sofa, 2 lamps, bookcase, rug, 3 pillows, throw, candle |
| **Semi-Pro Kitchen** | 8 | Cookware, knife set, cutting board, stand mixer, dinnerware, glassware, candle, perishable food. WS only. |
| **Kitchen Appliances** | 7 | Stand mixer, blender, espresso machine, food processor, cookware, knife set, cutting board. WS only. |

### Unique Rooms

Age-specific and specialized setups for kids' and family brands.

| Preset | Items | What's Included | Brands |
|--------|-------|-----------------|--------|
| **Nursery** | 9 | Crib (bed frame), lamp, rug, 2 pillows, throw, frame, candle, personalized blanket | PB, PBK, WE, GR |
| **Child Bedroom** | 9 | Bed, lamp, bookcase, rug, 2 pillows, throw, frame, personalized blanket | PB, PBK, WE, GR |
| **Tween Room** | 11 | Bed, 2 lamps, rug, 3 monogrammed pillows, monogrammed throw, 2 frames, candle, vase | PBK, PBT |
| **Teen Bedroom** | 9 | Bed, lamp, bookcase, rug, 2 monogrammed pillows, monogrammed throw, frame, personalized backpack | PBT, PBK, Dormify |
| **Studio Apartment** | 10 | Bed, sofa, 2 lamps, rug, 2 pillows, throw, dinnerware, towel set, candle | PB, WS, WE, RJ, GR, DM |

### Events

| Preset | Items | What's Included | Brands |
|--------|-------|-----------------|--------|
| **New House** | 63 | The big one — furnishes an entire house: living room, dining room, kitchen, main bedroom, guest bedroom, kid's room, home office, 2 bathrooms, and outdoor patio. | PB, WS, WE, RJ, GR |
| **Dorm Room** | 12 | Bed, desk, lamp, bookcase, rug, monogrammed pillow and throw, towels, candle, frame, personalized backpack, personalized towel | PBT, PBK |
| **Bathroom Remodel** | 13 | Cabinet hardware, 3 towel sets, 2 rugs, lamp, 2 frames, 2 vases, 2 candles | PB, WS, WE, RJ, GR |
| **Back to School** | 7 | Personalized backpack, towel, blanket, luggage, gift, lamp, towel set. Item availability varies by brand. | PBK, PBT |
| **Outdoor Patio** | 6 | Grill, 3 planters, 2 candles. WS only. | WS |
| **Garden Party** | 14 | 3 planters, dinnerware, glassware, 3 candles, 4 pillows, rug, vase | PB, WE, RJ, GR |
| **Housewarming Party** | 9 | Dinnerware, glassware, 3 candles, 2 vases, cutting board, towel set | PB, WS, WE, MG, GR |
| **Holiday Entertaining** | 12 | Dinnerware, glassware, 4 candles, 2 throws, 2 pillows, vase, frame | PB, WS, WE, MG, GR, RJ |
| **Housewarming** | 6 | Dinnerware, glassware, bath towels, candle, vase, throw — welcome-home essentials | All brands |
| **Weekend Host** | 5 | Dinnerware, glassware, barware, candle, pillow — everything needed to entertain in style | PB, WS, WE, MG, RJ |
| **Outdoor Living** | 5 | Planter, candle, rug, pillow, dinnerware — al fresco dining and relaxation | PB, WS, WE, RJ |
| **Wedding Registry Haul** | 11 | 2× dinnerware, glassware, cookware, throw, 2× pillows, vase, 2× candles, bath towels — the big haul | PB, WS, WE, MG, RJ |
| **New Homeowner Essentials** | 10 | Sofa, dining table, bed frame, dresser, 2 lamps, rug, 2 bath towel sets, cookware — first home fundamentals | All brands |
| **Cabin Weekend** | 10 | 2 throws, 3 pillows, 2 candles, rug, cutting board, glassware — cozy getaway comfort | PB, WS, WE, RJ |
| **Complete the Registry** | 14 | Nadia & Graham's PB wedding registry — 14 unfulfilled items with 15% completion discount active. Includes one NLA item, one backorder item, and one excluded item (lamp). **Auto signs in as Nadia Graham** so the completion flow works end-to-end without a manual sign-in step. | PB, WS, WE, PBK, PBT |

---

## Custom Cart Mode

Build item by item with full attribute control.

### Step 1: Choose an Item Type

40 types across 11 categories:

| Category | Item Types |
|----------|-----------|
| **Furniture** | Sofa, Dining Table, Bed Frame, Dresser, Accent Chair, Bookcase, Desk, Desk Chair, File Cabinet |
| **Lighting** | Table Lamp, Chandelier |
| **Decor** | Area Rug, Pillow/Cover, Throw/Blanket, Vase |
| **Tabletop** | Dinnerware Set, Glassware Set |
| **Parcel / Small** | Candle, Picture Frame, Bath Towel Set |
| **Kitchen** | Cookware Set, Knife Set, Cutting Board, Stand Mixer, Blender, Espresso Machine, Food Processor |
| **Hardware** | Cabinet Hardware |
| **Outdoor** | Outdoor Grill, Planter |
| **Food** | Perishable Food |
| **Personalized** | Personalized Blanket, Backpack, Towel, Luggage, Gift |
| **Special** | eGift Card, Gift Card, Free Swatches, Donation |

![Custom Cart mode showing the item type picker grid](docs/screenshots/cart-builder-custom.png)

Click any type to select it.

### Step 2: Configure the Item

- **Product preview** — Real product from the active brand's catalog. Click **Next product** to cycle through options.
- **Quantity** — +/- buttons (1-10).
- **Add to Cart** — Adds to the preview on the right.

### Step 3: Customize Attributes (Optional)

Click **Customize attributes** to toggle sale pricing, gift wrap, monogram, delivery type, and more. Defaults are applied automatically (sofas get White Glove, etc.). Blue badges show active attributes at a glance.

### Seeding from a Preset

In Custom Cart mode, a collapsible **Start from a preset** section lets you load a preset as a starting point, then add or remove individual items on top of it.

---

## Brand Awareness

- **Products** come from the active brand's catalog
- **Presets** are filtered — irrelevant presets are hidden, not disabled
- **Colors** match the active brand's accent
- **Brand-specific presets** (Semi-Pro Kitchen = WS only, Nursery = PB/PBK/WE/GR, etc.) only appear for their brands

![Brand-aware checkout showing Pottery Barn styling and products](docs/screenshots/brand-checkout-pottery-barn.png)

---

## Tips

![Cart preview panel showing selected items and running total](docs/screenshots/cart-order-summary.png)

- **Combine presets** in Quick Start mode — click multiple presets to build a larger, multi-room cart
- **Toggle presets** — click a selected preset again to remove just its items without affecting others
- **The right panel** always shows a running total and item count so you know what you're loading
- **Clear All** removes everything and deselects all presets so you can start fresh
- **Escape** closes the Cart Builder at any time
- **Sale and Holiday presets** automatically toggle their respective modes when loaded — and turn them off if you deselect the preset
- **New House** is the largest preset at 63 items — great for stress-testing the cart and checkout with a large order
