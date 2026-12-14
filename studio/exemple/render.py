import cairocffi as cairo, json, math, sys, subprocess
from collections import namedtuple
_TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')
_orig = cairo.Context.text_extents
cairo.Context.text_extents = lambda self, s: _TE(*_orig(self, s))

W, H, FPS = 1080, 1920, 30
TL = json.load(open('/home/claude/v2/timeline.json'))
TOTAL = TL['total']
LINES = TL['lines']

NAVY0 = (0x14/255, 0x17/255, 0x2d/255)
NAVY1 = (0x23/255, 0x28/255, 0x47/255)
PANEL = (0x0d/255, 0x10/255, 0x20/255)
ORANGE = (0xE4/255, 0x57/255, 0x2E/255)
CREAM = (0xF6/255, 0xF1/255, 0xEA/255)
YELLOW = (1.0, 0.82, 0.25)
GREEN = (0.45, 0.85, 0.5)
RED = (0.93, 0.27, 0.27)
GREY = (0.6, 0.62, 0.7)


def scene_bounds():
    b = {}
    for l in LINES:
        s = l['scene']
        b.setdefault(s, [l['start'], l['end']])
        b[s][1] = l['end']
    return b


SB = scene_bounds()
ORDER = ['hook', 'drop', 'backup', 'restore', 'cta']
# scene windows: from first line start (minus a little) to next scene start
WIN = {}
for i, s in enumerate(ORDER):
    st = 0 if i == 0 else SB[s][0] - 0.25
    en = TOTAL if i == len(ORDER) - 1 else SB[ORDER[i + 1]][0] - 0.25
    WIN[s] = (st, en)


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def font(ctx, size, weight='bold', family='Jost', mono=False):
    fam = 'JetBrains Mono' if mono else family
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if weight == 'bold' else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def text_c(ctx, s, cx, y, col, a=1.0):
    e = ctx.text_extents(s)
    ctx.set_source_rgba(*col, a)
    ctx.move_to(cx - e.width / 2 - e.x_bearing, y)
    ctx.show_text(s)
    return e


def wrap(ctx, s, maxw):
    words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if ctx.text_extents(t).x_advance > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def background(ctx, t):
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgb(0, *NAVY1)
    g.add_color_stop_rgb(1, *NAVY0)
    ctx.set_source(g); ctx.paint()
    # subtle grid of dots
    ctx.set_source_rgba(1, 1, 1, 0.035)
    off = (t * 12) % 60
    for yy in range(0, H + 60, 60):
        for xx in range(0, W + 60, 60):
            ctx.arc(xx, yy + off, 2, 0, 2 * math.pi); ctx.fill()
    # header
    font(ctx, 40, 'bold')
    ctx.set_source_rgba(*CREAM, 0.95)
    ctx.move_to(70, 140); ctx.show_text('ELOA')
    e = ctx.text_extents('ELOA')
    font(ctx, 30, 'normal')
    ctx.set_source_rgba(*ORANGE, 1)
    ctx.move_to(70 + e.x_advance + 20, 140); ctx.show_text('ASTUCE SQL #2')
    # small cylinder icon right
    cx, cy = W - 110, 118
    ctx.set_source_rgb(*ORANGE)
    ctx.save(); ctx.translate(cx, cy - 22); ctx.scale(34, 10); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.rectangle(cx - 34, cy - 22, 68, 44); ctx.fill()
    ctx.save(); ctx.translate(cx, cy + 22); ctx.scale(34, 10); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()


KW = {'DROP', 'DATABASE', 'BACKUP', 'TO', 'DISK', 'WITH', 'CHECKSUM', 'COMPRESSION', 'RESTORE', 'FROM'}


