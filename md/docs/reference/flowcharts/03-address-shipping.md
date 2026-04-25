# Address & Shipping Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

20 diagrams covering address entry and shipping: guest inline forms with AVS verification (close match, not found, verified, validation errors), signed-in address selection (carousel vs A/B single card), address book modal, multi-ship, rush shipping, CYODD perishable calendar, gift options, shipment consolidation, and address verification summary paths (close match and not found).

**Source:** `src/components/checkout/CheckoutPage.jsx`, `src/components/checkout/InlineAddressForm.jsx`

---

### 3.1 Guest Inline Form -- AVS Close Match -- Use Suggested

```mermaid
flowchart LR
    A([Inline Address Form]) --> B[Fill all fields]
    B --> C[Click Continue]
    C --> D["validateAddress()"]
    D --> E{Errors?}
    E -->|No| F["verifyAddress()"]
    F --> G{AVS result?}
    G -->|closeMatch| H([AVS Modal: original vs suggested])
    H --> I[Click Use Suggested]
    I --> J[Apply suggested address]
    J --> K([Step 2: Delivery])
```

### 3.2 Guest Inline Form -- AVS Close Match -- Keep Original

```mermaid
flowchart LR
    A([AVS Modal: close match]) --> B[Click Use Address as Entered]
    B --> C[Keep original address]
    C --> D([Step 2: Delivery])
```

### 3.3 Guest Inline Form -- AVS Not Found -- Edit

```mermaid
flowchart LR
    A([Inline Address Form]) --> B[Fill fields + Continue]
    B --> C["verifyAddress()"]
    C --> D{AVS result?}
    D -->|notFound| E([AVS Modal: address not found])
    E --> F[Click Edit Address]
    F --> G([Back to Step 1: form pre-filled])
```

### 3.4 Guest Inline Form -- AVS Not Found -- Use as Entered

```mermaid
flowchart LR
    A([AVS Modal: not found]) --> B[Click Use Address as Entered]
    B --> C[Keep original despite warning]
    C --> D([Step 2: Delivery])
```

### 3.5 Guest Inline Form -- AVS Verified (Clean Match)

```mermaid
flowchart LR
    A([Inline Address Form]) --> B[Fill valid address]
    B --> C[Click Continue]
    C --> D["verifyAddress()"]
    D --> E{AVS result?}
    E -->|verified| F([Step 2: Delivery -- no modal])
```

### 3.6 Guest Inline Form -- Validation Errors (Patina Progressive)

```mermaid
flowchart LR
    A([Inline Address Form: Patina mode]) --> B[Submit with errors]
    B --> C["validateAddress()"]
    C --> D{Has errors}
    D -->|Yes| E["pickFirstError(): show FIRST error only"]
    E --> F([Form: single amber error shown])
    F --> G[Fix first error + resubmit]
    G --> H{More errors?}
    H -->|Yes| I[Show next error]
    H -->|No| J[Proceed to AVS]
```

### 3.7 Guest Inline Form -- Validation Errors (CD Simultaneous)

```mermaid
flowchart LR
    A([Inline Address Form: Today]) --> B[Submit with errors]
    B --> C["validateAddress()"]
    C --> D{Has errors}
    D -->|Yes| E[Show ALL errors simultaneously]
    E --> F([Form: all red error messages shown])
```

### 3.8 Signed-In -- Saved Address Selection (Carousel)

```mermaid
flowchart LR
    A([Checkout: signed-in user]) --> B{abAddressBook?}
    B -->|false| C([Address card carousel])
    C --> D[Radio-select an address]
    D --> E[Address applied]
    E --> F([Continue to Delivery])
```

### 3.9 Signed-In -- A/B Address Book (Single Card Mode)

```mermaid
flowchart LR
    A([Checkout: signed-in user]) --> B{abAddressBook?}
    B -->|true| C([Single default address card])
    C --> D["Click 'Change >' link"]
    D --> E([AddressBookModal: 100 addresses])
    E --> F[Select different address]
    F --> G([Card updates to new selection])
```

