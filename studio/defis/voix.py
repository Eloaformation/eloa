import json,sys,time
src=open('/home/claude/t3/voix.py').read().split('def dire(')[0];exec(src)
sys.path.insert(0,'/home/claude/s17');from esp import att,norm,ecart
sr=m.sr;G=44100
def pose(a):
    b=librosa.resample(a,orig_sr=sr,target_sr=16000);P=ph(b.astype('float32'));e=P[-1][0]
    r=librosa.feature.rms(y=b,frame_length=400,hop_length=160)[0];db=20*np.log10(r+1e-6);k=int((e+.06)*100);end=min(len(db),k+28)
    c=next((j for j in range(k,end) if db[j]<-40),k+int(np.argmin(db[k:end])) if end>k else k);n=int((c/100+.02)*sr)
    a=a[:n].copy();q=int(.045*sr);a[-q:]*=np.linspace(1,0,q)**1.5;a[:200]*=np.linspace(0,1,200)
    sf.write(W+'/x.wav',a,sr);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',W+'/x.wav','-af',AF,'-ar','44100','-ac','1',W+'/y.wav'],check=True)
    a,_=sf.read(W+'/y.wav');v=np.abs(a)>.02;a=np.clip(a*(.13/np.sqrt((a[v]**2).mean())),-.95,.95);a[-900:]*=np.linspace(1,0,900);a[:200]*=np.linspace(0,1,200)
    return a
def dire(t):
    f=f"{W}/{hashlib.md5(t.encode()).hexdigest()[:12]}.wav"
    if os.path.exists(f): return sf.read(f)[0]
    A=att(t);best=None
    for s in (11,12,13,14):
        torch.manual_seed(s);w=m.generate(t,'fr',exaggeration=.9,cfg_weight=.4,temperature=.65)[0].numpy()
        try: a=pose(w)
        except Exception as x: print('raté',x);continue
        h=''.join(x for _,x in ph(librosa.resample(a,orig_sr=G,target_sr=16000).astype('float32')));d=ecart(A,norm(h));r=len(a)/G/(len(t)/18.5);d2=d+max(0,r-1.35)+max(0,.6-r)
        if best is None or d2<best[0]: best=(d2,a,h)
        if d2<.18: break
    sf.write(f,best[1],G);print(f"-- {best[0]:.2f} s{s} {len(best[1])/G:.1f}s {t[:60]} | {best[2][:70] if best[0]>.2 else ''}",flush=True);return best[1]
def tic(f,d=.09,g=.16):
    x=np.arange(int(d*G))/G;return g*np.sin(2*np.pi*f*x)*np.exp(-x*45)
for v in json.load(open('/home/claude/exo2/plan.json')):
    O=f"/home/claude/exo2/{v['n']}";os.makedirs(O,exist_ok=True);A=[dire(l['say']) for l in v['L']];t=.3;put=[];L=[]
    for i,(l,a) in enumerate(zip(v['L'],A)):
        e=t+len(a)/G;put.append((a,t));L.append(dict(l,start=round(t,3),end=round(e,3)))
        if l.get('pause'): put+=[(tic(880),e+.3+k) for k in range(4)]+[(tic(1320,.25,.18),e+4.3)];L[-1]['cd']=round(e+.3,3);t=e+4.7
        else: t=e+(2.2 if i+1==len(A) else .42 if v['L'][i+1]['scene']==l['scene'] else .5)
    o=np.zeros(int(t*G)+10)
    for a,s in put: i=int(s*G);o[i:i+len(a)]+=a
    sf.write(O+'/voice.wav',o,G);json.dump(dict(v,total=round(t,2),lines=L),open(O+'/timeline.json','w'),ensure_ascii=False);print('@@',v['n'],round(t,1),flush=True)
print('@@FIN')