def code_panel(ctx, x, y, w, lines, t0, t, cps=28, dim=None, hi=None):
    """lines: list of strings; types out from t0. returns panel height"""
    lh = 64; pad = 44
    h = pad * 2 + lh * len(lines) + 30
    ctx.set_source_rgba(*PANEL, 0.96); rrect(ctx, x, y, w, h, 26); ctx.fill()
    for i, c in enumerate([(0.93, 0.33, 0.3), (0.96, 0.75, 0.25), (0.35, 0.8, 0.4)]):
        ctx.set_source_rgb(*c); ctx.arc(x + 40 + i * 32, y + 34, 9, 0, 2 * math.pi); ctx.fill()
    font(ctx, 40, 'bold', mono=True)
    total_chars = 0
    shown = max(0, int((t - t0) * cps))
    for li, s in enumerate(lines):
        yy = y + pad + 40 + li * lh + 30
        if hi is not None and li == hi[0] and t >= hi[1]:
            a = ease((t - hi[1]) / 0.3)
            ctx.set_source_rgba(*GREEN, 0.16 * a); rrect(ctx, x + 18, yy - 48, w - 36, lh + 2, 10); ctx.fill()
        n = max(0, min(len(s), shown - total_chars)); total_chars += len(s)
        part = s[:n]
        xx = x + pad
        tokens = []
        buf = ''
        for ch in part:
            if ch in " ,;=":
                if buf: tokens.append(buf); buf = ''
                tokens.append(ch)
            else:
                buf += ch
        if buf: tokens.append(buf)
        for tok in tokens:
            if tok.strip(",; =").upper() in KW and tok.strip(",;").isupper():
                col = ORANGE
            elif tok.startswith("'"):
                col = GREEN
            elif tok in ",;=":
                col = GREY
            else:
                col = CREAM
            a = 0.45 if (dim is not None and li in dim) else 1
            ctx.set_source_rgba(*col, a)
            ctx.move_to(xx, yy); ctx.show_text(tok)
            xx += ctx.text_extents(tok).x_advance
        # caret
        if n < len(s) and n > 0 or (li == len(lines) - 1 and n == len(s) and int(t * 2) % 2 == 0 and shown < total_chars + 20):
            if n < len(s) or li == len(lines) - 1:
                ctx.set_source_rgba(*CREAM, 0.8); ctx.rectangle(xx + 4, yy - 38, 18, 46); ctx.fill()
    return h


def cross_item(ctx, x, y, label, t0, t):
    a = ease((t - t0) / 0.35)
    if a <= 0: return
    font(ctx, 54, 'bold')
    ctx.set_source_rgba(*CREAM, a)
    ctx.move_to(x + 90, y); ctx.show_text(label)
    e = ctx.text_extents(label)
    # red X badge
    ctx.set_source_rgba(*RED, a); ctx.arc(x + 30, y - 18, 30, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(7)
    ctx.move_to(x + 18, y - 30); ctx.line_to(x + 42, y - 6); ctx.move_to(x + 42, y - 30); ctx.line_to(x + 18, y - 6); ctx.stroke()
    # strike
    s = ease((t - t0 - 0.25) / 0.3)
    if s > 0:
        ctx.set_source_rgba(*RED, 0.9); ctx.set_line_width(7)
        ctx.move_to(x + 86, y - 18); ctx.line_to(x + 90 + e.x_advance * s, y - 18); ctx.stroke()


def check_chip(ctx, cx, y, label, t0, t, col=GREEN, size=50):
    a = ease((t - t0) / 0.35)
    if a <= 0: return
    font(ctx, size, 'bold')
    e = ctx.text_extents(label)
    w = e.x_advance + 130; h = size + 50
    sc = 0.85 + 0.15 * a
    ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc)
    ctx.set_source_rgba(*col, 0.18 * a); rrect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.fill()
    ctx.set_source_rgba(*col, a); ctx.set_line_width(4); rrect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.stroke()
    ctx.set_source_rgba(*col, a); ctx.arc(-w / 2 + 55, 0, 24, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*NAVY0, a); ctx.set_line_width(6)
    ctx.move_to(-w / 2 + 43, 0); ctx.line_to(-w / 2 + 52, 10); ctx.line_to(-w / 2 + 68, -10); ctx.stroke()
    ctx.set_source_rgba(*CREAM, a); ctx.move_to(-w / 2 + 95, size * 0.35); ctx.show_text(label)
    ctx.restore()


def L(i):
    return LINES[i]


