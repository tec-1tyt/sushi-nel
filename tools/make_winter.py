"""Renders the holiday decorations as transparent images: a snowy fir tree and a wreath.

Our own drawing, needle by needle, so nothing is borrowed. Run from site/:  python tools/make_winter.py
Tree coordinates are a 200 x 270 box; server/render/winter.js lays the twinkling lights over the same box.
"""
import math
import os
import random

from PIL import Image, ImageChops, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'img', 'winter')
S = 8  # pixels per unit while drawing (downscaled at the end for smooth edges)
rnd = random.Random(2027)


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def layer(w, h):
    img = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def px(*p):
    return [(x * S, y * S) for x, y in p]


DEEP, MID, LIGHT, TIP = (6, 38, 34), (18, 82, 64), (46, 128, 98), (118, 182, 156)


def sprig(d, x, y, angle, length, shade, needle=5.2):
    """A twig with needles on both sides. shade 0 = in shadow, 1 = lit."""
    ex, ey = x + math.cos(angle) * length, y + math.sin(angle) * length
    d.line(px((x, y), (ex, ey)), fill=(52, 38, 26, 255), width=int(0.55 * S))
    steps = max(4, int(length * 1.5))
    for i in range(steps + 1):
        t = i / steps
        bx, by = x + (ex - x) * t, y + (ey - y) * t
        for side in (-1, 1):
            a = angle + side * rnd.uniform(0.55, 1.15)
            n = needle * (1 - 0.45 * t) * rnd.uniform(0.7, 1.15)
            base = mix(DEEP, MID, min(1, shade * 1.4)) if shade < 0.6 else mix(MID, LIGHT, (shade - 0.6) * 2.2)
            if rnd.random() < 0.10 * shade + 0.55 * max(0, t - 0.75):
                base = mix(base, TIP, rnd.uniform(0.35, 0.8))
            col = tuple(max(0, min(255, c + rnd.randint(-10, 10))) for c in base)
            d.line(px((bx, by), (bx + math.cos(a) * n, by + math.sin(a) * n)), fill=col + (255,), width=max(1, int(rnd.uniform(0.42, 0.72) * S)))


def snow_clump(snow, x, y, w, h):
    """Soft, lumpy snow resting on a branch: a blue underside, then white on top."""
    lumps = [(x + rnd.uniform(-w, w), y + rnd.uniform(-h * 0.35, h * 0.35), rnd.uniform(0.45, 1.0) * h) for _ in range(int(5 + w))]
    for lx, ly, r in lumps:
        snow.ellipse(px((lx - r * 1.25, ly - r * 0.55 + 0.7), (lx + r * 1.25, ly + r * 0.75 + 0.7)), fill=(166, 200, 214, 235))
    for lx, ly, r in lumps:
        snow.ellipse(px((lx - r, ly - r * 0.7), (lx + r, ly + r * 0.45)), fill=(246, 251, 253, 255))


def shaded_ball(size, base):
    """A glossy bauble: dark rim, light from the upper left."""
    n = int(size * S)
    ball = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(ball)
    steps = 26
    for i in range(steps):
        t = i / (steps - 1)
        col = mix(mix(base, (0, 0, 0), 0.3), mix(base, (255, 255, 255), 0.55), t ** 1.4)
        r = n / 2 * (1 - t * 0.86)
        cx, cy = n / 2 - t * n * 0.17, n / 2 - t * n * 0.19
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (255,))
    d.ellipse([n * 0.24, n * 0.18, n * 0.40, n * 0.32], fill=(255, 255, 255, 220))
    return ball


