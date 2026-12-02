"""Animate the original native-pixel paintings in sources/landmarks, keeping their footpoints fixed."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
MASTERS = Path(__file__).parent / "sources" / "landmarks"


def printer(pen, frame_index):
    """Feed a barcode label from the printer."""
    drop = [0, 1, 3, 2][frame_index]
    pen.polygon([(75, 92), (82, 92), (83, 95), (84, 101 + drop), (76, 101 + drop), (75, 99 + drop)], fill='#3f3340')
    pen.polygon([(76, 93), (81, 93), (82, 95), (83, 100 + drop), (77, 100 + drop), (76, 98 + drop)], fill='#f2dbb1')
    pen.line((77, 93, 81, 93), fill='#a7876b')
    for (dx, dy) in ((0, 0), (1, 1), (3, 0), (4, 0)):
        pen.line((77 + dx, 95 + drop + dy, 77 + dx, 96 + drop + dy), fill='#564855')
    pen.line((78, 99 + drop, 81, 99 + drop), fill='#c29978')
    pen.point((82, 89), fill=['#74917f', '#b7e4ad', '#cbe3a6', '#758f7e'][frame_index])


def headlights(pen, frame_index):
    if frame_index in (1, 2):
        for x in (47, 82):
            pen.rectangle((x, 67, x + 1, 68), fill='#ed983e')
            pen.point((x, 67), fill='#ffdc80')
    if frame_index == 2:
        pen.line((35, 40, 57, 40), fill='#f3c68b')
    if frame_index == 3:
        pen.point((47, 68), fill='#af653b')
        pen.point((82, 68), fill='#af653b')


def page(pen, frame_index):
    corner = [0, 2, 5, 3][frame_index]
    if corner:
        (x, y) = (53, 41)
        pen.polygon([(x, y), (x + 4, y), (x + 4, y + corner + 2), (x, y + 1)], fill='#a27d66')
        pen.polygon([(x, y), (x + 4, y - 1), (x + 4, y + corner), (x + 2, y + 1)], fill='#fff1c8')
        pen.line((x + 4, y, x + 4, y + corner), fill='#e1bd96')


def townhouse(pen, frame_index):
    """The neighbor peeks between the curtains of the upstairs window."""
    x = 31
    pen.rectangle((x, 22, x + 3, 28), fill='#eab677')
    pen.line((x, 22, x, 27), fill='#b37655')
    bob = [0, 1, 3, 2][frame_index]
    if bob:
        pen.rectangle((x + 1, 27 - bob, x + 3, 28), fill='#724938')
        pen.point((x + 2, 27 - bob), fill='#382e30')
        pen.point((x + 2, 28 - bob), fill='#e39c62')
    pen.line((x, 29, x + 4, 29), fill='#734c3b')


def bird(pen, x, y, phase, color):
    if phase == 0:
        pen.line([(x - 3, y - 1), (x - 2, y - 1), (x, y + 1), (x + 2, y - 1), (x + 3, y - 1)], fill=color)
    elif phase == 1:
        pen.line([(x - 3, y), (x - 1, y), (x, y + 1), (x + 1, y), (x + 3, y)], fill=color)
    elif phase == 2:
        pen.line([(x - 2, y + 2), (x - 1, y), (x, y), (x + 1, y), (x + 2, y + 2)], fill=color)
    else:
        pen.line([(x - 2, y), (x, y + 1), (x + 2, y)], fill=color)


def highschool(pen, frame_index):
    """Ripple the two pennants half a beat apart."""
    for (x, phase) in [(24, frame_index), (66, (frame_index + 2) % 4)]:
        y = 43
        pen.rectangle((x, y, x + 5, y + 11), fill='#9a5d43')
        shift = [0, 1, 2, 1][phase]
        pen.polygon([(x, y), (x + 4, y), (x + 4 + shift, y + 10), (x + 2 + shift, y + 8), (x + shift, y + 10)], fill='#792c39')
        pen.line((x + 1, y + 2, x + 3 + shift, y + 5 + [0, 0, 1, 1][phase]), fill='#ebb957')


def glare(pen, x, y, frame_index):
    bright = ['#ded1ab', '#f8e0a8', '#d6ba82', '#b79b75'][frame_index]
    pen.line((x - 1, y, x + 1, y), fill=bright)
    pen.point((x, y - 1), fill=bright)
    if frame_index == 1:
        pen.point((x, y + 1), fill='#fff1bc')


def campus(pen, frame_index):
    x = 15
    pen.polygon([(x - 2, 36), (x + 2, 36), (x + 2, 47), (x + 2 - [0, 1, 2, 1][frame_index], 45), (x - 2, 47)], fill='#a72b38')
    pen.line((x - 1, 37, x - 1, 44), fill='#e05345')
    pen.line((x - 2, 46, x, 44), fill='#f1d2a9')
    glare(pen, 55 + [0, 2, 4, 2][frame_index], 17 - [0, 1, 1, 0][frame_index], frame_index)


def royce(pen, frame_index):
    bird(pen, 42 + [0, 6, 12, 18][frame_index], 17 - [0, 2, 3, 1][frame_index], frame_index, '#3e364c')
    bird(pen, 38 + [0, 5, 10, 15][frame_index], 21 - [0, 1, 2, 1][frame_index], (frame_index + 1) % 4, '#554353')
    for x in (21, 76):
        if frame_index == 1:
            pen.point((x, 70), fill='#ffe1a2')


def vestibule(pen, frame_index):
    """A small under-eave camera pans above the anonymous office entrance."""
    pen.line([(76, 17), (76, 20), (73, 20)], fill='#525954')
    x = [0, -1, -1, 0][frame_index]
    y = [0, 0, 1, 1][frame_index]
    pen.polygon([(68 + x, 19 + y), (73, 18), (75, 19), (74, 21),
                 (69 + x, 22 + y)], fill='#c9cbbd', outline='#404947')
    pen.line([(68 + x, 20 + y), (69 + x, 21 + y)], fill='#414948')
    pen.point((71 + x, 19 + y), fill='#e1dbc5')


def steam(pen, x, y, frame_index):
    x += [0, 1, 0, -1][frame_index]
    y += [0, -1, -2, -1][frame_index]
    pen.line([(x, y), (x - 1, y - 2), (x, y - 3)], fill='#c3ae99')
    pen.point((x + 1, y - 5), fill='#8f7f82')


def writer(pen, frame_index):
    steam(pen, 81, 54, frame_index)
    for (n, w) in enumerate([6, 8, 5]):
        pen.line((64, 44 + 2 * n, 64 + w, 44 + 2 * n), fill='#bd9b7c')
    if frame_index in (0, 1):
        pen.line((70, 48, 70, 49), fill='#65494c')


def finance(pen, frame_index):
    """Highlight the active spreadsheet column."""
    for row in range(4):
        for col in range(4):
            (x, y) = (26 + col * 5, 31 + row * 2)
            if row <= frame_index and col == frame_index:
                pen.rectangle((x, y, x + 2, y + 1), fill='#eddb88')
            elif (row + col) % 2 == 0:
                pen.line((x, y, x + 2, y), fill='#58988c')
    steam(pen, 69, 49, frame_index)


def classroom(pen, frame_index):
    """Move the active speaker frame and level indicators."""
    coords = [(4, 12), (23, 12), (39, 12), (23, 30)]
    (x, y) = coords[frame_index]
    pen.line([(x, y + 4), (x, y), (x + 6, y)], fill='#a3f3bf', width=1)
    pen.line([(x + 13, y + 10), (x + 13, y + 14), (x + 9, y + 14)], fill='#76d6b8', width=1)
    for (i, h) in enumerate(([1, 2, 4, 2], [2, 4, 6, 3], [1, 3, 5, 2], [2, 5, 3, 1])[frame_index]):
        pen.line((73 + i * 2, 47, 73 + i * 2, 47 - h), fill='#85e4cc')
    glare(pen, 45 + [0, 1, 2, 1][frame_index], 71, frame_index)

PAINT_FRAME = {
    "stockroom": printer,
    "driveway": headlights,
    "highschool": highschool,
    "conference": page,
    "mtsac": campus,
    "office": finance,
    "ucla": royce,
    "desk": writer,
    "townhouse": townhouse,
    "classroom": classroom,
    "summit": vestibule,
}


def render():
    for world, paint in PAINT_FRAME.items():
        base = Image.open(MASTERS / f"{world}.png").convert("RGBA")
        strip = Image.new("RGBA", (base.width * 4, base.height))
        for index in range(4):
            frame = base.copy()
            paint(ImageDraw.Draw(frame), index)
            strip.paste(frame, (index * base.width, 0))
        strip.save(ROOT / "public" / "art" / "worlds" / world / "hero.png", optimize=True)


if __name__ == "__main__":
    render()
