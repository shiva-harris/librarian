# Feature Toggle Paths Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

23 diagrams covering every feature toggle: Sale Mode, Holiday Mode, Donation Widget placement, Promo Viz, Registry Display modes, Cart Sort Order, Saved For Later Display, Chat Widget per-page toggles, Split Tender, Financing Choice, Rush Shipping, Key Rewards Enrollment, Address Verification, B2B Selective Checkout, Shipment Consolidation, Dark Mode, Express Checkout, Styling Mode switch, CYODD Display, Gift Options Display, Simulation toggles, A/B Address Book, and Device Preview.

**Source:** `src/App.jsx`, `src/components/controls/ControlPanel.jsx`

---

### 11.1 Sale Mode ON vs OFF

```mermaid
flowchart TD
    A{saleMode?}
    A -->|true| B[Sale banner shown on cart]
    B --> C[Sale-priced items show strikethrough]
    C --> D[Sale badge on eligible items]
    A -->|false| E[No sale banner]
    E --> F[Regular pricing only]
```

### 11.2 Holiday Mode ON vs OFF

```mermaid
flowchart TD
    A{holidayMode?}
    A -->|true| B[Holiday urgency banner]
    B --> C[Delivery cutoff messaging]
    C --> D["Holiday-themed copy"]
    A -->|false| E[No holiday banner]
    E --> F[Standard delivery messaging]
```

### 11.3 Donation Widget ON vs OFF + Placement

```mermaid
flowchart TD
    A{donationWidget?}
    A -->|true| B{donationPlacement?}
    B -->|center| C([Donation banner: center of cart])
    B -->|sidebar| D([Donation widget: order summary sidebar])
    B -->|checkout| E([Donation widget: checkout page])
    A -->|false| F[No donation widget anywhere]
```

### 11.4 Promo Viz ON vs OFF

```mermaid
flowchart TD
    A{promoViz?}
    A -->|true| B[Inline promo messages on eligible items]
    B --> C["Per-item savings shown"]
    A -->|false| D[No inline promo messaging]
```

### 11.5 Registry Display Modes

```mermaid
flowchart TD
    A{registryDisplay?}
    A -->|off| B[No registry UI]
    A -->|badge| C[Registry ribbon badge on items]
    A -->|grouped| D[Items grouped under registry header]
    A -->|card| E[Full registry card with details]
```

### 11.6 Cart Sort Order

```mermaid
flowchart TD
    A{cartSortOrder?}
    A -->|added| B[Items in order added to cart]
    A -->|delivery| C[Items grouped by delivery type]
    C --> D[6 delivery type groups]
```

### 11.7 Saved For Later Display

```mermaid
flowchart TD
    A{savedForLaterDisplay?}
    A -->|rows| B[Saved items as row list]
    A -->|cards| C[Saved items as card grid]
```

### 11.8 Chat Widget Per-Page Toggles

```mermaid
flowchart TD
    A{Which page?}
    A -->|Cart| B{chatCart?}
    B -->|true| C([Chat FAB visible on cart])
    B -->|false| D[No chat on cart]
    A -->|Checkout| E{chatCheckout?}
    E -->|true| F([Chat FAB on checkout])
    E -->|false| G[No chat on checkout]
    A -->|Furniture| H{chatFurnitureCheckout?}
    H -->|true| I([Chat FAB on furniture checkout])
    H -->|false| J[No chat on furniture checkout]
    A -->|Confirmation| K{chatConfirmation?}
    K -->|true| L([Chat FAB on confirmation])
    K -->|false| M[No chat on confirmation]
```

### 11.9 Split Tender Toggle ON vs OFF

```mermaid
flowchart TD
    A{splitPaymentToggle?}
    A -->|true| B["'+ Split across 2 cards' link visible"]
    B --> C[User can add second card]
    A -->|false| D[Single card only]
    D --> E[No split payment link]
```

### 11.10 Financing Choice Toggle ON vs OFF

```mermaid
flowchart TD
    A{financingChoiceToggle?}
    A -->|true| B{Key Rewards + >= $750?}
    B -->|Yes| C([Financing choice card shown])
    B -->|No| D[No card: not eligible]
    A -->|false| E[Never show financing choice]
```

### 11.11 Rush Shipping Toggle ON vs OFF

```mermaid
flowchart TD
    A{rushShippingToggle?}
    A -->|true| B{All items rush-eligible?}
    B -->|Yes| C([Standard vs Next-Day radio])
    B -->|No: has WG| D[Rush option hidden]
    A -->|false| E[No rush shipping option]
```

