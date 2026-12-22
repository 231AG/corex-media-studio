import React from 'react';
import {flushSync} from 'react-dom';
import {createRoot} from 'react-dom/client';
import {Page,Subtitles,current,plateName,state,type Cue,type Placement} from './College';
const root=createRoot(document.getElementById('app')!);
let images:Record<string,string>,titles:Record<string,Cue[]>,previous='';
Object.assign(window,{
  install:(plates:typeof images,cues:typeof titles)=>{images=plates;titles=cues},
  display:async({kind,f,clean}:{kind:Placement;f:number;clean:boolean})=>{
    const values=state(f);
    const cue=clean?undefined:current(titles[kind==='status'?'status':'feed-reels'],f);
    const id=plateName(kind,values.scene);
    const key=JSON.stringify([id,values,cue?.text]);
    if(previous!==key){
      flushSync(()=>root.render(<><Page svg={images[id]} frame={f}/><Subtitles tall={kind!=='feed'} cue={cue}/></>));
      if(!previous||JSON.parse(previous)[0]!==id){
        await document.fonts.ready;
        if(!document.fonts.check('620 46px Inter'))throw Error('Inter unavailable');
        await Promise.all([...document.querySelectorAll('image')].map(el=>{
          const image=new Image();image.src=el.href.baseVal;return image.decode();
        }));
        await new Promise(ok=>requestAnimationFrame(()=>requestAnimationFrame(ok)));
      }
      previous=key;
    }
    return key;
  }
});
