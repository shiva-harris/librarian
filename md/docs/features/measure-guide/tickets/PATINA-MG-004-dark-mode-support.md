# PATINA-MG-004: Dark mode support

> Created: 2026-04-13 | Feature: Make Sure It Fits

| Field | Value |
|-------|-------|
| **Ticket ID** | PATINA-MG-004 |
| **Epic** | Furniture & White Glove |
| **Priority** | Medium (P2) |
| **Status** | Done |
| **Issue Type** | Story |

## Description

> Created: 2026-03-29 | Last updated: 2026-03-29 | v1.0.7.7 A product-specific measurement guide that opens from cart item rows for furniture, rugs, lighting, and other large-format items. Helps customers verify their space can accommodate the item before committing to a high-value purchase — reducing returns, delivery failures, and post-purchase regret. Called "Make Sure It Fits" in Polished mode, "Measure Guide" in Today mode. Renders as either a right-panel flyout or a centered popup modal depending on the modalDisplay setting. MG-013: Dark Mode Support • Full dark palette adaptation for Patina dark mode and all always-dark design mode design exploration patinas • Page canvas: #242120 (popup) / inherited (flyout) • Card surface: #2e2a27 • Primary text: #f5f0eb • Muted text: #b8a99a • Subtle text: #8a7b6b • Accent: #d4a574 (warm gold) • Checkbox unchecked: #6b5c4f • All color values pass WCAG 2.1 AA against dark backgrounds MG-004: Modal Display Modes Respects the global modalDisplay setting: | Mode | Rendering | |------|-----------| | flyout | Right-panel flyout via FlyoutContainer with isModalFlyout | | popup | Centered modal, max-width 32rem, max-height 90vh, scrollable | Both modes share identical content — only the chrome differs.

## Acceptance Criteria

_See REQUIREMENTS.md §PATINA-MG-004_

## Technical Notes

_See REQUIREMENTS.md for full implementation details and code examples._
