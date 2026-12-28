"""Generate transparent, looping pastel-pink & cocoa pixel-art GIFs for the profile README."""
from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'gifs'
OUT.mkdir(parents=True, exist_ok=True)

# Palette
T = (0, 0, 0, 0)         # Transparent
C = (61, 37, 43, 255)    # Cocoa outline
W = (255, 248, 250, 255) # Cream white
P1 = (252, 231, 243, 255)# Softest baby pink
P2 = (249, 168, 212, 255)# Baby pink
P3 = (236, 72, 153, 255) # Berry pink
P4 = (244, 114, 182, 255)# Rose pink
L1 = (246, 223, 208, 255)# Latte cream
L2 = (198, 139, 103, 255)# Caramel brown
G1 = (253, 224, 71, 255) # Soft buttercup sparkle


def save_gif(name: str, frames: list[Image.Image], duration_ms: int = 160) -> None:
    # Convert RGBA frames to palette mode with transparency index 0
    p_frames: list[Image.Image] = []
    for im in frames:
        alpha = im.getchannel('A')
        p_im = im.convert('RGB').convert('P', palette=Image.Palette.ADAPTIVE, colors=255)
        mask = Image.eval(alpha, lambda a: 255 if a <= 128 else 0)
        p_im.paste(255, mask)
        p_frames.append(p_im)
    p_frames[0].save(
        OUT / name,
        save_all=True,
        append_images=p_frames[1:],
        duration=duration_ms,
        loop=0,
        transparency=255,
        disposal=2,
    )


def px_canvas(gw: int, gh: int, scale: int) -> tuple[Image.Image, callable]:
    im = Image.new('RGBA', (gw * scale, gh * scale), T)
    draw = ImageDraw.Draw(im)

    def put(x: int, y: int, col: tuple[int, int, int, int], w: int = 1, h: int = 1) -> None:
        if 0 <= x < gw and 0 <= y < gh:
            draw.rectangle(
                [x * scale, y * scale, (x + w) * scale - 1, (y + h) * scale - 1],
                fill=col,
            )

    return im, put


def draw_heart(put, cx: int, cy: int, col: tuple[int, int, int, int]) -> None:
    pts = [
        (-2, -1), (-1, -2), (0, -1), (1, -2), (2, -1),
        (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0),
        (-1, 1), (0, 1), (1, 1),
        (0, 2),
    ]
    for dx, dy in pts:
        put(cx + dx, cy + dy, col)


def draw_sparkle(put, cx: int, cy: int, col: tuple[int, int, int, int], big: bool = True) -> None:
    put(cx, cy, col)
    put(cx - 1, cy, col)
    put(cx + 1, cy, col)
    put(cx, cy - 1, col)
    put(cx, cy + 1, col)
    if big:
        put(cx - 2, cy, col)
        put(cx + 2, cy, col)
        put(cx, cy - 2, col)
        put(cx, cy + 2, col)


def make_ribbon_sparkles() -> None:
    frames = []
    for f in range(8):
        im, put = px_canvas(84, 11, 5)
        # Dotted pastel line
        for x in range(2, 82, 3):
            if 34 <= x <= 50:
                continue
            col = P2 if (x + f) % 2 == 0 else P1
            put(x, 5, col)
        # Center bow
        bow = [
            '  CC      CC  ',
            ' CP2C    CP2C ',
            'CP2P4C  CP4P2C',
            'CP2P4CCCCP4P2C',
            ' CP2CP3P3CP2C ',
            '  CC CP3C CC  ',
            '    CP2CP2C   ',
            '   CP2C CP2C  ',
        ]
        cmap = {'C': C, 'P2': P2, 'P3': P3, 'P4': P4}
        bx0 = 35
        for r, row in enumerate(bow):
            i = 0
            x = 0
            while i < len(row):
                if row[i] == ' ':
                    i += 1
                    x += 1
                elif row[i] == 'C':
                    put(bx0 + x, 1 + r, C)
                    i += 1
                    x += 1
                else:
                    tok = row[i:i + 2]
                    put(bx0 + x, 1 + r, cmap[tok])
                    i += 2
                    x += 1
        # Twinkling hearts & sparkles
        draw_heart(put, 24, 5, P3 if f % 4 < 2 else P2)
        draw_heart(put, 60, 5, P3 if f % 4 >= 2 else P2)
        draw_sparkle(put, 12, 4 + (f % 2), P4, big=(f % 4 < 2))
        draw_sparkle(put, 72, 4 + ((f + 1) % 2), P4, big=(f % 4 >= 2))
        frames.append(im)
    save_gif('ribbon-sparkles.gif', frames, 200)


