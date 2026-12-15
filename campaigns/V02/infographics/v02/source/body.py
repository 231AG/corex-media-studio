"""Refined paperwork and ledger-to-product stills. Reuse the original paper and UI sources."""
import papers as documents
from layout import INK, TEAL, PALE, ORANGE, group, lines, path, rect, words
from proof import ROW, screenshot


def papers(tall: bool) -> str:
    height = 1920 if tall else 1350
    background = (rect(0, 0, 1080, height, 'url(#p-desk)')
                  + f'<rect width="1080" height="{height}" fill="url(#p-fibres)" opacity=".34"/>')
    artwork = documents.definitions() + group('Warm-desk', background)
    if tall:
        x, y, size, leading = 120, 371, 84, 91
        supporting = lines(x, 580, ['Cash receipts. Bank deposits.', 'Mobile money.'],
                           46, 54, 520, INK, -1.4)
        poses = [(156, 755, -8.5, 1.13), (440, 892, 6.8, 1.08), (213, 1153, -4, 1.18)]
    else:
        x, y, size, leading = 80, 212, 90, 97
        supporting = lines(x, 615, ['Cash receipts.', 'Bank deposits.', 'Mobile money.'],
                           49, 61, 530, INK, -1.8)
        poses = [(472, 468, -9, 1.01), (604, 621, 7, .96), (482, 877, -4.5, 1.11)]
    heading = (words(x, y, 'Different payments.', size, 735, INK, -4.2) +
               words(x, y + leading, 'Scattered records.', size, 735, TEAL, -4.2))
    slips = [('Cash-book', documents.cash_leaf), ('Bank-advice', documents.bank_advice),
             ('Thermal-receipt', documents.thermal_ticket)]
    artwork += group('Problem', heading) + group('Methods', supporting)
    for (name, draw), pose in zip(slips, poses):
        artwork += documents.place(name, *pose, draw())
    return artwork


def aligned_pages(left, top, width, bottom):
    """Three different paper stocks share the straight lower edge used for the picture cut."""
    layers = []
    for name, dx, dy, tint, rule in [
        ('Cash-leaf', -24, 47, '#D8E0C7', '#A5B29C'),
        ('Bank-slip', -12, 27, '#EBDCBD', '#C1AC83'),
        ('Thermal-sheet', 0, 8, '#FBFAF5', '#CBC9BB'),
    ]:
        layers.append(group(name, rect(left+dx, top+dy, width, bottom-top, tint)
                            + path(f'M{left+dx} {bottom+dy} h{width}', stroke=rule, width=2)))
    return ''.join(layers)


def solution(tall: bool) -> str:
    height = 1920 if tall else 1350
    art = group('Mint-ground', rect(0, 0, 1080, height, PALE))
    if tall:
        x, y = 120, 382
        title = lines(x, y, ['What was each', 'payment for?'], 87, 96, 720, INK, -4.0)
        description = lines(x, 615, ['Track income and expenses', 'in Corex Finance.'],
                            48, 58, 520, TEAL, -1.5)
        left, width, top, row_y = 90, 890, 841, 972
    else:
        x, y = 80, 217
        title = lines(x, y, ['What was each', 'payment for?'], 90, 96, 720, INK, -4.1)
        description = words(x, 423, 'Track income and expenses in Corex Finance.',
                            45, 530, TEAL, -1.5)
        left, width, top, row_y = 78, 927, 605, 731
    row_height = width*279/1035
    bottom = row_y+row_height
    art += group('Payment-question', title) + group('Benefit', description)
    art += aligned_pages(left, top, width, bottom)
    # A clearly separate editorial label precedes the native row. No paper prop
    # shares a transaction number or value with the authentic demonstration.
    label = (rect(left, top, width, row_y-top, TEAL) +
             words(left+42, top+79, 'Corex Finance · Live demo', 43, 570, '#FFFFFF', -1.2))
    art += group('Demo-source', label)
    art += group('Native-transaction', screenshot('Genuine-shop-sales-row', ROW, left, row_y, width))
    art += group('Continuous-ledger-rule', path(f'M0 {bottom} H{left+width}', stroke=TEAL, width=3)
                 + rect(left-24, bottom-3.5, 38, 7, ORANGE))
    return art
