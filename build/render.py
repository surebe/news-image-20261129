"""Render page.html to the final entry image.

Chain: WeasyPrint (HTML -> PDF at 1024x1024 pt-equivalent px), PyMuPDF
(rasterise at 2x), PIL (downscale to exactly 1024x1024, save JPEG).
Deterministic: same inputs give the same bytes.
"""

import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_page  # noqa: E402


def render():
    html_path = build_page.build()
    out_dir = os.path.join(HERE, "build")
    os.makedirs(out_dir, exist_ok=True)

    from weasyprint import HTML

    pdf_bytes = HTML(filename=html_path).write_pdf()

    import pymupdf

    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    page = doc[0]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2))
    png2x = pix.tobytes("png")

    from PIL import Image

    img = Image.open(io.BytesIO(png2x)).convert("RGB")
    img = img.resize((1024, 1024), Image.LANCZOS)
    out = os.path.join(out_dir, "entry.png")
    img.save(out, "JPEG", quality=90, optimize=True)
    size = os.path.getsize(out)
    print(f"page raster: {pix.width}x{pix.height}; wrote {out}: {size} bytes")
    assert size <= 1_048_576, "entry image over the 1 MiB cap"
    return out


if __name__ == "__main__":
    render()
