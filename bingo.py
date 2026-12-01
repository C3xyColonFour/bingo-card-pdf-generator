from fpdf import FPDF

import functions

for i in range(5):
    printOut = FPDF()
    printOut.add_page()
    printOut.set_font("helvetica", size=18)

    functions.mkPDF(printOut)

    printOut.output(str(f"bingo_{i}.pdf"))
