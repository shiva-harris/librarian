# TODO — Active Items


> Created: 2026-03-15 | Last updated: 2026-03-28 | v1.0.3.0

_No active items. All clear._

---

## Completed Items (archived)

> These items are done and verified. Kept here for reference.

- [x] **Sale Event Banner — Drop SAVE40 + simplify copy** — Removed fake promo code and triple-stacked offers. Headline: "Up to 40% Off — Premiere Event" (WSI's actual quarterly sale event name). Body: "Save on select regular-priced furniture, bedding, and decor." No fake promos, no free shipping claim.
- [x] **Gift Cards — Cross-brand redemption codified** — BUSINESS-RULES.md §6 and §15: any brand's gift card redeemable on any other brand within same market (US ↔ US, CA ↔ CA). No cross-market.
- [x] **Gift Cards — Cross-brand rule surfaced in UI** — GiftCardModal info banner, CheckoutPage gift card tooltip, Canadian card note.
- [x] **"Give us feedback" link** — Wired with inline placeholder. Click shows "✓ Thank you for your feedback!" with 3s auto-reset. (Production uses Verint Comment Card in a new browser window — we'll do better.)
- [x] **"*Exclusions apply" link** — Inline promo exclusions popover: excluded categories, contextual to active promo code, shipping note for free-shipping promos.
- [x] **Secure Checkout — Today** — Footer "Secure Checkout" is dead text with no onClick. Matches production exactly.
- [x] **Secure Checkout — Patina** — 4-card reassurance popup with sky blue icons and honest tokenization copy. Net-new feature.
- [x] **Promo Viz** — Toggle-able per-item promo messages on eligible cart items. Excludes clearance, final sale, personalized, gift cards, donations, swatches. Amber Tag icon.
- [x] **Config Import via JSON** — Debug Tools → Import Config reads a JSON file and applies all settings, cart state, brand, and scenario. Export also complete.
- [x] **Allstate B2B suppression** — B2B users see no protection plans; plans auto-removed on B2B sign-in with toast. Codified in BUSINESS-RULES.md §7.
- [x] **VALUE-PROP.md** — Created. Stakeholder value proposition with real examples.
- [x] **Associate account & discount** — 40% off (20% electrics, 20% sale). Promo field locked. Order Summary line item.
- [x] **Gift card & reward cert line items** — Order Summary displays count and total for applied GCs and reward certs.
- [x] **Codify B2B Allstate ineligibility** — BUSINESS-RULES.md §7: suppression, sign-in edge case, notification.
