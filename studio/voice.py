# Usage: python voice.py script.json OUTDIR  -> OUTDIR/voice.wav + OUTDIR/timeline.json
import json,sys,wave,subprocess,os
from piper import PiperVoice
S=json.load(open(sys.argv[1])); O=sys.argv[2]; os.makedirs(O,exist_ok=True)
D=os.path.dirname(os.path.abspath(__file__))
v=PiperVoice.load(f'{D}/voice/fr_FR-tom-medium.onnx')
t=0.35; lines=[]; parts=[]
for i,l in enumerate(S):
    p=f'{O}/l{i}.wav'
    with wave.open(p,'wb') as w: v.synthesize_wav(l['say'],w)
    d=float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',p]))
    gap=0.45 if i+1<len(S) and S[i+1]['scene']!=l['scene'] else 0.2
    lines.append({**l,'start':round(t,3),'end':round(t+d,3)}); parts.append((p,t)); t+=d+gap
total=round(t+3.0,2)
json.dump({'total':total,'lines':lines},open(f'{O}/timeline.json','w'),ensure_ascii=False,indent=1)
inp=sum([['-i',p] for p,_ in parts],[])
f=';'.join(f'[{i}:a]adelay={int(s*1000)}:all=1[a{i}]' for i,(_,s) in enumerate(parts))
f+=';'+''.join(f'[a{i}]' for i in range(len(parts)))+f'amix=inputs={len(parts)}:normalize=0,apad=whole_dur={total}[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',f,'-map','[o]','-ar','44100',f'{O}/voice.wav'],check=True)
print(total)