def make_bow_kitty() -> None:
    frames = []
    # Cute 24x24 grid scaled x5 = 120x120
    for f in range(8):
        im, put = px_canvas(26, 26, 5)
        bob = -1 if f in (2, 3, 6, 7) else 0
        blink = f in (3, 7)

        # Ears
        for dx, dy in [(6, 5), (7, 4), (8, 5), (17, 5), (18, 4), (19, 5)]:
            put(dx, dy + bob, C)
        for dx, dy in [(7, 5), (8, 6), (17, 6), (18, 5)]:
            put(dx, dy + bob, P2)

        # Head outline & fill
        for y in range(6, 17):
            w = 12 if 8 <= y <= 14 else 10
            x0 = 13 - w // 2
            put(x0 - 1, y + bob, C)
            put(x0 + w, y + bob, C)
            for x in range(x0, x0 + w):
                put(x, y + bob, W)
        for x in range(8, 18):
            put(x, 6 + bob, C)
            put(x, 16 + bob, C)

        # Pink bow on left ear
        for bx, by, col in [
            (6, 5, P3), (7, 5, P2), (8, 6, P3), (9, 5, P2), (10, 5, P3),
            (7, 6, P2), (9, 6, P2), (8, 5, P4),
        ]:
            put(bx, by + bob, col)

        # Eyes & blush & nose
        if blink:
            put(9, 11 + bob, C, 2, 1)
            put(15, 11 + bob, C, 2, 1)
        else:
            put(9, 10 + bob, C, 1, 2)
            put(16, 10 + bob, C, 1, 2)
        put(8, 13 + bob, P2, 2, 1)
        put(16, 13 + bob, P2, 2, 1)
        put(12, 12 + bob, P3, 2, 1)

        # Cute body with pink cardigan
        for y in range(17, 23):
            for x in range(9, 17):
                put(x, y + bob, P1 if y < 21 else W)
            put(8, y + bob, C)
            put(17, y + bob, C)
        for x in range(9, 17):
            put(x, 23 + bob, C)
        # Little paws
        put(10, 19 + bob, W, 2, 2)
        put(14, 19 + bob, W, 2, 2)

        # Floating heart on right
        hy = 6 - (f % 4) // 2
        draw_heart(put, 22, hy, P3 if f % 2 == 0 else P2)
        draw_sparkle(put, 3, 9 + (f % 2), P2, big=(f % 4 < 2))
        frames.append(im)
    save_gif('bow-kitty.gif', frames, 180)


def make_laptop_bunny() -> None:
    frames = []
    for f in range(8):
        im, put = px_canvas(28, 24, 5)
        bob = -1 if f % 4 in (1, 2) else 0
        # Long bunny ears
        for ey in range(2, 8):
            put(9, ey + bob, C)
            put(10, ey + bob, W)
            put(11, ey + bob, P2 if ey > 3 else W)
            put(12, ey + bob, C)

            put(15, ey + bob, C)
            put(16, ey + bob, P2 if ey > 3 else W)
            put(17, ey + bob, W)
            put(18, ey + bob, C)
        put(10, 1 + bob, C, 2, 1)
        put(16, 1 + bob, C, 2, 1)

        # Bunny head
        for y in range(8, 15):
            for x in range(9, 19):
                put(x, y + bob, W)
            put(8, y + bob, C)
            put(19, y + bob, C)
        for x in range(9, 19):
            put(x, 7 + bob, C)
            put(x, 15 + bob, C)

        # Eyes & blush
        if f in (3, 7):
            put(10, 11 + bob, C, 2, 1)
            put(16, 11 + bob, C, 2, 1)
        else:
            put(11, 10 + bob, C, 1, 2)
            put(16, 10 + bob, C, 1, 2)
        put(9, 12 + bob, P2, 2, 1)
        put(17, 12 + bob, P2, 2, 1)
        put(13, 12 + bob, P3, 2, 1)

        # Pink laptop in front
        for y in range(15, 21):
            for x in range(7, 21):
                put(x, y, P2 if y < 20 else P3)
            put(6, y, C)
            put(21, y, C)
        for x in range(7, 21):
            put(x, 14, C)
            put(x, 21, C)
        # Heart on laptop lid
        draw_heart(put, 14, 17, W)

        # Floating sparkles above laptop
        draw_sparkle(put, 4, 10 - (f % 3), P3, big=(f % 2 == 0))
        draw_sparkle(put, 24, 8 - ((f + 1) % 3), P4, big=(f % 2 == 1))
        frames.append(im)
    save_gif('laptop-bunny.gif', frames, 170)


def make_strawberry_boba() -> None:
    frames = []
    for f in range(8):
        im, put = px_canvas(24, 26, 5)
        # Straw
        for y in range(2, 8):
            put(13, y, P3 if y % 2 == 0 else W)
            put(12, y, C)
            put(14, y, C)
        put(13, 1, C)

        # Lid
        put(6, 7, C, 12, 1)
        put(5, 8, C)
        put(6, 8, P2, 12, 1)
        put(18, 8, C)
        put(5, 9, C, 14, 1)

        # Cup body (strawberry milk + cocoa boba pearls)
        for y in range(10, 22):
            inset = 1 if y > 18 else 0
            x0, x1 = 6 + inset, 18 - inset
            put(x0 - 1, y, C)
            put(x1, y, C)
            for x in range(x0, x1):
                put(x, y, P1 if y < 18 else L1)
        for x in range(7, 17):
            put(x, 22, C)

        # Cute face on cup
        put(9, 13, C, 1, 2)
        put(14, 13, C, 1, 2)
        put(8, 15, P2)
        put(15, 15, P2)
        put(11, 15, C, 2, 1)

        # Bobbing cocoa pearls
        pearl_y = 19 if f % 4 < 2 else 20
        for px in (8, 11, 14):
            put(px, pearl_y, C, 2, 2)

        # Floating heart
        draw_heart(put, 20, 7 - (f % 3), P3)
        draw_sparkle(put, 3, 12 + (f % 2), P2, big=(f % 2 == 0))
        frames.append(im)
    save_gif('strawberry-boba.gif', frames, 180)


if __name__ == '__main__':
    make_ribbon_sparkles()
    make_bow_kitty()
    make_laptop_bunny()
    make_strawberry_boba()
    print('Generated 4 cutesy pastel GIFs in', OUT)
