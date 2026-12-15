"""Regenerate only collateral from the approved copy and artwork."""
from pathlib import Path
import csv,shutil
from urllib.parse import urlencode,quote
from assemble import D,COUNT
c=D.parents[1]
out=D/'posting'
out.mkdir(exist_ok=True)
covers=out/'covers'
covers.mkdir(exist_ok=True)
fields=['variant','platform','placement','video','accountant_demo','whatsapp_inquiry','keyword']
places=[('facebook','feed','FB'),('linkedin','feed','LI'),('instagram','reels','IGR'),('facebook','reels','FBR'),('whatsapp','status','WA')]
with (out/'campaign-links.csv').open('w',newline='',encoding='utf-8-sig') as stream:
    writer=csv.writer(stream)
    writer.writerow(fields)
    for h,key in zip(COUNT,('visibility','reporting','channels')):
        for size in ('feed','portrait'):
            src=c/'infographics/v02/png'/f'{size}-01-{h.lower()}-{key}.png'
            shutil.copyfile(src,covers/f'V02-{h}_{size}.png')
        lines=[]
        for site,where,tag in places:
            params=dict(role='accountant',utm_source=site,utm_medium='organic_social',
                        utm_campaign='corex_finance_v02',utm_content='v02-'+h.lower(),utm_term=where)
            url='https://demo-finance.corexlr.com/login?'+urlencode(params)
            message=f'Hello Corex, I saw your Finance Management System video and would like to learn more. FINANCE ({tag}-{h})'
            wa='https://wa.me/231770021026?text='+quote(message,safe='') if tag!='WA' else ''
            media=f'COREX_V02-{h}_{where}.mp4'
            writer.writerow([f'V02-{h}',site,where,media,url,wa,'FINANCE'])
            if tag=='FB':
                copy=f"""Can you trace a mobile money payment back to what it was for?

See how Corex Finance helps you find a fuel expense and keep income and expenses in one place.

Try the live demo
{url}

For a walkthrough, message FINANCE on WhatsApp at +231 770 021 026.
{wa}"""
            elif tag=='LI':
                copy=f"""What was paid, from which account, and why?

Explore a sample sale and a fuel expense in Corex Finance Management System. See how your finance team can filter transactions by account and type.

Open the Accountant demo
{url}

For a walkthrough, message FINANCE on WhatsApp at +231 770 021 026.
{wa}"""
            elif tag=='WA':
                copy='What was that mobile money payment for? See how to find it in Corex Finance. Reply FINANCE for a walkthrough.'
            else:
                copy='What was that payment for? Follow a mobile money expense in Corex Finance.\n\nTry the live demo at demo-finance.corexlr.com or message FINANCE on WhatsApp at +231 770 021 026.'
            lines.append(site.upper()+' '+where.upper()+'   /   '+media+'\n\n'+copy)
            if tag in ('IGR','FBR','WA'):
                lines.append('SEPARATE DEMO LINK FOR '+site.upper()+' '+where.upper()+'\n'+url)
        (out/f'V02-{h}-captions.txt').write_text('\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n'.join(lines)+'\n')
shutil.copyfile(c/'planning/refinement-v01/performance-template.csv',out/'performance-template.csv')
