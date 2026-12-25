# Editorial Design & Python Preprocessing Guide

Reference patterns for building non-AI-looking HTML infographics and harmonizing website images with Python.

---

## 1. Editorial Layout Archetypes

Pick one structure that fits the story rather than defaulting to a generic card grid:

- **Swiss Grid / Asymmetric Split**: Bold left-aligned headline column (35%) paired with a structured data/visual column (65%), separated by `1px` hairline rules.
- **Broadsheet Editorial**: Top masthead rule + serif headline + deck, 2–3 newspaper-style columns with drop caps or pull-quote callouts, and a clean bottom data strip.
- **Annotated Diagram / Anatomy**: One large central visual or SVG schematic surrounded by numbered callout lines (`1`, `2`, `3`) and crisp marginalia notes.
- **Comparative Matrix / Before-After**: Stark two-column contrast with shared horizontal baselines so rows align across both sides.
- **Narrative Spine / Timeline**: Vertical or stepped horizontal axis with alternating milestones, bold date/metric markers, and concise captions.

---

## 2. Typography Pairings

Use real, intentional type contrast (display + body + mono for data/labels):

| Vibe | Display / Headline | Body / UI | Data / Mono Labels |
| :--- | :--- | :--- | :--- |
| **Editorial Print** | `Instrument Serif` or `Playfair Display` | `Inter` or `Source Sans 3` | `IBM Plex Mono` |
| **Modern Swiss** | `Space Grotesk` or `Syne` | `DM Sans` or `Inter` | `JetBrains Mono` |
| **Warm Literary** | `Fraunces` | `Plus Jakarta Sans` | `Space Mono` |
| **Technical Blueprint** | `IBM Plex Sans` (Bold/Tight) | `IBM Plex Sans` | `IBM Plex Mono` |

Rules:
- Set `font-variant-numeric: tabular-nums;` on all stats, tables, and axis labels.
- Tighten headline tracking (`letter-spacing: -0.02em` to `-0.04em`) and keep body line-height comfortable (`1.45`–`1.6`).
- Use uppercase + wide tracking (`letter-spacing: 0.08em`, `11px`–`12px`) for eyebrow labels and footnotes.

---

## 3. Restrained Color Palettes

Limit yourself to **1 background + 1 ink + 1–2 accents**:

- **Warm Paper & Vermilion**: BG `#F6F3EC`, Surface `#EDE8DD`, Ink `#191816`, Muted `#5C5852`, Accent `#C84B31`
- **Archival Slate**: BG `#F4F5F7`, Surface `#E7E9EE`, Ink `#111827`, Muted `#4B5563`, Accent `#1D4ED8`
- **Forest & Ochre**: BG `#F3F4EF`, Surface `#E4E7DC`, Ink `#14221B`, Muted `#4A5950`, Accent `#B45309`
- **Deep Ink Editorial (Dark)**: BG `#121316`, Surface `#1B1D22`, Ink `#F3F1EC`, Muted `#9CA3AF`, Accent `#E07A5F`

When working from a reference website, sample the brand's primary/accent color and pair it with an editorial paper or deep-ink neutral rather than raw saturated web backgrounds.

---

## 4. Python Image Preprocessing Recipes

Use Pillow (`PIL`) + NumPy to make website images look cohesive with the infographic:

### A. Aspect-Ratio Smart Crop & Retina Resize

```python
from PIL import Image, ImageOps

def prep_crop(src_path: str, dst_path: str, target_w: int, target_h: int) -> None:
    img = Image.open(src_path).convert("RGBA")
    # 2x for sharp retina PNG rendering
    fitted = ImageOps.fit(img, (target_w * 2, target_h * 2), method=Image.Resampling.LANCZOS)
    fitted.save(dst_path, format="PNG", optimize=True)
```

### B. Duotone / Brand Palette Tinting

Converts a clashing full-color photo into a cohesive two-tone editorial graphic:

```python
from PIL import Image, ImageOps, ImageEnhance

def to_duotone(src_path: str, dst_path: str, shadow_hex: str, highlight_hex: str) -> None:
    img = Image.open(src_path).convert("L")
    img = ImageEnhance.Contrast(img).enhance(1.15)
    duotone = ImageOps.colorize(img, black=shadow_hex, white=highlight_hex)
    duotone.save(dst_path, format="PNG", optimize=True)
```

### C. Soft Paper / Editorial Tone Normalization

Desaturates slightly and lifts blacks so photos blend onto warm paper backgrounds without harsh digital contrast:

```python
from PIL import Image, ImageEnhance

def editorial_grade(src_path: str, dst_path: str, saturation: float = 0.65, contrast: float = 1.08) -> None:
    img = Image.open(src_path).convert("RGB")
    img = ImageEnhance.Color(img).enhance(saturation)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img.save(dst_path, format="PNG", optimize=True)
```

---

## 5. Headless Chromium PNG + Vector PDF Export Pattern

Example Playwright Python snippet to render both outputs from the exact same `infographic.html`:

```python
from playwright.sync_api import sync_playwright

WIDTH, HEIGHT = 1200, 1600

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=2)
    page.goto(f"file://{html_abs_path}", wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.screenshot(path="infographic.png", full_page=False)
    page.pdf(
        path="infographic.pdf",
        width=f"{WIDTH}px",
        height=f"{HEIGHT}px",
        print_background=True,
        margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
    )
    browser.close()
```
