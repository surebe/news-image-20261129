# SV renderer: page.html -> entry.png (1024x1024 JPEG bytes), deterministic.
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_page as build2
from weasyprint import HTML
import pymupdf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
html = build2.build()
pdf = HTML(filename=html).write_pdf()
doc = pymupdf.open(stream=pdf, filetype="pdf")
assert doc.page_count == 1, f"page count {doc.page_count} != 1"
pix = doc[0].get_pixmap(dpi=200)
img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
img = img.resize((1024, 1024), Image.LANCZOS)
buf = io.BytesIO()
img.save(buf, "JPEG", quality=90)
data = buf.getvalue()
out = os.path.join(HERE, "entry.png")
open(out, "wb").write(data)
print(f"wrote {out}: {len(data)} bytes")
