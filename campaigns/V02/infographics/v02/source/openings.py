"""The two payment-channel openers and the placement-specific closing artwork."""
from layout import INK, MINT, ORANGE, TEAL, WHITE, group, lines, mark, owner_logo, paper_edge, path, rect, words


def teal_paper(tall):
    h = 1920 if tall else 1350
    return group('Teal-ground', rect(0,0,1080,h,TEAL)) + paper_edge(h,tall)


def visibility(tall):
    x=120 if tall else 80
    icon_y=330 if tall else 176
    g=teal_paper(tall)
    for i,kind in enumerate(('cash','mobile','bank')):
        g+=group('Method-'+kind,mark(kind,x+i*99,icon_y,57,MINT))
    top=690 if tall else 493
    g+=group('Opening-question',words(x,top,'Making money?',72,510,'#C7E3D9',-2.5))
    y=top+(208 if tall else 162)
    g+=group('Main-question',lines(x-4,y,['Where is','it going?'],145 if tall else 147,148,730,WHITE,-6.8))
    return g+group('Orange-rule',rect(x,y+200,117,9,ORANGE))


def channels(tall):
    g=teal_paper(tall)
    labels=[('cash','Cash.'),('mobile','Mobile money.'),('bank','Bank transfers.')]
    if tall:
        for i,(kind,label) in enumerate(labels):
            y=398+i*119
            item=mark(kind,121,y-45,59,MINT)+words(215,y,label,55,550,WHITE,-1.8)
            item+=path(f'M121 {y+31} H935',stroke='#43776E',width=2)
            g+=group('Channel-'+kind,item)
        x,y,size,gap=120,929,89,101
    else:
        for (kind,label),x in zip(labels,(80,344,673)):
            g+=group('Channel-'+kind,mark(kind,x,227,60,MINT)+words(x,357,label,45,560,WHITE,-1.5))
        g+=group('Ledger-line',path('M80 408 H998',stroke='#43776E',width=2))
        x,y,size,gap=80,661,96,108
    return g+group('Accountability-question',lines(x,y,['Can you account','for every payment?'],size,gap,710,WHITE,-4.3))+group('Orange-rule',rect(x,y+gap+47,117,9,ORANGE))


def invitation(tall,status):
    x=120 if tall else 80
    h,split=(1920,1100) if tall else (1350,818)
    art=group('Teal-ground',rect(0,0,1080,h,TEAL))+group('Contact-paper',rect(0,split,1080,h-split,WHITE))
    tears=''.join(path(f'M{n} {split} l12 -9 12 9 Z',WHITE) for n in range(-8,1080,24))
    art+=group('Receipt-edge',tears)
    if tall:
        art+=group('Preamble',words(x,380,'Don’t just take our word for it.',45,500,'#D1E8E0',-1.1))
        art+=group('Invitation',lines(x-2,574,['Try the','live demo.'],112,117,715,WHITE,-5))
        dest_y=891
    else:
        art+=group('Preamble',words(x,202,'Don’t just take our word for it.',45,500,'#D1E8E0',-1.1))
        art+=group('Invitation',words(x-2,415,'Try the live demo.',99,715,WHITE,-5))
        dest_y=616
    art+=group('Direct-demo-address',words(x,dest_y,'demo-finance.corexlr.com',61 if tall else 65,600,WHITE,-1.95)
               +rect(x,dest_y+28,114,7,ORANGE))
    if tall:
        art+=group('Official-logo',owner_logo(110,1175,350))
        footer=words(x,1394,'Reply FINANCE.' if status else 'Message FINANCE on WhatsApp.',47,590,INK,-1.4)
        if not status: footer+=words(x,1466,'+231 770 021 026',46,500,TEAL,-1.0)
    else:
        art+=group('Official-logo',owner_logo(690,950,305))
        footer=lines(x,969,['Message FINANCE','on WhatsApp.'],47,58,600,INK,-1.5)+words(x,1112,'+231 770 021 026',44,510,TEAL,-1)
    return art+group('Secondary-action',footer)