def scene_hook(ctx, t):
    a = ease((t - 0.2) / 0.4)
    font(ctx, 104, 'bold')
    y = 760
    for i, s in enumerate(['Tu vas supprimer', 'une base', 'de données ?']):
        text_c(ctx, s, W / 2, y + i * 125 - 30 * (1 - a), CREAM, a)
    t2 = L(1)['start']
    b = ease((t - t2) / 0.35)
    if b > 0:
        sc = 1.25 - 0.25 * b
        ctx.save(); ctx.translate(W / 2, 1220); ctx.scale(sc, sc)
        font(ctx, 92, 'bold')
        s = 'STOP.'
        text_c(ctx, s, 0, -20, CREAM, b)
        font(ctx, 120, 'bold')
        e = ctx.text_extents('Fais ça AVANT')
        ctx.set_source_rgba(*ORANGE, b); rrect(ctx, -e.x_advance / 2 - 40, 30, e.x_advance + 80, 160, 30); ctx.fill()
        text_c(ctx, 'Fais ça AVANT', 0, 150, CREAM, b)
        ctx.restore()


def scene_drop(ctx, t):
    t0 = WIN['drop'][0]
    a = ease((t - t0) / 0.4)
    ctx.save(); ctx.translate(0, 40 * (1 - a))
    font(ctx, 62, 'bold')
    text_c(ctx, 'Une seule commande…', W / 2, 330, CREAM, a)
    code_panel(ctx, 70, 400, W - 140, ['DROP DATABASE Ventes;'], L(2)['start'] + 0.2, t, cps=24)
    ctx.restore()
    # items
    d = L(2)
    span = d['end'] - d['start']
    items = [('Les tables', d['start'] + span * 0.55), ('Les données', d['start'] + span * 0.72), ('Les procédures', d['start'] + span * 0.86)]
    for i, (lab, ts) in enumerate(items):
        cross_item(ctx, 150, 760 + i * 120, lab, ts, t)
    ts = L(3)['start']
    b = ease((t - ts) / 0.35)
    if b > 0:
        sc = 1.15 - 0.15 * b
        ctx.save(); ctx.translate(W / 2, 1185); ctx.scale(sc, sc)
        font(ctx, 66, 'bold')
        e = ctx.text_extents('AUCUN RETOUR EN ARRIÈRE')
        ctx.set_source_rgba(*RED, b); rrect(ctx, -e.x_advance / 2 - 40, -70, e.x_advance + 80, 112, 24); ctx.fill()
        text_c(ctx, 'AUCUN RETOUR EN ARRIÈRE', 0, 8, (1, 1, 1), b)
        ctx.restore()


def scene_backup(ctx, t):
    t0 = WIN['backup'][0]
    a = ease((t - t0) / 0.4)
    ctx.save(); ctx.translate(0, 40 * (1 - a))
    font(ctx, 66, 'bold')
    text_c(ctx, 'Le réflexe pro :', W / 2, 330, ORANGE, a)
    font(ctx, 58, 'bold')
    text_c(ctx, 'une sauvegarde complète', W / 2, 410, CREAM, a)
    code_panel(ctx, 50, 480, W - 100,
               ['BACKUP DATABASE Ventes', "TO DISK = 'D:\\Backup\\Ventes.bak'", 'WITH CHECKSUM, COMPRESSION;'],
               L(4)['start'] + 0.9, t, cps=30, hi=(2, L(5)['start'] + 0.3))
    ctx.restore()
    check_chip(ctx, W / 2, 1010, '1 seule commande', L(4)['start'] + 2.6, t, col=ORANGE)
    check_chip(ctx, W / 2, 1160, 'Sauvegarde vérifiée', L(5)['start'] + 1.1, t)


