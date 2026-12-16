import cairocffi as cairo, json, math, sys, subprocess
from collections import namedtuple
_TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')
_orig = cairo.Context.text_extents
cairo.Context.text_extents = lambda self, s: _TE(*_orig(self, s))

W, H, FPS = 1080, 1920, 30
TL = json.load(open('/home/claude/quiz_sonnet/timeline.json'))
TOTAL = TL['total']
LINES = TL['lines']

NAVY0 = (0x0b/255, 0x06/255, 0x1a/255)
NAVY1 = (0x2a/255, 0x0e/255, 0x4f/255)
PANEL = (0x12/255, 0x08/255, 0x24/255)
ORANGE = (0x22/255, 0xD3/255, 0xEE/255)
CREAM = (0xF6/255, 0xF1/255, 0xEA/255)
YELLOW = (1.0, 0.35, 0.85)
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


CTA0 = [l for l in LINES if l['scene'] == 'cta'][0]['start']
ORDER = ['quiz', 'cta']
WIN = {'quiz': (0, CTA0 - 0.25), 'cta': (CTA0 - 0.25, TOTAL)}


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
    # neon blobs + scanlines
    for k,(cx,cy,r,col) in enumerate([(200,400,520,(1,0.35,0.85)),(900,1300,600,(0.13,0.83,0.93)),(500,1800,450,(0.55,0.3,1))]):
        x=cx+80*math.sin(t*0.7+k*2); y=cy+60*math.cos(t*0.5+k)
        g2=cairo.RadialGradient(x,y,0,x,y,r); g2.add_color_stop_rgba(0,*col,0.22); g2.add_color_stop_rgba(1,*col,0)
        ctx.set_source(g2); ctx.paint()
    ctx.set_source_rgba(1,1,1,0.025)
    for yy in range(int((t*40)%8),H,8): ctx.rectangle(0,yy,W,2)
    ctx.fill()
    # diagonal light sweep
    sx=((t*350)%(W+1400))-700
    g3=cairo.LinearGradient(sx,0,sx+300,300); g3.add_color_stop_rgba(0,1,1,1,0); g3.add_color_stop_rgba(.5,1,1,1,0.05); g3.add_color_stop_rgba(1,1,1,1,0)
    ctx.set_source(g3); ctx.paint()
    # header
    font(ctx, 40, 'bold')
    ctx.set_source_rgba(*CREAM, 0.95)
    ctx.move_to(70, 140); ctx.show_text('ELOA')
    e = ctx.text_extents('ELOA')
    font(ctx, 30, 'normal')
    ctx.set_source_rgba(*ORANGE, 1)
    ctx.move_to(70 + e.x_advance + 20, 140); ctx.show_text("QUIZ SQL #06")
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


OPTS = [('A', 'INNER JOIN'), ('B', 'LEFT JOIN'), ('C', 'RIGHT JOIN'), ('D', 'CROSS JOIN')]
QL = ['Quelle jointure garde', 'toutes les lignes de', 'la table de gauche ?']
T_TIMER_END = L(6)['end']
CH0 = T_TIMER_END + 0.15
CH1 = CH0 + 5.0
REV = L(7)['start']
CORRECT = 1


def scene_quiz(ctx, t):
    # pill
    a = ease((t - 0.2) / 0.4)
    font(ctx, 34, 'bold')
    e = ctx.text_extents('QUIZ #06')
    ctx.set_source_rgba(*ORANGE, a); rrect(ctx, W / 2 - e.x_advance / 2 - 30, 220, e.x_advance + 60, 64, 32); ctx.fill()
    text_c(ctx, 'QUIZ #06', W / 2, 264, CREAM, a)
    # question
    q = ease((t - L(1)['start'] + 0.1) / 0.4)
    font(ctx, 68, 'bold')
    for i, s_ in enumerate(QL):
        text_c(ctx, s_, W / 2, 375 + i * 80 + 20 * (1 - q), CREAM, q)
    # cards
    for i, (k, lab) in enumerate(OPTS):
        c = ease((t - L(2 + i)['start'] + 0.05) / 0.35)
        if c <= 0: continue
        x, y, w, h = 70, 590 + i * 160 + 30 * (1 - c), W - 140, 132
        good = (i == CORRECT)
        rv = ease((t - REV) / 0.4)
        al = c * (1 - 0.65 * rv) if not good else c
        if good and rv > 0:
            ctx.set_source_rgba(*GREEN, 0.9 * rv); rrect(ctx, x, y, w, h, 30); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.08 * al); rrect(ctx, x, y, w, h, 30); ctx.fill()
        # badge
        bc = ORANGE if not (good and rv > 0) else (1, 1, 1)
        ctx.set_source_rgba(*bc, al); ctx.arc(x + 80, y + h / 2, 42, 0, 2 * math.pi); ctx.fill()
        font(ctx, 48, 'bold')
        text_c(ctx, k, x + 80, y + h / 2 + 17, CREAM if not (good and rv > 0) else NAVY0, al)
        font(ctx, 54, 'bold', mono=True)
        ctx.set_source_rgba(*(NAVY0 if good and rv > 0.5 else CREAM), al)
        ctx.move_to(x + 160, y + h / 2 + 19); ctx.show_text(lab)
    # timer
    if L(6)['start'] - 0.1 <= t < REV - 0.1:
        j = ease((t - L(6)['start']) / 0.4)
        font(ctx, 58, 'bold')
        text_c(ctx, 'À vous de jouer !', W / 2, 1300, ORANGE, j)
        cx, cy, r = W / 2, 1395, 70
        ctx.set_source_rgba(1, 1, 1, 0.12 * j); ctx.set_line_width(16); ctx.new_sub_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.stroke()
        if t >= CH0:
            p = min(1.0, (t - CH0) / 5.0)
            ctx.set_source_rgba(*ORANGE, 1); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.new_sub_path(); ctx.arc(cx, cy, r, -math.pi / 2 + 2 * math.pi * p, 1.5 * math.pi); ctx.stroke()
            n = max(1, 5 - int(t - CH0)) if t < CH1 else 0
            if n:
                font(ctx, 80, 'bold'); text_c(ctx, str(n), cx, cy + 28, CREAM)
        else:
            ctx.set_source_rgba(*ORANGE, j); ctx.new_sub_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.stroke()
            font(ctx, 80, 'bold'); text_c(ctx, '5', cx, cy + 28, CREAM, j)
    # reveal
    if t >= REV:
        b = ease((t - REV) / 0.4)
        font(ctx, 72, 'bold')
        text_c(ctx, 'Réponse B : LEFT JOIN', W / 2, 1340 + 20 * (1 - b), GREEN, b)
        c2 = ease((t - L(8)['start'] - 2.0) / 0.4)
        if c2 > 0:
            check_chip(ctx, W / 2, 1425, 'NULL si pas de correspondance', L(8)['start'] + 2.0, t, col=GREEN, size=42)


