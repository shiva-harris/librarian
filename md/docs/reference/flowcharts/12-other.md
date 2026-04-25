# Other Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

38 diagrams covering: Confirmation Page paths, Navigation & Page Transitions, Checkout Step Accordion (Today), Chat Widget, Protection Plans, Sign-In Modal (non-checkout), Empty Cart interactions, Onboarding, Easter Eggs, and Control Panel.

---

## 12. Confirmation Page Paths

### 12.1 Standard Confirmation -- Full Layout

```mermaid
flowchart LR
    A([Order placed]) --> B([Confirmation Page])
    B --> C[Order number + date]
    B --> D[Delivery-grouped items]
    B --> E[Payment summary]
    B --> F["You May Also Like sidebar"]
```

### 12.2 Furniture Confirmation -- WG Details

```mermaid
flowchart LR
    A([Furniture order placed]) --> B([Furniture Confirmation])
    B --> C[WG delivery schedule per item]
    B --> D[Protection plan summary]
    B --> E[Delivery method per item]
    B --> F[Support contact info]
```

### 12.3 Confirmation -- Concierge Badge ($10K+)

```mermaid
flowchart LR
    A([Order total >= $10,000]) --> B([Confirmation Page])
    B --> C[Concierge badge displayed]
    C --> D[Dedicated support messaging]
```

### 12.4 Confirmation -- Key Rewards Enrollment

```mermaid
flowchart LR
    A([Order with enrollment data]) --> B([Confirmation Page])
    B --> C[Key Rewards enrollment confirmed]
    C --> D[Welcome to rewards messaging]
```

### 12.5 Confirmation -- Swatch Order

```mermaid
flowchart LR
    A([Swatch order placed]) --> B([Confirmation Page])
    B --> C[Free swatch order confirmed]
    C --> D[No payment charged]
```

---

## 13. Navigation & Page Transitions

### 13.1 Cart to Checkout -- Signed-In Direct

```mermaid
flowchart LR
    A([Cart Page]) --> B[Click Checkout]
    B --> C{isSignedIn?}
    C -->|Yes| D{Order difficulty injection?}
    D -->|No| E{Patina + WG?}
    E -->|No| F([Standard Checkout])
    E -->|Yes| G([Furniture Checkout])
```

### 13.2 Cart to Checkout -- Gate to Guest

```mermaid
flowchart LR
    A([Cart Page]) --> B[Click Checkout]
    B --> C{isSignedIn?}
    C -->|No| D([Sign-In Gate])
    D --> E[Continue as Guest]
    E --> F{Patina + WG?}
    F -->|No| G([Standard Checkout])
```

### 13.3 Cart to Checkout -- Gate to Sign-In

```mermaid
flowchart LR
    A([Cart Page]) --> B[Click Checkout]
    B --> C{isSignedIn?}
    C -->|No| D([Sign-In Gate])
    D --> E[Sign in with email/password]
    E --> F{B2B domain?}
    F -->|Yes| G[Strip protection plans]
    G --> H{Patina + WG?}
    F -->|No| H
    H -->|No| I([Standard Checkout])
    H -->|Yes| J([Furniture Checkout])
```

### 13.4 Order Difficulty Injection -- Flyout on Checkout

```mermaid
flowchart LR
    A([Checkout transition]) --> B{maybeInjectOrderDifficulty?}
    B -->|true| C["setCurrentPage('checkout')"]
    C --> D["triggerFlyout()"]
    D --> E([Checkout with flyout overlaid])
```

### 13.5 Empty Cart Redirect from Checkout

```mermaid
flowchart LR
    A([Standard or Furniture Checkout]) --> B{Cart becomes empty?}
    B -->|Yes| C["setCurrentPage('cart')"]
    C --> D([Empty Cart Landing])
```

### 13.6 Master Card List (Dev Tool)

```mermaid
flowchart LR
    A([Cart Page]) --> B[Control Panel: Dev Mode]
    B --> C[Click Master Card List]
    C --> D([MasterCardList.jsx: lazy-loaded])
    D --> E[All product cards x 40 attribute combos]
```

---

## 14. Checkout Step Accordion (Today Only)

### 14.1 CD Step 1 to Step 2 -- Address Continue

