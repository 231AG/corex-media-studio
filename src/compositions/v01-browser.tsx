import {createRoot} from 'react-dom/client';
import {flushSync} from 'react-dom';
import {V01Picture, type PictureProps} from './v01';

declare global {
  interface Window {
    V01_PROPS: Omit<PictureProps, 'frame'>;
    setFrame(frame: number): void;
  }
}

const props = window.V01_PROPS;
const root = createRoot(document.getElementById('root')!);
window.setFrame = (frame) => {
  const index = Math.min(props.timing.totalFrames - 1, Math.max(0, Math.floor(frame)));
  flushSync(() => root.render(<V01Picture {...props} frame={index}/>));
};
window.setFrame(0);