def scene_restore(ctx, t):
    t0 = WIN['restore'][0]
    a = ease((t - t0) / 0.4)
    l = L(6); span = l['end'] - l['start']
    ctx.save(); ctx.translate(0, 40 * (1 - a))
    font(ctx, 62, 'bold')
    text_c(ctx, 'Tu supprimes…', W / 2, 330, CREAM, a)
    code_panel(ctx, 50, 390, W - 100, ['DROP DATABASE Ventes;'], l['start'] + 0.1, t, cps=40, dim=[0] if t > l['start'] + span * 0.35 else None)
    tb = l['start'] + span * 0.35
    b = ease((t - tb) / 0.4)
    if b > 0:
        font(ctx, 62, 'bold')
        text_c(ctx, '…et tu restaures.', W / 2, 690, ORANGE, b)
        code_panel(ctx, 50, 740, W - 100, ['RESTORE DATABASE Ventes', "FROM DISK = 'D:\\Backup\\Ventes.bak';"], tb + 0.2, t, cps=36)
    ctx.restore()
    check_chip(ctx, W / 2, 1180, 'Base récupérée en 1 minute', l['start'] + span * 0.78, t, size=46)


def scene_cta(ctx, t):
    t0 = WIN['cta'][0]
    a = ease((t - t0) / 0.45)
    c1 = L(8)['start']
    k = ease((t - c1) / 0.45)
    # title area: swaps from tagline to "Rejoins ELOA Formation"
    font(ctx, 60, 'bold')
    for i, s in enumerate(["Je t'apprends tout,", 'pas à pas.']):
        text_c(ctx, s, W / 2, 330 + i * 75, CREAM, a * (1 - k))
    if k > 0:
        font(ctx, 96, 'bold')
        text_c(ctx, 'Rejoins', W / 2, 330, CREAM, k)
        text_c(ctx, 'ELOA Formation', W / 2, 440, ORANGE, k)
    # course card
    cy = 520 + 30 * (1 - a)
    x, w, h = 80, W - 160, 470
    ctx.set_source_rgba(1, 1, 1, 0.06 * a); rrect(ctx, x, cy, w, h, 34); ctx.fill()
    ctx.set_source_rgba(*ORANGE, 0.85 * a); ctx.set_line_width(3); rrect(ctx, x, cy, w, h, 34); ctx.stroke()
    font(ctx, 30, 'bold')
    ctx.set_source_rgba(*ORANGE, a); ctx.move_to(x + 50, cy + 70); ctx.show_text('FORMATION SQL SERVER')
    font(ctx, 54, 'bold')
    ctx.set_source_rgba(*CREAM, a)
    ctx.move_to(x + 50, cy + 145); ctx.show_text('Le cours complet sur')
    ctx.move_to(x + 50, cy + 210); ctx.show_text('les BACKUP et RESTORE')
    # pills
    font(ctx, 34, 'normal')
    px = x + 50
    for lab in ['22 leçons', 'Exemples concrets', 'Accès à vie']:
        e = ctx.text_extents(lab)
        ctx.set_source_rgba(1, 1, 1, 0.1 * a); rrect(ctx, px, cy + 250, e.x_advance + 40, 62, 31); ctx.fill()
        ctx.set_source_rgba(*CREAM, a); ctx.move_to(px + 20, cy + 293); ctx.show_text(lab)
        px += e.x_advance + 58
    # author
    ctx.set_source_rgba(*ORANGE, a); ctx.arc(x + 85, cy + 395, 36, 0, 2 * math.pi); ctx.fill()
    font(ctx, 34, 'bold'); text_c(ctx, 'OT', x + 85, cy + 407, CREAM, a)
    font(ctx, 36, 'bold'); ctx.set_source_rgba(*CREAM, a); ctx.move_to(x + 145, cy + 388); ctx.show_text('Olivier Thuillier')
    font(ctx, 30, 'normal'); ctx.set_source_rgba(*CREAM, 0.75 * a); ctx.move_to(x + 145, cy + 430); ctx.show_text('20 ans de DBA · Canal+ · TF1')
    # site + button
    if k > 0:
        font(ctx, 62, 'bold')
        text_c(ctx, 'cours.eloaformation.com', W / 2, 1105, CREAM, k)
        pulse = 1 + 0.04 * math.sin((t - c1) * 6) if t > c1 + 0.5 else 1
        ctx.save(); ctx.translate(W / 2, 1215); ctx.scale(pulse * (0.9 + 0.1 * k), pulse * (0.9 + 0.1 * k))
        bw, bh = 560, 120
        ctx.set_source_rgba(*ORANGE, k); rrect(ctx, -bw / 2, -bh / 2, bw, bh, bh / 2); ctx.fill()
        # shine
        sx = ((t - c1) * 400) % (bw + 400) - bw / 2 - 200
        g = cairo.LinearGradient(sx - 80, 0, sx + 80, 0)
        g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(0.5, 1, 1, 1, 0.28 * k); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.save(); rrect(ctx, -bw / 2, -bh / 2, bw, bh, bh / 2); ctx.clip(); ctx.set_source(g); ctx.paint(); ctx.restore()
        font(ctx, 54, 'bold'); text_c(ctx, 'LIEN EN BIO  →', 0, 19, (1, 1, 1), k)
        ctx.restore()


