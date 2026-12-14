# Usage: bash mix.sh OUTDIR  (voice.wav + ../music.wav -> mix.wav)
D=$(dirname "$0"); O=$1; T=$(python3 -c "import json;print(json.load(open('$O/timeline.json'))['total'])")
ffmpeg -y -loglevel error -i $O/voice.wav -stream_loop -1 -i $D/music.wav -filter_complex "[0:a]highpass=f=70,acompressor,pan=stereo|c0=c0|c1=c0,apad[v];[v]asplit[v1][v2];[1:a]volume=0.09[m];[m][v1]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=400[md];[v2][md]amix=inputs=2:normalize=0,atrim=0:$T,afade=t=out:st=$(python3 -c "print($T-1.5)"):d=1.5,loudnorm=I=-14[o]" -map "[o]" -ar 44100 $O/mix.wav
