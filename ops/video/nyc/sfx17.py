import numpy as np, wave
SR=44100; DUR=22.0; N=int(SR*DUR)
w=wave.open('base.wav'); n=w.getnframes(); base=np.frombuffer(w.readframes(n),dtype=np.int16).reshape(-1,2).astype(float)/32767; w.close()
out=np.zeros((N,2)); L=min(len(base),N); out[:L]+=base[:L]*0.5
i=int(19.4*SR); seg=base[int(3*SR):]; L2=min(len(seg),N-i); out[i:i+L2]=seg[:L2]*0.5
def add(s,t0,g=1.0):
    i=int(t0*SR); s=s[:max(0,N-i)]*g; out[i:i+len(s)]+=s[:,None]
tt=np.arange(N)/SR
out*=(1-0.9*((tt>2.85)&(tt<3.55)))[:,None]
t=np.arange(int(.65*SR))/SR; add(np.sin(2*np.pi*1000*t)*0.6,2.9)  # BLEEP
for j in range(2):  # OMNY error beeps
    t=np.arange(int(.18*SR))/SR; add(np.sign(np.sin(2*np.pi*330*t))*0.15*np.minimum(1,t/0.005),5.75+j*0.25)
for j in range(2):  # slush splashes
    t=np.arange(int(.3*SR))/SR; n=np.random.randn(len(t)); n=np.convolve(n,np.ones(12)/12,'same'); add(n*0.9*np.exp(-t*12),8.15+j*0.4)
for j,fr in enumerate([392,392,440,392,523,494]):  # muffled jingle through the wall
    t=np.arange(int(.17*SR))/SR; add((np.sin(2*np.pi*fr*t)+0.3*np.sin(2*np.pi*fr*2*t))*0.18*np.exp(-t*6),10.3+j*0.17)
for j,fr in enumerate([392,370,349,311]):  # sad trombone
    t=np.arange(int((.22 if j<3 else .5)*SR))/SR; add(np.sin(2*np.pi*fr*t+0.6*np.sin(2*np.pi*5*t))*0.22*np.minimum(1,t/0.02),12.3+j*0.22)
def hit(t0):
    t=np.arange(int(.4*SR))/SR; f=50+120*np.exp(-t*25); add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7),t0,1.2)
    add(np.random.randn(int(.15*SR))*np.exp(-np.arange(int(.15*SR))/SR*25)*0.5,t0)
for t0 in (6.8,9.1,11.2,13.2,14.0): hit(t0)
t=np.arange(int(.4*SR))/SR; f=900*np.exp(-t*8)+100; add((np.random.randn(len(t))*0.4+np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*5),4.2,0.6)
fade=int(1.0*SR); out[-fade:]*=np.linspace(1,0,fade)[:,None]
out=np.tanh(out*1.2); out/=np.abs(out).max(); out*=0.9
w=wave.open('nyc.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('ok')
