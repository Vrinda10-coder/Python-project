from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import red, gray
from pathlib import Path
import tempfile

# ----------------------------
#  Function to create a diagonal watermark
# ----------------------------
def create_watermark(text: str) -> Path:
    """Create a stylish watermark PDF."""
    tmp = Path(tempfile.gettempdir()) / "custom_watermark.pdf"
    c = canvas.Canvas(str(tmp), pagesize=letter)

    c.saveState()
    c.setFont("Helvetica-Bold", 70)
    c.setFillColor(gray, alpha=0.2)   # Light gray, semi-transparent
    c.translate(300, 400)
    c.rotate(45)
    c.drawCentredString(0, 0, text.upper())
    c.restoreState()
    c.save()
    return tmp



# ----------------------------
#  Function to create a red stamp
# ----------------------------
def create_stamp(text: str) -> Path:
    """Create a realistic red stamp in bottom-right corner."""
    tmp = Path(tempfile.gettempdir()) / "custom_stamp.pdf"
    c = canvas.Canvas(str(tmp), pagesize=letter)

    c.saveState()
    c.setStrokeColor(red)
    c.setFillColor(red)
    c.setLineWidth(4)

    # Place stamp in bottom-right corner
    x, y = 450, 150  # Adjust if needed

    c.translate(x, y)
    c.rotate(-20)  # Slight rotation for realism
    c.setFont("Helvetica-Bold", 26)

    # Draw circular border
    c.circle(0, 0, 60)
    c.drawCentredString(0, -10, text.upper())

    c.restoreState()
    c.save()
    return tmp


# ----------------------------
#  Function to merge multiple PDFs
# ----------------------------
def merge_pdfs(output_path: Path) -> Path:
    """Merge multiple PDFs into a single file."""
    writer = PdfWriter()
    pdfs = []

    n = int(input("Enter number of PDFs to merge: "))
    for i in range(n):
        name = input(f"Enter path for PDF {i+1}: ").strip()
        pdfs.append(name)

    for pdf in pdfs:
        writer.append(pdf)

    with open(output_path, "wb") as f:
        writer.write(f)

    writer.close()
    print(f"PDFs merged successfully! Saved as '{output_path}'")
    return output_path


# ----------------------------
#  Function to apply both watermark and stamp
# ----------------------------
def apply_watermark_and_stamp(input_pdf: Path, output_pdf: Path, watermark_text: str , stamp_text: str ):
    """Overlay both a watermark and a stamp on every page."""
    watermark_pdf = create_watermark(watermark_text)
    stamp_pdf = create_stamp(stamp_text)

    reader = PdfReader(str(input_pdf))
    writer = PdfWriter()

    watermark_page = PdfReader(str(watermark_pdf)).pages[0]
    stamp_page = PdfReader(str(stamp_pdf)).pages[0]

    for i, page in enumerate(reader.pages):
        # Apply watermark first (underlay)
        watermark_page_copy = PdfReader(str(watermark_pdf)).pages[0]
        page.merge_page(watermark_page_copy)

        if i == 0:# Apply stamp second (overlay)
           page.merge_page(stamp_page)
        writer.add_page(page)

    with open(output_pdf, "wb") as f:
        writer.write(f)

    print(f"Watermark + Stamp applied successfully! Saved as '{output_pdf}'")


# ----------------------------
#  Main Program Flow
# ----------------------------
merged_pdf = Path("merged-pdf.pdf")
merge_pdfs(merged_pdf)

watermark_text = input("Enter text for watermark (e.g., CONFIDENTIAL): ").strip() or "CONFIDENTIAL"
stamp_text = input("Enter text for stamp (e.g., APPROVED): ").strip() or "APPROVED"

apply_watermark_and_stamp(merged_pdf, Path("merged-stamped-watermarked.pdf"), watermark_text, stamp_text)