def paste(canvas, stamp, cx, cy, shadow=True):
    x, y = int(cx * S - stamp.width / 2), int(cy * S - stamp.height / 2)
    if shadow:
        sh = Image.new('RGBA', stamp.size, (0, 14, 12, 0))
        sh.putalpha(stamp.getchannel('A').point(lambda v: int(v * 0.5)))
        pad = Image.new('RGBA', (stamp.width + 8 * S, stamp.height + 8 * S), (0, 0, 0, 0))
        pad.paste(sh, (4 * S, 4 * S))
        canvas.alpha_composite(pad.filter(ImageFilter.GaussianBlur(1.4 * S)), (x - 4 * S + S, y - 4 * S + 2 * S))
    canvas.alpha_composite(stamp, (x, y))


def bauble(canvas, x, y, r, base):
    d = ImageDraw.Draw(canvas)
    d.line(px((x, y - r - 3.5), (x, y - r)), fill=(214, 178, 92, 255), width=int(0.45 * S))
    paste(canvas, shaded_ball(r * 2, base), x, y)
    d.rounded_rectangle(px((x - r * 0.36, y - r - 1.1), (x + r * 0.36, y - r + 1.0)), radius=S * 0.5, fill=(224, 188, 96, 255))


def maki(canvas, x, y, r):
    """A maki roll hung as a bauble: nori, grains of rice, salmon and cucumber."""
    n = int(r * 2 * S)
    m = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(m)
    d.ellipse([0, 0, n - 1, n - 1], fill=(14, 34, 30, 255))
    d.ellipse([n * 0.10, n * 0.10, n * 0.90, n * 0.90], fill=(250, 247, 238, 255))
    for _ in range(int(r * r * 2.6)):
        a, q = rnd.uniform(0, 6.283), math.sqrt(rnd.random()) * n * 0.37
        gx, gy = n / 2 + math.cos(a) * q, n / 2 + math.sin(a) * q
        d.ellipse([gx - 0.55 * S, gy - 0.35 * S, gx + 0.55 * S, gy + 0.35 * S], fill=rnd.choice([(255, 255, 252, 255), (232, 228, 214, 255)]))
    d.rounded_rectangle([n * 0.30, n * 0.34, n * 0.60, n * 0.66], radius=n * 0.08, fill=(240, 126, 80, 255))
    d.line([n * 0.33, n * 0.44, n * 0.57, n * 0.40], fill=(255, 190, 160, 255), width=int(0.4 * S))
    d.line([n * 0.34, n * 0.57, n * 0.58, n * 0.53], fill=(255, 190, 160, 255), width=int(0.4 * S))
    d.ellipse([n * 0.56, n * 0.30, n * 0.72, n * 0.48], fill=(96, 164, 92, 255))
    d.arc([n * 0.05, n * 0.05, n * 0.95, n * 0.95], 190, 285, fill=(150, 196, 188, 170), width=int(0.6 * S))
    ImageDraw.Draw(canvas).line(px((x, y - r - 4), (x, y - r + 0.5)), fill=(214, 178, 92, 255), width=int(0.45 * S))
    paste(canvas, m, x, y)


def garland(canvas, points, sag):
    d = ImageDraw.Draw(canvas)
    (x0, y0), (x1, y1) = points
    n = int(math.hypot(x1 - x0, y1 - y0) / 2.1)
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t + math.sin(math.pi * t) * sag
        d.ellipse(px((x - 0.95, y - 0.95), (x + 0.95, y + 0.95)), fill=(176, 132, 46, 255))
        d.ellipse(px((x - 0.62, y - 0.75), (x + 0.32, y + 0.2)), fill=(252, 224, 140, 255))


def finish(img, name, sizes):
    os.makedirs(OUT, exist_ok=True)
    w, h = img.size[0] // S, img.size[1] // S
    for width in sizes:
        img.resize((width, round(width * h / w)), Image.LANCZOS).save(os.path.join(OUT, f'{name}-{width}.webp'), quality=84, method=6, alpha_quality=90)