### 11.12 Key Rewards Enrollment Toggle ON vs OFF

```mermaid
flowchart TD
    A{keyRewardsEnrollment?}
    A -->|true| B{User not using Key card?}
    B -->|Yes| C([Phone enrollment strip shown])
    B -->|No: already Gold| D[Skip: already member]
    A -->|false| E[No enrollment widget]
```

### 11.13 Address Verification Toggle ON vs OFF

```mermaid
flowchart TD
    A{addressVerification?}
    A -->|true| B[AVS runs after address entry]
    B --> C{Result: verified/closeMatch/notFound}
    A -->|false| D[Skip AVS entirely]
    D --> E[Proceed directly to next step]
```

### 11.14 B2B Selective Checkout Toggle ON vs OFF

```mermaid
flowchart TD
    A{b2bSelectiveCheckout?}
    A -->|true| B{User is B2B?}
    B -->|Yes| C[Per-item checkboxes on cart]
    C --> D[Only checked items proceed to checkout]
    B -->|No| E[No effect for non-B2B]
    A -->|false| F[All items always go to checkout]
```

### 11.15 Shipment Consolidation Toggle ON vs OFF

```mermaid
flowchart TD
    A{shipmentConsolidation?}
    A -->|true| B{Any overlapping windows?}
    B -->|Yes| C([Ship-together option offered])
    B -->|No| D[No consolidation possible]
    A -->|false| E[Never offer consolidation]
```

### 11.16 Dark Mode Toggle (Patina Only)

```mermaid
flowchart TD
    A{Dark mode enabled?}
    A -->|true| B{stylingMode = patina?}
    B -->|Yes| C["CSS injection: .patina-dark wrapper"]
    C --> D["Canvas: #1a1714, cards: #242120"]
    C --> E["getDarkBrandColor() for brand accents"]
    B -->|No| F[Dark mode ignored: Patina only]
    A -->|false| G[Light mode: default palette]
```

### 11.17 Express Checkout Toggle ON vs OFF

```mermaid
flowchart TD
    A{Express checkout enabled?}
    A -->|true| B([Apple Pay + PayPal buttons in order summary])
    A -->|false| C[No express checkout buttons]
```

### 11.18 Styling Mode Switch

```mermaid
flowchart TD
    A{stylingMode?}
    A -->|currentDesign| B[Flat, no rounded corners, no shadows]
    B --> B1[3-step accordion checkout]
    B --> B2[Production-matching guest forms]
    A -->|patina| D[Flat but warm, polished, spacious]
    D --> D1[All sections visible checkout]
    D --> D2[Furniture checkout auto-routing for WG]
    D --> D3[Dark mode available]
```

### 11.19 CYODD Display Toggle

```mermaid
flowchart TD
    A{cyoddDisplay?}
    A -->|on| B{Has perishable items?}
    B -->|Yes| C([DeliveryDatePicker calendar shown])
    B -->|No| D[No calendar: no perishables]
    A -->|off| E[Standard delivery window only]
```

### 11.20 Gift Options Display Mode

```mermaid
flowchart TD
    A{giftOptionsDisplay?}
    A -->|button| B([Gift Options button opens modal])
    A -->|card| C([Inline gift options card])
    A -->|off| D[No gift options shown]
```

### 11.21 Simulation Toggles -- Error Testing

```mermaid
flowchart TD
    A{Error simulation toggles}
    A --> B{simulateServerError}
    B -->|on| B1(["500 crash recovery screen"])
    A --> C{simulateDecline}
    C -->|on| C1([Payment declined banner])
    A --> D{simulateCvvError}
    D -->|on| D1([CVV mismatch banner])
    A --> E{simulateInsufficientFunds}
    E -->|on| E1([Insufficient funds banner])
    A --> F{simulateSessionTimeout}
    F -->|on| F1([30s inactivity timeout overlay])
```

### 11.22 A/B Address Book Toggle

```mermaid
flowchart TD
    A{abAddressBook?}
    A -->|true| B([Single default card + Change > link])
    B --> C[Opens AddressBookModal on click]
    A -->|false| D([Multi-card carousel with radio select])
    D --> E[Change Address link for full modal]
```

### 11.23 Device Preview Mode

```mermaid
flowchart TD
    A{devicePreview?}
    A -->|mobile| B["375x812 device frame"]
    B --> C[Single-column layouts]
    C --> D[Mobile-specific overrides]
    A -->|tablet| E["768x1024 device frame"]
    A -->|off| F[Full desktop viewport]
```
