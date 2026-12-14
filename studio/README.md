# Studio ELOA — fabrication des vidéos courtes
1. `pip install piper-tts cairocffi --break-system-packages` ; `mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts && fc-cache -f`
2. Écrire `OUT/script.json` : liste de {scene, say (phonétique pour Tom), show (texte affiché)}. Accroche forte en 1re ligne, CTA final vers cours.eloaformation.com.
3. `python voice.py OUT/script.json OUT` → voice.wav + timeline.json
4. Copier `exemple/render.py` dans OUT, adapter les scènes (ORDER, scene_*) et le chemin du timeline, garder la charte (navy #14172d, orange #E4572E, crème, sous-titres jaunes, en-tête ELOA, barre de progression, CTA). 1080x1920, 30 fps.
5. `bash mix.sh OUT` → mix.wav ; assembler : `ffmpeg -i v.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest final.mp4`
6. Vérifier quelques images fixes avant de valider.
