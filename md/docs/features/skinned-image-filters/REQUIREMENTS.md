# Skinned Image Filters — Requirements

> Feature: Per-patina CSS filters applied to product photography
> Source: `src/styles/index.css` (filter rules), `src/App.jsx` (class toggle), `src/components/controls/ControlPanel.jsx` (setting)

---

## Description

Skinned Image Filters apply per-patina CSS `filter` properties to product photography,
tinting images to match the visual identity of the active Atelier patina. When enabled,
product images across the entire app shift in saturation, contrast, brightness, and hue
to blend with the patina's aesthetic — Neon images become desaturated with a green hue
shift, Wasteland images take on a sepia-toned post-apocalyptic look, Bubblegum images
become hyper-saturated, and so on.

The feature is opt-in via a toggle. It works through pure CSS: the page wrapper gets a
`.skin-image-filter` class combined with the patina's class name (e.g.,
`.skin-image-filter.neon`), and CSS descendant selectors apply the appropriate `filter`
to `img` elements matching product image patterns.

---

## Requirements

### Toggle

1. The feature is controlled by the `skinImageFilter` toggle (default: `false`).
2. The toggle appears in the ATELIER section of the Control Panel.
3. When enabled, a `.skin-image-filter` class is added to the page wrapper alongside the patina class.
4. When disabled, no image filters are applied regardless of patina.

### CSS Filter Application

5. Filters target product images via CSS selectors: `img[class*="product"]`, `.product-image img`, `[data-product-image] img`, and `img[src*="/products/"]`.
6. Each patina has its own filter recipe combining `saturate()`, `contrast()`, `brightness()`, `sepia()`, and `hue-rotate()`.
7. Filters include a `transition: filter 0.4s ease` for smooth visual transitions when toggling or switching patinas.
8. Only Atelier patinas have filter definitions. Production modes (Today, Patina) do not apply filters.

### Per-Patina Filter Recipes

9. **Galleria**: `saturate(0.35) contrast(1.08) brightness(1.02)` — desaturated gallery aesthetic.
10. **Neon**: `saturate(0.15) contrast(1.3) brightness(0.85) hue-rotate(120deg)` — dark, green-tinged cyber look.
11. **Nice City**: `saturate(1.4) contrast(1.05) brightness(1.05) hue-rotate(-10deg)` — vibrant, warm.
12. **Slab**: `saturate(0) contrast(1.15) brightness(0.95)` — fully desaturated, high contrast.
13. **Meadow**: `saturate(1.15) contrast(0.95) brightness(1.05) sepia(0.15)` — warm, natural.
14. **Zen**: `saturate(0.5) contrast(1.0) brightness(1.05) sepia(0.08)` — calm, muted.
15. **Bubblegum**: `saturate(1.6) contrast(0.95) brightness(1.08) hue-rotate(5deg)` — hyper-saturated pop.
16. **Shadows**: `saturate(0.25) contrast(1.25) brightness(0.75)` — dark, moody.
17. **Mainframe**: `saturate(0) contrast(1.1) brightness(0.9) sepia(0.3)` — monochrome amber terminal.
18. **Bauhaus**: `saturate(1.3) contrast(1.15) brightness(0.98)` — bold, primary-color-forward.
19. **Solarpunk**: `saturate(1.2) contrast(0.95) brightness(1.1) sepia(0.1) hue-rotate(15deg)` — green-warm.
20. **Millennium**: `saturate(0.8) contrast(1.05) brightness(1.02) sepia(0.05)` — slightly muted Y2K.
21. **Broadsheet**: `saturate(0.2) contrast(1.1) brightness(1.0) sepia(0.15)` — newspaper-like.
22. **Meridian**: `saturate(0.9) contrast(1.05) brightness(1.0) sepia(0.08) hue-rotate(-5deg)` — warm, slight shift.
23. **Wasteland**: `saturate(0.3) contrast(1.2) brightness(0.8) sepia(0.35)` — post-apocalyptic sepia.
24. **Gotham**: `saturate(0.4) contrast(1.15) brightness(0.85) sepia(0.1) hue-rotate(-10deg)` — noir, cool.
25. **Leather**: Defined in leather section of index.css.
26. **Cast Iron**: Defined in cast-iron section.
27. **Carbon Steel**: Defined in carbonSteel section.
28. **LoveShack**: Defined in loveshack section.
29. **Le Creuset**: Defined in le-creuset section.
30. **LiminaL**: Defined in liminal section.
31. **Bazaar**: Defined in bazaar section.

### Scope

32. Filters apply to all product images across all pages: cart, checkout, confirmation, modals, carousels, and Cart Builder preview.
33. Non-product images (brand logos, icons, UI elements) are not affected by the filters.
34. The filter selector specificity ensures only images under product-related containers or with product-related URLs are targeted.

---

## Setting Keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `skinImageFilter` | boolean | `false` | Apply patina-specific CSS filters to product images (Atelier modes only) |

---

## Copy Keys

No patinaCopy keys. This is a pure visual feature with no text content.

---

## Screen IDs

No dedicated screen ID. Image filters are a global visual effect.

---

## Dark Mode Notes

- Filters are independent of dark mode — they apply the same way in both light and dark.
- Some dark patinas (Shadows, Mainframe, Wasteland) have filters that darken images further, which compounds with the dark background. This is intentional — it reinforces the patina's mood.
- The `shadows-dark` variant shares the same filter as `shadows`.

---

## Mobile Notes

- Filters apply to product images at all viewport sizes.
- No performance concerns on mobile — CSS `filter` is GPU-accelerated in modern browsers.
- The 0.4s transition keeps filter changes smooth during patina switching.

---

## Technical Notes

- The `.skin-image-filter` class is added to the page wrapper in `App.jsx` (line ~2542): `const imageFilterClass = settings.skinImageFilter ? 'skin-image-filter' : '';`
- The class is concatenated with other page-level classes: `pageClass`, `brandClass`, `darkClass`, `skinClass`, etc.
- Filter rules in `index.css` use compound selectors (`.skin-image-filter.{patina} img[src*="/products/"]`) to ensure both the toggle and the patina class must be present.
- Some patinas (Galleria, Neon, Nice City) have broader selectors targeting `img[class*="product"]`, `.product-image img`, and `[data-product-image] img` in addition to URL-based selectors.
- The transition property ensures smooth visual changes when toggling the filter on/off or switching between patinas.
- Production modes (Today, Patina) have no filter rules — enabling `skinImageFilter` in production mode has no visible effect.
