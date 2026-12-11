import math, wave, struct
from pathlib import Path
p=Path(__file__).parent/'openfilm-project'/'assets'
p.mkdir(exist_ok=True)
sr=44100
with wave.open(str(p/'score.wav'),'wb') as w:
 w.setparams((1,2,sr,0,'NONE','not compressed'))
 for sec in range(40):
  data=bytearray()
  for n in range(sr):
   t=sec+n/sr
   bass=[65.406,65.406,77.782,87.307][int(t//8)%4]
   beat=t%.5
   v=.13*math.sin(2*math.pi*bass*t)*math.exp(-beat*9)
   for k,f in enumerate([261.626,311.127,391.995]):
    v+=.028*math.sin(2*math.pi*f*t)*(.6+.4*math.sin(t*.7+k))
   v*=min(1,t/2,(40-t)/3)
   data.extend(struct.pack('<h',int(max(-1,min(1,v))*32767)))
  w.writeframes(data)
