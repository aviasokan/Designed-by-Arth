# Synthesised Christmas soundtrack (16s stereo): sleigh bells, music-box melody ("Jingle Bells"-style original-ish phrase), pads, soft kick, whooshes, sparkle on events.
import numpy as np, wave
SR=44100; T=16; N=SR*T; rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
def add(sig,t0,pan=0.0,g=1.0):
    i=int(t0*SR); 
    if i>=N: return
    s=sig[:N-i]*g; L[i:i+len(s)]+=s*(1-max(0,pan)); R[i:i+len(s)]+=s*(1+min(0,pan))
def env(n,a=0.005,d=0.3):
    t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def bell(f,dur=1.6,g=0.3):
    t=np.arange(int(dur*SR))/SR; s=sum(a*np.sin(2*np.pi*f*m*t) for m,a in ((1,1),(2.76,.5),(5.4,.25),(8.93,.12)))
    return s*env(len(t),0.002,dur/4)*g
def music_box(f,dur=0.9,g=0.3):
    t=np.arange(int(dur*SR))/SR; s=np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2*t)+.12*np.sin(2*np.pi*f*4*t)
    return s*env(len(t),0.003,dur/3.2)*g
def pad(f,dur,g=0.12):
    t=np.arange(int(dur*SR))/SR; s=sum(np.sin(2*np.pi*f*(1+d)*t) for d in (-.004,0,.004))/3+.3*np.sin(2*np.pi*f*2*t)
    e=np.minimum(t/0.8,1)*np.minimum((dur-t)/1.0,1); return s*e*g
def kick(g=0.5):
    t=np.arange(int(.35*SR))/SR; f=110*np.exp(-t*14)+40; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)*g
def jingle(g=0.1):
    n=int(.09*SR); x=rng.standard_normal(n); x=np.diff(x,prepend=0); return x*np.exp(-np.arange(n)/SR/0.02)*g
def whoosh(dur,g=0.12):
    n=int(dur*SR); x=rng.standard_normal(n); k=np.ones(60)/60; x=np.convolve(x,k,'same'); t=np.arange(n)/SR
    return x*np.sin(np.pi*t/dur)**2*g*6
def boom(g=0.5):
    t=np.arange(int(1.2*SR))/SR; x=rng.standard_normal(len(t)); k=np.ones(40)/40; x=np.convolve(x,k,'same'); return (x*2+np.sin(2*np.pi*(60*np.exp(-t*3)+30)*t))*np.exp(-t*3.2)*g*.5
def crackle(dur=.8,g=.15):
    n=int(dur*SR); x=np.zeros(n); idx=rng.integers(0,n,int(dur*70)); x[idx]=rng.standard_normal(len(idx)); x=np.convolve(x,np.exp(-np.arange(300)/30),'same'); return x*np.linspace(1,0,n)*g
midi=lambda m:440*2**((m-69)/12)
# fade-in sparkle on lights ignition
for i,t in enumerate(np.linspace(1.0,2.6,9)): add(bell(midi(84+[0,2,4,7,9,12,9,7,4][i]),1.2,.16),t,pan=(i%2-.5)*.8)
add(whoosh(1.2),0.9)
# pad chord progression (C - Am - F - G, 4s each in C major)
chords=[[48,55,64,67],[45,52,60,64],[41,53,60,65],[43,50,59,62]]
for k,c in enumerate(chords):
    for m in c: add(pad(midi(m),4.4),k*4-0.2 if k else 0.3)
# melody (original merry phrase in C): start at the title stamp
mel=[(2.6,76),(3.0,76),(3.4,76),(4.0,76),(4.4,76),(4.8,76),(5.2,76),(5.6,79),(5.95,72),(6.3,74),(6.6,76),
     (8.0,77),(8.4,77),(8.8,77),(9.2,77),(9.6,77),(10.0,76),(10.4,76),(10.8,76),(11.0,76),(11.4,74),(11.8,74),(12.2,76),(12.8,74),(13.6,79)]
for t,m in mel: add(music_box(midi(m),1.0,.26),t,pan=.15)
# bass + kick from the title
for b in range(int(2.6*2),int(14.5*2)):
    t=b/2; add(kick(.38 if b%2==0 else .16),t); 
    if b%2==0: add(music_box(midi([36,33,29,31][int(t//4)%4]),0.8,.28),t)
# sleigh bells rhythm
for b in np.arange(2.6,15.0,0.25): add(jingle(.09 if (b*4)%2==0 else .06),b,pan=np.sin(b)*.5)
# sleigh whoosh with bells
add(whoosh(3.8,.1),7.2); 
for b in np.arange(7.2,11.0,0.12): add(jingle(.07),b,pan=(1-(b-7.2)/3.8)*1.0-.5)
# title stamp hits
for i in range(5): add(bell(midi(72+i*2),1.0,.22),2.6+i*0.1)
for i in range(9): add(bell(midi(79+(i%3)*2),0.9,.18),3.2+i*0.075)
# bursts
for t in (4.4,5.0,11.0,11.6,12.2,12.7,13.3,13.6,13.8): add(whoosh(.8,.09),t-.8); add(boom(.42),t); add(crackle(.9,.12),t+.1); add(bell(midi(88),1.0,.14),t,pan=np.sin(t))
# finale shimmer
for i,t in enumerate(np.linspace(13.5,15.0,10)): add(bell(midi(84+[0,4,7,12,7,4,0,7,12,16][i]),1.4,.14),t)
add(pad(midi(60),2.4,.2),13.6)
# stereo echo, normalise, fade
d=int(.28*SR); L2=L.copy(); R2=R.copy(); L2[d:]+=R[:-d]*.28; R2[d:]+=L[:-d]*.28
fade=np.ones(N); fade[:int(.5*SR)]=np.linspace(0,1,int(.5*SR)); fade[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))
x=np.stack([L2*fade,R2*fade],1); x=np.tanh(x*1.2); x=x/np.abs(x).max()*0.89
print('rms',np.sqrt((x**2).mean()).round(3),'peak',np.abs(x).max().round(3))
w=wave.open('christmas-music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
