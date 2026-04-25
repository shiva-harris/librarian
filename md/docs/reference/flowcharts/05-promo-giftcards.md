# Promo & Gift Cards Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

10 diagrams covering promotional codes (percentage, dollar, free shipping, invalid), gift card and reward certificate application, associate promo lockout, B2B tax exemption paths, and gift card quick add from the cart sidebar.

**Source:** `src/components/checkout/CheckoutPage.jsx`, `src/data/promoCodes.js`

---

### 5.1 Promo Code -- Percentage Discount Applied

```mermaid
flowchart LR
    A([Order Summary]) --> B[Enter promo code]
    B --> C[Click Apply]
    C --> D{Code valid?}
    D -->|Yes: percent| E[Percentage discount applied]
    E --> F([Subtotal reduced, savings shown])
```

### 5.2 Promo Code -- Dollar Discount Applied

```mermaid
flowchart LR
    A([Order Summary]) --> B[Enter promo code]
    B --> C[Click Apply]
    C --> D{Code valid?}
    D -->|Yes: dollar| E[Dollar amount deducted]
    E --> F([Fixed savings shown])
```

### 5.3 Promo Code -- Free Shipping

```mermaid
flowchart LR
    A([Order Summary]) --> B[Enter promo code]
    B --> C[Click Apply]
    C --> D{Code valid?}
    D -->|Yes: freeShipping| E[Shipping cost zeroed]
    E --> F([Free shipping applied])
```

### 5.4 Promo Code -- Invalid Code Error

```mermaid
flowchart LR
    A([Order Summary]) --> B[Enter invalid promo code]
    B --> C[Click Apply]
    C --> D{Code valid?}
    D -->|No| E[Error message: invalid code]
    E --> F([Promo field: error state])
```

### 5.5 Gift Card Applied -- Balance Deducted

```mermaid
flowchart LR
    A([Payment section]) --> B[Enter gift card number]
    B --> C[Apply gift card]
    C --> D[giftCardCredit calculated]
    D --> E{Balance covers total?}
    E -->|Partially| F([Remaining balance charged to card])
    E -->|Fully| G([No card charge needed])
```

### 5.6 Reward Certificate Applied

```mermaid
flowchart LR
    A([Payment section]) --> B[Enter reward certificate]
    B --> C[Certificate validated]
    C --> D[Credit applied to order total]
    D --> E([Order total reduced])
```

### 5.7 Associate -- Promo Field Locked

```mermaid
flowchart LR
    A([Checkout: associate signed in]) --> B{isAssociate?}
    B -->|Yes| C[Promo code field disabled/locked]
    C --> D[Employee discount auto-applied]
```

### 5.8 B2B -- Tax Exemption Applied

```mermaid
flowchart LR
    A([Checkout: B2B signed in]) --> B{B2B account?}
    B -->|Yes| C{Shipping state is tax exempt?}
    C -->|Yes| D[Tax exemption applied]
    D --> E([Tax line shows $0.00])
```

### 5.9 B2B -- Tax Exemption Not in Exempt State

```mermaid
flowchart LR
    A([Checkout: B2B signed in]) --> B{B2B account?}
    B -->|Yes| C{Shipping state is tax exempt?}
    C -->|No| D[Standard tax calculated]
    D --> E([Tax applied normally])
```

### 5.10 Gift Card Quick Add

```mermaid
flowchart LR
    A([Cart Page]) --> B{giftCardWidget ON?}
    B -->|Yes| C[Gift Card Quick Add widget in sidebar]
    C --> D[Click Add Gift Card]
    D --> E[GiftCardModal opens]
    E --> F{Physical or eGift?}
    F -->|Physical| G["Enter recipient details + amount"]
    F -->|eGift| H["Enter email + amount + delivery date"]
    G --> I["Gift card added to cart"]
    H --> I
    I --> J([Cart updates with new line item])
    B -->|No| K["Widget hidden"]
```
