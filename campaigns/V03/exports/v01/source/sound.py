"""V03 original felt piano, page turn and mix. Only the approved Voice A takes are imported."""
from pathlib import Path
import numpy as np
from scipy import signal
import subprocess as sp, json, re
D=Path(__file__).resolve().parents[1]
A=D/'audio'
P=D.parents[1]/'planning/v02'
sr=48000
N=813*1600
rng=np.random.default_rng(23103)
def encoded(x):return np.ascontiguousarray(x,dtype='<f4').tobytes()
def ff(x,flags):
    return sp.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','pipe:0',*flags],input=encoded(x),check=True,capture_output=True)
def save(name,x):
    ff(x,['-c:a','pcm_s24le',str(A/(name+'.wav'))])
def measure(x):
    result=sp.run(['ffmpeg','-nostdin','-nostats','-hide_banner','-f','f32le','-ar','48000','-ac','2','-i','pipe:0','-af','loudnorm=I=-15:TP=-1.5:LRA=8:print_format=json','-f','null','-'],input=encoded(x),check=True,capture_output=True)
    data=json.loads(re.search(r'[{][^{}]+[}]',result.stderr.decode()).group())
    return float(data['input_i']),float(data['input_tp'])
def noise(size,lo,hi):
    a=signal.sosfilt(signal.butter(2,[lo,hi],btype='band',fs=sr,output='sos'),rng.standard_normal(size))
    return a/a.std()
def add(track,mono,time,pan):
    pos=round(time*sr)
    n=min(len(mono),len(track)-pos)
    if n>0:
        track[pos:pos+n]+=mono[:n,None]*np.sqrt([1-pan,1+pan])
def keys(track,note,when,strength,duration):
    # Two unison strings, inharmonic partials, a damped hammer and a soft release.
    f=440*2**((note-69)/12)
    t=np.arange(round(duration*sr))/sr
    pan=np.clip((note-60)/65,-.31,.31)
    env=(1-np.exp(-t/.004))*np.minimum(1,(duration-t)/.29)
    wave=np.zeros_like(t)
    for i,wt in enumerate([1,.41,.24,.132,.055,.037,.022,.009],1):
        phase=t*2*np.pi*f*i*(1+.00009*i*i)
        wave+=wt*np.exp(-t*(.68+.54*i)*(f/350)**.27)*(.6*np.sin(phase)+.4*np.sin(phase*1.0012))
    wave+=.025*noise(len(t),180,2100)*np.exp(-t*58)
    add(track,wave*env*strength,when,pan)
def score():
    y=np.zeros((N,2))
    # Fmaj9, Am7, Bbmaj9, Gm9, C6/9 and a final F6/9 cadence.
    changes=[(41,57,60,64,67),(45,55,60,64,67),(46,57,62,65,72),(43,53,58,62,69),
             (48,55,58,62,64),(41,57,60,64,67),(46,53,57,62,65),(43,53,58,62,69),
             (48,55,57,62,64),(41,53,57,60,67)]
    beat=2/3
    for i,chord in enumerate(changes):
        start=.04+4*beat*i
        for j,note in enumerate(chord[:4]):
            keys(y,note,start+j*.024,[.42,.28,.24,.19][j]*rng.uniform(.87,1.05),3.6)
        for offset,j,vel in [(1.5,4,.26),(2.5,3,.17),(3.25,2,.14)]:
            if i==9 or (i+offset/4>5.52 and i+offset/4<5.76):continue
            if (i%2==1 and j==2):continue
            keys(y,chord[j],start+offset*beat+rng.uniform(-.015,.015),vel,2.1)
    for start,note,vel in [(2.94,69,.29),(3.32,67,.26),(3.68,64,.24),(16.94,69,.26),
                            (20.1,69,.31),(20.49,67,.23),(20.9,64,.20),(24.16,69,.29),(24.55,67,.2)]:
        keys(y,note,start,vel,2.45)
    for ch in range(2):
        t=np.arange(sr*2)/sr
        ir=noise(len(t),160,4400)*np.exp(-4.75*t)*(t>.026)
        ir/=np.linalg.norm(ir)
        y[:,ch]+=.26*signal.fftconvolve(y[:,ch],ir)[:N]
    y=signal.sosfilt(signal.butter(2,66,btype='highpass',fs=sr,output='sos'),y,axis=0)
    y[:7200]*=np.sin(np.linspace(0,np.pi/2,7200))[:,None]**2
    y[-52800:]*=np.cos(np.linspace(0,np.pi/2,52800))[:,None]**2
    return y
def paper():
    y=np.zeros((N,2))
    t=np.arange(11*1600)/sr
    flutter=.72+.14*np.sin(2*np.pi*(19*t+22*t*t))+.09*np.cos(2*np.pi*43*t)
    arc=.34*np.exp(-((t-.042)/.017)**2)+np.exp(-((t-.16)/.08)**2)+.48*np.exp(-((t-.292)/.025)**2)
    rustle=(.45*noise(len(t),540,1850)+.18*noise(len(t),1850,6900)+.32*noise(len(t),190,720))
    sheet=rustle*flutter*arc*np.sin(np.pi*t/t[-1])**.52
    add(y,sheet,15,-.035)
    return y
def decode(kind):
    file=P/('voice-'+kind+'.mp3')
    raw=sp.check_output(['ffmpeg','-v','error','-i',str(file),'-ac','2','-ar','48000','-f','f32le','-'])
    x=np.frombuffer(raw,dtype='<f4').reshape(-1,2).astype(float)
    assert len(x)==N
    return x
def gain(db):return 10**(db/20)
music=score()
v=decode('feed-reels')
power=np.sqrt(np.mean(v[:,0].reshape(-1,480)**2,axis=1))
# Soft pre-duck based on measured speech. Keep the same bed across all versions.
active=np.convolve((power>.003).astype(float),np.ones(23),'same')>0
ducker=np.convolve(active.astype(float),np.hanning(61)/30,'same')
music*=gain(-4*np.repeat(ducker,480))[:,None]
music*=gain(-33.5-measure(music)[0])
sfx=paper()
sfx*=gain(-25)/np.max(abs(sfx))
save('piano',music)
save('page',sfx)
report=dict(music=measure(music),page_peak_db=round(float(20*np.log10(abs(sfx).max())),3))
for name in ['feed-reels','status']:
    v=decode(name)
    v*=gain(-15.25-measure(v)[0])
    save('voice-'+name,v)
    # A soft ceiling catches only the tallest sample peaks before AAC encoding.
    mix=v+music+sfx
    hot=np.maximum(0,abs(mix)-.68)
    mix=np.sign(mix)*(np.minimum(abs(mix),.68)+.10*np.tanh(hot/.10))
    assert np.isfinite(mix).all()
    save('mix-'+name,mix)
    report[name]={'voice':measure(v),'mix':measure(mix),'seconds':len(mix)/sr}
print(report)
(D/'qa/mix.json').write_text(json.dumps(report,indent=2)+'\n')
