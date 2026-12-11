"""Generate test inputs.

sample.pdf      - image-only PDF (no text layer) for the OCR workflow
sample_scan.pdf - 3 pages of 300 dpi JPEG scans, for the compress workflow
"""
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.pagesizes import A4
from PIL import Image, ImageDraw, ImageFont
import pypdfium2 as pdfium

A4_PT = A4


def make_text_pdf():
    c = canvas.Canvas("_text.pdf", pagesize=A4_PT)
    c.setFont("Helvetica-Bold", 26)
    c.drawString(60, 720, "GITHUB ACTIONS OCR TEST")
    c.setFont("Helvetica", 18)
    c.drawString(60, 680, "Line two: 42 apples and 7 oranges.")
    c.drawString(60, 650, "The quick brown fox jumps over the lazy dog.")
    c.save()


def make_ocr_sample():
    make_text_pdf()
    doc = pdfium.PdfDocument("_text.pdf")
    doc[0].render(scale=200 / 72).to_pil().save("_page.png")
    doc.close()
    c = canvas.Canvas("sample.pdf", pagesize=A4_PT)
    c.drawImage(ImageReader("_page.png"), 0, 0, width=A4_PT[0], height=A4_PT[1])
    c.save()
    print("sample.pdf        image-only, 200 dpi")


def make_scan_sample(pages=3, dpi=300):
    w = int(A4_PT[0] / 72 * dpi)
    h = int(A4_PT[1] / 72 * dpi)
    try:
        font = ImageFont.truetype("arial.ttf", int(dpi * 0.9))
    except OSError:
        font = ImageFont.load_default()
    c = canvas.Canvas("sample_scan.pdf", pagesize=A4_PT)
    for p in range(1, pages + 1):
        img = Image.new("RGB", (w, h), "white")
        d = ImageDraw.Draw(img)
        d.text((int(dpi * 0.8), int(dpi * 0.8)), f"Scanned page {p}", fill="black", font=font)
        d.text((int(dpi * 0.8), int(dpi * 2.0)), "300 dpi JPEG - compress me",
               fill="black", font=font)
        # noise so JPEG is realistic in size
        for y in range(0, h, 7):
            d.line((0, y, w, y), fill=(230, 230, 230))
        jpg = f"_scan_{p}.jpg"
        img.save(jpg, quality=92)
        c.drawImage(ImageReader(jpg), 0, 0, width=A4_PT[0], height=A4_PT[1])
        c.showPage()
    c.save()
    print(f"sample_scan.pdf   {pages} pages of {dpi} dpi JPEG")


if __name__ == "__main__":
    make_ocr_sample()
    make_scan_sample()