def scene_cta(ctx, t):
    t0 = WIN['cta'][0]
    a = ease((t - t0) / 0.45)
    c1 = L(11)['start']
    k = ease((t - c1) / 0.45)
    font(ctx, 64, 'bold')
    text_c(ctx, 'La réponse complète', W / 2, 330, CREAM, a)
    text_c(ctx, 'est dans ce cours', W / 2, 410, ORANGE, a)
    cy = 480 + 30 * (1 - a)
    x, w, h = 80, W - 160, 470
    ctx.set_source_rgba(1, 1, 1, 0.06 * a); rrect(ctx, x, cy, w, h, 34); ctx.fill()
    ctx.set_source_rgba(*ORANGE, 0.85 * a); ctx.set_line_width(3); rrect(ctx, x, cy, w, h, 34); ctx.stroke()
    font(ctx, 30, 'bold')
    ctx.set_source_rgba(*ORANGE, a); ctx.move_to(x + 50, cy + 70); ctx.show_text('COURS COMPLET')
    font(ctx, 54, 'bold')
    ctx.set_source_rgba(*CREAM, a)
    ctx.move_to(x + 50, cy + 145); ctx.show_text('Masterclass')
    ctx.move_to(x + 50, cy + 210); ctx.show_text('SQL Server 2022 (30 h)')
    font(ctx, 34, 'normal')
    px = x + 50
    for lab in ['T-SQL', 'Jointures', 'Accès à vie']:
        e = ctx.text_extents(lab)
        ctx.set_source_rgba(1, 1, 1, 0.1 * a); rrect(ctx, px, cy + 250, e.x_advance + 40, 62, 31); ctx.fill()
        ctx.set_source_rgba(*CREAM, a); ctx.move_to(px + 20, cy + 293); ctx.show_text(lab)
        px += e.x_advance + 58
    ctx.set_source_rgba(*ORANGE, a); ctx.arc(x + 85, cy + 395, 36, 0, 2 * math.pi); ctx.fill()
    font(ctx, 34, 'bold'); text_c(ctx, 'OT', x + 85, cy + 407, CREAM, a)
    font(ctx, 36, 'bold'); ctx.set_source_rgba(*CREAM, a); ctx.move_to(x + 145, cy + 388); ctx.show_text('Olivier Thuillier')
    font(ctx, 30, 'normal'); ctx.set_source_rgba(*CREAM, 0.75 * a); ctx.move_to(x + 145, cy + 430); ctx.show_text('20 ans de DBA · Canal+ · TF1')
    if k > 0:
        pulse = 1 + 0.04 * math.sin((t - c1) * 6) if t > c1 + 0.5 else 1
        ctx.save(); ctx.translate(W / 2, 1110); ctx.scale(pulse * (0.9 + 0.1 * k), pulse * (0.9 + 0.1 * k))
        bw, bh = 640, 120
        ctx.set_source_rgba(*ORANGE, k); rrect(ctx, -bw / 2, -bh / 2, bw, bh, bh / 2); ctx.fill()
        font(ctx, 48, 'bold'); text_c(ctx, 'LIEN EN DESCRIPTION', 0, 17, (1, 1, 1), k)
        ctx.restore()


SCENES = {'quiz': scene_quiz, 'cta': scene_cta}

# subtitles: chunks of up to 4 words, per line, word timing by characters
CHUNKS = []
for i, l in enumerate(LINES):
    if l['scene'] in ('hook', 'ans'):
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
            frame(float(tt)).write_to_png(f'/home/claude/quiz_sonnet/neon_{tt}.png')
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
