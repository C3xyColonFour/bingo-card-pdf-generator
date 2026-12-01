import random


def mkCard():
    card = []
    for _ in range(5):
        row = []
        for _ in range(5):
            row.append(str(random.randrange(1, 91)))
        card.append(row)
    card[2][2] = "Free!"
    return card


def mkTable(data, i, pdf):
    with pdf.table(
        col_widths=18,
        line_height=18,
        text_align="CENTER",
        align="LEFT" if i % 2 == 0 else "RIGHT",
        first_row_as_headings=False,
        rows=data,
    ) as _:
        pass


def mkPDF(pdf):
    for i in range(3):
        for j in range(2):
            pdf.set_y(i * 92 + 2)
            mkTable(mkCard(), j, pdf)
