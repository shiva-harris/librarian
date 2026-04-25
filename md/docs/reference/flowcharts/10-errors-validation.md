# Error & Validation Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

12 diagrams covering the error chain priority (server, decline, CVV, funds, card-specific, address-triggered), error copy differences across styling modes, session timeout with timer reset, AVS address validation, progressive vs simultaneous form validation, furniture checkout error chain, and auto-dismiss behavior.

**Source:** `src/components/checkout/CheckoutPage.jsx`, `src/furniture/FurnitureCheckoutPage.jsx`

---

### 10.1 Error Chain -- Server Error First

```mermaid
flowchart LR
    A[Place Order clicked] --> B[1500ms auth]
    B --> C{simulateServerError?}
    C -->|Yes| D(["Error type:'server' -- We hit an unexpected error"])
    D --> E[Auto-dismiss 8s]
```

### 10.2 Error Chain -- Decline After Server Pass

```mermaid
flowchart LR
    A[1500ms auth] --> B{simulateServerError?}
    B -->|No| C{simulateDecline?}
    C -->|Yes| D(["Error type:'payment' -- Payment declined"])
    D --> E[Auto-dismiss 8s]
```

### 10.3 Error Chain -- CVV After Decline Pass

```mermaid
flowchart LR
    A{simulateDecline?} -->|No| B{simulateCvvError?}
    B -->|Yes| C(["Error type:'payment' -- Security code mismatch"])
    C --> D[Auto-dismiss 8s]
```

### 10.4 Error Chain -- Funds After CVV Pass

```mermaid
flowchart LR
    A{simulateCvvError?} -->|No| B{simulateInsufficientFunds?}
    B -->|Yes| C(["Error type:'payment' -- Insufficient balance"])
    C --> D[Auto-dismiss 8s]
```

### 10.5 Error Chain -- Card triggerError After All Sims Pass

```mermaid
flowchart LR
    A{simulateInsufficientFunds?} -->|No| B{activeCard.triggerError = 'decline'?}
    B -->|Yes| C(["Error: Unable to process payment"])
    B -->|No| D{Guest last4 in DECLINE_LAST4?}
    D -->|Yes| C
    D -->|No| E{selectedAddress.triggerError?}
```

### 10.6 Error Copy -- Patina vs Today

```mermaid
flowchart TD
    A[Error triggered] --> B{stylingMode?}
    B -->|Patina| C["Warm, conversational copy"]
    C --> C1["Server: 'We hit an unexpected error...'"]
    C --> C2["Decline: 'This payment didn't go through'"]
    C --> C3["CVV: 'Security code didn't match'"]
    C --> C4["Funds: 'Not enough available balance'"]
    C --> C5["Phone: 'One more thing...'"]
    B -->|Today| D["Terse, standard copy"]
    D --> D1["Server: 'Server Error'"]
    D --> D2["Decline: 'Payment Declined'"]
    D --> D3["CVV: 'CVV Mismatch'"]
    D --> D4["Funds: 'Insufficient Funds'"]
    D --> D5["Phone: 'Phone number required'"]
```

### 10.7 Session Timeout -- Timer Reset on Activity

```mermaid
flowchart LR
    A{simulateSessionTimeout on?} --> B[30s inactivity timer starts]
    B --> C{User clicks or types?}
    C -->|Yes| D[Timer resets to 30s]
    D --> B
    C -->|No: 30s elapses| E(["Full-screen timeout overlay"])
```

### 10.8 AVS Validation -- Address Not Found Flow

```mermaid
flowchart LR
    A([Inline Address Form]) --> B[Enter unrecognized address]
    B --> C["verifyAddress()"]
    C --> D{result.status}
    D -->|notFound| E([AVS Modal: address could not be verified])
    E --> F{User choice}
    F -->|Edit| G[Return to form]
    F -->|Use as entered| H[Proceed with unverified address]
```

### 10.9 Patina Progressive Validation -- Multi-Error

```mermaid
flowchart TD
    A([Patina: form has 3 errors]) --> B[Submit]
    B --> C["pickFirstError(): error 1 shown"]
    C --> D[User fixes error 1]
    D --> E[Resubmit]
    E --> F["pickFirstError(): error 2 shown"]
    F --> G[User fixes error 2]
    G --> H[Resubmit]
    H --> I["pickFirstError(): error 3 shown"]
    I --> J[User fixes error 3]
    J --> K[Resubmit: no errors]
    K --> L([Proceeds to next step])
```

### 10.10 Today Simultaneous Validation

```mermaid
flowchart LR
    A([CD: form has 3 errors]) --> B[Submit]
    B --> C[All 3 errors shown at once]
    C --> D([Form: red error state on all invalid fields])
    D --> E[User fixes all + resubmits]
```

### 10.11 Furniture Checkout -- Error Chain (Same as Standard)

```mermaid
flowchart LR
    A([Furniture Checkout: Place Order]) --> B[1500ms auth]
    B --> C{simulateServerError?}
    C -->|Yes| D[Payment error banner]
    C -->|No| E{simulateDecline?}
    E -->|Yes| D
    E -->|No| F{simulateCvvError?}
    F -->|Yes| D
    F -->|No| G{simulateInsufficientFunds?}
    G -->|Yes| D
    G -->|No| H([Order placed successfully])
```

### 10.12 Error Auto-Dismiss Behavior

```mermaid
flowchart LR
    A([Error banner shown]) --> B{8 seconds elapsed?}
    B -->|Yes| C[Auto-dismiss: banner fades]
    B -->|No| D{User clicks X?}
    D -->|Yes| E[Manual dismiss]
    D -->|No| B
```
