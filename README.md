# Commerce Image Skills | 電商影像技能庫

Reusable Agent Skills for product photography and quality control, designed around faithful representation of real merchandise.

以商品真實性為核心的電商影像 AI 技能庫。第一個技能專注於白底商品精修，尤其適合珠寶、水晶、手作飾品等對顏色及細節敏感的商品。

## Skills | 技能

| Skill | Purpose |
| --- | --- |
| [white-background-product-photo](white-background-product-photo/SKILL.md) | Faithful 1200 × 1200 white-background product photos / 真實商品白底精修 |

This repository does not contain brand-specific data, credentials, private spreadsheets, product photos, or publishing integrations.

## How to use | 使用方式

1. In an agent that supports [Agent Skills](https://agentskills.io/home), import or install the entire skill folder using that agent's documented method. The folder name and `SKILL.md` must stay together. Merely uploading a ZIP to GitHub does not install the skill.
2. Supply an original product photo and ask the agent to use the skill. An image editing capability is required for retouching.
3. The agent edits the supplied image and reviews the output against the original. Export is 1200 × 1200 by default, with a pure white backdrop; preserve true materials, proportions and geometry.

English example: "Use white-background-product-photo on the attached bracelet. Keep the exact same beads and colors; output a square product photo."

中文範例：「使用白底圖技能精修這張手鍊實拍照，保留珠數、順序、天然紋理與真實顏色，輸出 1200 × 1200 純白商品照。」

If the agent lacks image editing or cannot verify authenticity, it must report that rather than inventing a pass.

## Optional local QA | 選用的程式品檢

Requires Python 3.9+ and Pillow.

```sh
python -m pip install Pillow
python white-background-product-photo/scripts/check_photo.py output.jpg
```

The checker reads an existing file; it never modifies it. It verifies actual image decoding, dimensions, format, orientation and opacity. Supply manually verified background rectangles (x0,y0,x1,y1, exclusive right/bottom), and optionally a visually identified product bounding rectangle:

```sh
python white-background-product-photo/scripts/check_photo.py output.jpg --background 0,0,80,80 --background 1120,1120,1200,1200 --product-box 90,100,1110,1100
```

These coordinates are examples only; use rectangles appropriate for each image. For JPEG, sampled background must be near-white (at least 99% of pixels have each RGB channel >= 250); for PNG it must be exactly white in each chosen region. No automatic product segmentation is attempted, because light-colored or transparent products can be mistaken for background. The manual product-box check measures width, not area.

The checker is intentionally limited: neither a clean file nor sampled white pixels prove full-background purity, correct bead count, material appearance, or fidelity to the original. A visual review is always required. `FAIL` indicates a failed measured check; `REVIEW` indicates required inspection. Exit code 0 means only that no measured check failed, not final approval.

## Status | 開發狀態

Initial draft (v0.1). File-check utility tested on synthetic fixtures; not benchmarked across image-editing models.

## License | 授權方式

- Software and scripts: PolyForm Noncommercial License 1.0.0.
- Skill instructions and documentation: CC BY-NC 4.0.
- Commercial use beyond these licenses requires separate written authorization from the rights holder. See [LICENSE](LICENSE) for full terms and contact information.

本專案提供非商業用途分享。程式採 PolyForm Noncommercial 1.0.0；技能文字與說明文件採 CC BY-NC 4.0。超出授權範圍的商業使用須另行取得書面授權，詳見 [LICENSE](LICENSE)。

Copyright (c) 2026 amykikiart-arch.