def tree():
    canvas, d = layer(200, 270)
    # snow mound under the tree
    ground, g = layer(200, 270)
    g.ellipse(px((8, 244), (192, 266)), fill=(182, 212, 222, 255))
    g.ellipse(px((14, 242), (186, 261)), fill=(247, 252, 253, 255))
    canvas.alpha_composite(ground.filter(ImageFilter.GaussianBlur(0.9 * S)))
    # trunk with bark
    d.polygon(px((92, 218), (108, 218), (111, 252), (89, 252)), fill=(82, 54, 34, 255))
    for _ in range(90):
        x, y = rnd.uniform(91, 109), rnd.uniform(220, 250)
        d.line(px((x, y), (x + rnd.uniform(-0.6, 0.6), y + rnd.uniform(2, 6))), fill=rnd.choice([(116, 80, 52, 255), (54, 34, 22, 255)]), width=int(0.7 * S))

    top, bottom = 26, 226
    spread = lambda y: 7 + 86 * ((y - top) / (bottom - top)) ** 0.92
    # a dark core so there are no holes to see through
    core, c = layer(200, 270)
    c.polygon(px((100, top), (100 + spread(bottom) * 0.62, bottom - 8), (100, bottom), (100 - spread(bottom) * 0.62, bottom - 8)), fill=DEEP + (255,))
    canvas.alpha_composite(core.filter(ImageFilter.GaussianBlur(1.6 * S)))

    snow_img = []
    tiers = 17
    for k in range(tiers - 1, -1, -1):          # bottom boughs first, upper ones lie over them
        t = k / (tiers - 1)
        y = top + 10 + (bottom - 18 - top) * t
        half = spread(y + 6)
        boughs, b = layer(200, 270)
        snow, s = layer(200, 270)
        count = int(9 + half / 4.6)
        order = sorted(range(count), key=lambda i: -abs(i / (count - 1) - 0.5))   # side boughs behind, front ones last
        for i in order:
            u = i / (count - 1) * 2 - 1          # -1 left .. 1 right
            front = 1 - abs(u)
            ex = 100 + u * half * rnd.uniform(0.9, 1.08)
            ey = y + 8 + abs(u) * 3 + front * rnd.uniform(3, 11) + rnd.uniform(-3, 3)
            sx, sy = 100 + u * half * 0.08, y - 9
            shade = min(1, max(0.08, 0.34 + 0.42 * front - 0.22 * (u > 0.35) + 0.2 * (u < -0.2) + rnd.uniform(-0.14, 0.14) - 0.12 * t))
            segs = 5
            for j in range(segs):
                q = (j + 1) / segs
                bx = sx + (ex - sx) * q
                by = sy + (ey - sy) * q ** 1.35 - math.sin(q * math.pi) * 1.5
                ang = math.atan2(ey - sy, ex - sx)
                for side in (-1, 1):
                    sprig(b, bx, by, ang + side * rnd.uniform(0.35, 1.0), rnd.uniform(5, 10) * (1.1 - q * 0.4), shade * (0.8 + 0.3 * q))
            sprig(b, ex - math.cos(math.atan2(ey - sy, ex - sx)) * 4, ey - 2, math.atan2(ey - sy, ex - sx) + rnd.uniform(-0.2, 0.3), rnd.uniform(6, 9), min(1, shade + 0.25))
            if rnd.random() < 0.34 + 0.3 * (abs(u) > 0.6):
                snow_clump(s, ex - u * 3.5, ey - rnd.uniform(0.5, 3.5), rnd.uniform(2.2, 6.0), rnd.uniform(1.3, 2.3))
        canvas.alpha_composite(boughs)
        # snow lies along the top of the needles
        canvas.alpha_composite(snow.filter(ImageFilter.GaussianBlur(0.28 * S)))
    # crown
    crown, cd = layer(200, 270)
    for _ in range(70):
        y = rnd.uniform(top - 2, top + 20)
        sprig(cd, 100 + rnd.uniform(-1.5, 1.5), y, math.pi / 2 + rnd.uniform(-1.1, 1.1) * min(1, (y - top + 6) / 18), rnd.uniform(4, 9), rnd.uniform(0.4, 0.95), 4)
    canvas.alpha_composite(crown)
    snowy, sn = layer(200, 270)
    for x, y, w in ((100, 27, 2.4), (93, 41, 2.6), (108, 47, 2.8)):
        snow_clump(sn, x, y, w, 1.3)
    # frost dust
    for _ in range(520):
        y = rnd.uniform(top + 6, bottom)
        x = 100 + rnd.uniform(-1, 1) * spread(y) * 0.96
        r = rnd.uniform(0.18, 0.55)
        sn.ellipse(px((x - r, y - r), (x + r, y + r)), fill=(236, 249, 252, rnd.randint(130, 230)))
    canvas.alpha_composite(snowy)

    garland(canvas, ((74, 86), (128, 96)), 9)
    garland(canvas, ((57, 128), (148, 140)), 13)
    garland(canvas, ((36, 176), (166, 190)), 17)
    red, gold, blue, pearl = (196, 34, 30), (214, 164, 48), (42, 112, 176), (214, 226, 232)
    for x, y, r, col in ((92, 62, 4.4, red), (113, 80, 4.8, gold), (72, 116, 5.4, blue), (126, 114, 4.6, red), (99, 136, 5.6, pearl),
                         (54, 160, 5.8, gold), (142, 158, 5.6, blue), (84, 180, 6.2, red), (162, 196, 5.6, pearl), (38, 202, 5.4, blue), (122, 206, 6.2, gold)):
        bauble(canvas, x, y, r, col)
    for x, y, r in ((102, 100, 6.6), (80, 146, 7.2), (122, 164, 7.4), (58, 194, 7.4), (102, 202, 7.6), (142, 208, 7.2)):
        maki(canvas, x, y, r)

    # star with a warm halo
    halo, h = layer(200, 270)
    h.ellipse(px((84, 4), (116, 36)), fill=(255, 208, 96, 170))
    canvas.alpha_composite(halo.filter(ImageFilter.GaussianBlur(5.5 * S)))
    pts = [(100 + math.cos(-math.pi / 2 + i * math.pi / 5) * (14 if i % 2 == 0 else 6), 20 + math.sin(-math.pi / 2 + i * math.pi / 5) * (14 if i % 2 == 0 else 6)) for i in range(10)]
    d = ImageDraw.Draw(canvas)
    for i in range(10):
        d.polygon(px((100, 20), pts[i], pts[(i + 1) % 10]), fill=((255, 214, 92, 255) if i % 2 == 0 else (222, 156, 36, 255)))

    # presents in the snow
    def present(x, y, w, hgt, body, band):
        sh, q = layer(200, 270)
        q.ellipse(px((x - 3, y + hgt - 3), (x + w + 6, y + hgt + 4)), fill=(30, 70, 82, 120))
        canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(1.6 * S)))
        dd = ImageDraw.Draw(canvas)
        for i in range(int(w)):
            dd.rectangle(px((x + i, y), (x + i + 1.05, y + hgt)), fill=mix(mix(body, (255, 255, 255), 0.18), mix(body, (0, 0, 0), 0.34), i / w) + (255,))
        dd.rectangle(px((x - 1.2, y - 1), (x + w + 1.2, y + 5)), fill=mix(body, (255, 255, 255), 0.1) + (255,))
        dd.rectangle(px((x + w * 0.43, y - 1), (x + w * 0.57, y + hgt)), fill=band + (255,))
        for sign in (-1, 1):
            dd.polygon(px((x + w / 2, y - 1), (x + w / 2 + sign * 9, y - 8), (x + w / 2 + sign * 10, y - 1.5)), fill=mix(band, (0, 0, 0), 0.08 if sign > 0 else 0) + (255,))
        dd.ellipse(px((x + w / 2 - 2.4, y - 3.6), (x + w / 2 + 2.4, y + 0.8)), fill=mix(band, (255, 255, 255), 0.25) + (255,))

    present(34, 228, 30, 24, (190, 32, 30), (238, 190, 80))
    present(134, 234, 36, 19, (34, 110, 128), (232, 246, 248))
    present(58, 240, 20, 14, (222, 168, 60), (176, 30, 28))
    finish(canvas, 'tree', (640, 360))


