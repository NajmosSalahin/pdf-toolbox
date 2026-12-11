from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.pagesizes import A4
import pypdfium2 as pdfium

c = canvas.Canvas("_text.pdf", pagesize=A4)
c.setFont("Helvetica-Bold", 26)
c.drawString(60, 720, "GITHUB ACTIONS OCR TEST")
c.setFont("Helvetica", 18)
c.drawString(60, 680, "Line two: 42 apples and 7 oranges.")
c.drawString(60, 650, "The quick brown fox jumps over the lazy dog.")
c.save()

doc = pdfium.PdfDocument("_text.pdf")
doc[0].render(scale=200 / 72).to_pil().save("_page.png")
doc.close()

c2 = canvas.Canvas("sample.pdf", pagesize=A4)
c2.drawImage(ImageReader("_page.png"), 0, 0, width=A4[0], height=A4[1])
c2.save()
print("wrote sample.pdf (image only, no text layer)")
