# Graph Report - eloa10  (2026-12-23)

## Corpus Check
- 77 files · ~94,454 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 16 file(s) not represented in the graph (top: (none) 6, .ttf 5, .woff2 2)

## Summary
- 249 nodes · 421 edges · 45 communities (10 shown, 35 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8b15ac72`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- app.js
- ref_fs
- json
- render.py
- quiz_exemple_render.py
- neon_exemple_render.py
- build.js
- acces.js
- Liens directs des cours ELOA (à utiliser dans chaque CTA et légende)
- Studio ELOA — fabrication des vidéos courtes
- ech.js
- py.js
- exercices/README.md
- homme.js
- mix.sh

## God Nodes (most connected - your core abstractions)
1. `font()` - 11 edges
2. `ease()` - 10 edges
3. `H()` - 8 edges
4. `tuile()` - 8 edges
5. `cadre()` - 8 edges
6. `run()` - 8 edges
7. `H()` - 8 edges
8. `code_panel()` - 8 edges
9. `scene_drop()` - 8 edges
10. `font()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `background()` --indirect_call--> `H()`  [INFERRED]
  studio/exemple/render.py → studio/defis/plan.py
- `frame()` --indirect_call--> `H()`  [INFERRED]
  studio/exemple/render.py → studio/defis/plan.py
- `background()` --indirect_call--> `H()`  [INFERRED]
  studio/themes/neon_exemple_render.py → studio/defis/plan.py
- `frame()` --indirect_call--> `H()`  [INFERRED]
  studio/themes/neon_exemple_render.py → studio/defis/plan.py
- `background()` --indirect_call--> `H()`  [INFERRED]
  studio/themes/quiz_exemple_render.py → studio/defis/plan.py

## Import Cycles
- None detected.

## Communities (45 total, 35 thin omitted)

### Community 0 - "app.js"
Cohesion: 0.08
Nodes (52): AD(), att(), b64(), BAD(), BR, cadre(), CO(), color() (+44 more)

### Community 1 - "ref_fs"
Cohesion: 0.08
Nodes (18): {chromium}, fs, {chromium}, fs, {chromium}, fs, {chromium}, fs (+10 more)

### Community 2 - "json"
Cohesion: 0.13
Nodes (7): fin(), L(), P(), T(), dire(), pose(), synth()

### Community 3 - "render.py"
Cohesion: 0.32
Nodes (16): background(), check_chip(), code_panel(), cross_item(), ease(), font(), frame(), L() (+8 more)

### Community 4 - "quiz_exemple_render.py"
Cohesion: 0.25
Nodes (14): H(), background(), check_chip(), code_panel(), cross_item(), ease(), font(), frame() (+6 more)

### Community 5 - "neon_exemple_render.py"
Cohesion: 0.26
Nodes (13): background(), check_chip(), code_panel(), cross_item(), ease(), font(), frame(), L() (+5 more)

### Community 6 - "build.js"
Cohesion: 0.13
Nodes (13): app, corps, deb(), fs, g(), L, mot, PUB (+5 more)

### Community 7 - "acces.js"
Cohesion: 0.35
Nodes (11): b(), ckey(), cle(), dec(), emb(), enc(), fs, neuf() (+3 more)

### Community 8 - "Liens directs des cours ELOA (à utiliser dans chaque CTA et légende)"
Cohesion: 0.50
Nodes (3): Liens directs des cours ELOA (à utiliser dans chaque CTA et légende), PRONONCIATION (Tom), RÈGLE LIENS (obligatoire)

### Community 9 - "Studio ELOA — fabrication des vidéos courtes"
Cohesion: 0.50
Nodes (3): FIN DE VIDÉO (règle d'Olivier), Studio ELOA — fabrication des vidéos courtes, STYLE QUI CHANGE À CHAQUE VIDÉO (règle d'Olivier)

## Knowledge Gaps
- **2 isolated node(s):** `HF_HUB_DISABLE_XET`, `NODE_PATH`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 110 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `H()` connect `quiz_exemple_render.py` to `json`, `render.py`, `neon_exemple_render.py`?**
  _High betweenness centrality (0.006) - this node is a cross-community bridge._
- **What connects `HF_HUB_DISABLE_XET`, `NODE_PATH` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `app.js` be split into smaller, more focused modules?**
  _Cohesion score 0.07597402597402597 - nodes in this community are weakly interconnected._
- **Should `ref_fs` be split into smaller, more focused modules?**
  _Cohesion score 0.08374384236453201 - nodes in this community are weakly interconnected._
- **Should `json` be split into smaller, more focused modules?**
  _Cohesion score 0.12666666666666668 - nodes in this community are weakly interconnected._
- **Should `build.js` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._