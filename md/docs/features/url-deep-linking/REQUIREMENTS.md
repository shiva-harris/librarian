# URL Deep Linking

## Description

Patina's full presentation state is encodable in the URL, making it easy to share specific
demo configurations via link. The system supports two layers of parameters:

1. **First-class params** -- short names for common state (brand, mode, page, scenario, etc.)
2. **Generic `s.*` params** -- any setting from `DEFAULT_SETTINGS` via `s.key=value`

URL params override localStorage on mount. Only non-default values appear in the URL,
keeping it clean. Default state produces a clean `/patina/` with no query string.

This enables stakeholders to share exact demo states -- "Here's a West Elm dark-mode
checkout with Holiday Mode on" becomes a single URL.

## Requirements

### First-Class Parameters

1. `brand` -- WSI brand ID (e.g., `pottery-barn`, `west-elm`, `williams-sonoma`).
   Validated against `BRAND_IDS`.
2. `mode` -- Styling mode (e.g., `currentDesign`, `polished`, `galleria`, `neon`, `slab`).
   Validated against `VALID_MODES` set.
3. `page` -- Navigation target: `cart`, `checkout`, `confirmation`, `masterCardList`.
4. `scenario` -- NLA/XBO scenario ID: validated against `SCENARIO_IDS`.
5. `preset` -- Cart Builder preset key: validated against `PRESET_MAP` keys.
6. `demo` -- Demo mode toggle: `1` or `0`.
7. `device` -- Device Preview: `desktop`, `mobile`, `tablet`.
8. `signedIn` -- Sign-in state: `1` or `0`.
9. `user` -- User type: `b2b`, `associate`, `guest`.
10. `brandColor` -- Custom brand color hex (e.g., `FF5733` or `#FF5733`). Auto-prefixes `#`.
11. `screenId` -- Screen ID for direct navigation. Takes precedence over all other params.
12. `panel` -- `0` hides the Control Panel FAB and sidebar entirely (for shareable demo
    links where the recipient should not see the Master's Bench).
13. `cart` -- Compact encoded cart items (decoded with brand context on mount).

### Generic Settings Parameters

14. Any URL parameter starting with `s.` maps to a `DEFAULT_SETTINGS` key.
15. Values are coerced to match the default's type: boolean (`'1'`/`'true'` -> true),
    number, string, or array (comma-separated).
16. Only known setting keys (present in `DEFAULT_SETTINGS`) are accepted. Unknown keys
    are silently ignored.
17. First-class aliases (`stylingMode`, `demoMode`, `devicePreview`) are promoted into
    `settingsOverrides` automatically -- you don't need to use both `mode=patina` and
    `s.stylingMode=patina`.

### URL Building (Serialization)

18. `buildUrlParams(state, defaultSettings)` serializes current state into URLSearchParams.
19. Only non-default values appear in the URL. Default state produces no query string.
20. First-class aliases are emitted as short names (`mode`, `demo`, `device`), not as `s.*`.
21. Booleans serialize as `'1'`/`'0'`. Arrays serialize as comma-joined strings.
22. Sign-in state is intentionally NOT written to the URL -- auth should start fresh on
    every page load.

### Share URL

23. `buildShareUrl(state, defaultSettings)` returns a complete URL string (e.g.,
    `https://host/patina/?brand=west-elm&mode=patina`).
24. The Share Cart modal and the `window.__PATINA.getShareUrl()` API use this function.

### Cart URL Encoding

25. Cart items encode as compact strings: `SKU:QTY|FLAGS` per item, comma-separated.
26. QTY is omitted when 1. FLAGS is omitted when none. Pipe is omitted when no flags.
27. Flag characters: `p` = personalization, `g` = gift, `w` = protectionPlan, `s` = sale,
    `b` = BOPIS.
28. Example: `PB-1010001:2|pw,PB-1020001|g` (2x item with plan + personalization, 1x gift).

### Cart URL Decoding

29. `decodeCartFromUrl(cartParam, brandId)` hydrates cart items from the compact string.
30. Each SKU is looked up in the brand's product catalog via `getCatalog(brandId)`.
31. Unknown SKUs are silently skipped.
32. Attributes are reconstructed from flags. Sale items get a 20% off placeholder price.

### Validation and Safety

33. Invalid or unrecognized parameter values are silently ignored (no errors, no partial state).
34. Brand color hex values are validated against `^#?[0-9a-fA-F]{3,8}$`.
35. URL params override localStorage on mount, but don't persist -- refreshing without
    params returns to localStorage state.

## Setting Keys

All 88+ settings are addressable via `s.*` URL params. The most commonly used via URL:

| URL Param | Setting Key | Purpose |
|-----------|-------------|---------|
| `s.holidayMode` | `holidayMode` | Holiday urgency banners |
| `s.saleMode` | `saleMode` | Promotional sale banners |
| `s.darkMode` | `darkMode` | Dark mode toggle |
| `s.onboardingStyle` | `onboardingStyle` | Onboarding visual style |
| `s.donationWidget` | `donationWidget` | Charity donation banner |

## Copy Keys

No patina-specific copy keys. URL deep linking is infrastructure, not user-facing.

## Screen IDs

The `screenId` URL param enables direct navigation to any registered screen:
`?screenId=MODAL-ONBOARDING`, `?screenId=CART-EMPTY`, etc. Screen IDs are defined in
`src/data/screenIds.js`.

## Dark Mode Notes

- `s.darkMode=1` or selecting an isDarkFirst mode via `mode=neon` activates dark mode via URL.
- Dark mode state serializes to URL when manually enabled.

## Mobile Notes

- `device=mobile` or `device=tablet` activates Device Preview via URL.
- Mobile-specific layout changes apply when activated via URL, same as via Control Panel.

## Technical Notes

- **Source file**: `src/utils/urlParams.js`
- **Consumer**: `src/App.jsx` calls `parseUrlParams(DEFAULT_SETTINGS)` on mount to extract
  URL state. Results feed into initial settings and navigation.
- **Share URL generation**: Used by Share Cart modal and `window.__PATINA.getShareUrl()`.
- **Cart encoding**: Uses brand catalog lookup via `getCatalog(brandId)` from
  `src/data/products/index.js` for SKU hydration.
- **URL cleaning**: After params are consumed on mount, the URL is not cleaned -- the
  query string remains visible. This is intentional so the URL can be copied and shared.

### Example URLs

```
# West Elm in Patina mode
/patina/?brand=west-elm&mode=polished

# NLA scenario with demo mode
/patina/?scenario=nla&demo=1

# Mobile preview with holiday mode
/patina/?device=mobile&s.holidayMode=1&s.saleMode=1

# Direct to checkout, signed in as B2B
/patina/?page=checkout&signedIn=1&user=b2b

# Specific screen ID
/patina/?screenId=MODAL-ONBOARDING

# Hidden control panel for stakeholder sharing
/patina/?brand=west-elm&mode=polished&panel=0

# Cart with specific items
/patina/?brand=pottery-barn&cart=PB-1010001:2|pw,PB-1020001|g
```
