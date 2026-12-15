"""Editable Gate B paper illustrations for the V02 scattered-records scene."""

from xml.sax.saxutils import escape

INK = "#173532"
TEAL = "#064843"
ORANGE = "#EF6C2F"


def text(x, y, content, size, weight=500, color=INK, tracking=0, family="Inter"):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" letter-spacing="{tracking}" fill="{color}">{escape(content)}</text>'
    )


def rule(x1, y1, x2, y2, color, width=1):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="{width}" fill="none"/>'


def definitions():
    return """
    <defs>
      <linearGradient id="p-desk" x1="0" x2="1" y1="0" y2="1" gradientUnits="objectBoundingBox">
        <stop stop-color="#faf6ef"/><stop offset=".53" stop-color="#f3ede2"/><stop offset="1" stop-color="#e6dbca"/>
      </linearGradient>
      <linearGradient id="p-cash-stock" x1="0" x2="1" y1="0" y2="1">
        <stop stop-color="#eef2df"/><stop offset=".8" stop-color="#e8ecd7"/><stop offset="1" stop-color="#e0e7d1"/>
      </linearGradient>
      <linearGradient id="p-bank-stock" x1="0" x2="1" y1="0" y2=".7">
        <stop stop-color="#eeddb9"/><stop offset=".24" stop-color="#fcf0d5"/><stop offset=".88" stop-color="#eee0c4"/><stop offset="1" stop-color="#e4d3ae"/>
      </linearGradient>
      <linearGradient id="p-thermal-stock" x1="0" x2=".92" y1="0" y2="1">
        <stop stop-color="#f7f6ef"/><stop offset=".12" stop-color="#fffef8"/><stop offset=".64" stop-color="#fbfaf5"/><stop offset="1" stop-color="#efeee6"/>
      </linearGradient>
      <filter id="p-shadow" x="-.23" y="-.23" width="1.5" height="1.65" color-interpolation-filters="sRGB">
        <feGaussianBlur stdDeviation="8"/>
      </filter>
      <pattern id="p-fibres" width="19" height="23" patternUnits="userSpaceOnUse">
        <path d="M1 3l2 .25m7 7l1 -.25m5 9l2 .25m-12 1l1 0" fill="none" stroke="#59472e" stroke-width=".7" opacity=".16"/>
      </pattern>
      <pattern id="p-bank-stripe" width="7" height="7" patternUnits="userSpaceOnUse">
        <path d="M-2 2l4 -4M0 7l7 -7m-2 9l4 -4" stroke="#a58e60" stroke-width=".9" opacity=".65"/>
      </pattern>
    </defs>
    """


def sheet(path, stock, detail):
    return (
        f'<path d="{path}" transform="translate(5 13)" fill="#59442c" opacity=".23" filter="url(#p-shadow)"/>'
        f'<path d="{path}" transform="translate(1.4 3)" fill="#a39173" opacity=".54"/>'
        f'<path d="{path}" fill="url(#{stock})" stroke="#ad9f87" stroke-opacity=".55" stroke-width="1"/>'
        f'<path d="{path}" fill="url(#p-fibres)"/>'
        + detail
    )


def cash_leaf():
    # Notches on the edge expose the desk through the torn binder holes.
    left = "L0 277"
    for y in (235, 170, 105, 40):
        left += f"L0 {y+7}L11 {y+7}A7 7 0 1 0 11 {y-7}L0 {y-7}"
    outline = f"M0 0H450V277{left}Z"
    details = '<g id="cash-ledger-rules">'
    for y in (112, 172, 207, 242):
        details += rule(30, y, 431, y, "#9fae94", 1.1)
    details += rule(45, 0, 45, 277, "#bf8b74", 1.25) + rule(50, 0, 50, 277, "#ccaa91", .8)
    details += '</g><g id="cash-print">'
    details += text(66, 43, "CASH BOOK", 17, 650, "#536854", 3)
    details += text(65, 99, "Cash received", 46, 650, "#263e31", -1.3)
    details += text(66, 157, "Counter sale", 38, 450, "#435543", -.9) + "</g>"
    return sheet(outline, "p-cash-stock", details)


