"""Read-only public website source capture. Always run in a new folder for comparison."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from urllib.parse import urlsplit,urljoin
import sys,json,datetime,urllib.request as ur,urllib.error as ue,hashlib,re
class NoRedirect(ur.HTTPRedirectHandler):
 def redirect_request(self,*args):return None
opener=ur.build_opener(NoRedirect)
def route(r):
 q=r.request;u=urlsplit(q.url)
 if u.hostname not in ('corexlr.com','www.corexlr.com') or q.method!='GET' or q.resource_type in ['media','image']:return r.abort()
 try:res=opener.open(ur.Request(q.url,headers={'User-Agent':q.headers['user-agent']}),timeout=16)
 except ue.HTTPError as e:res=e
 except Exception:return r.abort()
 with res:
  r.fulfill(status=res.status,headers={k:v for k,v in res.headers.items() if k.lower() not in ('transfer-encoding','content-length','connection','content-encoding')},body=res.read())
out=Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=False)
(out/'evidence').mkdir()
records=[]
def shot(name,loc):
 loc.wait_for(state='visible')
 assert loc.bounding_box()['width']>0
 f=out/'evidence'/(name+'.png')
 loc.screenshot(path=str(f),animations='disabled')
 records.append(dict(file=str(f.relative_to(out)),type='website_preview',url=p.url,accessed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),role='public visitor',viewport_css=[1440,900],device_scale_factor=5,bounds_css=loc.bounding_box(),observed_feature=loc.inner_text(),destination=loc.evaluate("e=>e.href||null"),redactions='None. Public element only.',permission='Corex-owned marketing material for Corex campaign.',claim_status='verified_public_page',sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
 print(name,loc.inner_text(),loc.bounding_box(),flush=True)
 (out/'evidence.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n')
def openpage(url):
 assert p.goto(url,wait_until='domcontentloaded',timeout=75000).status==200
 p.evaluate('document.fonts.ready');p.wait_for_timeout(800)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-dev-shm-usage'])
 c=b.new_context(viewport={'width':1440,'height':900},device_scale_factor=5,service_workers='block')
 c.route('**/*',route);p=c.new_page()
 openpage('https://www.corexlr.com/')
 shot('identity',p.locator('header a[href="/"]').first)
 shot('offer',p.get_by_text(re.compile('^Software for schools, clinics and businesses$',re.I)).first)
 shot('contact',p.locator('header nav a[href="/contact"]').first)
 assert records[-1]['destination']=='https://www.corexlr.com/contact'
 openpage(records[-1]['destination'])
 link=p.locator('main a[href*="wa.me"]').filter(has_text='Message us on WhatsApp').first
 assert link.get_attribute('href').split('?')[0]=='https://wa.me/231770021026'
 assert '+231 770 021 026' in p.locator('main').inner_text()
 shot('whatsapp',link)
 c.unroute_all(behavior='wait');b.close()
