import {useEffect, useState} from 'react';
import {
  Composition, Html5Audio, getInputProps, registerRoot, staticFile,
  useCurrentFrame, useDelayRender,
} from 'remotion';
import {V01Picture, type PictureProps} from '../../src/compositions/v01';

export type RenderProps = Omit<PictureProps, 'frame'> & {audioFile: string; fontFile: string};

export function CorexVideo({audioFile, fontFile, ...picture}: RenderProps) {
  const frame = useCurrentFrame();
  const {delayRender, continueRender, cancelRender} = useDelayRender();
  const [fontHandle] = useState(() => delayRender('Load the approved Inter font'));
  useEffect(() => {
    let active = true;
    const face = new FontFace('Inter', `url("${staticFile(fontFile)}")`, {weight:'100 900'});
    face.load().then(loaded => {
      if (!active) return;
      document.fonts.add(loaded);
      continueRender(fontHandle);
    }).catch(error => { if (active) cancelRender(error); });
    return () => { active = false; document.fonts.delete(face); };
  }, [fontFile, fontHandle, continueRender, cancelRender]);
  return <>
    <V01Picture {...picture} frame={frame}/>
    <Html5Audio src={staticFile(audioFile)}/>
  </>;
}

function Root() {
  const props = getInputProps() as RenderProps;
  if (!props.timing || !props.assets || !props.cues || !props.audioFile || !props.fontFile) {
    throw new Error('Supply a generated format-props.json file using --props.');
  }
  return <Composition id="CorexV01" component={CorexVideo} width={1080}
    height={props.format === '4x5' ? 1350 : 1920}
    fps={props.timing.fps} durationInFrames={props.timing.totalFrames} defaultProps={props}/>;
}

registerRoot(Root);