SCENES = {'hook': scene_hook, 'drop': scene_drop, 'backup': scene_backup, 'restore': scene_restore, 'cta': scene_cta}

# subtitles: chunks of up to 4 words, per line, word timing by characters
CHUNKS = []
for i, l in enumerate(LINES):
    if l['scene'] == 'hook':
        continue
    words = l['show'].split()
    weights = [len(w) + 1 for w in words]
    tot = sum(weights); dur = l['end'] - l['start']
    times = []
    acc = 0
    for w_ in weights:
        times.append(l['start'] + dur * acc / tot); acc += w_
    times.append(l['end'])
    for j in range(0, len(words), 4):
        ws = words[j:j + 4]
        CHUNKS.append({'words': ws, 'wt': times[j:j + len(ws) + 1], 'start': times[j], 'end': times[j + len(ws)]})


def subtitles(ctx, t):
    cur = None
    for c in CHUNKS:
        if c['start'] <= t < c['end'] + 0.15:
            cur = c
    if cur is None:
        return
    font(ctx, 64, 'bold')
    sp = ctx.text_extents(' ').x_advance + 6
    widths = [ctx.text_extents(w).x_advance for w in cur['words']]
    total = sum(widths) + sp * (len(widths) - 1)
    lines = [list(range(len(widths)))]
    if total > W - 140:
        mid = len(widths) // 2
        lines = [list(range(mid)), list(range(mid, len(widths)))]
    y0 = 1520 if len(lines) == 1 else 1480
    for li, idxs in enumerate(lines):
        lw = sum(widths[i] for i in idxs) + sp * (len(idxs) - 1)
        x = W / 2 - lw / 2
        y = y0 + li * 84
        for i in idxs:
            w = cur['words'][i]
            active = cur['wt'][i] <= t < cur['wt'][i + 1]
            ctx.move_to(x, y); ctx.text_path(w)
            ctx.set_source_rgba(0, 0, 0, 0.85); ctx.set_line_width(10); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
            ctx.set_source_rgb(*(YELLOW if active else (1, 1, 1))); ctx.fill()
            x += widths[i] + sp


def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    background(ctx, t)
    for s in ORDER:
        st, en = WIN[s]
        if st - 0.01 <= t < en + 0.35:
            # crossfade out
            fo = 1 - ease((t - en) / 0.35) if t > en else 1
            if fo < 1:
                ctx.push_group(); SCENES[s](ctx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(fo)
            elif t >= st:
                SCENES[s](ctx, t)
    subtitles(ctx, t)
    # progress bar
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.rectangle(0, H - 14, W, 14); ctx.fill()
    ctx.set_source_rgb(*ORANGE); ctx.rectangle(0, H - 14, W * t / TOTAL, 14); ctx.fill()
    # fade from black at start
    if t < 0.25:
        ctx.set_source_rgba(0, 0, 0, 1 - t / 0.25); ctx.paint()
    surf.flush()
    return surf


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for tt in sys.argv[2:]:
            frame(float(tt)).write_to_png(f'/home/claude/v2/still_{tt}.png')
    else:
        out = sys.argv[2]
        n = int(TOTAL * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(n):
            s = frame(i / FPS)
            p.stdin.write(bytes(s.get_data()))
        p.stdin.close(); p.wait()
        print('rc', p.returncode)
