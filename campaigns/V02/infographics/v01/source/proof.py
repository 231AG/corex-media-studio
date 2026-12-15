"""Scene four: real, separately editable crops of the same verified demo workflow."""
from base64 import b64encode
from pathlib import Path

from PIL import Image

CAMPAIGN = Path(__file__).resolve().parents[3]
REPOSITORY = CAMPAIGN.parents[1]
FILTERS = CAMPAIGN / 'evidence/gate-a-v02'
ROW = CAMPAIGN / 'evidence/gate-b-v01/compact-sample-row.png'
HEADING = REPOSITORY / 'assets/screenshots/raw/V02_finance_accountant_transactions_heading.png'


def screenshot(name, source, x, y, width):
    with Image.open(source) as original:
        height = width * original.height / original.width
    data = b64encode(source.read_bytes()).decode('ascii')
    return (f'<image id="{name}" x="{x}" y="{y}" width="{width}" height="{height:.3f}" '
            f'xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'xlink:href="data:image/png;base64,{data}" />')


def text(x, y, value, size, weight, spacing, color):
    return (f'<text x="{x}" y="{y}" font-family="Inter, sans-serif" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{spacing}" fill="{color}">{value}</text>')


def screen(x, y, width, height):
    """Physical display edge. All interface content is native demo imagery."""
    return f'''<g id="display-housing">
      <rect x="{x}" y="{y+5}" width="{width}" height="{height}" rx="29" fill="#526864"/>
      <rect x="{x}" y="{y}" width="{width}" height="{height}" rx="29" fill="#273f3d"/>
      <rect x="{x+2}" y="{y+2}" width="{width-4}" height="{height-4}" rx="27"
            fill="none" stroke="#748681" stroke-width="2"/>
      <rect x="{x+9}" y="{y+9}" width="{width-18}" height="{height-18}" rx="21" fill="#142a28"/>
      <rect x="{x+16}" y="{y+16}" width="{width-32}" height="{height-32}" rx="14" fill="#f6faf9"/>
    </g>'''


def scene(portrait: bool) -> str:
    h = 1920 if portrait else 1350
    x = 120 if portrait else 80
    label_y = 327 if portrait else 158
    bg = f'<g id="background"><rect width="1080" height="{h}" fill="#EDF6F4"/></g>'
    label = '<g id="source-label">' + text(x, label_y, 'Corex Finance · Live demo',
                                             42, 550, -1.4, '#245954') + '</g>'

    if portrait:
        headline = (text(x-3, 447, 'See how', 106, 740, -5.5, '#173532')
                    + text(x-3, 553, 'it works.', 106, 740, -5.5, '#173532'))
        # Cropping the display housing on the right opens the portrait layout.
        # Its entire compact source row and all meaningful text remain inside.
        pane = screen(45, 691, 1099, 675)
        tx_x, tx_y = 121, 775
        filter_y, row_y, row_width = 920, 1061, 918
        row_x = 78
        after = ''
    else:
        headline = text(x-3, 282, 'See how it works.', 97, 740, -5.2, '#173532')
        pane = screen(43, 403, 994, 588)
        tx_x, tx_y = 94, 467
        filter_y, row_y, row_width = 590, 715, 950
        row_x = 65
        # A short, low-profile stand anchors the screen in the wider layout.
        after = '''<g id="display-stand">
          <path d="M478 992 H602 L616 1060 Q616 1067 628 1070 L696 1087
                   Q700 1088 700 1092 H380 Q380 1088 384 1087 L452 1070
                   Q464 1067 464 1060 Z" fill="#82958e"/>
          <path d="M479 992 H601 L604 1007 H476 Z" fill="#637c73"/>
          <path d="M379 1092 H701 V1097 H379 Z" fill="#526b63"/>
        </g>'''

    # No typography, value or control in this group is redrawn.
    title = screenshot('transactions-heading', HEADING, tx_x, tx_y, 522)
    filter_width = 335 if portrait else 350
    account_x = tx_x + filter_width + 18
    filters = (screenshot('income-type', FILTERS / 'filter-type.png', tx_x, filter_y, filter_width)
               + screenshot('mobile-account', FILTERS / 'filter-account.png', account_x,
                            filter_y, filter_width * 1.4))
    row = screenshot('sample-transaction', ROW, row_x, row_y, row_width)
    if portrait:
        accent_x = 70
    else:
        accent_x = 58
    signal = (f'<g id="row-highlight"><rect x="{accent_x}" y="{row_y+42}" '
              f'width="6" height="{row_width*0.147:.1f}" rx="3" fill="#EF6C2F"/></g>')
    return (bg + label + '<g id="headline">' + headline + '</g>'
            + after + pane + '<g id="source-screenshots">' + title + filters + row + '</g>' + signal)
