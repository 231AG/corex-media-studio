import {memo, type CSSProperties} from 'react';

export type Artwork = 'cover' | 'question' | 'demo' | 'action';
export type Format = '9x16' | '4x5' | 'status';
export type Cue = {start: number; end: number; text: string};
export type Timing = {
  fps: number;
  totalFrames: number;
  secondHookFrame: number;
  sceneFrames: {cover: number; question: number; entries: number; demo: number; action: number};
  entryFrames: [number, number, number];
  ctaFullFrame: number;
};
export type PictureProps = {
  frame: number;
  assets: Record<Artwork, string>;
  format: Format;
  timing: Timing;
  cues: Cue[];
};

function progress(frame: number, start: number, length: number) {
  if (length <= 1) return frame >= start ? 1 : 0;
  return Math.min(1, Math.max(0, (frame - start) / (length - 1)));
}

// Invert the x-axis of cubic-bezier(0.22, 1, 0.36, 1) to sample it at frame time.
function easeOut(x: number) {
  if (x === 0 || x === 1) return x;
  let low = 0;
  let high = 1;
  for (let i = 0; i < 16; i++) {
    const t = (low + high) / 2;
    const s = 1 - t;
    const curveX = 3 * s * s * t * 0.22 + 3 * s * t * t * 0.36 + t ** 3;
    if (curveX < x) low = t;
    else high = t;
  }
  return 1 - (1 - (low + high) / 2) ** 3;
}

const layer: CSSProperties = {position: 'absolute', inset: 0};
const ArtworkLayer = memo(function ArtworkLayer({name, svg}: {name: Artwork; svg: string}) {
  return <div data-art={name} style={layer} dangerouslySetInnerHTML={{__html: svg}}/>;
});

function coverMotion(frame: number, tall: boolean, secondHookFrame: number) {
  const suffix = tall ? 'spine' : 'register';
  const direction = tall ? 'X' : 'Y';
  const settle = ['fees', 'attendance', 'grades'].map((book, i) => {
    const offset = 12 * (1 - easeOut(progress(frame, i * 2, 18 - i * 2)));
    return `#${book}-${suffix}{transform:translate${direction}(${offset}px)}`;
  });
  return settle.join('\n') + `#headline text:last-child{opacity:${frame >= secondHookFrame ? 1 : 0}}`;
}

function questionMotion(frame: number, transition: boolean, timing: Timing) {
  const pages = progress(frame, timing.sceneFrames.question, 10);
  return timing.entryFrames.map((start, i) => {
    const reveal = easeOut(progress(frame, start, 8));
    const id = i + 1;
    return `
      #ruled-page-${id}{opacity:${pages}}
      #ruled-page-${id} text{opacity:${0.68 + 0.32 * reveal}}
      #support-${id}{clip-path:inset(0 ${100 * (1 - reveal)}% 0 0) fill-box}
    `;
  }).join('\n') + (transition ? '#ruled-page-2 path[stroke="#EF6C2F"]{opacity:0}' : '');
}

function captionFor({frame, format, cues, timing}: PictureProps) {
  const {fps} = timing;
  const cue = cues.find(({start, end}) => frame / fps >= start && frame / fps < end);
  if (!cue) return null;
  const line = cue.text.toLowerCase().replace(/[“”"’.,?!]/g, '').replace(/\s+/g, ' ').trim();
  const onCover = frame < timing.sceneFrames.question && (line === 'three record books' || (line === 'one school' && frame >= timing.secondHookFrame));
  const onQuestion = frame >= timing.sceneFrames.question && frame < timing.sceneFrames.demo && line === 'how is my child doing this term';
  const onAction = frame >= timing.ctaFullFrame && line === (format === 'status' ? 'reply school' : 'message school on whatsapp');
  return onCover || onQuestion || onAction ? null : cue.text;
}

// The two pairs of endpoints come from the paper margin and source-label rule
// in the approved 4:5 and 9:16 SVGs, expressed in native artboard coordinates.
function MatchRule({mix, tall}: {mix: number; tall: boolean}) {
  const from = tall ? [137, 1005, 137, 1128] : [413, 642, 413, 882];
  const to = tall ? [120, 1357, 178, 1357] : [80, 1065, 138, 1065];
  const [x1,y1,x2,y2] = from.map((value, i) => value + (to[i] - value) * mix);
  return <svg style={layer} width={1080} height={tall ? 1920 : 1350} aria-hidden="true">
    <line x1={x1} y1={y1} x2={x2} y2={y2} stroke="#EF6C2F" strokeWidth={2 + 4 * mix}/>
  </svg>;
}

export function V01Picture(props: PictureProps) {
  const {frame, assets, format, timing} = props;
  const tall = format !== '4x5';
  const height = tall ? 1920 : 1350;
  const matching = frame >= timing.sceneFrames.demo && frame < timing.sceneFrames.demo + 12;
  const chapter = frame < timing.sceneFrames.question ? 'cover' : frame < timing.sceneFrames.demo ? 'question' : frame < timing.sceneFrames.action ? 'demo' : 'action';
  const dissolve = progress(frame, timing.sceneFrames.demo, 12);
  const cue = captionFor(props);
  let motion = '';
  if (chapter === 'cover') motion = coverMotion(frame, tall, timing.secondHookFrame);
  if (chapter === 'question' || matching) motion = questionMotion(frame, matching, timing);
  if (matching) motion += `
    [data-art=question] #parent-question{opacity:${1 - progress(frame,timing.sceneFrames.demo,6)}}
    [data-art=demo]>svg>text{opacity:${progress(frame,timing.sceneFrames.demo+6,6)}}
    [data-art=demo]{opacity:${dissolve}}
    [data-art=demo] path[stroke="#EF6C2F"]{opacity:0}
  `;
  if (chapter === 'action') {
    const reveal = easeOut(progress(frame, timing.sceneFrames.action, timing.ctaFullFrame - timing.sceneFrames.action + 1));
    motion = `
      [data-art=action]>svg>text:nth-of-type(n+3){opacity:${reveal}}
      [data-art=action]>svg>path:last-of-type,
      [data-art=action]>svg>svg{transform:translateY(-${tall ? 118 : 108}px)}
    `;
  }
  return <div style={{position: 'relative', width: 1080, height, overflow: 'hidden', backgroundColor: 'white'}}>
    <style>{motion}</style>
    {matching && <ArtworkLayer key="outgoing-question" name="question" svg={assets.question}/>}
    <ArtworkLayer key={chapter} name={chapter} svg={assets[chapter]}/>
    {matching && <MatchRule mix={easeOut(dissolve)} tall={tall}/>}
    {cue && <div style={{
      position: 'absolute', left: tall ? 120 : 80, right: tall ? 120 : 80,
      bottom: tall ? 350 : 96, textAlign: 'center', fontFamily: 'Inter, sans-serif',
      color: '#173532', fontSize: 43, fontWeight: 540, lineHeight: '49px', letterSpacing: '-1px',
    }}><span style={{display: 'inline-block', backgroundColor: '#EDF6F4', padding: '10px 18px',
      whiteSpace: 'pre-line', borderRadius: 4}}>{cue}</span></div>}
  </div>;
}
