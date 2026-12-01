import random

from fpdf import FPDF


def mkCard():
    card = []
    for _ in range(5):
        row = []
        for _ in range(5):
            row.append(str(random.randrange(1, 91)))
        card.append(row)
    card[2][2] = "Free!"
    return card


def mkTable(data, i):
    with printOut.table(
        col_widths=18,
        line_height=18,
        text_align="CENTER",
        align="LEFT" if i % 2 == 0 else "RIGHT",
        first_row_as_headings=False,
        rows=data,
    ) as _:
        pass


printOut = FPDF()
printOut.add_page()
printOut.set_font("helvetica", size=18)
printOut.footer()
for i in range(1, 280, 93):
    for j in range(2):
        printOut.set_y(i)
        mkTable(mkCard(), j)

printOut.output("bingo.pdf")


def debug(card):
    print(f"{card}\n")
    for i in range(0, 5):
        for j in range(0, 5):
            print(card[i][j], end=" ")
        print()
