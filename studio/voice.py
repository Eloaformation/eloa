# Usage: python voice.py script.json OUTDIR  -> OUTDIR/voice.wav + OUTDIR/timeline.json
import json,sys,wave,subprocess,os
from piper import PiperVoice
S=json.load(open(sys.argv[1])); O=sys.argv[2]; os.makedirs(O,exist_ok=True)
D='/home/claude/eloa/studio'
v=PiperVoice.load(f'{D}/voice/fr_FR-tom-medium.onnx')
import re
ve=PiperVoice.load(f'{D}/voice/en_US-ryan-medium.onnx')
def synth(text,p):
    segs=re.split(r'\[en\](.*?)\[/en\]',text)
    if len(segs)==1:
        with wave.open(p,'wb') as w: v.synthesize_wav(text,w)
        return
    fs=[]
    for k,sg in enumerate(segs):
        if not sg.strip(): continue
        q=f'{p}.{k}.wav'
        with wave.open(q,'wb') as w: (ve if k%2 else v).synthesize_wav(sg.strip(),w)
        fs.append(q)
    inp=sum([['-i',q] for q in fs],[])
    subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',''.join(f'[{i}:a]' for i in range(len(fs)))+f'concat=n={len(fs)}:v=0:a=1[o]','-map','[o]','-ar','22050',p],check=True)
t=0.35; lines=[]; parts=[]
for i,l in enumerate(S):
    p=f'{O}/l{i}.wav'
    synth(l['say'],p)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-af','atempo=1.12,volume=1.1',p+'.f.wav'],check=True); os.replace(p+'.f.wav',p)
    d=float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',p]))
    gap=S[i].get('gap_after') or (0.35 if i+1<len(S) and S[i+1]['scene']!=l['scene'] else 0.12)
    lines.append({**l,'start':round(t,3),'end':round(t+d,3)}); parts.append((p,t)); t+=d+gap
total=round(t+3.0,2)
json.dump({'total':total,'lines':lines},open(f'{O}/timeline.json','w'),ensure_ascii=False,indent=1)
inp=sum([['-i',p] for p,_ in parts],[])
f=';'.join(f'[{i}:a]adelay={int(s*1000)}:all=1[a{i}]' for i,(_,s) in enumerate(parts))
f+=';'+''.join(f'[a{i}]' for i in range(len(parts)))+f'amix=inputs={len(parts)}:normalize=0,apad=whole_dur={total}[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',f,'-map','[o]','-ar','44100',f'{O}/voice.wav'],check=True)
print(total)
