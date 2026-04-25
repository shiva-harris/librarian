# Cart Routing Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

12 diagrams covering how carts route to checkout: empty cart landing, standard vs furniture checkout routing by styling mode, swatch-only orders, order ceiling blocks, B2B selective checkout, URL deep linking, share cart (copy link and email), and Memphis DC pickup.

**Source:** `src/App.jsx`

---

### 2.1 Empty Cart -- Start Shopping

```mermaid
flowchart LR
    A([App Mounts]) --> B["currentPage = 'cart'"]
    B --> C{cartLoaded && items > 0?}
    C -->|No| D([Empty Cart Landing])
    D --> E[Recently Viewed carousel]
    D --> F[Shop by Category grid]
    D --> G[Recommendations carousel]
```

### 2.2 Cart with Parcel Items -- Standard Checkout

```mermaid
flowchart LR
    A([Cart: parcel items only]) --> B[Click Checkout]
    B --> C{Subtotal < $75K}
    C -->|Yes| D{isSignedIn or guest?}
    D --> E{stylingMode?}
    E -->|Any| F{Has White Glove?}
    F -->|No| G([Standard Checkout: CheckoutPage.jsx])
```

### 2.3 Cart with WG Items -- Patina Mode -- Furniture Checkout

```mermaid
flowchart LR
    A([Cart: has WG items]) --> B[Click Checkout]
    B --> C{stylingMode?}
    C -->|Patina| D{hasWhiteGloveItems?}
    D -->|Yes| E([Furniture Checkout: FurnitureCheckoutPage.jsx])
```

### 2.4 Cart with WG Items -- Today -- Standard Checkout

```mermaid
flowchart LR
    A([Cart: has WG items]) --> B[Click Checkout]
    B --> C{stylingMode?}
    C -->|Today| D([Standard Checkout])
```

### 2.5 Swatch-Only Cart -- Swatch Checkout

```mermaid
flowchart LR
    A([Cart: swatch items]) --> B["Click Order Swatches Only"]
    B --> C["swatchCheckoutMode = true"]
    C --> D([Standard Checkout])
    D --> E["CTA: REQUEST FREE SWATCHES"]
    E --> F[600ms delay: no payment auth]
    F --> G([Confirmation Page])
```

### 2.7 Cart Over Order Ceiling -- Blocked

```mermaid
flowchart LR
    A([Cart: subtotal > $75,000]) --> B[Click Checkout]
    B --> C{Subtotal > $75K?}
    C -->|Yes| D[Show Concierge callout error]
    D --> E([Cart Page: checkout blocked])
```

### 2.8 B2B Selective Checkout -- Partial Items

```mermaid
flowchart LR
    A([Cart: B2B signed in]) --> B{b2bSelectiveCheckout enabled?}
    B -->|Yes| C[Per-item checkboxes shown]
    C --> D[User selects subset of items]
    D --> E[Click Checkout]
    E --> F[Snapshot selected items only]
    F --> G([Checkout: only selected items])
```

### 2.9 URL Deep Link -- Direct Page Load

```mermaid
flowchart LR
    A([App Mounts]) --> B{URL has params?}
    B -->|Yes| C["parseUrlParams()"]
    C --> D["setCurrentPage(params.page)"]
    D --> E([Target page loads directly])
```

### 2.10 Share Cart -- Copy Link

```mermaid
flowchart LR
    A([Cart Page]) --> B[Click Share icon]
    B --> C[ShareCartModal opens]
    C --> D[Click Copy Link tab]
    D --> E["URL with cart state copied to clipboard"]
    E --> F([Toast: Link copied])
```

### 2.11 Share Cart -- Email

```mermaid
flowchart LR
    A([Cart Page]) --> B[Click Share icon]
    B --> C[ShareCartModal opens]
    C --> D[Click Email tab]
    D --> E[Enter recipient email]
    E --> F{Valid @wsgc.com?}
    F -->|Yes| G["Cloudflare Worker sends email with cart link"]
    G --> H([Toast: Email sent])
    F -->|No| I["Validation error: domain not allowed"]
```

### 2.12 Memphis DC Pickup

```mermaid
flowchart LR
    A([Cart Page]) --> B{Associate signed in?}
    B -->|Yes| C[Memphis DC Pickup toggle ON]
    C --> D([Checkout Page])
    D --> E["Pickup address: Memphis DC"]
    E --> F([Confirmation: Pickup order])
    B -->|No| G["Toggle hidden — associate only"]
```
