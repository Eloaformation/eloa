# Studio ELOA — fabrication des vidéos courtes
1. `pip install piper-tts cairocffi --break-system-packages` ; `mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts && fc-cache -f`
2. Écrire `OUT/script.json` : liste de {scene, say (phonétique pour Tom), show (texte affiché)}. Accroche forte en 1re ligne, CTA final vers cours.eloaformation.com.
3. `python voice.py OUT/script.json OUT` → voice.wav + timeline.json
4. Copier `exemple/render.py` dans OUT, adapter les scènes (ORDER, scene_*) et le chemin du timeline, garder la charte (navy #14172d, orange #E4572E, crème, sous-titres jaunes, en-tête ELOA, barre de progression, CTA). 1080x1920, 30 fps.
5. `bash mix.sh OUT` → mix.wav ; assembler : `ffmpeg -i v.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest final.mp4`
6. Vérifier quelques images fixes avant de valider.

## STYLE QUI CHANGE À CHAQUE VIDÉO (règle d'Olivier)
Change le fond et les couleurs à CHAQUE vidéo (ne jamais reprendre le style de la veille), en gardant le logo ELOA et la lisibilité :
1. Bleu nuit + orange (charte d'origine) — studio/exemple/render.py
2. Néon violet + cyan, sous-titres roses, halos animés, lignes rétro, balayage lumineux — studio/themes/neon_exemple_render.py
3. Vert terminal (fond noir #0a0f0a, vert #22c55e, texte blanc, effet curseur qui clignote)
4. Rouge et anthracite (fond #1a1a1a, rouge #ef4444, crème)
5. Bleu océan (dégradé #0c4a6e → #082f49, jaune #facc15)
Tourne dans l'ordre 1→5. Modèle de QUIZ (4 réponses, chrono 5 s) : studio/themes/quiz_exemple_render.py.

## FIN DE VIDÉO (règle d'Olivier)
Tom dit TOUJOURS le NOM du cours à la fin, ex. « La réponse complète est dans ma Masterclass SQL Server 2022, trente heures de formation. Le lien est en description ! »
