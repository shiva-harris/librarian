# Flowchart 13 — Registry Completion

> Source: `RegistryCompletionBanner.jsx`, `CartItemRow.jsx`, `SignInBanner.jsx`, `App.jsx`, `roomPresets.js`
> Added: v1.0.8.52

---

## 13.1 — Preset Load + Auto Sign-In

```mermaid
flowchart LR
  A([User selects "Complete the Registry" preset]) --> B[buildPresetCart stamps completionDiscount + completionWindowEnd + completionExcluded on items]
  B --> C[cart.loadCart called with 14 items]
  C --> D{preset.registrant defined?}
  D -->|Yes| E[setIsSignedIn true\nsetSignedInUser Nadia Graham\nnadia.graham@example.com]
  D -->|No| F[No auto sign-in]
  E --> G([Cart page renders — Nadia is signed in])
  F --> G
```

---

## 13.2 — RegistryCompletionBanner Render Decision

```mermaid
flowchart TD
  A{DS.isPatina?} -->|No| Z([Banner hidden — Today shows nothing at cart])
  A -->|Yes| B{registryItems.length > 0?}
  B -->|No| Z
  B -->|Yes| C{registryCompletion?}
  C -->|'eligible'| D{firstItem.completionWindowEnd exists?}
  C -->|'expired'| E([Expired state: window closed message])
  C -->|'off'| Z
  D -->|No| Z
  D -->|Yes| F([Eligible state: discount confirmed + availability rows])
```

---

## 13.3 — Eligible Banner: Per-Item Availability Rows

```mermaid
flowchart TD
  A([Banner eligible state]) --> B[Render section label: YOUR WEDDING REGISTRY\nor YOUR occasionWord REGISTRY]
  B --> C[Render: 15% registry discount applied]
  C --> D[Render: Valid until windowEndDisplay]
  D --> E{unavailableItems.length > 0?}
  E -->|Yes| F[For each unavailable item: render 48px thumbnail + name]
  F --> G{item.attributes.nla?}
  G -->|Yes| H[Copy: No longer available — this item won't ship with your order]
  G -->|No| I{item.attributes.backorder?}
  I -->|Yes| J{backorderDate parseable?}
  J -->|Yes| K[Copy: Ships around Month Year when restocked. Your 15% discount applies when it ships.]
  J -->|No| L[Copy: Backordered — ships when restocked. Your 15% discount applies when it ships.]
  E -->|No| M[Skip availability section]
  H --> N{excludedCount > 0?}
  K --> N
  L --> N
  M --> N
  N -->|Yes| O[Footer: N item\(s\) ship at standard pricing. + What's excluded? popover]
  N -->|No| P([Banner complete])
  O --> P
```

---

## 13.4 — CartItemRow Backorder 60-Day Gate

```mermaid
flowchart LR
  A[item.attributes.backorder = true] --> B{backorderDate present and parseable?}
  B -->|No| C[backorderDaysOut = 0]
  B -->|Yes| D[backorderDaysOut = \(backorderDate - now\) / ms_per_day]
  C --> E{backorderDaysOut >= 60?}
  D --> E
  E -->|Yes| F[isBackorder = true\nShow amber ◷ Backordered in delivery bar]
  E -->|No| G[isBackorder = false\nItem shows as normal — longer delivery window only]
  F --> H{isCompletionItem?}
  H -->|Yes| I[Append: Your 15% discount applies when it ships.]
  H -->|No| J([Standard backorder copy])
```

---

## 13.5 — Excluded Items Filter

```mermaid
flowchart LR
  A[All registry items] --> B{i.attributes.completionExcluded?}
  B -->|No| C[Item eligible for 15% discount]
  B -->|Yes| D{i.attributes.nla?}
  D -->|Yes| E[Item counted as NLA only\nNot counted in excludedCount]
  D -->|No| F[Item counted in excludedCount\nShown in excluded footnote]
```

---

## 13.6 — SignInBanner Completion State

```mermaid
flowchart TD
  A{isSignedIn?} -->|No| Z([Standard sign-in prompt])
  A -->|Yes| B{registryCompletion?}
  B -->|'eligible'| C([Welcome back, Nadia — your 15% registry discount is applied and ready to go.])
  B -->|'expired'| D{completionWindowEnd present?}
  B -->|'off'| E([Standard signed-in greeting])
  D -->|No| F[daysSinceExpiry = Infinity]
  D -->|Yes| G[daysSinceExpiry = \(now - expiredDate\) / ms_per_day]
  F --> H{daysSinceExpiry <= 30?}
  G --> H
  H -->|Yes| I([Welcome back, Nadia — your completion discount window has closed, but your registry items are still here.])
  H -->|No| E
```

---

## 13.7 — URL Param Entry Path

```mermaid
flowchart LR
  A([URL: ?preset=registryCompletion]) --> B[Parse URL params on mount]
  B --> C[preset = PRESET_MAP\['registryCompletion'\]]
  C --> D[buildPresetCart + cart.loadCart]
  D --> E[Apply preset.settingsOverride\nregistryCompletion: eligible\nregistryCompletionContext: true\nregistryDisplay: badge]
  E --> F{preset.registrant defined?}
  F -->|Yes| G[Auto sign-in as Nadia Graham]
  F -->|No| H[No sign-in]
  G --> I([Cart page: signed in, banner visible, discount active])
  H --> I
```
