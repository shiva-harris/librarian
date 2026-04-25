# Skinned Image Filters — UAT Test Cases

> Feature: Per-patina CSS filters applied to product photography
> Source: `src/styles/index.css`, `src/App.jsx`

---

## Prerequisites

- Patina running locally or on GitHub Pages
- Switch to an Atelier patina (filters only apply in Atelier modes)
- Enable `skinImageFilter` in Control Panel (ATELIER section)

---

## Test Cases

### 1. Toggle Behavior

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 1.1 | Default off | Load Patina in any Atelier mode. Verify `skinImageFilter` is off. | Product images display with original, unfiltered colors. |
| 1.2 | Enable filter | Toggle `skinImageFilter` on. | Product images shift in color/tone to match the active patina. Transition animates smoothly (0.4s). |
| 1.3 | Disable filter | Toggle `skinImageFilter` off. | Product images return to original colors with smooth transition. |
| 1.4 | Toggle in production mode | Switch to Patina or Today mode. Enable `skinImageFilter`. | No visible change — production modes have no filter rules. |

### 2. Per-Patina Filters

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 2.1 | Galleria | Switch to Galleria. Enable filter. | Images become desaturated, slightly higher contrast — gallery/museum aesthetic. |
| 2.2 | Neon | Switch to Neon. Enable filter. | Images are heavily desaturated with a green hue shift and darkened brightness — cyberpunk look. |
| 2.3 | Nice City | Switch to Nice City. Enable filter. | Images become more vibrant and saturated with a warm shift. |
| 2.4 | Slab | Switch to Slab. Enable filter. | Images are fully desaturated (black and white) with high contrast. |
| 2.5 | Meadow | Switch to Meadow. Enable filter. | Images have a warm, natural look with slight sepia and added saturation. |
| 2.6 | Zen | Switch to Zen. Enable filter. | Images are calmed — reduced saturation, slight sepia warmth. |
| 2.7 | Bubblegum | Switch to Bubblegum. Enable filter. | Images are hyper-saturated and bright — candy-colored pop aesthetic. |
| 2.8 | Shadows | Switch to Shadows. Enable filter. | Images are dark and moody — low saturation, high contrast, reduced brightness. |
| 2.9 | Mainframe | Switch to Mainframe. Enable filter. | Images are monochrome with amber/sepia tone — CRT terminal look. |
| 2.10 | Broadsheet | Switch to Broadsheet. Enable filter. | Images are nearly desaturated with sepia — newspaper print feel. |
| 2.11 | Wasteland | Switch to Wasteland. Enable filter. | Heavy sepia, low saturation, darkened — post-apocalyptic grit. |
| 2.12 | Gotham | Switch to Gotham. Enable filter. | Dark noir look — desaturated, high contrast, slight cool shift. |

### 3. Image Targeting

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 3.1 | Cart page product images | Enable filter. Navigate to cart with items. | Product images in cart item rows are filtered. |
| 3.2 | Checkout page images | Navigate to checkout. | Product images in the order summary are filtered. |
| 3.3 | Product carousel | View a "You May Also Like" or "Trending Now" carousel. | All carousel product images are filtered. |
| 3.4 | Cart Builder preview | Open Cart Builder, add items. | Product images in CartPreview panel are filtered. |
| 3.5 | Brand logos unaffected | Inspect the Masthead logo, footer logos. | Brand SVG logos and UI icons are NOT filtered — only product images. |
| 3.6 | Non-product images | Inspect category tiles, placeholder graphics. | Only images matching `/products/` URL pattern or product CSS classes are filtered. |

### 4. Transition Animation

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 4.1 | Toggle transition | Toggle filter on. | Images transition from original to filtered over 0.4s (smooth, not instant). |
| 4.2 | Patina switch transition | With filter on, switch from Galleria to Neon. | Images transition between the two filter recipes smoothly. |

### 5. Combined with Dark Mode

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 5.1 | Shadows filter + dark mode | Shadows patina (isDarkFirst) with filter on. | Images are darkened by both the dark mode context and the Shadows filter. Intentionally moody. |
| 5.2 | Neon filter + dark mode | Neon patina with filter on. | Images have the green hue shift on the dark page. Cohesive cyberpunk look. |

### 6. Mobile

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 6.1 | Filter on mobile | 375px viewport, Atelier patina, filter on. | Product images are filtered. No performance degradation visible. |
| 6.2 | Scroll performance | Scroll through a cart with 10+ filtered images on mobile. | Smooth scrolling. No jank (CSS filter is GPU-accelerated). |

### 7. Edge Cases

| # | Test Case | Steps | Expected Result |
|---|-----------|-------|-----------------|
| 7.1 | Empty cart with filter | Enable filter on empty cart page. | Category grid images and carousel images are filtered (if they match product selectors). Empty state images may or may not be filtered depending on their src path. |
| 7.2 | Rapid patina switching | With filter on, rapidly switch between 5 patinas. | Each switch applies the new filter. No visual artifacts or stuck filters. |
| 7.3 | Production mode fallback | In Today mode with filter enabled, switch to Galleria. | Filter activates when entering Galleria. Filter disappears when returning to Today. |
