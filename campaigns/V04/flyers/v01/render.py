"""Build the V04 companion flyers from the approved campaign layers."""
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

output = Path(__file__).resolve().parent
approved = output.parents[1] / 'infographics/v01'
sys.path.insert(0, str(approved / 'source'))
from artwork import defs, text, rule, cursor, g, rect, logo, globe, proof, teal, pale, orange, ink, B

def heading(lines, x, y, size, step, color=teal):
    return ''.join(text(word,x,y+i*step,size,740,color,-.047) for i,word in enumerate(lines))

def render_flyer(placement):
    tall = placement != 'feed'
    status = placement == 'status'
    height = 1920 if tall else 1350
    left = 120 if tall else 84
    right = 1080-left
    layers = [defs, g('paper',rect(0,0,1080,height,'white'))]
    top = 253 if tall else 99
    layers += [logo(left,top,360), rule(left,top+158,right,'#8BAFA7',2)]
    y = top + (263 if tall else 242)
    layers += [g('subject', globe(left,y-32,40,teal)+text('Your website',left+56,y,40,580,teal))]
    layers += [g('hook',heading(['Give someone','your phone.'],left,y+112,101,100))]
    layers += [g('direction',rect(left,y+265,47,8,orange)+text('No hints.',left+68,y+286,56,650,teal))]
    layers += [cursor(right-(162 if tall else 181),y+(182 if tall else 130),.61 if tall else .66)]
    if status:
        start=926
        layers += [g('contact-background',rect(0,start,1080,390,pale))]
        layers += [g('question',heading(['How do I contact you?'],left,start+114,70,78))]
        layers += [g('real-website-button',proof('whatsapp',left,start+164,690))]
        layers += [g('source-credit',text('Corex website',left,start+344,40,530,ink))]
    else:
        start = y + (387 if tall else 337)
        gap = 116 if tall else 93
        layers += [g('checklist-paper',rect(0,start-32,1080,gap*3+64,pale))]
        for i,question in enumerate(('Who are you?','What do you offer?','How do I contact you?')):
            row=start+gap*i
            layers += [g('question-'+str(i+1),
                         text('0'+str(i+1),left,row+59,42,580,teal)+
                         text(question,left+106,row+60,64 if tall else 61,665,ink,-.035))]
            if i<2:
                layers.append(rule(left,row+gap-7,right,'#AFCAC4',2))
    base=1310 if tall else 998
    layers += [g('invitation',text('Let’s talk about your website.',left,base+68,49,620,ink,-.035))]
    if status:
        layers += [g('reply',heading(['Reply WEBSITE'],left,base+180,78,80))]
    else:
        layers += [g('keyword',heading(['Message WEBSITE'],left,base+165,76,80))]
        layers += [g('contact',text('WhatsApp  +231 770 021 026',left,base+242,43,540,teal,-.027))]
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{height}" viewBox="0 0 1080 {height}">'+''.join(layers)+'</svg>'

def main():
    names=['feed','reels','status']
    thumbnails=[]
    with sync_playwright() as runtime:
        browser=runtime.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-dev-shm-usage'])
        for name in names:
            svg=render_flyer(name)
            (output/(name+'.svg')).write_text(svg)
            height=1350 if name=='feed' else 1920
            page=browser.new_page(viewport={'width':1080,'height':height})
            page.set_content('<style>body{margin:0}</style>'+svg)
            page.evaluate('document.fonts.ready')
            edges=page.locator('text,[data-proof]').evaluate_all("els=>els.map(e=>[e.textContent||e.id,...['left','right','top','bottom'].map(key=>Math.round(e.getBoundingClientRect()[key]))])")
            for item,x,right,top,bottom in edges:
                safe=(80,1000,96,1254) if name=='feed' else (120,960,250,1570)
                assert safe[0]<=x<right<=safe[1] and safe[2]<=top<bottom<=safe[3],(name,item,x,right,top,bottom)
            page.screenshot(path=str(output/(name+'.png')))
            page.close()
            with Image.open(output/(name+'.png')) as image:
                thumbnails.append(image.convert('RGB').resize((360,height//3),Image.Resampling.LANCZOS))
        browser.close()
    sheet=Image.new('RGB',(1160,745),'#DBE9E5')
    font=ImageFont.truetype(str(B/'fonts/Inter[opsz,wght].ttf'),20)
    draw=ImageDraw.Draw(sheet)
    for i,(label,tile) in enumerate(zip(['Feed  /  4:5','Reels  /  9:16','WhatsApp Status  /  9:16'],thumbnails)):
        x=20+i*380
        draw.text((x,17),label,fill=teal,font=font)
        sheet.paste(tile,(x,59))
    sheet.save(output/'V04-flyers-preview.png')
    with ZipFile(output/'V04-flyers.zip','w',compression=ZIP_DEFLATED) as archive:
        for name in names:
            for extension in ('.png','.svg'):
                archive.write(output/(name+extension),name+extension)
        for file in ['Inter[opsz,wght].ttf','OFL.txt']:
            archive.write(B/'fonts'/file,'fonts/'+file)
        archive.write(output/'README.md','README.md')
    print('Validated all artwork bounds and exported 3 placements.')
if __name__=='__main__':
    main()
