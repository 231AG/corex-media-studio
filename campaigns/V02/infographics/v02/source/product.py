"""Finance report opener and expense result, with unmodified official screenshot layers."""
from pathlib import Path

from PIL import Image

from layout import INK, ORANGE, PALE, TEAL, WHITE, group, lines, rect, words
from openings import teal_paper
from proof import HEADING, screenshot

EVIDENCE = Path(__file__).resolve().parents[3] / 'evidence' / 'refinement-g2'


def native_crop(identifier, filename, x, y, width):
    return screenshot(identifier, EVIDENCE / filename, x, y, width)


def scaled_height(filename, width):
    with Image.open(EVIDENCE / filename) as image:
        return width * image.height / image.width


def report(tall):
    """Monthly report opener; USD values are kept inside their original report crop."""
    x=120 if tall else 80
    y=396 if tall else 236
    question1=words(x,y,'What came in?',76,510,'#C7E3D9',-2.8)
    question2=words(x-4,y+148,'What went out?',111,735,WHITE,-5.5)
    artwork=teal_paper(tall)+group('Monthly-question',question1+question2)
    artwork+=group('Orange-rule',rect(x,y+198,116,9,ORANGE))

    source_y=802 if tall else 595
    label=words(x,source_y,'Corex Finance · Live demo',42,520,'#D3E8E1',-1.2)
    artwork+=group('Demo-source-label',label)
    width=805 if tall else 905
    heading_y=source_y+89
    heading_w=width
    table_y=heading_y+scaled_height('report-basis.png',heading_w)+43
    bottom_y=table_y+scaled_height('report-month.png',width)+54
    block=rect(x-32,source_y+42,width+64,bottom_y-source_y-42,WHITE)
    artwork+=group('Report-ground',block)
    artwork+=group('Real-monthly-report',
                   native_crop('Cash-basis-heading','report-basis.png',x,heading_y,heading_w)
                   +native_crop('Month-income-expenses','report-month.png',x,table_y,width))
    return artwork


def expense(tall):
    """Hold the entire filtered row and enlarge its exact signed amount below it."""
    h=1920 if tall else 1350
    x=120 if tall else 80
    top,label_y,head_y=(689,324,461) if tall else (426,153,281)
    artwork=group('Pale-ground',rect(0,0,1080,h,PALE))
    artwork+=group('Demo-source-label',words(x,label_y,'Corex Finance · Live demo',
                                             42,550,'#245954',-1.4))
    headline=lines(x-3,head_y,['See where the','money went.'],95,100,730,INK,-4.6)
    artwork+=group('Outflow-question',headline)

    # The product close-up extends to the edge. No device bezel competes with the data.
    row_x,row_width=(100,836) if tall else (64,946)
    tx_y=top+46
    filter_y=tx_y+110
    row_y=filter_y+120
    detail_y=row_y+scaled_height('fuel-row.png',row_width)+46
    art_end=detail_y+139
    ground=(rect(0,top,1080,art_end-top,'#F6FAF9')
            +rect(0,row_y,1080,art_end-row_y,WHITE)
            +rect(0,top,1080,2,'#BBD4CC'))
    artwork+=group('Product-closeup-ground',ground)
    artwork+=group('Real-screen-title',screenshot('Native-transactions',HEADING,x,tx_y,457))
    type_width,account_width=(300,437) if tall else (327,470)
    controls=(native_crop('Filtered-expenses','expense-filter.png',x,filter_y,type_width)
              +native_crop('Filtered-account','account-filter.png',x+type_width+20,filter_y,account_width))
    artwork+=group('Actual-filters',controls)
    artwork+=group('Genuine-result',native_crop('Fuel-result','fuel-row.png',row_x,row_y,row_width))
    artwork+=group('Selected-result',rect(row_x-6,row_y+20,6,scaled_height('fuel-row.png',row_width)-40,ORANGE))
    artwork+=group('Signed-amount-closeup',amount_detail(x,detail_y))
    return artwork


def amount_detail(x,y):
    # Embed the same original amount-cell PNG and magnify only its text. The source
    # stays in one editable layer alongside the complete record above it.
    source=EVIDENCE/'fuel-amount.png'
    with Image.open(source) as image:
        rgb=image.convert('L')
        box=rgb.point(lambda value:255 if value<125 else 0).getbbox()
        left,top,right,bottom=box
        margin=6
        left=max(0,left-margin)
        top=max(0,top-margin)
        right=min(image.width,right+margin)
        bottom=min(image.height,bottom+margin)
        width=505
        height=width*(bottom-top)/(right-left)
        zoom=width/(right-left)
        original_width=image.width*zoom
    return (f'<defs><clipPath id="Signed-amount-window">{rect(x,y,width,height,WHITE)}</clipPath></defs>'
            +f'<g clip-path="url(#Signed-amount-window)">'
            +screenshot('Native-signed-fuel-amount',source,x-left*zoom,y-top*zoom,original_width)
            +'</g>')
