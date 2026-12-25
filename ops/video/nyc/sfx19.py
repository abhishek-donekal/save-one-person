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
for j in range(3):  # gift wrap: tape rips
    t=np.arange(int(.2*SR))/SR; n=np.random.randn(len(t)); n=n-np.convolve(n,np.ones(4)/4,'same'); add(n*0.35*np.linspace(0.2,1,len(t))*np.exp(-np.maximum(0,t-.17)*200),5.7+j*0.3)
for j,fr in enumerate([659,523]):  # subway door chime
    t=np.arange(int(.5*SR))/SR; add(np.sin(2*np.pi*fr*t)*np.exp(-t*4)*0.3,8.1+j*0.28)
for j in range(4):  # super: wrench clanks on the pipe
    t=np.arange(int(.25*SR))/SR; add((np.sin(2*np.pi*870*t)+0.6*np.sin(2*np.pi*2310*t)+0.4*np.sin(2*np.pi*3470*t))*0.2*np.exp(-t*18),10.3+j*0.2)
t=np.arange(int(.7*SR))/SR; f=240+90*np.sin(2*np.pi*2.2*t)+60*t; add(np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*0.13*np.sin(np.pi*t/.7),12.3)  # closet door creak
def hit(t0):
    t=np.arange(int(.4*SR))/SR; f=50+120*np.exp(-t*25); add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7),t0,1.2)
    add(np.random.randn(int(.15*SR))*np.exp(-np.arange(int(.15*SR))/SR*25)*0.5,t0)
for t0 in (6.8,9.1,11.2,13.2,14.0): hit(t0)
t=np.arange(int(.4*SR))/SR; f=900*np.exp(-t*8)+100; add((np.random.randn(len(t))*0.4+np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*5),4.2,0.6)
fade=int(1.0*SR); out[-fade:]*=np.linspace(1,0,fade)[:,None]
out=np.tanh(out*1.2); out/=np.abs(out).max(); out*=0.9
w=wave.open('nyc.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('ok')
