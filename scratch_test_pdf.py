import io
from fpdf import FPDF

try:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 24)
    pdf.cell(0, 20, "Test Roadmap", ln=True, align='C')
    
    output = io.BytesIO()
    # In fpdf2, output() returns bytes by default
    pdf_bytes = pdf.output()
    output.write(pdf_bytes)
    output.seek(0)
    print("Success: PDF generated and written to buffer")
    print(f"Buffer size: {len(output.getvalue())} bytes")
except Exception as e:
    print(f"Error: {e}")
