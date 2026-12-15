import React from 'react';
import {AbsoluteFill, Audio, Composition, OffthreadVideo, Sequence, registerRoot, staticFile, useCurrentFrame} from 'remotion';
import type {Caption} from '@remotion/captions';
import profiles from './edits.json';

type Edit = {
  height:number; frames:number; opener:string; body:string; ending:string;
  sound:string; cues:Caption[];
};
const media=(path:string)=>staticFile('campaigns/V02/exports/v01/'+path);
const Subtitle:React.FC<{cue:Caption;onTeal:boolean;feed:boolean}> = ({cue,onTeal,feed}) => {
  const frame=useCurrentFrame();
  const duration=Math.round(cue.endMs*.03)-Math.round(cue.startMs*.03);
  return <div style={{position:'absolute',top:feed?1101:1406,left:120,width:840,height:156,
    fontFamily:'Inter',fontSize:cue.text.split('\n').some(s=>s.length>26)?50:54,fontWeight:575,
    whiteSpace:'pre',display:'flex',alignItems:'center',justifyContent:'center',lineHeight:'65px',
    textAlign:'center',color:onTeal?'#FFFFFF':'#173532',opacity:Math.min(1,Math.max(0,Math.min(frame+1,duration-frame)/2))}}>
    {cue.text}
  </div>;
};
const Finance: React.FC<Edit>=({height,frames,opener,body,ending,sound,cues})=>{
  const lead=frames-849;
  return <AbsoluteFill style={{backgroundColor:'#064843'}}>
    <style>{`@font-face{font-family:Inter;src:url("${staticFile('brand/fonts/Inter[opsz,wght].ttf')}") format("truetype");font-weight:100 900;}`}</style>
    <Sequence name="Question" from={0} durationInFrames={lead}>
      <OffthreadVideo muted src={media('remotion/picture/'+opener+'.mp4')}/>
    </Sequence>
    <Sequence name="Receipts, ledger and payment" from={lead} durationInFrames={615}>
      <OffthreadVideo muted src={media('remotion/picture/'+body+'.mp4')}/>
    </Sequence>
    <Sequence name="Invitation" from={lead+615} durationInFrames={234}>
      <OffthreadVideo muted src={media('remotion/picture/'+ending+'.mp4')}/>
    </Sequence>
    <Audio name="Voice A" src={media('audio/'+sound+'/voice.wav')} volume={1}/>
    <Audio name="Original score" src={media('audio/'+sound+'/music.wav')} volume={1}/>
    <Audio name="Paper and filter" src={media('audio/'+sound+'/sfx.wav')} volume={1}/>
    {cues.map(cue=>{
      const start=Math.round(cue.startMs*.03);
      return <Sequence key={start} name={cue.text.replace('\n',' ')} from={start}
        durationInFrames={Math.round(cue.endMs*.03)-start}>
        <Subtitle cue={cue} onTeal={start<lead} feed={height===1350}/>
      </Sequence>;
    })}
  </AbsoluteFill>;
};
const Root=()=> <>{Object.entries(profiles).map(([id,props])=>
  <Composition key={id} id={id} component={Finance} width={1080} height={props.height}
    fps={30} durationInFrames={props.frames} defaultProps={props}/>)}</>;
registerRoot(Root);
