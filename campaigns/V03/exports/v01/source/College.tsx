import React,{memo,useLayoutEffect,useRef} from 'react';

export type Placement='feed'|'reels'|'status';
export type Cue={text:string;startMs:number;endMs:number;timestampMs:number|null;confidence:number|null};
export const cuts=[0,120,270,450,645,813];
export const shotAt=(f:number)=>cuts.findIndex((start,i)=>f>=start && f<cuts[i+1]);
export function plateName(placement:Placement,index:number){
  const key=placement==='feed'?'feed':placement==='status'&&index===4?'status':'vertical';
  return key+'-'+index;
}
export function current(cues:Cue[],f:number){
  return cues.find(c=>Math.round(c.startMs*.03)<=f && f<Math.round(c.endMs*.03));
}
const ramp=(frame:number,start:number,end:number)=>Math.max(0,Math.min(1,(frame-start)/(end-start)));
const ease=(v:number)=>1-(1-v)**3;
const smooth=(v:number)=>v*v*(3-2*v);

// A single timeline defines the movement and the image cache key.
export function state(f:number){
  const scene=shotAt(f);
  const title=scene===0?ease(ramp(f,0,13)):scene===1?ease(ramp(f,120,135)):
              scene===2?ease(ramp(f,270,284)):scene===3?ease(ramp(f,450,461)):1;
  const bracket=scene===0?smooth(ramp(f,22,49)):scene===2?smooth(ramp(f,326,354)):1;
  const program=scene===1?ease(ramp(f,125,147)):1;
  const entry=scene===2?ease(ramp(f,303,324)):1;
  const rule=scene<3?ease(ramp(f,cuts[scene],cuts[scene]+18)):1;
  return {scene,title,bracket,program,entry,rule};
}

const Plate=memo(({svg}:{svg:string})=><div style={{lineHeight:0}} dangerouslySetInnerHTML={{__html:svg}}/>);
export function Page({svg,frame}:{svg:string;frame:number}){
  const host=useRef<HTMLDivElement>(null);
  useLayoutEffect(()=>{
    const {scene,title,bracket,program,entry,rule}=state(frame);
    const root=host.current!;
    function annotate(selector:string,fn:(el:SVGElement)=>void){
      root.querySelectorAll<SVGElement>(selector).forEach(fn);
    }
    // Move only editorial text. The PDF, code and heading are exchanged as a single page at frame 450.
    annotate('#headline',e=>{
      e.style.transform=title===1?'none':'translateY('+((1-title)*(scene===0?10:16))+'px)';
      e.style.opacity=String((scene===0?.88:.78)+title*(scene===0?.12:.22));
    });
    annotate('#role > path:last-child',e=>{
      e.style.transformOrigin='left center';e.style.transformBox='fill-box';
      e.style.transform=rule===1?'none':'scaleX('+(.20+.80*rule)+')';
    });
    annotate('#one-index path',e=>{
      e.setAttribute('pathLength','1');
      e.style.visibility=bracket===0?'hidden':'visible';
      e.style.strokeDasharray=bracket===1?'none':'1 1';
      e.style.strokeDashoffset=String(1-bracket);
    });
    annotate('[data-proof^="program"]',e=>{
      e.style.transform=program===1?'none':'translateY('+(1-program)*9+'px)';
      e.style.opacity=String(.50+.50*program);
    });
    annotate('#source-course',e=>{
      e.style.transform=entry===1?'none':'translateY('+(entry-1)*12+'px)';
      e.style.opacity=String(.65+.35*entry);
    });
  },[svg,frame]);
  return <div ref={host}><Plate svg={svg}/></div>
}
export function Subtitles({cue,tall}:{cue?:Cue;tall:boolean}){
  if(!cue)return null;
  const lines=cue.text.split('\n'),x=tall?127:90,w=tall?823:900,cy=tall?1494:1178;
  const height=lines.length>1?142:92;
  return <svg width={1080} height={tall?1920:1350} style={{position:'absolute',inset:0}}>
    <rect fill="#173532" x={x} y={cy-height/2} width={w} height={height}/>
    {lines.map((line,j)=><text key={j} x={x+w/2} y={cy+16+(j-(lines.length-1)/2)*54}
      textAnchor="middle" fill="white" fontFamily="Inter" fontSize={46} fontWeight={620}
      letterSpacing={-.46}>{line}</text>)}
  </svg>
}
