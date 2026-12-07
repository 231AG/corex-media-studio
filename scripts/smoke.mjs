import {build} from 'esbuild';
import {chromium} from 'playwright-core';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {mkdir, mkdtemp, rename, rm, writeFile} from 'node:fs/promises';
import {createServer} from 'node:http';
import {tmpdir} from 'node:os';
import {join} from 'node:path';

const [mode, requested] = process.argv.slice(2);
const formats = {'9x16': 1920, '4x5': 1350};
if (!['studio', 'still', 'render'].includes(mode) || (requested && !(requested in formats))) {
  throw new Error('Use studio, still or render with optional 9x16 or 4x5.');
}

const {outputFiles} = await build({
  entryPoints: ['src/compositions/smoke.tsx'], bundle: true, minify: true, write: false,
  define: {'process.env.NODE_ENV': '"production"'}
});
const html = '<!doctype html><meta charset="utf-8"><title>Corex studio · calibration</title>' +
  '<style>html,body,#root{margin:0;height:100%;overflow:hidden;background:#152332}</style>' +
  '<div id="root"></div><script>' + outputFiles[0].text.replaceAll('</script', '<\\/script') + '</script>';

if (mode === 'studio') {
  const server = createServer((_request, response) => {
    response.writeHead(200, {'content-type':'text/html; charset=utf-8'});
    response.end(html);
  });
  server.listen(Number(process.env.PORT ?? 4173), '127.0.0.1', () => {
    console.log('Local React preview at http://127.0.0.1:' + server.address().port + '/?play');
  });
} else {
  const out = 'out/smoke';
  await mkdir(out, {recursive:true});
  const scratch = await mkdtemp(join(tmpdir(), 'corex-smoke-'));
  let browser;
  try {
    browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium'});
    for (const [aspect, height] of Object.entries(formats)) {
      if (requested && requested !== aspect) continue;
      const page = await browser.newPage({viewport: {width:1080, height}, deviceScaleFactor:1});
      await page.setContent(html);
      await page.waitForFunction(() => typeof window.setFrame === 'function');
      const count = mode === 'still' ? 1 : 90;
      for (let n = 0; n < count; n++) {
        const frame = count === 1 ? 44 : n;
        await page.evaluate(frame => window.setFrame(frame), frame);
        const png = await page.screenshot();
        if (frame === 44) await writeFile(join(out, aspect + '.png'), png);
        if (count > 1) await writeFile(join(scratch, String(n).padStart(3, '0') + '.png'), png);
      }
      await page.close();
      if (mode === 'render') {
        const temporary = join(out, '.' + aspect + '-' + process.pid + '.mp4');
        const child = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-nostdin',
          '-framerate', '30', '-i', join(scratch, '%03d.png'),
          '-f', 'lavfi', '-i', 'sine=frequency=440:sample_rate=48000:duration=3',
          '-af', 'afade=t=in:d=0.15,afade=t=out:st=2.7:d=0.3',
          '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-threads', '2',
          '-pix_fmt','yuv420p','-c:a','aac','-ac','2','-b:a','160k','-movflags','+faststart',temporary],
          {stdio:['ignore','inherit','inherit']});
        const [code] = await once(child, 'exit');
        if (code !== 0) throw new Error('FFmpeg exited with ' + code);
        await rename(temporary, join(out, aspect + '.mp4'));
      }
      console.log('Completed ' + aspect);
    }
  } finally {
    await browser?.close();
    await rm(scratch, {recursive:true, force:true});
  }
}
