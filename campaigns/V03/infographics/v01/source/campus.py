"""Original architectural vignette. Fictional campus, drawn as movable SVG layers."""
import math,random
INK='#064843'
LIT='#edf6f4'
SEA='#659b93'
def campus():
 rng=random.Random(321)
 s=[]
 put=s.append
 def rect(x,y,w,h,c=INK):
  put(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
 def path(d,c=INK,edge='none',weight=1):
  put(f'<path d="{d}" fill="{c}" stroke="{edge}" stroke-width="{weight}"/>')
 def line(d,c=INK,w=1):path(d,'none',c,w)
 def group(t):put(f'<g transform="{t}">')
 def end():put('</g>')
 def circle(x,y,r,c):put(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
 def palm(x,y,k,tilt):
  group(f'translate({x} {y}) rotate({tilt}) scale({k})')
  path('M-5 1 Q23 112 -7 340 L27 340 Q31 103 4 1Z')
  line('M-3 2 Q22 112 -2 339',SEA,2)
  for i in range(4,330,7):
   line(f'M{4+i*.062-i*i*.00019:.1f} {i}l7 2',SEA,1.5)
  for angle,rad,drop in [(-110,88,-84),(110,106,-50),(-83,135,-20),(65,137,14),(-45,161,56),(38,167,86),(-4,136,115),(3,97,111),(-20,89,130),(45,114,95),(-75,117,27)]:
   side=1 if angle>0 else -1
   rad=rad*(.7+abs(angle)/275)*rng.uniform(.91,1.13)
   amp=rng.uniform(47,104)
   pts=[]
   def pos(t):return (side*rad*t,drop*t-4*t*(1-t)*amp)
   for n in range(51):
    t=n/50
    u,v=pos(t)
    pts.append(f'{u:.1f},{v:.1f}')
    if n<2:continue
    ln=math.sin(t*math.pi)**.65*rng.uniform(.6,1.08)
    dx=side*(8+ln*(28-14*t))
    dy=(20+t*69+drop*.12)*ln
    path(f'M{u:.1f} {v:.1f}q{dx*.84:.1f} {dy*.3:.1f} {dx:.1f} {dy:.1f}q{-dx*.25:.1f} {-dy*.74:.1f} {-dx+side*4.1:.1f} {-dy-4:.1f}Z')
    if n%3==0:line(f'M{u:.1f} {v:.1f}l{side*7} -6',INK,1.6)
   line('M'+' '.join(pts),INK,2.6)
   line('M'+' '.join(pts[:25]),SEA,1)
  end()
 def shrubs(x,y,w,h,col):
  d=f'M{x},480 L{x},{y}'
  for j in range(w):
   wave=5*math.sin(j*.25)+11*math.sin(j*.08)+math.cos(j*.034)*h
   d+=f' {x+j},{int(y-wave+rng.uniform(-7,7))}'
  path(d+f'L{x+w} 480Z',col)
 put('<g id="campus-engraving">')
 put('<g id="garden">')
 for x,y in [(0,308),(800,321)]:
  shrubs(x,y,320,46,'#b9d4cb')
  shrubs(x,y+26,305,34,SEA)
 end()
 put('<g id="lecture-halls">')
 for mirror in ['translate(0 0)','translate(1080 0) scale(-1 1)']:
  group(mirror)
  path('M84 266L232 190H498V254Z',SEA)
  for n in range(22):
   x=234+12*n
   line(f'M{x} 190l-55 65',INK,1.5)
  path('M84 266L232 190H498', 'none', INK,4)
  rect(124,250,355,215,LIT)
  for y in [267,355]:
   rect(124,y,345,78,'#9cc2b8')
   for x in range(131,470,47):
    group(f'translate({x} {y})')
    path('M0 74V24a18 18 0 0 1 36 0V74Z')
    path('M5 74V29a14 14 0 0 1 28 0V74Z',SEA)
    rect(9,32,20,42)
    line('M19 32V74 M9 47H29 M9 59H29',LIT,1.6)
    path('M-9 74V23A27 27 0 0 1 18 0A21 21 0 0 0 -1 23V74Z',LIT)
    rect(-12,24,14,3,LIT)
    end()
   rect(115,y-6,357,7)
   rect(111,y-12,357,6,LIT)
   rect(110,y-16,357,4)
   rect(123,y+70,347,5)
  rect(106,431,369,8)
  end()
 end()
 put('<g id="lantern">')
 group('translate(540 0)')
 line('M0 5V63',INK,4)
 circle(0,6,5,INK)
 path('M-2 9 Q-32 1 -60 17L-48 26L-61 42Q-32 26 -2 35Z')
 path('M-56 102Q-48 60 -9 53L-5 39H5L9 53Q48 60 56 102Z')
 for i in [-1,1]:
  for k in (12,27,44):
   line(f'M{i*3} 56 Q{i*k} 66 {i*k} 101',SEA,2)
 rect(-51,103,102,72,LIT)
 for x in (-43,-15,13):
  path(f'M{x} 160v-31a11 11 0 0 1 22 0v31Z')
  rect(x+5,128,2,29,SEA)
  rect(x+10,124,2,34,SEA)
 for y,w in [(100,126),(109,114),(158,108)]:
  rect(-w/2,y,w,6)
  rect(-w/2,y+6,w,2,SEA)
 end();end()
 put('<g id="portico">')
 rect(329,220,422,225,INK)
 rect(350,266,380,169,SEA)
 for x in range(374,711,72):
  path(f'M{x} 422V328a22 22 0 0 1 44 0V422Z')
  line(f'M{x+22} 333V422 M{x} 333h44 M{x} 367h44',SEA,2)
  line(f'M{x+6} 333a16 16 0 0 1 32 0',SEA,2)
 for x in range(337,716,73):
  group(f'translate({x} 263)')
  path('M0 0H39L43 158H-4Z',LIT)
  for k in range(5,39,6):
   line(f'M{k} 3l{int((k-18)/6)} 150',SEA if k<23 else INK,1 if k<24 else 3)
  for y,w,h,c in [(0,57,10,LIT),(10,50,4,INK),(14,46,5,LIT),(19,38,4,SEA),(149,46,5,INK),(154,48,5,LIT),(161,57,6,LIT)]:
   rect(20-w/2,y,w,h,c)
  end()
 path('M300 225L540 121L780 225Z',LIT,INK,5)
 path('M322 221L540 130L758 221Z',INK)
 path('M348 217L540 141L732 217Z','#b4d1c9')
 for x in range(365,720,6):
  h=66-abs(x-540)*.36
  line(f'M{x} 215l-4 {-h:.1f}',SEA,1.5)
 for r,c in [(35,LIT),(32,INK),(28,LIT),(24,INK),(22,LIT)]:circle(540,183,r,c)
 for i in range(12):
  group(f'rotate({i*30} 540 183)');rect(539,162,2,4);end()
 path('M530 171L540 183L554 175','none',INK,3)
 for y,w,h,c in [(223,486,6,INK),(229,480,6,LIT),(235,459,9,INK),(244,450,11,LIT),(255,462,5,INK),(260,452,4,LIT)]:
  rect(540-w/2,y,w,h,c)
 for i in range(320,765,10):rect(i,234,5,6,LIT)
 for n in range(6):
  rect(314-n*13,431+9*n,452+n*26,9,LIT)
  rect(314-n*13,434+9*n,452+n*26,6)
 end()
 put('<g id="palms">')
 palm(180,190,.86,-4);palm(0,268,.72,4)
 palm(914,164,1,2);palm(1060,242,.84,6)
 end()
 put('<g id="hedges">')
 for x,y in [(0,375),(763,369)]:
  shrubs(x,y,323,31,INK)
  shrubs(x,y+51,325,22,SEA)
  shrubs(x,y+62,325,18,INK)
 end();end()
 return ''.join(s)
