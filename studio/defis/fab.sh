cd /home/claude/exo2; export HF_HUB_DISABLE_XET=1 NODE_PATH=$(npm root -g)
(../clone/venv/bin/python voix.py >> voix.log 2>&1; echo fini > voix.fin) &
for n in 4 5 6 7 8 9 10; do V=$(ls ELOA_Defi_SQL_${n}_*.mp4 2>/dev/null); [ -n "$V" ] && continue
 until [ -s $n/timeline.json ]; do [ -f voix.fin ] && [ ! -s $n/timeline.json ] && { echo "arret voix"; exit 1; }; sleep 10; done; sleep 3
 S=$(python3 -c "import json;print(json.load(open('$n/timeline.json'))['slug'])"); bash ../eloa/studio/mix.sh $n && node r.js $n && ffmpeg -y -loglevel error -i $n/v.mp4 -i $n/mix.wav -c:v copy -af alimiter=limit=0.8:level=false -c:a aac -b:a 192k -shortest -movflags +faststart $n/f.mp4 && mv $n/f.mp4 ELOA_Defi_SQL_${n}_$S.mp4 && echo "@@ $n $(date +%H:%M)" >> fin.log; done; wait
