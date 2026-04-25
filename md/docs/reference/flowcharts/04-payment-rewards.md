# Payment & Rewards Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

16 diagrams covering payment selection and rewards: Key Rewards Visa tiers, financing choice (earn rewards vs 0% APR), non-Key card tiers, Key Rewards enrollment, split payment across two cards, CBCC free shipping, guest inline payment form, signed-in card selection via modal, and 3rd party payment (Apple Pay and PayPal).

**Source:** `src/components/checkout/CheckoutPage.jsx`, `src/furniture/FurnitureCheckoutPage.jsx`, `src/data/paymentCards.js`

---

### 4.1 Key Rewards Visa -- Gold Tier -- Earn 5%

```mermaid
flowchart LR
    A([Payment section]) --> B[Key Rewards Visa selected]
    B --> C["isKeyRewardsCard = true"]
    C --> D["effectiveRewardsTier = 'gold'"]
    D --> E[earnRate = 5%]
    E --> F([Gold tier banner shown])
```

### 4.2 Key Rewards Visa -- Financing Choice: Earn Rewards

```mermaid
flowchart LR
    A([Payment: Key Rewards Visa]) --> B{financingChoiceToggle && subtotal >= $750?}
    B -->|Yes| C([Financing Choice Card])
    C --> D["Select 'Earn 5% rewards'"]
    D --> E["financingChoice = 'rewards'"]
    E --> F[earnRate = 5% active]
```

### 4.3 Key Rewards Visa -- Financing Choice: 0% APR

```mermaid
flowchart LR
    A([Payment: Key Rewards Visa]) --> B{financingChoiceToggle && subtotal >= $750?}
    B -->|Yes| C([Financing Choice Card])
    C --> D["Select '0% APR for 12 months'"]
    D --> E["financingChoice = 'financing'"]
    E --> F[earnRate = 0: no rewards earned]
```

### 4.4 Non-Key Card -- Silver Tier -- Earn 2%

```mermaid
flowchart LR
    A([Payment section]) --> B[Non-Key card selected]
    B --> C{User persona tier?}
    C -->|Silver| D["effectiveRewardsTier = 'silver'"]
    D --> E[earnRate = 2%]
    E --> F([Silver tier display])
```

### 4.5 Non-Key Card -- No Tier -- Enrollment Pre-Checked -- Enrolled

```mermaid
flowchart LR
    A([Payment: non-Key card]) --> B{keyRewardsEnrollment toggle on?}
    B -->|Yes| C{User has no rewards tier}
    C -->|Yes| D([KeyRewardsEnrollment widget])
    D --> E[Phone number pre-filled, opt-in checked]
    E --> F[Place Order]
    F --> G["rewardsEnrollmentData captured"]
    G --> H([Confirmation: enrolled in Key Rewards])
```

### 4.6 Non-Key Card -- No Tier -- Enrollment Declined

```mermaid
flowchart LR
    A([KeyRewardsEnrollment widget]) --> B[User unchecks opt-in]
    B --> C["optedIn = false"]
    C --> D[Place Order]
    D --> E([Confirmation: no enrollment])
```

### 4.7 Split Tender -- Two Cards

```mermaid
flowchart LR
    A([Payment section]) --> B{splitPaymentToggle enabled?}
    B -->|Yes| C["Click '+ Split across 2 cards'"]
    C --> D["splitPayment.enabled = true"]
    D --> E([Second card modal opens])
    E --> F[Select second card]
    F --> G[Enter dollar amount for Card 2]
    G --> H([Two cards shown with amounts])
```

### 4.8 Split Tender -- Both Key Rewards -- Per-Card Financing

```mermaid
flowchart LR
    A([Split payment active]) --> B{Both cards are Key Rewards?}
    B -->|Yes| C["effectiveRewardsTier = 'gold'"]
    C --> D{financingChoiceToggle && total >= $750?}
    D -->|Yes| E([Financing choice available])
    E --> F[Select earn or 0% APR]
```

### 4.9 Split Tender -- One Key Rewards Card

```mermaid
flowchart LR
    A([Split payment active]) --> B{Either card is Key Rewards?}
    B -->|Yes| C["effectiveRewardsTier = 'gold'"]
    C --> D[Entire order earns at Gold rate]
    D --> E[CBCC free shipping if WS brand]
```

### 4.10 CBCC Free Shipping -- WS Brand

```mermaid
flowchart LR
    A([Payment: Key Rewards Visa]) --> B{brand === WS?}
    B -->|Yes| C[CBCC free parcel shipping]
    C --> D{Free shipping promo also active?}
    D -->|Yes| E[Promo takes precedence]
    D -->|No| F[CBCC discount applied to shipping]
```

### 4.11 CBCC Free Shipping -- Non-WS Brand

```mermaid
flowchart LR
    A([Payment: Key Rewards Visa]) --> B{brand === WS?}
    B -->|No| C[Standard shipping rates apply]
    C --> D[No CBCC shipping benefit]
```

### 4.12 Guest Inline Payment Form

```mermaid
flowchart LR
    A([Checkout: guest user]) --> B{useInlineForms = true}
    B --> C([InlinePaymentForm])
    C --> D[Enter card number]
    D --> E[Enter expiry date]
    E --> F[Enter CVV]
    F --> G[Card details captured for auth]
```

### 4.13 Signed-In -- Change Payment via Modal

```mermaid
flowchart LR
    A([Payment: signed-in]) --> B[Saved card displayed]
    B --> C["Click 'Change' link"]
    C --> D([PaymentMethodModal opens])
    D --> E[Browse saved cards]
    E --> F[Select different card]
    F --> G([Modal closes: card updated])
```

### 4.14 Financing Choice Not Eligible (Below $750)

```mermaid
flowchart LR
    A([Payment: Key Rewards Visa]) --> B{subtotal >= $750?}
    B -->|No| C[No financing choice card shown]
    C --> D[Standard earn rate applies]
```

### 4.15 3rd Party Payment -- Apple Pay

```mermaid
flowchart LR
    A([Checkout / Order Summary]) --> B{expressCheckout ON?}
    B -->|Yes| C[Apple Pay button visible]
    C --> D[Click Apple Pay]
    D --> E["Simulated Apple Pay authorization"]
    E --> F([Order placed → Confirmation])
    B -->|No| G["Button hidden"]
```

### 4.16 3rd Party Payment -- PayPal

```mermaid
flowchart LR
    A([Checkout / Order Summary]) --> B{expressCheckout ON?}
    B -->|Yes| C[PayPal button visible]
    C --> D[Click PayPal]
    D --> E["Simulated PayPal redirect + authorization"]
    E --> F([Order placed → Confirmation])
    B -->|No| G["Button hidden"]
```
