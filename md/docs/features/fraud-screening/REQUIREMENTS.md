# Requirements: Fraud Screening & Prevention

> Created: 2026-03-30 | Last updated: 2026-03-30 | v1.0.8.17

| Field | Value |
|-------|-------|
| **Ticket** | FRAUD-001 |
| **Status** | Production Reference 🏢 |
| **Components** | N/A (upstream of checkout UI) |
| **Epic** | Security & Payments |
| **Priority** | P0 |

---

## Overview

WSI uses two third-party fraud screening partners that operate at different layers of the
customer journey. **Accertify** handles account-level and transaction-level fraud detection —
everything from suspicious account creation to gift card abuse to real-time order screening
at Place Order. **Ping Identity** handles identity risk scoring — evaluating the likelihood
that a login attempt or sensitive page visit is fraudulent based on device intelligence,
behavioral analytics, and network signals.

Neither system is visible to the customer unless fraud is detected. The entire screening
pipeline runs silently behind the checkout UI — a customer placing a legitimate order
never knows it happened.

**Patina does not simulate fraud screening.** All orders auto-approve. This document describes
the production fraud architecture for stakeholder reference, integration planning, and
checkout flow documentation. See also: BUSINESS-RULES.md §30 (Fraud & Security).

---

## Accertify — Account & Retail Fraud

Accertify is an American Express-backed enterprise fraud platform that combines machine
learning, device intelligence, rules engines, and consortium data to detect fraud across
the full customer lifecycle. WSI uses several Accertify modules:

### Module 1: Account Creation Logging

| Field | Detail |
|-------|--------|
| **Trigger** | Customer submits the Create Account form |
| **What Accertify sees** | Email address, device fingerprint, IP/geolocation, browser metadata, account velocity (how many accounts from this device/IP in the last N hours) |
| **Risk signals** | Disposable email domains, VPN/proxy detection, rapid account creation from same device, email patterns matching known fraud rings |
| **Outcome** | Risk score attached to the new account. High-risk accounts may be flagged for manual review or restricted from certain actions (e.g., gift card purchases) |

### Module 2: Login Logging

| Field | Detail |
|-------|--------|
| **Trigger** | Customer authenticates (email + password, social sign-in, magic link) |
| **What Accertify sees** | Login method, device fingerprint, IP/geolocation, time-of-day pattern, login velocity, credential stuffing indicators |
| **Risk signals** | Unfamiliar device + familiar account, brute-force patterns, credential dumps (known compromised email/password pairs), geographic impossibility (login from NYC, then Tokyo 10 minutes later) |
| **Outcome** | Login event logged with risk metadata. Correlated with downstream events (order placement within N minutes of suspicious login = escalated risk) |

### Module 3: Gift Card Balance Inquiry

| Field | Detail |
|-------|--------|
| **Trigger** | Customer checks gift card balance (web or API) |
| **What Accertify sees** | Card number (masked), device fingerprint, inquiry velocity, pattern analysis |
| **Risk signals** | Rapid sequential balance checks across multiple card numbers (fraud ring testing stolen cards), automated/scripted requests, non-browser user agents |
| **Why it matters** | Fraudsters use balance inquiry endpoints to validate stolen gift card numbers before draining them. A burst of 50 balance checks from one device in 2 minutes is not a customer — it's a bot |

### Module 4: Gift Card Purchase

| Field | Detail |
|-------|--------|
| **Trigger** | Customer adds gift cards to cart and proceeds to payment |
| **What Accertify sees** | Gift card quantity, total gift card value, payment method, device fingerprint, account age, purchase history |
| **Risk signals** | New account + high-value gift card purchase, bulk gift card orders (10+ cards), gift card as sole cart item with expedited shipping, mismatched billing/shipping, known fraud patterns |
| **Outcome** | Orders exceeding risk thresholds may be held for manual review. Some retailers cap gift card purchase quantities for new accounts |

### Module 5: Gift Card Redemption

| Field | Detail |
|-------|--------|
| **Trigger** | Customer applies a gift card to an order at checkout |
| **What Accertify sees** | Card number (masked), redemption amount, account applying the card, device fingerprint, card acquisition source |
| **Risk signals** | Redemption of cards reported stolen, rapid multi-card redemption (draining multiple cards in one session), redemption from a device/account flagged in balance inquiry screening |
| **Outcome** | Flagged redemptions may be blocked or the order held. Gift card fraud is one of the highest-loss categories in retail |

### Module 6: Order Placement Screening

| Field | Detail |
|-------|--------|
| **Trigger** | Customer clicks Place Order (the final fraud gate) |
| **What Accertify sees** | Full order payload — items, quantities, prices, payment method, billing address, shipping address, device fingerprint, session history, account risk score, all prior signals from modules 1–5 |
| **Risk signals** | Signal correlation is the key differentiator. A single suspicious signal (new device) might pass. But new device + new account + high-value order + gift card payment + expedited shipping + mismatched addresses = automatic hold |
| **Decision** | Approve / Review / Decline. Most orders auto-approve in <200ms. Flagged orders enter a manual review queue. Declined orders show a generic error (never "fraud detected") |
| **Latency** | Real-time. The Place Order button should feel instant — Accertify's decision comes back before the confirmation page renders |

### Accertify Platform Capabilities