```mermaid
flowchart LR
    A(["Step 1: Shipping visible"]) --> B[Fill address + Continue]
    B --> C["setCheckoutStep(2)"]
    C --> D(["Step 2: Delivery visible, Step 1 collapsed"])
```

### 14.2 CD Step 2 to Step 3 -- Delivery Continue

```mermaid
flowchart LR
    A(["Step 2: Delivery visible"]) --> B[Review delivery + Continue]
    B --> C["setCheckoutStep(3)"]
    C --> D(["Step 3: Payment visible, Steps 1-2 collapsed"])
```

### 14.3 CD Step Back Navigation

```mermaid
flowchart LR
    A(["Step 3: Payment"]) --> B[Click Edit on Step 1 header]
    B --> C["setCheckoutStep(1)"]
    C --> D(["Step 1 expanded, Steps 2-3 collapsed"])
```

### 14.4 Patina -- No Stepper

```mermaid
flowchart LR
    A([Checkout: Patina]) --> B{DS.isCurrentDesign?}
    B -->|No| C([All sections visible simultaneously])
    C --> D[No step navigation needed]
```

---

## 15. Chat Widget Paths

### 15.1 Chat Widget -- Open and Ask Question

```mermaid
flowchart LR
    A([Page with chat enabled]) --> B[Click Chat FAB]
    B --> C([Chat panel opens])
    C --> D[Type question]
    D --> E["FAQ matching: priority-weighted"]
    E --> F([Response from knowledge base])
```

### 15.2 Chat Widget -- No Match Fallback

```mermaid
flowchart LR
    A([Chat panel]) --> B[Type unrecognized question]
    B --> C{FAQ match found?}
    C -->|No| D[Rotating fallback response]
    D --> E(["Generic help message"])
```

### 15.3 Chat Widget -- Close

```mermaid
flowchart LR
    A([Chat panel open]) --> B[Click close or FAB again]
    B --> C([Chat panel closes])
    C --> D[FAB returns to idle state]
```

---

## 16. Protection Plan Paths

### 16.1 Protection Plan -- Standard Checkout Add

```mermaid
flowchart LR
    A([Cart: eligible item]) --> B[Protection plan offer shown]
    B --> C[Click Add Protection Plan]
    C --> D["Plan price: ~11% of item price"]
    D --> E([Plan added to cart as line item])
```

### 16.2 Protection Plan -- Standard Checkout Decline

```mermaid
flowchart LR
    A([Cart: eligible item]) --> B[Protection plan offer shown]
    B --> C[User ignores or declines]
    C --> D[No plan added]
```

### 16.3 Protection Plan -- Eligibility by Category

```mermaid
flowchart TD
    A{Item category?}
    A -->|Furniture| B([Eligible: sofa, table, bed, dresser, chair, bookcase])
    A -->|Lighting| C([Eligible: lamp, chandelier])
    A -->|Rugs| D([Eligible])
    A -->|Electrics: WS only| E([Eligible: mixer, blender, espresso, processor])
    A -->|Other| F[Not eligible: no plan offered]
```

### 16.4 Protection Plan -- B2B Excluded

```mermaid
flowchart LR
    A([B2B sign-in]) --> B[Protection plans stripped from cart]
    B --> C[No plans offered during checkout]
```

### 16.5 Protection Plan -- What's Covered Modal

```mermaid
flowchart LR
    A([Cart: protection plan shown]) --> B["Click What's Covered"]
    B --> C([ProtectionPlanModal: two-panel detail])
    C --> D[Coverage categories listed]
    D --> E[Close modal]
```

---

## 17. Sign-In Modal Paths (Non-Checkout)

### 17.1 Header Sign-In -- Full Flow

```mermaid
flowchart LR
    A([Masthead]) --> B[Click Sign In icon]
    B --> C([SignInModal opens])
    C --> D[Enter email]
    D --> E{Account found?}
    E -->|Yes| F[Enter password]
    F --> G["setIsSignedIn(true)"]
    E -->|No| H[Create account flow]
```

### 17.2 Sign-In Banner -- To Modal

```mermaid
flowchart LR
    A([Cart Page: not signed in]) --> B([SignInBanner shown])
    B --> C["Click Sign in or create an account"]
    C --> D([SignInModal opens])
```

