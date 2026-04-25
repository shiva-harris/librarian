# Patina & Gestalt

> The whole is other than the sum of the parts.
> — Kurt Koffka, 1935

---

## Overview

Gestalt is a concept from perceptual psychology. It describes the tendency for humans to
perceive organized wholes rather than collections of individual parts. A face is not two
eyes, a nose, and a mouth — it is a face. A melody is not a sequence of notes — it is a
melody. The whole carries meaning that the parts, examined individually, do not.

Patina demonstrates this concept. No single feature in Patina — the product images, the
brand typography, the delivery grouping, the order summary — is remarkable on its own.
These are standard checkout components. But they are designed to work together, and
together they become something that none of them are alone: a checkout experience that
feels trustworthy, coherent, and real.

You cannot evaluate Patina by looking at any one feature in a vacuum. The features tie
together to become something greater than any one idea. And the features that seem least
important in isolation are often the ones whose absence would be felt most.

---

## The Six Principles

Gestalt psychology identifies six principles that govern how people organize visual
information. All six are present on a checkout page.

### Proximity

Elements that are near each other are perceived as related. In Patina, the delivery
address sits close to its shipping method because they represent one decision. The order
total sits close to the Place Order button because they represent the final commitment.
Delivery groups cluster items that share a shipping window, with whitespace separating
unrelated groups. The spatial relationships tell the customer what belongs together
without requiring labels or explanations.

### Similarity

Elements that look alike are perceived as doing the same thing. Every input field in
Patina uses the same height, padding, font size, and border treatment. Every price uses
the same typographic weight. Every action link uses the same color. This consistency
means customers learn the visual grammar once and can read the rest of the page without
effort. Patina's design system (`createDS`) enforces this — one function generates every
token, so similarity is structural rather than incidental.

### Continuity

The eye follows the smoothest path. Checkout is a linear process, and the page is
designed to feel like one continuous downward scan: label, input, label, input, section
break, label, input. The progress bar (Cart → Checkout → Confirm) is the explicit
version; the consistent left-edge alignment and vertical rhythm are the implicit version.
When something breaks the flow — an unexpected banner, a misaligned heading — the eye
has to recalibrate, and that recalibration costs a small amount of trust.

### Closure

The mind completes incomplete shapes. A cart item card does not need borders on all four
sides to be perceived as a contained unit — consistent padding and a bottom divider are
enough. More broadly, when a customer sees three steps in the progress bar, they
mentally complete the pattern ("I fill this out, I review, I confirm") before seeing the
remaining screens. Patina respects that expectation by keeping each step focused and
predictable.

### Figure-Ground

Important elements are perceived as foreground; everything else recedes. The Place Order
button is the most visually prominent element on the checkout page — full-width,
high-contrast, brand-colored. The legal disclaimers are small and muted. The order total
is bold; the line-item breakdown is lighter. This hierarchy means a customer can scan the
page in a few seconds and find what matters: total, delivery date, button.

### Common Fate

Elements that change together are perceived as part of one system. When a customer enters
a promo code, the subtotal, savings line, and total all update in the same render cycle.
When they select rush shipping, the delivery date and the shipping cost both change at
once. If one updated but the other lagged — even briefly — the page would feel like
disconnected parts rather than a unified system.

---

## Why This Matters for Patina

The practical implication of Gestalt is that fidelity is not optional. These six principles
are emergent properties — they only appear when the parts are assembled with real data at
real scale.

- **Proximity** cannot be evaluated in wireframes that use placeholder spacing.
- **Similarity** cannot be evaluated in a single-brand comp.
- **Continuity** cannot be evaluated in a Figma prototype made of discrete screens.
- **Figure-ground** requires real typography at real sizes.
- **Common fate** requires real state that actually changes.

This is why Patina uses 16,000 real product images instead of gray boxes, 9 real brands
instead of "Brand A," and working prices, promo codes, and delivery dates instead of
static text. These are not decorative choices. They are the minimum requirements for the
Gestalt to emerge — for the parts to stop being parts and start being a checkout.

It also explains why Patina invests in details that, individually, no one would prioritize.
A rotating headline on the cart page is not a critical feature. But a cart page that greets
you with something fresh each time you visit feels alive in a way that a static heading
does not. That difference — between a page that feels maintained and one that feels
forgotten — is not something a customer consciously evaluates. They just stay longer, or
they don't. They click Start Shopping, or they close the tab. The detail is trivial. The
compounding is not.

---

## Registry Completion: All Six Principles at Once

The registry completion flow is a useful stress test for all six principles simultaneously.
A registrant returning to buy their remaining registry items brings a specific context
(they know whose registry it is, they know what they added), a specific anxiety (will the
15% discount apply to everything?), and a specific urgency (the window closes on a specific
date). Every Gestalt principle is load-bearing:

- **Proximity:** The discount confirmation, the expiry date, and the per-item availability
  statuses all cluster together in one section. They are one decision.
- **Similarity:** NLA items and backorder items get parallel visual treatment — same
  product thumbnail size, same copy structure — even though their statuses differ.
- **Continuity:** The left border accent guides the eye from the section label through
  the discount confirmation to the item list without a break.
- **Closure:** The registrant sees every affected item before they proceed. The list is
  complete. Nothing surfaces mid-checkout. The mind can close the question.
- **Figure-Ground:** The discount confirmation ("15% registry discount applied") is the
  foreground. The exclusions footnote and expiry date recede appropriately.
- **Common Fate:** The discount amount, the expiry date, and the item availability states
  all reflect the same underlying registry data. They change together or not at all —
  which is why the completion banner must be rendered from live cart state, not hardcoded.

See also: [What Patina Does for People Who Give Gifts and People Who Use
Registries](../misc/ODDS-AND-ENDS.md) — an essay on the three kinds of customers
Patina serves in the gifting and registry space, and why each requires different checkout
awareness.

---

## Further Reading

- Koffka, K. (1935). *Principles of Gestalt Psychology*
- Wertheimer, M. (1923). Laws of organization in perceptual forms
- [Gestalt principles in UI design](https://www.nngroup.com/articles/gestalt-proximity/) — Nielsen Norman Group

---

*This document is actively maintained. As new patterns are identified, they will be
added here.*

*Last updated: v1.0.8.52*
