# Headline Rewriter Tool


> Created: 2026-03-24 | Last updated: 2026-03-29 | v1.0.7.5

A standalone Node.js tool for managing the 2,500+ rotating headlines
across all 33 Patina styling modes. Runs without Claude — no AI
tokens consumed after the tool is built.

## Location

`docs/tools/headline-rewriter.cjs`

## Commands

```bash
# List all headline arrays and their sizes
node docs/tools/headline-rewriter.cjs --list

# Count headlines per patina (compact table)
node docs/tools/headline-rewriter.cjs --count

# Smart quality audit — scores every headline
node docs/tools/headline-rewriter.cjs --audit

# Export all headlines to JSON for bulk editing
node docs/tools/headline-rewriter.cjs --export headlines.json

# Import edited headlines from JSON
node docs/tools/headline-rewriter.cjs --import headlines.json

# Validate: check for duplicates, short headlines, commanding endings
node docs/tools/headline-rewriter.cjs --validate
```

## Workflow for Bulk Rewrite

1. **Export**: `--export headlines.json` — dumps all arrays to a JSON file
2. **Edit**: Modify the JSON (manually, via script, or via AI generation)
3. **Import**: `--import headlines.json` — splices the new arrays into CartPage.jsx
4. **Audit**: `--audit` — scores every headline for quality
5. **Build**: `npm run build` — verify no syntax errors

Total time: ~30 seconds instead of ~30 minutes of sequential edits.

## Quality Rules (enforced by --audit)

The audit command scores each headline on these criteria:

| Rule | Good | Bad |
|------|------|-----|
| **Warm curiosity** | "There's something here..." | (no curiosity) |
| **Gentle nudge** | "...worth seeing" | "Shop. Buy. Go." |
| **Not commanding** | "Come see" | "Fill it. Start." |
| **Not pure aphorism** | "Something arrived. Worth a look." | "Beauty is truth." |
| **Right length** | 20-100 chars | <15 or >120 chars |
| **Thematic** | Matches patina voice | Generic/bland |

### Tone Target

A friend who found something and wants to show you:
- "There's something here you're going to love."
- "We found a few things we think you'll like."
- "This one has your name on it."

### Per-Patina Tone Examples

| Patina | Tone | Example |
|------|------|---------|
| design mode | Whispered suggestion | "Something arrived. It might be what you need." |
| design mode | Field report | "FRESH SALVAGE. Might be worth a look." |
| design mode | Dark invitation | "The vault opened something new tonight." |
| design mode | Grandma inviting | "Nana would have wanted you to see this." |
| boutique design mode | Warm flirtation | "Something gorgeous just walked in, gorgeous." |
| design mode | Blunt offer | "SOMETHING GOOD IS HERE. WORTH YOUR TIME." |
| experimental design mode | System notice | "SCAN_RESULT: Something interesting in the feed." |
| Production/Brand | Fire shopping copy | "Your kitchen is one upgrade away from changing everything." |

## Target: 100 Headlines Per Patina

Every patina should have exactly 100 unique headlines. At 4-second rotation,
that's 6+ minutes before any repeat — long enough that most visitors
will never see a duplicate.

## JSON Format

```json
{
 "GALLERIA_HEADLINES": [
 "Something arrived that the gallery wall has been waiting for.",
 "We found one piece worth the entire visit. Come see which.",
 ...
 ],
 "NEON_HEADLINES": [
 "SCAN_RESULT: Something interesting showed up in the feed.",
 ...
 ]
}
```

Array names must match the `const` declarations in CartPage.jsx exactly.