### 3.10 Signed-In -- Change Address via Modal

```mermaid
flowchart LR
    A([Address card carousel]) --> B["Click Change Address link"]
    B --> C([AddressBookModal opens])
    C --> D[Browse / search 100 addresses]
    D --> E[Select address]
    E --> F([Modal closes: address updated])
```

### 3.11 Signed-In -- Multi-Ship

```mermaid
flowchart LR
    A([Checkout: signed-in]) --> B{multiShipDisplay enabled?}
    B -->|Yes| C["Click Ship to Multiple Addresses"]
    C --> D([MultiShipPanel])
    D --> E[Assign address per item]
    E --> F[Items grouped by destination]
    F --> G([Continue to Payment])
```

### 3.12 Rush Shipping -- Standard Selected

```mermaid
flowchart LR
    A([Delivery section]) --> B{rushShippingToggle && eligible?}
    B -->|Yes| C([Standard vs Next-Day radio])
    C --> D[Select Standard]
    D --> E[shippingSpeed = standard]
    E --> F[No surcharge applied]
```

### 3.13 Rush Shipping -- Next-Day Selected (Eligible)

```mermaid
flowchart LR
    A([Delivery section]) --> B{rushShippingToggle && eligible?}
    B -->|Yes| C([Standard vs Next-Day radio])
    C --> D[Select Next-Day]
    D --> E["shippingSpeed = 'nextDay'"]
    E --> F[$27.50 surcharge added to totals]
```

### 3.14 Rush Shipping -- WG Items Block Rush

```mermaid
flowchart LR
    A([Delivery section]) --> B{Has White Glove items?}
    B -->|Yes| C[Rush shipping option hidden]
    C --> D[Standard shipping only]
```

### 3.15 CYODD -- Perishable Calendar Picker

```mermaid
flowchart LR
    A([Delivery section]) --> B{cyoddDisplay='on' && has perishables?}
    B -->|Yes| C([DeliveryDatePicker inline calendar])
    C --> D[Route-filtered available dates]
    D --> E[Select delivery date]
    E --> F[Date locked for perishable group]
```

### 3.16 Gift Options -- Wrap and Message via Button

```mermaid
flowchart LR
    A([Delivery section]) --> B{giftOptionsDisplay?}
    B -->|'button'| C[Gift Options button visible]
    C --> D[Click button]
    D --> E([GiftOptionsModal])
    E --> F[Add gift message + select wrap]
    F --> G[Save]
    G --> H([Gift indicator shown on items])
```

### 3.17 Gift Options -- Inline Card

```mermaid
flowchart LR
    A([Delivery section]) --> B{giftOptionsDisplay?}
    B -->|'card'| C([Gift options card inline])
    C --> D[Toggle gift message on/off]
    D --> E[Enter message text]
```

### 3.18 Shipment Consolidation -- Ship Together

```mermaid
flowchart LR
    A([Delivery groups rendered]) --> B{shipmentConsolidation enabled?}
    B -->|Yes| C{Overlapping delivery windows?}
    C -->|Yes| D([Ship-together option shown])
    D --> E[User selects consolidated shipping]
    E --> F[Windows merged into single delivery]
```

### 3.19 Address Verification -- Close Match

```mermaid
flowchart LR
    A([Checkout]) --> B[Enter address]
    B --> C{AVS check}
    C -->|Close match| D[AddressVerificationModal shows suggested + entered]
    D --> E{User choice}
    E -->|Use suggested| F["Update address to suggested"]
    E -->|Use as entered| G["Keep original address"]
    F --> H([Continue to payment])
    G --> H
```

### 3.20 Address Verification -- Not Found

```mermaid
flowchart LR
    A([Checkout]) --> B[Enter address]
    B --> C{AVS check}
    C -->|Not found| D[AddressVerificationModal shows warning]
    D --> E{User choice}
    E -->|Edit address| F["Return to address form"]
    E -->|Use as entered| G["Accept unverified address"]
    F --> A
    G --> H([Continue to payment])
```
