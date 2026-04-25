# Identity & Sign-In Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

18 diagrams covering every sign-in path: guest checkout, email/password for consumer tiers (Gold, Silver, No Tier), B2B tiers (Gold, Diamond, Platinum), associate accounts, social OAuth (Google, Apple), magic link, forgot password flows, and validation errors.

**Source:** `src/components/checkout/CheckoutSignInGate.jsx`, `src/components/layout/SignInModal.jsx`

---

### 1.1 Guest Checkout (Email Only)

```mermaid
flowchart LR
    A([Cart Page]) --> B[Click Checkout]
    B --> C{isSignedIn?}
    C -->|No| D([Sign-In Gate Modal])
    D --> E[Enter email address]
    E --> F[Click Continue as Guest]
    F --> G([Guest Confirm Screen])
    G --> H[Click Continue]
    H --> I["onComplete({action:'guest', email})"]
    I --> J([Checkout Page with Inline Forms])
```

### 1.2 Email/Password Sign-In -- Consumer Gold

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Enter email]
    B --> C[Submit email]
    C --> D{Account exists?}
    D -->|Yes| E([Password Screen])
    E --> F[Enter password]
    F --> G{Password valid?}
    G -->|Yes| H[1000ms auth delay]
    H --> I["onComplete({action:'signIn', user})"]
    I --> J{User is Gold tier}
    J --> K([Checkout: earnRate=5%])
```

### 1.3 Email/Password Sign-In -- Consumer Silver

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Enter email]
    B --> C[Submit: account found]
    C --> D([Password Screen])
    D --> E[Enter valid password]
    E --> F[Auth success]
    F --> G{User is Silver tier}
    G --> H([Checkout: earnRate=2%])
```

### 1.4 Email/Password Sign-In -- Consumer No Tier

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Enter email]
    B --> C[Submit: account found]
    C --> D([Password Screen])
    D --> E[Enter valid password]
    E --> F[Auth success]
    F --> G{No rewards tier}
    G --> H([Checkout: enrollment widget visible])
    H --> I[KeyRewardsEnrollment phone strip]
```

### 1.5 Email/Password Sign-In -- B2B Gold

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B["Enter B2B email (b2b domain)"]
    B --> C[Submit: account found]
    C --> D([Password Screen])
    D --> E[Enter valid password]
    E --> F[Auth: B2B account detected]
    F --> G[Strip protection plans from cart]
    G --> H{B2B Gold tier}
    H --> I([Checkout: tax exemption + B2B pricing])
```

### 1.6 Email/Password Sign-In -- B2B Diamond

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Enter B2B email]
    B --> C[Account found]
    C --> D[Enter valid password]
    D --> E[Auth: B2B Diamond tier]
    E --> F[Strip protection plans]
    F --> G([Checkout: Diamond tier pricing + tax exempt])
```

### 1.7 Email/Password Sign-In -- B2B Platinum

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Enter B2B email]
    B --> C[Account found]
    C --> D[Enter valid password]
    D --> E[Auth: B2B Platinum tier]
    E --> F[Strip protection plans]
    F --> G([Checkout: Platinum pricing + tax exempt])
```

### 1.8 Email/Password Sign-In -- Associate (WSI Employee)

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B["Enter associate email (@wsgc.com)"]
    B --> C[Account found]
    C --> D[Enter valid password]
    D --> E[Auth: associate account]
    E --> F([Checkout: employee discount + promo field locked])
```

### 1.9 Social Sign-In -- Google

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Click Google button]
    B --> C["socialLoading = 'google'"]
    C --> D[1000ms simulated OAuth]
    D --> E["onComplete({action:'signIn', method:'google'})"]
    E --> F([Checkout Page])
```

### 1.10 Social Sign-In -- Apple

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Click Apple button]
    B --> C["socialLoading = 'apple'"]
    C --> D[1000ms simulated OAuth]
    D --> E["onComplete({action:'signIn', method:'apple'})"]
    E --> F([Checkout Page])
```

### 1.11 Magic Link Sign-In

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Enter email]
    B --> C[Account found]
    C --> D([Password Screen])
    D --> E[Click Forgot Password]
    E --> F([Forgot Password Screen])
    F --> G["Select Magic Link radio"]
    G --> H[Click Continue]
    H --> I(["Magic Link Screen: Check your email"])
    I --> J["Click Open in Email App"]
    J --> K["onComplete({action:'signIn'})"]
    K --> L([Checkout Page])
```

### 1.12 Wrong Password -- Error and Retry

```mermaid
flowchart LR
    A([Password Screen]) --> B["Enter 'wrong' as password"]
    B --> C{password === 'wrong'}
    C -->|Yes| D["Error: The password you entered is incorrect."]
    D --> E([Password Screen: error shown])
    E --> F[Enter correct password]
    F --> G{Valid password}
    G -->|Yes| H[Auth success]
    H --> I([Checkout Page])
```

### 1.13 Empty Password -- Validation Error

```mermaid
flowchart LR
    A([Password Screen]) --> B[Submit with empty field]
    B --> C{password empty?}
    C -->|Yes| D["Error: Please enter your password."]
    D --> E([Password Screen: error shown])
```

### 1.14 Invalid Email -- Validation Error

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Enter invalid email]
    B --> C{EMAIL_RE test fails}
    C -->|Yes| D["Error: Please enter a valid email address."]
    D --> E([Sign-In Gate: error shown])
```

### 1.15 Forgot Password -- Code Entry Flow

```mermaid
flowchart LR
    A([Password Screen]) --> B[Click Forgot Password]
    B --> C([Forgot Password Screen])
    C --> D["Select Code radio"]
    D --> E[Click Continue]
    E --> F([Code Entry Screen])
    F --> G[Enter 6 digits]
    G --> H{All 6 filled?}
    H -->|Yes| I([New Password Screen])
    I --> J[Enter + confirm password]
    J --> K{Passwords match?}
    K -->|Yes| L["onComplete({action:'signIn'})"]
    L --> M([Checkout Page])
```

### 1.16 Forgot Password -- Code Entry Incomplete

```mermaid
flowchart LR
    A([Code Entry Screen]) --> B[Submit with < 6 digits]
    B --> C["Error: Please enter the full 6-digit code."]
    C --> D([Code Entry Screen: error shown])
```

### 1.17 New Password -- Mismatch Error

```mermaid
flowchart LR
    A([New Password Screen]) --> B[Enter mismatched passwords]
    B --> C{Passwords match?}
    C -->|No| D["Error: Passwords do not match."]
    D --> E([New Password Screen: error shown])
```

### 1.18 Sign-In Gate -- Cancel

```mermaid
flowchart LR
    A([Sign-In Gate]) --> B[Click X or close]
    B --> C["onComplete({action:'cancel'})"]
    C --> D([Cart Page: no navigation])
```
