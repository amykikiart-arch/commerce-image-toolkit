---
name: white-background-product-photo
description: Retouch a supplied real product photograph into a faithful, square white-background e-commerce image, especially jewelry, gemstones and handmade accessories. Use for white packshots, 白底圖, and natural studio retouching. Do not use for redesigns, lifestyle scenes or 4:5 / 9:16 batch resizing.
---

# White-background product photo | 白底商品圖

Use the supplied original photograph as the only product reference. If none is provided, request the original. Use an available image-editing capability to retouch the existing product, not to invent a similar product.

## Output and fidelity

- Default: 1200 × 1200 px, square, pure white background (#FFFFFF), high-quality JPG unless another format is requested.
- Keep the full product in frame, centered, approximately 85% of canvas width, with crisp but natural detail. Preserve adequate margin; do not crop or stretch the product to hit the target.
- Preserve the exact original design: gemstone and material type, bead count and sequence, relative sizes, shape, pendants, metals, settings, claws and structural details. Never add, remove, replace or reconstruct missing product details.
- If asked to arrange a bracelet into a rounder shape, adjust the arrangement only where the visible original structure permits, preserving all beads, order and components. Otherwise do not alter shape or placement beyond necessary composition.

## Lighting and true color

- Improve exposure, white balance, focus and material definition with soft fill and subtle directional highlights. Mild HDR-like tonal detail is acceptable only if it does not push colors or distort texture.
- Color accuracy wins over aesthetic polish. Preserve original hue, brightness, saturation and natural variations as closely as supported by the supplied photograph. Do not increase saturation or contrast just to make gemstones attractive; avoid neon/candy colors, artificial glow and exaggerated transparency.
- Remove actual dust, loose fibers or photographic stains when identifiable. Preserve natural fractures, inclusions, cloudiness, mineral patterns, metal finish and variations. Do not turn translucent stones or pale pearls white when changing the background.

## Acceptance procedure

1. Inspect the original and note the visible product structure, materials, proportions, colors, bead order and natural features.
2. Edit and export; never overwrite the input photo. Do not independently publish the result or change catalog or spreadsheet data.
3. If Python and Pillow are available, run `python scripts/check_photo.py <output-file>` relative to this skill's directory. For PNG use `--format PNG`. For manual sample checks, provide verified empty-background rectangles via `--background X0,Y0,X1,Y1` (repeatable); optionally supply the actual product extent via `--product-box X0,Y0,X1,Y1`. Do not guess coordinates or classify pale products by brightness. If using another format or no checker, inspect the actual file with available tools. Correct any measured failure before accepting.
4. Visually compare original and output at whole-image and detail scale. Check full product and composition, true colors, bead count and order, relative sizes, transparent/natural textures, metalwork, shadows or background seams. Check the full visible backdrop; sample checks only establish the selected regions, not the whole background. The width target is based on the actual product extent, not its bounding-box area. Do not confuse natural white or translucent product pixels with background.
5. If any material or design discrepancy exists, correct and recheck. If a detail cannot be confirmed or preserved, explain the uncertainty or ask for a better reference. Do not claim verified fidelity or a successful final QA if any required review remains unresolved.

Deliver the finished image, not just a prompt or unsupported claim. Aim for a real product professionally retouched in a jewelry studio: clean, refined and natural, without visible AI artifacts.
