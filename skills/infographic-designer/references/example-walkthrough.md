# Example: Hudson Coastal Dinner Invitation

## Original Prompt

> I want a single page printout to give my grandmother saying I will take her to dinner tomorrow at this resturant
> www.hudsoncoastal.com

## Original Output

- **High-DPI PNG (`2×`, `2400×3106`)**: [../assets/hudson-coastal-invite.png](../assets/hudson-coastal-invite.png)
- **Vector PDF (US Letter ratio)**: [../assets/hudson-coastal-invite.pdf](../assets/hudson-coastal-invite.pdf)

![Hudson Coastal Dinner Invitation Example](../assets/hudson-coastal-invite.png)

## How the Skill Executed This Request

1. **Multi-Page Site Extraction**: Navigated beyond the homepage to `hudsoncoastal.com/menus` and menu subpages to gather authentic dishes, prices, Saturday hours (`11:00 AM – 10:00 PM`), address (`11811 West Marketplace, Fulton, MD 20759`), phone (`(240) 280-8640`), the official logo, and dish photography (zero external stock images used).
2. **Python Preprocessing**: Trimmed logo whitespace, boosted wordmark/gold contrast for print readability, cropped out an edge-sliced cocktail glass from the mussels photo, and harmonized color grading and aspect ratios across all food photos with Pillow.
3. **Editorial HTML + Vector PDF/PNG**: Built a warm-linen (`#F7F3EA`) and coastal-navy (`#0B355E`) broadsheet layout using `Instrument Serif`, `Plus Jakarta Sans`, and `IBM Plex Mono` with tabular numerals and `1px` hairline rules.
4. **Adversarial Review Loop (4 Rounds)**: Iterated against the unmodified prompt in [adversarial-review-prompt.md](adversarial-review-prompt.md) until Round 4 returned `STATUS: PASS` with zero defects.
