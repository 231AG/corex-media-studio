import {createRoot} from 'react-dom/client';
import {flushSync} from 'react-dom';

const frames = 90;
const root = createRoot(document.getElementById('root')!);

function Calibration({frame}: {frame: number}) {
  const progress = frame / (frames - 1);
  return (
    <svg width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="none" aria-label="Motion calibration">
      <rect width="100" height="100" fill="#152332"/>
      <path d="M 10 50 H 90" stroke="#8391a1" strokeWidth=".25"/>
      <rect x={10 + 75 * progress} y="47" width="5" height="6" fill="#ffce65"/>
      <rect x="10" y="59" width={80 * progress} height=".6" fill="#8fcbe8"/>
    </svg>
  );
}

declare global {
  interface Window {setFrame(frame: number): void}
}

window.setFrame = (frame) => flushSync(() => root.render(<Calibration frame={frame}/>));
window.setFrame(0);
if (new URLSearchParams(location.search).has('play')) {
  const start = performance.now();
  const animate = (time: number) => {
    window.setFrame(Math.floor((time - start) * 0.03) % frames);
    requestAnimationFrame(animate);
  };
  requestAnimationFrame(animate);
}
