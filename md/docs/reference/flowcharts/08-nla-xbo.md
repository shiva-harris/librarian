# NLA/XBO Resolution Flowcharts


> Created: 2026-03-21 | Last updated: 2026-03-29 | v1.0.7.5

10 diagrams covering inventory resolution flyout flows: NLA group summary with remove all, view alternatives and swap, keep unavailable, backorder keep/remove, partial quantity reserve, partial swap, worst case mixed resolution, single-item skip-group-summary, and double-trigger guard.

**Source:** `src/hooks/useFlyoutLogic.js`, `src/hooks/useFlyoutState.js`, `src/components/flyout/Flyout.jsx`

---

### 8.1 NLA Scenario -- Group Summary -- Remove All

```mermaid
flowchart LR
    A([Load NLA scenario]) --> B[Click Trigger Flyout]
    B --> C["triggerFlyout()"]
    C --> D([GroupSummaryScreen: NLA items listed])
    D --> E[Click Remove All]
    E --> F["handleRemoveAllNLA: queue remove for each"]
    F --> G{More groups?}
    G -->|No| H["closeFlyout() + applyAllDecisions"]
    H --> I([Cart updated: NLA items removed])
```

### 8.2 NLA Scenario -- View Alternatives -- Swap

```mermaid
flowchart LR
    A([GroupSummaryScreen: NLA]) --> B[Click See Alternatives]
    B --> C["showGroupSummary = false"]
    C --> D([ItemDetailScreen: first NLA item])
    D --> E[Click See Alternatives]
    E --> F([AlternativesPanel: carousel/stacked/grid])
    F --> G[Select replacement item]
    G --> H["queueDecision({type:'swap', replacement})"]
    H --> I[Move to next item]
```

### 8.3 NLA Scenario -- Keep Unavailable

```mermaid
flowchart LR
    A([ItemDetailScreen: NLA item]) --> B[Click Keep Item]
    B --> C["queueDecision({type:'keepBackorder'})"]
    C --> D{More items in group?}
    D -->|Yes| E([Next NLA item])
    D -->|No| F{More groups?}
    F -->|No| G([Flyout closes: items kept])
```

### 8.4 Backorder Scenario -- Keep with Revised Date

```mermaid
flowchart LR
    A([Load Backorder scenario]) --> B[Trigger Flyout]
    B --> C([GroupSummaryScreen: backorder items])
    C --> D[Click Keep All on Backorder]
    D --> E["handleKeepAllBackorder"]
    E --> F["closeFlyout()"]
    F --> G([Cart: items kept with revised delivery dates])
```

### 8.5 Backorder Scenario -- Remove Item

```mermaid
flowchart LR
    A([Backorder GroupSummary]) --> B[Click See Alternatives]
    B --> C([ItemDetailScreen: backorder item])
    C --> D[Click Remove]
    D --> E["queueDecision({type:'remove'})"]
    E --> F[Move to next item or close]
```

### 8.6 Partial Scenario -- Reserve Partial Quantity

```mermaid
flowchart LR
    A([Load Partial scenario]) --> B[Trigger Flyout]
    B --> C([ItemDetailScreen: partial item])
    C --> D["Click Reserve Available (e.g. 2 of 4)"]
    D --> E["queueDecision({type:'partial'})"]
    E --> F[Quantity reduced to available amount]
    F --> G{More items?}
    G -->|No| H([Cart: quantities adjusted])
```

### 8.7 Partial Scenario -- View Alternatives -- Swap

```mermaid
flowchart LR
    A([ItemDetailScreen: partial item]) --> B[Click See Alternatives]
    B --> C([AlternativesPanel])
    C --> D[Select full-stock replacement]
    D --> E["queueDecision({type:'swap'})"]
    E --> F([Original replaced with alternative])
```

### 8.8 Worst Case -- Mixed Resolution

```mermaid
flowchart TD
    A([Load Worst Case scenario]) --> B[Trigger Flyout]
    B --> C{NLA items present}
    C -->|Yes| D([NLA GroupSummary])
    D --> E[Resolve each NLA item]
    E --> F{Partial items?}
    F -->|Yes| G([Partial items: reserve or swap])
    G --> H{Backorder items?}
    F -->|No| H
    H -->|Yes| I([Backorder GroupSummary])
    I --> J[Keep all or review individually]
    J --> K["closeFlyout()"]
    H -->|No| K
    K --> L["applyAllDecisions()"]
    L --> M([Cart updated: toast confirmation])
```

### 8.9 NLA -- Single Item (No Group Summary)

```mermaid
flowchart LR
    A([Trigger Flyout: 1 NLA item]) --> B{group length = 1}
    B --> C["showGroupSummary = false"]
    C --> D([ItemDetailScreen directly: skip group summary])
    D --> E[Remove or swap]
```

### 8.10 Flyout -- Double Trigger Guard

```mermaid
flowchart LR
    A[User clicks Trigger Flyout] --> B{flyoutTriggered already?}
    B -->|Yes| C[Return early: no double trigger]
    B -->|No| D{unavailableItems > 0?}
    D -->|No| C
    D -->|Yes| E([Flyout opens normally])
```