---

## 18. Empty Cart Interactions

### 18.1 Empty Cart -- Browse Categories

```mermaid
flowchart LR
    A([Empty Cart Landing]) --> B([CategoryGrid: brand-aware tiles])
    B --> C[Click category tile]
    C --> D[No navigation: demo only]
```

### 18.2 Empty Cart -- Product Carousel Interaction

```mermaid
flowchart LR
    A([Empty Cart Landing]) --> B([ProductCarousel: Recently Viewed])
    B --> C[Scroll through products]
    C --> D[Click product card]
    D --> E[No navigation: demo only]
```

### 18.3 Empty Cart -- Saved For Later Items

```mermaid
flowchart LR
    A([Empty Cart]) --> B{Saved for later items exist?}
    B -->|Yes| C([Saved items section shown])
    C --> D[Move item back to cart]
    D --> E([Cart now has items])
```

---

## 19. Onboarding Paths

### 19.1 First Visit -- Cinematic Intro

```mermaid
flowchart LR
    A([App first load]) --> B{First visit?}
    B -->|Yes| C([CinematicIntro overlay])
    C --> D[Keynote-style animation]
    D --> E[Dismiss]
    E --> F([Cart Page])
```

### 19.2 Onboarding Walkthrough -- Modal Steps

```mermaid
flowchart LR
    A([Onboarding triggered]) --> B([OnboardingModal: step 1])
    B --> C[Next step]
    C --> D([Step 2])
    D --> E[Continue through steps]
    E --> F([Final step])
    F --> G[Complete or Skip]
    G --> H([Normal app usage])
```

### 19.3 Coach Mark -- Feature Highlight

```mermaid
flowchart LR
    A([Scenario loaded]) --> B{Coach marks for scenario?}
    B -->|Yes| C([CoachMark flyout overlay])
    C --> D[Finger pointer + hint text]
    D --> E[Dismiss]
    E --> F([Feature highlighted])
```

---

## 20. Easter Egg Paths

### 20.1 Pineapple Explosion

```mermaid
flowchart LR
    A([Any page]) --> B[Press Ctrl+Shift+P]
    B --> C([PineappleExplosion component])
    C --> D[Animated pineapple SVGs + rainbow]
```

### 20.2 Reticulating Splines

```mermaid
flowchart LR
    A([Any page]) --> B[Press Ctrl+Shift+L]
    B --> C([ReticulatingSplines component])
    C --> D[Animated loading messages]
```

### 20.3 Dark Mode Toggle Shortcut

```mermaid
flowchart LR
    A([Any page: Patina mode]) --> B[Press Ctrl+Shift+M]
    B --> C{stylingMode = patina?}
    C -->|Yes| D[Toggle dark mode]
    C -->|No| E[No effect]
```

---

## 21. Control Panel Paths

### 21.1 Dev Mode vs Demo Mode

```mermaid
flowchart TD
    A{demoMode?}
    A -->|false: Dev Mode| B([Full control panel: 92 settings])
    B --> C[Brand-aware accordion sections]
    B --> D[All toggles, radios, sliders]
    A -->|true: Demo Mode| E([Simplified panel])
    E --> F[Scenario cards with descriptions]
    E --> G[Trigger/Reset buttons]
    E --> H[4 key settings only]
```

### 21.2 Scenario Load from Control Panel

```mermaid
flowchart LR
    A([Control Panel]) --> B[Click scenario card]
    B --> C["loadScenario('nla'|'backorder'|'partial'|'worstCase')"]
    C --> D[Cart populated with scenario items]
    D --> E[Trigger Flyout button enabled]
```

### 21.3 Config Export

```mermaid
flowchart LR
    A([Control Panel]) --> B[Click Export Config]
    B --> C["CONFIG_META array processed"]
    C --> D[Settings JSON copied to clipboard]
```

### 21.4 Brand Switch

```mermaid
flowchart LR
    A([Control Panel]) --> B[Select brand from dropdown]
    B --> C["setBrandId(newBrand)"]
    C --> D[Logo, colors, fonts, nav all update]
    D --> E[Favicon swapped]
    E --> F([Entire UI re-themed])
```
