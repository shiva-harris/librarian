# Furniture Checkout Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

11 diagrams covering the Patina-exclusive furniture checkout: White Glove vs doorstep delivery selection, protection plan add/decline, coverage details (inline vs modal), guest and signed-in full flows, Place Order success, B2B and associate paths.

**Source:** `src/furniture/FurnitureCheckoutPage.jsx`, `src/furniture/DeliveryDetailCard.jsx`, `src/furniture/ProtectionPlanCard.jsx`

---

### 7.1 WG Item -- White Glove Delivery Selected (Default)

```mermaid
flowchart LR
    A([Furniture Checkout]) --> B[DeliveryDetailCard renders]
    B --> C{Item eligible for doorstep?}
    C -->|Yes| D([Radio: White Glove vs Doorstep])
    D --> E[White Glove pre-selected]
    C -->|No| F[White Glove only shown]
```

### 7.2 WG Item -- Switched to Doorstep Delivery

```mermaid
flowchart LR
    A([DeliveryDetailCard: WG selected]) --> B{Doorstep eligible?}
    B -->|Yes| C[User selects Doorstep radio]
    C --> D[Delivery method updated]
    D --> E[Delivery cost recalculated]
    E --> F([Order summary updates])
```

### 7.3 WG Item -- Protection Plan Added

```mermaid
flowchart LR
    A([Furniture Checkout]) --> B{Item in WARRANTY_ELIGIBLE_TYPES?}
    B -->|Yes| C([ProtectionPlanCard inline])
    C --> D[User toggles plan ON]
    D --> E["Plan price ~11% of item price"]
    E --> F([Plan added to order summary])
```

### 7.4 WG Item -- Protection Plan Declined

```mermaid
flowchart LR
    A([ProtectionPlanCard inline]) --> B[User leaves toggle OFF]
    B --> C[No protection plan in order]
    C --> D([Order summary: no plan line item])
```

### 7.5 WG Item -- What's Covered Inline Expanded

```mermaid
flowchart LR
    A([ProtectionPlanCard]) --> B["Click What's Covered"]
    B --> C{Coverage display mode?}
    C -->|inline| D([Inline expansion: coverage details])
    D --> E[Accordion shows covered items list]
```

### 7.6 WG Item -- What's Covered Modal Opened

```mermaid
flowchart LR
    A([ProtectionPlanCard]) --> B["Click What's Covered"]
    B --> C{Coverage display mode?}
    C -->|modal| D([ProtectionPlanModal opens])
    D --> E[Two-panel coverage detail view]
    E --> F[Close modal]
```

### 7.7 Furniture Checkout -- Guest Address + Payment

```mermaid
flowchart LR
    A([Furniture Checkout: guest]) --> B[InlineAddressForm]
    B --> C[Fill address + Continue]
    C --> D[Address verification]
    D --> E([Delivery cards rendered])
    E --> F[InlinePaymentForm]
    F --> G[Enter card details]
    G --> H([Order Review Section])
```

### 7.8 Furniture Checkout -- Signed-In Full Flow

```mermaid
flowchart LR
    A([Furniture Checkout: signed-in]) --> B[Saved address shown]
    B --> C([Delivery cards per item])
    C --> D[Set delivery method per item]
    D --> E[Toggle protection plans]
    E --> F[Saved payment card shown]
    F --> G([OrderReviewSection])
    G --> H[Click Place Your Order]
```

### 7.9 Furniture Checkout -- Place Order Success

```mermaid
flowchart LR
    A([Furniture Checkout]) --> B[Click Place Your Order]
    B --> C{isProcessing?}
    C -->|No| D[1500ms auth delay]
    D --> E{Error chain: server/decline/CVV/funds}
    E -->|All pass| F["onPlaceOrder({items, deliverySelections, protectionSelections})"]
    F --> G([Furniture Confirmation Page])
```

### 7.10 Furniture Checkout -- B2B Customer

```mermaid
flowchart LR
    A([Furniture Checkout: B2B]) --> B[No protection plans offered]
    B --> C[Tax exemption applied if eligible]
    C --> D[B2B pricing displayed]
    D --> E([Order Review: B2B order])
```

### 7.11 Furniture Checkout -- Associate Customer

```mermaid
flowchart LR
    A([Furniture Checkout: associate]) --> B[Employee discount applied]
    B --> C[Promo field locked]
    C --> D([Order Review: associate pricing])
```