def wreath():
    canvas, d = layer(140, 140)
    cx, cy, R = 70, 72, 43
    # sprigs run around the ring, each layer a little lighter
    for n, shade, spread in ((70, 0.18, 9), (80, 0.45, 8), (70, 0.75, 6)):
        ring, rd = layer(140, 140)
        for i in range(n):
            a = i / n * 6.283 + rnd.uniform(-0.04, 0.04)
            r = R + rnd.uniform(-spread, spread)
            sprig(rd, cx + math.cos(a) * r, cy + math.sin(a) * r, a + math.pi / 2 + rnd.uniform(-0.75, 0.75), rnd.uniform(8, 14), min(1, shade + rnd.uniform(-0.1, 0.15) + 0.14 * -math.sin(a)), 5.6)
        canvas.alpha_composite(ring)
    snow, s = layer(140, 140)
    for a in (-2.75, -2.25, -0.85, -0.35, 3.05):
        snow_clump(s, cx + math.cos(a) * (R + 5), cy + math.sin(a) * (R + 5), rnd.uniform(3, 5), 1.7)
    for _ in range(150):
        a, r = rnd.uniform(0, 6.283), R + rnd.uniform(-10, 11)
        q = rnd.uniform(0.2, 0.55)
        s.ellipse(px((cx + math.cos(a) * r - q, cy + math.sin(a) * r - q), (cx + math.cos(a) * r + q, cy + math.sin(a) * r + q)), fill=(236, 249, 252, rnd.randint(130, 220)))
    canvas.alpha_composite(snow.filter(ImageFilter.GaussianBlur(0.22 * S)))
    for a in (-0.15, 0.55, 2.55, 3.45, 1.55):
        bx, by = cx + math.cos(a) * R, cy + math.sin(a) * R
        for ox, oy, r in ((-3.2, 0, 3.4), (2.6, -1.8, 3.0), (1.2, 3.4, 2.8)):
            paste(canvas, shaded_ball(r * 2, (190, 26, 30)), bx + ox, by + oy)
    for a, r in ((2.05, 9.4), (1.05, 9.4)):
        maki(canvas, cx + math.cos(a) * R, cy + math.sin(a) * R, r)
    maki(canvas, cx, cy + R + 1, 10.4)
    # velvet bow
    bow, b = layer(140, 140)
    x, y = 70, 28
    for sign in (-1, 1):
        b.polygon(px((x, y), (x + sign * 23, y - 12), (x + sign * 27, y - 1), (x + sign * 22, y + 9)), fill=(196, 30, 30, 255))
        b.polygon(px((x, y), (x + sign * 21, y - 7), (x + sign * 22, y + 3)), fill=(132, 14, 20, 255))
        b.polygon(px((x + sign * 1, y + 2), (x + sign * 7, y + 1), (x + sign * 18, y + 30), (x + sign * 12, y + 27), (x + sign * 9, y + 33)), fill=(178, 24, 26, 255))
        b.line(px((x + sign * 3, y - 2), (x + sign * 22, y - 10)), fill=(232, 90, 80, 255), width=int(0.9 * S))
    b.ellipse(px((x - 6, y - 6), (x + 6, y + 6)), fill=(160, 18, 24, 255))
    b.ellipse(px((x - 4, y - 4.6), (x + 1, y - 0.6)), fill=(226, 80, 74, 255))
    canvas.alpha_composite(bow.filter(ImageFilter.GaussianBlur(0.18 * S)))
    finish(canvas, 'wreath', (360, 200))


if __name__ == '__main__':
    tree()
    wreath()
    print('winter art rendered')