def bank_advice():
    outline = "M0 0H456V256H0Z"
    detail = '<g id="bank-paper-security-print">'
    detail += '<rect x="0" y="0" width="19" height="256" fill="url(#p-bank-stripe)"/>'
    detail += '<path d="M26 0V256" stroke="#b7a584" stroke-width="1.5" stroke-dasharray="4 5"/>'
    detail += rule(46, 45, 431, 45, "#75644c", 1.5) + rule(46, 50, 431, 50, "#9b896d", 1)
    detail += rule(46, 118, 431, 118, "#aa977b", 1)
    detail += rule(46, 202, 431, 202, "#aa977b", 1)
    detail += '</g><g id="bank-print">'
    detail += text(48, 32, "DEPOSIT ADVICE", 16, 650, "#625742", 2.6)
    detail += text(47, 105, "Bank deposit", 48, 630, "#3f4437", -1.6)
    detail += text(48, 173, "Invoice payment", 38, 480, "#4d5142", -1) + "</g>"
    return sheet(outline, "p-bank-stock", detail)


def thermal_ticket():
    # Sawtooth edges are the cut signature of the thermal printer.
    width, height = 426, 315
    pts = [(i, (i//6 % 2)*4) for i in range(0, width+1, 6)]
    pts += [(i, height - (i//6 % 2)*4) for i in range(width, -1, -6)]
    outline = "M" + "L".join(f"{x} {y}" for x,y in pts) + "Z"
    detail = '<g id="mobile-print">'
    detail += '<rect x="30" y="28" width="9" height="27" fill="#EF6C2F"/>'
    detail += text(51, 49, "PAYMENT RECEIPT", 17, 650, "#49504a", 2.5)
    detail += text(28, 114, "Mobile money", 49, 680, "#233e37", -1.7)
    detail += '<path d="M30 140H397" fill="none" stroke="#92988e" stroke-dasharray="7 5" stroke-width="1.5"/>'
    detail += text(31, 179, "PURPOSE", 17, 560, "#56635b", 2.2)
    detail += text(29, 231, "Customer deposit", 43, 570, "#263d37", -1.6)
    detail += rule(30, 258, 395, 258, "#a4aca0")
    detail += '</g><g id="thermal-printer-feed-marks" fill="#4f5951">'
    # Short printer registration marks, with no encoded customer or payment ID.
    for x in (31, 36, 42, 65, 70, 76, 82, 386, 391):
        detail += f'<rect x="{x}" y="272" width="2" height="13"/>'
    detail += '</g>'
    return sheet(outline, "p-thermal-stock", detail)


def place(name, tx, ty, angle, scale, drawing):
    return f'<g id="{name}" transform="translate({tx} {ty}) rotate({angle}) scale({scale})">{drawing}</g>'


def scene(portrait: bool):
    h = 1920 if portrait else 1350
    markup = definitions() + f'<g id="warm-desk"><rect width="1080" height="{h}" fill="url(#p-desk)"/><rect width="1080" height="{h}" fill="url(#p-fibres)" opacity=".34"/></g>'
    if portrait:
        head = text(120, 371, "Different payments.", 87, 740, INK, -4.7)
        head += text(120, 462, "Different records.", 87, 740, TEAL, -4.7)
        question = text(122, 602, "What was each payment for?", 51, 560, INK, -1.9)
        slips = place("cash-book-leaf", 156, 752, -8.5, 1.13, cash_leaf())
        slips += place("bank-deposit-advice", 440, 889, 6.8, 1.08, bank_advice())
        slips += place("mobile-money-receipt", 213, 1150, -4, 1.18, thermal_ticket())
    else:
        head = text(80, 210, "Different payments.", 91, 740, INK, -4.8)
        head += text(80, 308, "Different records.", 91, 740, TEAL, -4.8)
        question = "".join(text(80, 661 + i * 64, line, 55, 580, INK, -2.0) for i, line in enumerate(("What was each", "payment for?")))
        slips = place("cash-book-leaf", 472, 468, -9, 1.01, cash_leaf())
        slips += place("bank-deposit-advice", 604, 621, 7, .96, bank_advice())
        slips += place("mobile-money-receipt", 482, 877, -4.5, 1.11, thermal_ticket())
    return markup + '<g id="problem-statement">' + head + '</g><g id="payment-question">' + question + '</g><g id="scattered-records">' + slips + '</g>'