| Capability | Description |
|------------|-------------|
| **Device Intelligence** | Collects hundreds of data points about device, connection, and location. Analyzed in real-time against billions of consortium data points |
| **Machine Learning** | Self-learning models trained on merchant-specific fraud patterns. Improves over time without manual rule tuning |
| **Community Insights** | Consortium data from the Accertify network — a device flagged at one merchant raises its risk score across all merchants |
| **Chargeback Management** | Downstream workflows to dispute and recover fraudulent chargebacks |
| **Returns Abuse** | Distinguishes between legitimate returns, excessive returners, and policy abusers |

---

## Ping Identity — Identity Risk Scoring

Ping Identity provides identity-layer risk scoring via **PingOne Protect**. Where Accertify
focuses on transactions and account activity, Ping focuses on the identity itself — is the
person behind the screen who they claim to be?

### Integration Point 1: Login Risk Scoring

| Field | Detail |
|-------|--------|
| **Trigger** | Customer authenticates via any method |
| **What Ping evaluates** | Device reputation (has this device been involved in fraud?), user behavior baseline (is this login pattern normal for this account?), network risk (VPN, proxy, Tor, unusual geolocation), behavioral biometrics (typing cadence, mouse movement) |
| **Risk score** | Numeric score correlating to Low / Medium / High risk |
| **Low risk** | Familiar device, familiar location, normal behavior → authenticate normally |
| **Medium risk** | Unfamiliar device but familiar location → step-up authentication (MFA prompt, email verification) |
| **High risk** | Unfamiliar device + unfamiliar location + behavioral anomalies → block or require high-assurance verification (selfie + document) |

### Integration Point 2: Sensitive Page Visit Scoring

| Field | Detail |
|-------|--------|
| **Trigger** | Authenticated customer visits a sensitive page: payment method management, address book changes, password reset, gift card balance |
| **What Ping evaluates** | Continuous session risk — not just at login, but throughout the session. If a user logged in normally but then navigates to payment settings from a suddenly-different IP, the risk score updates in real-time |
| **Session telemetry** | Behavioral biometrics, mouse/touch patterns, scroll velocity, interaction cadence — deviations from the user's established baseline trigger re-evaluation |
| **Outcome** | If session risk exceeds threshold, Ping can trigger: re-authentication prompt, CAPTCHA challenge, session termination, or silent flagging for the fraud team |

### PingOne Protect Capabilities

| Capability | Description |
|------------|-------------|
| **Risk Predictors** | Multiple signal types combined into composite risk scores: device, network, behavior, velocity, geolocation |
| **Adaptive Friction** | Only introduces verification steps when risk demands it — legitimate users see zero friction |
| **Continuous Evaluation** | Shifts from point-in-time (login only) to continuous verification throughout the session |
| **Bot Detection** | Identifies automated scripts, headless browsers, emulators, and credential-stuffing tools |
| **SDK/API Integration** | Embeddable via JavaScript SDK for web, native SDKs for mobile |

---

## Signal Correlation: How Accertify + Ping Work Together

The two systems operate independently but their signals correlate at the order-screening
layer. The flow:

```
Customer visits site
  → Ping: evaluates session risk (device, behavior, network)
  → Customer logs in
    → Ping: login risk score (Low/Medium/High)
    → Accertify: login event logged (device, IP, method, velocity)
  → Customer browses, adds to cart
    → Ping: continuous session telemetry
  → Customer visits checkout
    → Ping: sensitive page scoring (payment entry)
  → Customer clicks Place Order
    → Accertify: full order screening
      - Incorporates: account risk score, login signals, session signals,
        order value, payment method, address match, gift card signals,
        device intelligence, consortium data
    → Decision: Approve (< 200ms) / Review / Decline
```

The critical insight: a login that Ping scored as "medium risk" (unfamiliar device) combined
with an order that Accertify sees as "new account + high-value + gift card payment" produces
a much stronger fraud signal together than either would alone.

---

## Simulated vs Production Behavior

| Aspect | Production | Patina |
|--------|-----------|--------|
| Login risk scoring | Ping evaluates every login | Not simulated — all logins succeed |
| Account creation screening | Accertify logs and scores | Not simulated — all accounts created |
| Gift card fraud detection | Accertify monitors balance/purchase/redeem | Not simulated — all gift cards accepted |
| Order placement screening | Accertify real-time decision (approve/review/decline) | Not simulated — all orders auto-approve |
| Sensitive page monitoring | Ping continuous session telemetry | Not simulated — no session risk tracking |
| Fraud decline UX | Generic error message (never reveals fraud detection) | Not simulated — could add as a future toggle |
| Manual review queue | Flagged orders enter analyst queue | Not simulated |

**Future toggle opportunity:** A "Fraud Screening" setting in the Control Panel could
simulate order decline scenarios (card flagged, address mismatch, velocity limit exceeded)
to test the error UX. The generic error message pattern is important — a well-designed
fraud decline is indistinguishable from a payment processing error.

---

## Dependencies

- **BUSINESS-RULES.md §30** — High-level fraud & security rules (cross-reference)
- **Checkout Error States** — The fraud decline UX uses the same error banner as payment failures
- **Gift Card Quick Add / Redemption** — Gift card fraud modules integrate at these touchpoints
- **Social Sign-In / Magic Link** — Login methods that Ping evaluates for risk scoring
- **Payment Method Modal** — Sensitive page that triggers Ping session scoring
