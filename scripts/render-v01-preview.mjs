// Render one approved SVG sequence using its measured narration, timed captions and local audio mix.
import {build} from 'esbuild';
import {chromium} from 'playwright-core';
import {execFileSync, spawn} from 'node:child_process';
import {once} from 'node:events';
import {access, readFile, readdir, mkdir, mkdtemp, rename, rm, writeFile, copyFile} from 'node:fs/promises';
import {join, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

process.chdir(fileURLToPath(new URL('../', import.meta.url)));
const formats = ['9x16', '4x5', 'status'];
const args = process.argv.slice(2);
const modes = ['--ai','--guide','--preview-v02','--export-v02'];
const selectedModes = args.filter(arg => modes.includes(arg));
if (selectedModes.length > 1) throw new Error('Select one render mode.');
const mode = selectedModes[0] ?? '--ai';
const guide = mode === '--guide';
const master = mode === '--export-v02';
const revision = mode.endsWith('v02') ? 'v02' : 'v01';
const selected = args.filter(arg => !modes.includes(arg));
if (selected.some(key => !formats.includes(key))) throw new Error('Expected 9x16, 4x5 or status.');
const post = 'campaigns/V01';
const inputs = join(post, guide ? 'previews/motion-v01' : 'previews/ai-'+revision);
const previews = guide ? 'out/v01-guide-rebuild' : join(post,master ? 'exports/'+revision : 'previews/motion-ai-'+revision);
const width = master ? 1080 : 576;
const sources = join(post, 'infographics/v02/source');
await mkdir(previews, {recursive:true});
const scratch = await mkdtemp(join(previews, '.render-'));
const font = (await readdir('brand/fonts')).find(file => file.endsWith('.ttf'));
const fontBase64 = await readFile(join('brand/fonts', font), 'base64');
const bundle = await build({
  entryPoints: ['src/compositions/v01-browser.tsx'], bundle: true, write: false,
  define: {'process.env.NODE_ENV': '"production"'}
});
const browser = await chromium.launch({executablePath: '/usr/bin/chromium'});

async function encode(page, height, mix, output, timing) {
  const client = await page.context().newCDPSession(page);
  const child = spawn('ffmpeg', [
    '-hide_banner', '-loglevel', 'error', '-y', '-nostdin', '-f','image2pipe',
    '-framerate',String(timing.fps),'-vcodec','png','-i','pipe:0','-i',mix,
    '-map','0:v:0','-map','1:a:0','-c:v','libx264','-pix_fmt','yuv420p',
    '-crf','18','-preset','veryfast','-threads','2','-c:a','aac',
    '-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart','-t',String(timing.totalFrames / timing.fps),output
  ], {stdio:['pipe','ignore','inherit']});
  const result = once(child,'close');
  child.stdin.on('error', () => {});
  try {
    let image;
    for (let frame = 0; frame < timing.totalFrames; frame++) {
      // Observe the DOM after each synchronous frame update. Static holds reuse the exact pixels.
      const changed = await page.evaluate(f => {
        window.previewObserver.takeRecords();
        window.setFrame(f);
        return window.previewObserver.takeRecords().length > 0;
      }, frame);
      if (changed || !image) {
        const screenshot = await client.send('Page.captureScreenshot',{
          format:'png',optimizeForSpeed:true,
          clip:{x:0,y:0,width,height,scale:1}
        });
        image = Buffer.from(screenshot.data, 'base64');
      }
      if (child.stdin.destroyed) throw new Error('FFmpeg input closed early');
      await new Promise((done,fail) => child.stdin.write(image, err => err ? fail(err) : done()));
    }
    child.stdin.end();
    const [code] = await result;
    if (code !== 0) throw new Error('FFmpeg exited with '+code);
  } finally {
    if (child.exitCode === null) child.kill();
    await client.detach();
  }
}

async function render(format) {
  const aspect = format === '4x5' ? '4x5' : '9x16';
  const height = Math.round(width * (aspect === '4x5' ? 5/4 : 16/9));
  const variant = format === 'status' ? 'status' : 'main';
  const mix = guide ? join(post,'audio/preview-v01','preview-'+variant+'.wav')
    : join(post,'audio/ai-'+revision,'mix-'+variant+'.wav');
  await access(mix); // Validate the audio dependency before starting frame capture.
  const cues = JSON.parse(await readFile(join(inputs,variant+'-cues.json'),'utf8'));
  const timing = guide ? {
    fps:30, totalFrames:900, sceneFrames:{cover:0,question:90,entries:225,demo:450,action:690},
    secondHookFrame:46, entryFrames:[225,306,378], ctaFullFrame:704
  } : JSON.parse(await readFile(join(inputs,variant+'-timeline.json'),'utf8'));
  const cuts = [timing.sceneFrames.cover, timing.secondHookFrame, timing.sceneFrames.question,
    ...timing.entryFrames, timing.sceneFrames.demo, timing.sceneFrames.action, timing.ctaFullFrame, timing.totalFrames];
  if (timing.fps !== 30 || cuts[0] !== 0 || cuts.some((f,i) => !Number.isInteger(f) || (i && f <= cuts[i-1])))
    throw new Error('Invalid or out-of-order timeline in '+variant);
  const seconds = timing.totalFrames / timing.fps;
  if (!cues.length || cues.some(({text,start,end},i) => !text || !Number.isFinite(start) || !Number.isFinite(end) ||
      start < 0 || end <= start || end > seconds || (i && start < cues[i-1].end - 0.001)))
    throw new Error('Invalid caption timing in '+variant);
  const mixSeconds = Number(execFileSync('ffprobe',['-v','error','-show_entries','format=duration',
    '-of','default=nw=1:nk=1',mix],{encoding:'utf8'}));
  if (!Number.isFinite(mixSeconds) || Math.abs(seconds-mixSeconds) > 1/timing.fps)
    throw new Error('Mix duration does not match picture timeline for '+variant);
  const assets = {};
  const frameNames = {cover:'01-cover',question:'02-question',demo:'03-demo',
    action:format === 'status' ? '04-action-status' : '04-action'};
  for (const [key,file] of Object.entries(frameNames)) {
    assets[key] = await readFile(join(sources,file+'_'+aspect+'.svg'),'utf8');
  }
  const page = await browser.newPage({viewport:{width,height}});
  try {
    await page.route(/^https?:/, route => route.abort());
    await page.setContent('<style>@font-face{font-family:Inter;src:url(data:font/ttf;base64,'+
      fontBase64+') format("truetype");font-weight:100 900}*{box-sizing:border-box}html,body{margin:0;overflow:hidden;background:white}#root{width:1080px;height:'+
      (aspect === '4x5' ? 1350 : 1920)+'px;transform-origin:0 0;transform:scale('+width/1080+');font-family:Inter,sans-serif}</style><div id="root"></div>');
    await page.evaluate(async (props) => {
      window.V01_PROPS = props;
      await document.fonts.load('650 96px Inter');
      // The source crop and logo are embedded rasters. Decode them before their first cut.
      const rasters = new Set();
      for (const svg of Object.values(props.assets)) {
        const art = new DOMParser().parseFromString(svg, 'image/svg+xml');
        for (const image of art.querySelectorAll('image')) {
          rasters.add(image.href.baseVal);
        }
      }
      await Promise.all([...rasters].map(url => {
        const image = new Image();
        image.src = url;
        return image.decode();
      }));
    }, {assets,format,cues,timing});
    await page.addScriptTag({content:bundle.outputFiles[0].text});
    await page.evaluate(async () => {
      window.setFrame(0);
      await document.fonts.ready;
      await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
      window.previewObserver = new MutationObserver(()=>{});
      window.previewObserver.observe(document.getElementById('root'), {
        subtree:true,childList:true,attributes:true,characterData:true
      });
    });
    const prefix = master ? 'COREX_V01_'+revision+'_' : guide ? 'COREX_V01_preview_v01_' : 'COREX_V01_AI_preview_'+revision+'_';
    const filename = prefix+format+'.mp4';
    await encode(page,height,mix,join(scratch,filename),timing);
    if (!guide) {
      // Retain the same frame clock and complete editable picture properties for licensed Remotion users.
      const props = {assets,format,cues,timing, audioFile:'v01/mix-'+variant+'.wav',fontFile:'v01/Inter.ttf'};
      await writeFile(join(scratch,format+'-props.json'),JSON.stringify(props)+'\n');
      await rename(join(scratch,format+'-props.json'),join(previews,format+'-props.json'));
      await copyFile(join(inputs, variant+'.srt'),join(previews,variant+'.srt'));
    }
    await rename(join(scratch,filename),resolve(previews,filename));
    console.log('Rendered '+join(previews,filename));
  } finally { await page.close(); }
}

try {
  for (const format of (selected.length ? selected : formats)) await render(format);
} finally {
  await browser.close();
  await rm(scratch,{recursive:true,force:true});
}
