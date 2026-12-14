# bouncy comedy bed: marimba + pizz bass + light clap, 116 bpm, C-Am-F-G
import numpy as np, wave, sys
dur=float(sys.argv[1]); SR=44100; n=int(dur*SR); bpm=116; beat=60/bpm
L=np.zeros(n)
def hz(m): return 440*2**((m-69)/12)
def note(t0,m,d,a,kind):
    s0=int(t0*SR); s1=min(n,s0+int(d*SR))
    if s0>=n: return
    tt=np.arange(s1-s0)/SR; f=hz(m)
    if kind=='mar': v=a*np.exp(-tt*9)*(np.sin(2*np.pi*f*tt)+0.35*np.sin(2*np.pi*4*f*tt)*np.exp(-tt*30))
    elif kind=='bass': v=a*np.exp(-tt*6)*(np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt))
    L[s0:s1]+=v
prog=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]
bars=int(dur/(4*beat))+2
rng=np.random.default_rng(3)
for b in range(bars):
    ch=prog[b%4]; t0=b*4*beat
    note(t0,ch[0]-24,beat*1.5,0.32,'bass'); note(t0+2*beat,ch[0]-24+7,beat*1.5,0.28,'bass')
    pat=[0,2,1,2,0,2,1,0]
    for k in range(8):
        m=ch[pat[k]]+12+(12 if k in (3,7) else 0)
        note(t0+k*beat/2,m,0.5,0.16 if k%2==0 else 0.11,'mar')
    for k in (1,3):  # clap
        s0=int((t0+k*beat)*SR); s1=min(n,s0+int(0.12*SR))
        if s0<n: L[s0:s1]+=0.10*rng.standard_normal(s1-s0)*np.exp(-np.arange(s1-s0)/SR*40)
fade=np.ones(n); fo=int(1.5*SR); fade[-fo:]=np.linspace(1,0,fo); fade[:int(0.05*SR)]=np.linspace(0,1,int(0.05*SR))
L*=fade; L/=np.abs(L).max()*1.12
d=(np.stack([L,L],1)*32767).astype(np.int16)
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
