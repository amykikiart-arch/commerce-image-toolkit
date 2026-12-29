"""Non-destructive checks for a square product photo (not a fidelity checker)."""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image

SIZE = (1200, 1200)

def rectangle(value):
    try:
        box = tuple(int(x) for x in value.split(","))
        if len(box) != 4:
            raise ValueError
    except ValueError:
        raise argparse.ArgumentTypeError("use x0,y0,x1,y1")
    return box

def valid_box(box, width, height):
    x0, y0, x1, y1 = box
    return 0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height

def inspect(path, expected_format, backgrounds, product_box):
    results = []
    def add(check, status, **details):
        results.append(dict(check=check, status=status, **details))
    try:
        with Image.open(path) as probe:
            probe.verify()
        with Image.open(path) as im:
            im.load()
            w, h = im.size
            add("decode", "PASS")
            add("dimensions", "PASS" if im.size == SIZE else "FAIL",
                actual=[w, h], expected=list(SIZE))
            add("format", "PASS" if im.format == expected_format else "FAIL",
                actual=im.format, expected=expected_format)
            orientation = im.getexif().get(274, 1)
            add("orientation", "PASS" if orientation == 1 else "FAIL",
                exif_orientation=orientation)
            rgba = im.convert("RGBA")
            alpha = rgba.getchannel("A").getextrema()
            add("opacity", "PASS" if alpha == (255, 255) else "FAIL")
            rgb = rgba.convert("RGB")
            for i, box in enumerate(backgrounds, 1):
                if not valid_box(box, w, h):
                    add("background_sample", "FAIL", region=i, reason="rectangle outside image")
                    continue
                patch = rgb.crop(box)
                cutoff = 255 if expected_format == "PNG" else 250
                count = sum(1 for pixel in patch.getdata() if min(pixel) >= cutoff)
                ratio = count / (patch.width * patch.height)
                required = 1.0 if expected_format == "PNG" else 0.99
                add("background_sample", "PASS" if ratio >= required else "FAIL",
                    region=i, box=list(box), white_fraction=round(ratio, 6),
                    minimum_channel=cutoff, required_fraction=required)
            if not backgrounds:
                add("background_sample", "REVIEW", reason="no manually verified empty-background region supplied")
            if product_box:
                if not valid_box(product_box, w, h):
                    add("product_geometry", "FAIL", reason="rectangle outside image")
                else:
                    x0, y0, x1, y1 = product_box
                    width_fraction = (x1 - x0) / w
                    offset_x = abs((x0 + x1) / 2 - w / 2) / w
                    offset_y = abs((y0 + y1) / 2 - h / 2) / h
                    passes = 0.8 <= width_fraction <= 0.9 and max(offset_x, offset_y) <= 0.05
                    add("product_geometry", "PASS" if passes else "REVIEW",
                        width_fraction=round(width_fraction, 4),
                        center_offset_fraction=[round(offset_x, 4), round(offset_y, 4)],
                        note="based only on supplied box; preserve full product over target fill")
            else:
                add("product_geometry", "REVIEW", reason="no visually identified product box supplied")
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as exc:
        add("decode", "FAIL", reason=str(exc))
    add("full_background_and_product_fidelity", "REVIEW",
        reason="compare full result against original; script cannot check composition or physical fidelity independently")
    failed = any(r["status"] == "FAIL" for r in results)
    return {"file": Path(path).name, "measured_checks_failed": failed,
            "manual_review_required": True, "checks": results}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--format", choices=("JPEG", "PNG"), default="JPEG")
    p.add_argument("--background", type=rectangle, action="append", default=[])
    p.add_argument("--product-box", type=rectangle)
    args = p.parse_args()
    results = inspect(args.file, args.format, args.background, args.product_box)
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 1 if results["measured_checks_failed"] else 0

if __name__ == "__main__":
    sys.exit(main())
