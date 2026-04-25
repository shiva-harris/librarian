# Place Order Outcomes Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

14 diagrams covering every Place Order outcome: standard and furniture confirmation success, Key Rewards enrollment on confirmation, concierge badge for high-value orders, card declined/CVV mismatch/insufficient funds retries, session timeout, server error, duplicate click prevention, card-specific decline triggers, address-triggered suggestions, WG phone validation, and swatch orders.

**Source:** `src/components/checkout/CheckoutPage.jsx`, `src/furniture/FurnitureCheckoutPage.jsx`

---

### 6.1 Success -- Standard Confirmation

```mermaid
flowchart LR
    A([Standard Checkout]) --> B[Click Place Your Order]
    B --> C[1500ms auth delay]
    C --> D{All error sims off}
    D -->|Pass| E["onPlaceOrder({...})"]
    E --> F([Confirmation Page: ConfirmationPage.jsx])
    F --> G[Order number generated]
    F --> H[Delivery groups shown]
    F --> I[Payment summary]
```

### 6.2 Success -- Furniture Confirmation

```mermaid
flowchart LR
    A([Furniture Checkout]) --> B[Click Place Your Order]
    B --> C[1500ms auth delay]
    C --> D{All error sims off}
    D -->|Pass| E["onPlaceOrder({targetPage:'furnitureConfirmation'})"]
    E --> F([Furniture Confirmation: FurnitureConfirmationPage.jsx])
    F --> G[WG delivery details + protection plan summary]
```

### 6.3 Success -- With Key Rewards Enrollment

```mermaid
flowchart LR
    A([Checkout: enrollment opted in]) --> B[Place Order]
    B --> C[Auth success]
    C --> D["rewardsEnrollment data included"]
    D --> E([Confirmation: Key Rewards enrollment confirmed])
```

### 6.4 Success -- With Concierge Badge ($10K+)

```mermaid
flowchart LR
    A([Checkout: order total >= $10,000]) --> B[Place Order]
    B --> C[Auth success]
    C --> D([Confirmation Page])
    D --> E[Concierge badge displayed]
    E --> F["Dedicated support messaging"]
```

### 6.5 Card Declined -- Retry

```mermaid
flowchart LR
    A([Checkout]) --> B[Place Order]
    B --> C[1500ms auth]
    C --> D{simulateDecline?}
    D -->|Yes| E(["Error: This payment didn't go through"])
    E --> F[Auto-dismiss after 8s or click X]
    F --> G[User retries Place Order]
```

### 6.6 CVV Mismatch -- Retry

```mermaid
flowchart LR
    A([Checkout]) --> B[Place Order]
    B --> C[1500ms auth]
    C --> D{simulateCvvError?}
    D -->|Yes| E(["Error: Security code didn't match"])
    E --> F[User re-enters CVV]
    F --> G[Retry Place Order]
```

### 6.7 Insufficient Funds -- Switch Card

```mermaid
flowchart LR
    A([Checkout]) --> B[Place Order]
    B --> C[1500ms auth]
    C --> D{simulateInsufficientFunds?}
    D -->|Yes| E(["Error: Not enough available balance"])
    E --> F[User clicks Change payment]
    F --> G([PaymentMethodModal])
    G --> H[Select different card]
    H --> I[Retry Place Order]
```

### 6.8 Session Timeout -- Sign Back In

```mermaid
flowchart LR
    A([Checkout]) --> B{simulateSessionTimeout?}
    B -->|Yes| C[30s inactivity timer starts]
    C --> D{No click/keydown for 30s}
    D -->|Timeout| E(["Full-screen overlay: Your session has expired"])
    E --> F[Click Sign Back In]
    F --> G([Redirected to sign-in])
```

### 6.9 Server Error -- Retry

```mermaid
flowchart LR
    A([Checkout]) --> B[Place Order]
    B --> C[1500ms auth]
    C --> D{simulateServerError?}
    D -->|Yes| E(["Error: We hit an unexpected error. No charges were made."])
    E --> F[Auto-dismiss after 8s]
    F --> G[User retries]
```

### 6.10 Duplicate Click -- Toast Prevention

```mermaid
flowchart LR
    A([Checkout]) --> B[Click Place Order]
    B --> C["isProcessing = true"]
    C --> D[User clicks Place Order again]
    D --> E{isProcessing?}
    E -->|Yes| F[duplicateOrderToast shown]
    F --> G[Second click ignored]
```

### 6.11 Card-Specific Decline (triggerError on Card)

```mermaid
flowchart LR
    A([Checkout]) --> B[Place Order]
    B --> C[1500ms auth]
    C --> D{activeCard.triggerError = 'decline'?}
    D -->|Yes| E(["Error: We weren't able to process this payment."])
    E --> F[User switches card or retries]
```

### 6.12 Address-Triggered Suggestion on Place Order

```mermaid
flowchart LR
    A([Checkout]) --> B[Place Order]
    B --> C[1500ms auth]
    C --> D{selectedAddress.triggerError = 'address'?}
    D -->|Yes| E([Address suggestion modal])
    E --> F[Original vs suggested comparison]
    F --> G{User choice}
    G -->|Use suggested| H[Address updated + order placed]
    G -->|Keep original| I[Order placed with original]
```

### 6.13 WG Phone Number Required -- Blocked

```mermaid
flowchart LR
    A([Checkout: has WG items]) --> B[Place Order]
    B --> C{Phone number < 10 digits?}
    C -->|Yes| D([Error: phone required for WG delivery])
    D --> E[User enters phone number]
    E --> F[Retry Place Order]
```

### 6.14 Swatch Order -- No Payment Auth

```mermaid
flowchart LR
    A([Checkout: swatchCheckoutMode]) --> B["Click REQUEST FREE SWATCHES"]
    B --> C[600ms delay: no card auth]
    C --> D["onPlaceOrder() directly"]
    D --> E([Confirmation: swatches ordered])
```
