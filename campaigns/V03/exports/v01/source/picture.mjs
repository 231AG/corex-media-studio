import {build} from 'esbuild';
import {chromium} from 'playwright-core';
import {mkdir,readFile,readdir,writeFile,link,copyFile,unlink} from 'node:fs/promises';
import {resolve,join,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
const src=dirname(fileURLToPath(import.meta.url)), D=resolve(src,'..');
const cache=resolve(D,'../../../../.cache/v03render');
const pilot=process.argv.includes('--pilot');
const dir=join(cache,pilot?'pilot':'full');
const data=join(src,'data');
const assets={},cues={};
for(const file of await readdir(data)){
  const content=await readFile(join(data,file),'utf8');
  if(file.endsWith('.svg')) assets[file.slice(0,-4)]=content;
  if(file.endsWith('.json')) cues[file.slice(0,-5)]=JSON.parse(content);
}
const app=(await build({entryPoints:[join(src,'browser.tsx')],bundle:true,minify:true,write:false,
    define:{'process.env.NODE_ENV':'"production"'},jsx:'automatic'})).outputFiles[0].text;
const browser=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--disable-dev-shm-usage']});
const seen=new Map(),overview={};
const pad=f=>String(f).padStart(4,'0')+'.png';
try{
 for(const kind of ['feed','reels','status']){
  const height=kind==='feed'?1350:1920;
  const target=join(dir,kind);await mkdir(target,{recursive:true});
  const p=await browser.newPage({viewport:{width:1080,height},deviceScaleFactor:pilot?1/3:1});
  await p.route(/^https?:/,r=>r.abort());
  p.on('pageerror',err=>console.error(err.message));
  await p.setContent('<!doctype html><meta charset=utf-8><style>body{margin:0;overflow:hidden}#app{position:relative}</style><div id="app"></div>');
  await p.addScriptTag({content:app});
  await p.evaluate(([a,c])=>window.install(a,c),[assets,cues]);
  const render=async(f,clean=false)=>{
    const key=await p.evaluate(v=>window.display(v),{kind,f,clean});
    if(!seen.has(key)){
      const tmp=join(dir,createHash('sha256').update(key).digest('hex')+'.png');
      await p.screenshot({path:tmp,timeout:30000});
      seen.set(key,tmp);
    }
    return seen.get(key);
  };
  if(kind!=='status'&&!pilot)await copyFile(await render(58,true),join(D,'covers',kind+'.png'));
  for(let f=0;f<813;f++){
    const path=join(target,pad(f));
    await unlink(path).catch(e=>{if(e.code!=='ENOENT')throw e});
    if(kind==='status'&&f<645){await link(join(dir,'reels',pad(f)),path);continue;}
    const tmp=await render(f);
    await link(tmp,path);
    if([119,269,449,644,812].includes(f))console.log(kind,'through',f,'unique frames',seen.size);
  }
  await p.close();
 }
}finally{await browser.close()}
