---
name: infographic-designer
description: Designs publication-grade, non-AI-looking HTML infographics exported as both high-DPI PNG and vector PDF. Crawls reference websites across multiple pages for content and images, preprocesses images with Python to match the visual style, iterates via vision inspection of the rendered image, and enforces an unmodified adversarial subagent review loop until zero issues remain. Use when asked to create an infographic, visual explainer, data poster, editorial one-pager, or graphic summary from a topic, document, or website URL.
---

# Infographic Designer

Create editorial, print-quality infographics in HTML/CSS/SVG that look like they were crafted by a human publication designer—never like generic AI output.

## When to Use

- The user asks for an infographic, visual explainer, poster, one-pager, comparison graphic, or visual summary.
- The user provides a topic, data, document, or reference website URL to turn into a shareable graphic.

## Anti-"AI Slop" Design Rules (Mandatory)

Avoid every hallmark of generic AI-generated graphics:

- **NO** purple/indigo/cyan glow gradients, neon dark-mode SaaS cards, or glassmorphism.
- **NO** uniform bento-grid layouts where every section is an identical rounded rectangle with drop shadows.
- **NO** emojis used as section icons or bullet points; use crisp custom inline SVG icons, geometric rules, or typographic numerals.
- **NO** walls of prose, crammed boxes, or symmetrical "everything has equal weight" compositions.
- **DO** use intentional editorial design: strong typographic hierarchy (expressive display font + clean body/mono font), restrained 2–4 color palette (paper/ink + 1–2 accents), asymmetric Swiss/editorial grid, generous whitespace (25–35%), crisp hairline rules, and custom inline SVG charts/diagrams.

See [references/design-and-preprocessing-guide.md](references/design-and-preprocessing-guide.md) for layout archetypes, font pairings, color systems, and Python image recipes.

## Workflow

### 1. Gather Content & Assets (If a Reference Website Is Provided)

1. **Navigate the full site**: Do not stop at the homepage. Follow navigation links, about/product/features/press/blog/case-study pages to gather accurate copy, metrics, brand voice, color cues, and typography.
2. **Extract images from the site**: Collect candidate images (`<img>`, `<picture>`, `og:image`, SVG logos/illustrations) across all visited pages of the linked website.
3. **Strict image fallback rule**: Only search the internet for external/stock images when **no comparable image is available on any page of the linked site**. If you must fall back to an external image, explicitly note why no site image was suitable.

### 2. Preprocess Images with Python

Before placing any pulled image into the HTML, transform it with Python (e.g., Pillow, NumPy, or background-removal tools) so it feels native to the infographic rather than pasted in:

- Crop cleanly to the target container's exact aspect ratio (avoid CSS distortion or awkward clipping).
- Harmonize color and tone (e.g., duotone tinting, monochrome + accent, contrast/exposure matching, or subtle paper grain) to match the infographic's palette.
- Remove clashing backgrounds or apply clean editorial framing/masks where appropriate.
- Verify resolution is sufficient for 2× retina rendering (no blurry upscales).

### 3. Plan Layout & Canvas

Choose an explicit canvas size suited to the content and lock CSS dimensions so the PNG and PDF match 1:1:

- **Editorial Poster (default)**: `1200px × 1600px` (or `1240px × 1754px` A4/A3 ratio)
- **Portrait Social / Tall**: `1080px × 1350px`
- **Widescreen / Deck**: `1600px × 900px`

Establish one unmistakable focal point (hero headline + key takeaway), 2–3 structured visual zones, and a quiet source/attribution footer.

### 4. Build in Self-Contained HTML/CSS/SVG

1. Write semantic HTML with CSS Grid/Flexbox and inline SVG for charts, timelines, callouts, and connectors.
2. Set `@page { size: <width>px <height>px; margin: 0; }` and `print-color-adjust: exact;` (`-webkit-print-color-adjust: exact;`) so vector PDF output preserves all backgrounds, colors, and exact dimensions.
3. Ensure all text uses real HTML/SVG text (never rasterized text) so the exported PDF remains sharp and vector-crisp.

### 5. Render to High-DPI PNG and Vector PDF

Use a headless Chromium browser (such as Playwright, Puppeteer, or Chromium CLI) from your shell to produce **both** outputs from the same HTML file:

1. **High-DPI PNG**: Render at the exact viewport dimensions with `device_scale_factor=2` (for vision inspection and raster sharing).
2. **Vector PDF**: Export to PDF with `print_background=True`, `margin={"top": 0, "right": 0, "bottom": 0, "left": 0}`, and exact page width/height matching the canvas.

### 6. Vision Self-Iteration Loop

1. **Inspect the actual rendered PNG** using your vision/image-reading capability. Never rely on HTML/CSS code inspection alone.
2. Check for text overflow, clipping, overlapping labels, weak contrast, orphan words, misaligned SVG elements, stretched/blurry images, or generic AI styling.
3. Fix every flaw in the HTML/CSS/Python preprocessing, re-render both PNG and PDF, and re-inspect until the graphic looks genuinely publication-grade.

### 7. Mandatory Adversarial Subagent Review Loop

Once your own vision pass looks clean, you **MUST** run an adversarial review loop:

1. **Spawn a fresh adversarial subagent** (using your environment's subagent/delegation mechanism, with a clean context that has not seen your design rationales) and pass it **only** the rendered PNG path and the **exact, unmodified prompt** from [references/adversarial-review-prompt.md](references/adversarial-review-prompt.md).
2. **STRICT RULE — NO PROMPT TAMPERING**: You **MUST NEVER** edit, soften, add hints to, or reword the adversarial subagent prompt to make it easier to pass. Use the verbatim prompt every single round.
3. **Fix & Repeat**: If the adversarial subagent returns `STATUS: FAIL` or identifies **any** issue (critical, major, or minor), fix every reported issue, re-render both PNG and PDF, verify with your own vision, and invoke a fresh adversarial subagent again with the same unmodified prompt.
4. **Exit Condition**: Only stop the loop when the adversarial subagent completes a full inspection and returns `STATUS: PASS` with zero issues found.

*(If your agent runtime does not support subagents, perform the same verbatim adversarial audit in a separate, unprimed review pass against the rendered PNG and apply the same zero-issue exit rule.)*

## Done Criteria

- [ ] Content and images sourced from the reference website across its pages (external images used only if no comparable site image existed).
- [ ] Images preprocessed with Python to match the infographic's palette, aspect ratio, and visual style.
- [ ] Both high-DPI PNG (`2x`) and vector PDF generated at matching dimensions with crisp vector text.
- [ ] Adversarial subagent loop completed using the **unmodified** prompt in [references/adversarial-review-prompt.md](references/adversarial-review-prompt.md) and returned `STATUS: PASS` with zero issues.

## Example

See [references/example-walkthrough.md](references/example-walkthrough.md) for a complete example prompt and its rendered PNG/PDF output ([assets/hudson-coastal-invite.png](assets/hudson-coastal-invite.png)).
