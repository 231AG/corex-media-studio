/** Optional editing adapter for a licensed Remotion workspace. See README.md. */
import React,{useEffect,useState} from 'react';
import {AbsoluteFill,Audio,Composition,Sequence,cancelRender,continueRender,delayRender,registerRoot,staticFile,useCurrentFrame} from 'remotion';
import type {Caption} from '@remotion/captions';
import {Page,Subtitles,current,plateName,cuts,type Placement} from '../source/College';
import mainCaptions from '../source/data/feed-reels.json';
import statusCaptions from '../source/data/status.json';

type Props={placement:Placement};
const asset=(s:string)=>staticFile('v03/'+s);
const Shot=({placement,index}:Props & {index:number})=>{
  const f=useCurrentFrame();
  const name=plateName(placement,index);
  const [data,setData]=useState('');
  const [handle]=useState(()=>delayRender('Reading '+name));
  useEffect(()=>{
    let active=true;
    (async()=>{
      const res=await fetch(asset('source/data/'+name+'.svg'));
      if(!res.ok)throw new Error('Could not read '+name);
      const svg=await res.text();
      if(!active)return;
      setData(svg);
      await new Promise<void>(ok=>requestAnimationFrame(()=>requestAnimationFrame(()=>ok())));
      await document.fonts.ready;
      if(active)continueRender(handle);
    })().catch(cancelRender);
    return ()=>{active=false};
  },[name,handle]);
  return data?<Page frame={cuts[index]+f} svg={data}/>:null;
};
const Captions=({placement}:Props)=>{
  const frame=useCurrentFrame();
  const cues:Caption[]=placement==='status'?statusCaptions:mainCaptions;
  const active=current(cues.map(c=>({...c,confidence:c.confidence??null,timestampMs:c.timestampMs??null})),frame);
  return <Subtitles cue={active} tall={placement!=='feed'}/>;
};
const College:React.FC<Props>=({placement})=>{
 const voice=placement==='status'?'status':'feed-reels';
 return <AbsoluteFill style={{backgroundColor:'white'}}>
   <Sequence from={0} durationInFrames={120} name="Student question"><Shot placement={placement} index={0}/></Sequence>
   <Sequence from={120} durationInFrames={150} name="Admission"><Shot placement={placement} index={1}/></Sequence>
   <Sequence from={270} durationInFrames={180} name="Program requirements"><Shot placement={placement} index={2}/></Sequence>
   <Sequence from={450} durationInFrames={195} name="Transcript match"><Shot placement={placement} index={3}/></Sequence>
   <Sequence from={645} durationInFrames={168} name="Invitation"><Shot placement={placement} index={4}/></Sequence>
   <Sequence from={0} durationInFrames={813} name="Voice captions"><Captions placement={placement}/></Sequence>
   <Audio name="Voice A" src={asset('audio/voice-'+voice+'.wav')} volume={1}/>
   <Audio name="Felt piano" src={asset('audio/piano.wav')} volume={1}/>
   <Audio name="Page turn" src={asset('audio/page.wav')} volume={1}/>
 </AbsoluteFill>;
};
const Root=()=> <>
 <Composition id="V03-Feed" component={College} defaultProps={{placement:'feed' as Placement}} width={1080} height={1350} fps={30} durationInFrames={813}/>
 <Composition id="V03-Reels" component={College} defaultProps={{placement:'reels' as Placement}} width={1080} height={1920} fps={30} durationInFrames={813}/>
 <Composition id="V03-Status" component={College} defaultProps={{placement:'status' as Placement}} width={1080} height={1920} fps={30} durationInFrames={813}/>
</>;
registerRoot(Root);
