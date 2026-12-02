"""Native pixel plates for the side quests. Each scene is 80 x 80 or smaller."""
from pathlib import Path
from PIL import Image, ImageDraw

INK = '#181724'
DUSK = '#303044'
SLATE = '#474a60'
STEEL = '#768696'
SILVER = '#a4b5bc'
LIGHT = '#dce0d3'
IVORY = '#fff0cc'
BUTTER = '#ffcd73'
GOLD = '#e79b3e'
RUST = '#b4613e'
RED = '#ce5053'
CORAL = '#f78c70'
PLUM = '#4b344c'
PURPLE = '#785477'
LILAC = '#b695bd'
GRAPE = '#685397'
LEAF = '#549475'
JADE = '#84c297'
MINT = '#b8e4b2'
GREEN = '#31645a'
DEEP = '#244741'
NAVY = '#28384a'
BLUE = '#3d6275'
SEA = '#538b9a'
ICE = '#95d3cf'
BARK = '#67443e'
WOOD = '#9c6650'
TAN = '#c89167'
SAND = '#e9b986'
SKIN = '#cb8865'
SKINLIGHT = '#f3bb83'
HAIR = '#402b32'
BLACK = '#161923'
ROOT = Path(__file__).resolve().parents[2]
FRAMES = 6
active = False

def rect(x,y,x1,y1,c,o=None):
    d.rectangle((x, y, x1, y1), fill=c, outline=o)
def line(*points,c,w=1):
    d.line(points, fill=c, width=w)
def dot(x,y,c):
    d.point((x, y), fill=c)
def poly(points,c,o=None):
    d.polygon(points, fill=c, outline=o)
def oval(x,y,x1,y1,c,o=None):
    d.ellipse((x, y, x1, y1), fill=c, outline=o)
def cast(x,y,w,h,c):
    oval(x, y, x + w, y + h, c)
def block(x,y,w,h,depth,top,front,edge=INK):
    # Low cabinet or plinth with its top plane facing the viewer.
    poly([(x + depth, y), (x + w, y), (x + w, y + h), (x + w - depth, y + h + depth), (x, y + h + depth), (x, y + depth)], front, edge)
    poly([(x + depth, y), (x + w, y), (x + w - depth, y + depth), (x, y + depth)], top, edge)
    line((x + w - depth, y + depth), (x + w - depth, y + h + depth - 1), c=edge)
def deck(face,edge,lip,top_y=38):
    poly([(9, top_y), (76, top_y), (79, top_y + 3), (78, 70), (71, 77), (5, 77), (1, 74), (2, top_y + 8)], edge, INK)
    poly([(9, top_y), (76, top_y), (78, top_y + 2), (77, 66), (69, 73), (4, 73), (1, 70), (3, top_y + 7)], face, INK)
    line((5, 74), (68, 74), (75, 68), c=lip)
    for x in [14,29,48,61]:
        dot(x, 75, lip)
def shadow(x,y,w,h,c=DUSK):
    cast(x, y, w, h, c)
def smallplant(x,y):
    rect(x - 1, y - 11, x, y - 4, GREEN)
    line((x, y - 7), (x - 4, y - 12), c=GREEN, w=2)
    poly([(x - 1, y - 7), (x - 7, y - 10), (x - 7, y - 14), (x - 5, y - 14), (x - 2, y - 11)], LEAF, DEEP)
    poly([(x, y - 9), (x + 2, y - 16), (x + 5, y - 17), (x + 6, y - 15), (x + 2, y - 9)], JADE, DEEP)
    poly([(x, y - 6), (x + 4, y - 12), (x + 8, y - 12), (x + 8, y - 10), (x + 3, y - 6)], LEAF, DEEP)
    poly([(x - 5, y - 6), (x + 5, y - 6), (x + 4, y), (x - 3, y)], RUST, INK)
    rect(x - 5, y - 7, x + 5, y - 5, TAN, INK)
def coffee(x,y):
    rect(x + 4, y + 1, x + 6, y + 3, IVORY, INK)
    rect(x, y, x + 4, y + 5, LIGHT, INK)
    line((x + 1, y + 1), (x + 3, y + 1), c=BARK)
def smallbook(x,y,w,col):
    rect(x, y, x + w, y + 3, col, INK)
    line((x + 1, y + 2), (x + w - 1, y + 2), c=LIGHT)
def digits(s,x,y,col,spacing=1):
    matrix = {'0': ['111', '101', '101', '101', '111'], '1': ['010', '110', '010', '010', '111'], '2': ['111', '001', '111', '100', '111'], '3': ['111', '001', '111', '001', '111'], '4': ['101', '101', '111', '001', '001'], '5': ['111', '100', '111', '001', '111'], '6': ['111', '100', '111', '101', '111'], '7': ['111', '001', '010', '010', '010'], '8': ['111', '101', '111', '101', '111'], '9': ['111', '101', '111', '001', '111'], '$': ['010', '111', '110', '011', '111'], ',': ['0', '0', '0', '1', '1']}
    for ch in s:
        for j,row in enumerate(matrix[ch]):
            for i,v in enumerate(row):
                if v=='1':
                    dot(x + i, y + j, col)
        x += len(matrix[ch][0]) + spacing
def head(x,y,hair=HAIR,skin=SKINLIGHT,profile=0):
    # Render in local coordinates so the forehead, nose, gaze, and hairline turn together.
    global d
    portrait = Image.new('RGBA', (13, 14))
    parent = d
    d = ImageDraw.Draw(portrait)
    X = 6
    Y = 3
    poly([(3, 3), (6, 2), (9, 3), (10, 5), (10, 7), (11, 8), (10, 9), (9, 9), (9, 11), (7, 12), (4, 11), (2, 9), (2, 5)], skin, INK)
    line((4, 9), (5, 10), (7, 10), c=SKIN if skin == SKINLIGHT else '#a36856')
    dot(8, 7, INK)
    dot(9, 9, WOOD)
    dot(5, 8, skin)
    poly([(2, 7), (1, 6), (1, 4), (2, 2), (3, 3), (4, 1), (6, 1), (7, 0), (10, 2), (11, 4), (10, 5), (8, 4), (7, 6), (5, 6), (5, 8), (3, 8)], hair, INK)
    line((3, 4), (5, 2), (7, 2), c=BARK)
    dot(4, 8, SKINLIGHT)
    if profile<0:
        portrait = portrait.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    d = parent
    img.alpha_composite(portrait, (x - X, y - Y))
def pine(x,bottom,h,p):
    trunk = 5
    rect(x - 2, bottom - 6, x + 2, bottom - 1, BARK, INK)
    rect(x - 1, bottom - 5, x - 1, bottom - 2, TAN)
    for tier in [0,1,2]:
        peak = bottom - h + tier * (h - 9) // 5
        y = bottom - h + (tier + 2) * (h - 6) // 4
        width = 3 + (tier + 1) * h // 11
        poly([(x, peak), (x + 2, peak + 2), (x + width - 1, y - 3), (x + width + 1, y - 1), (x + width, y), (x + 5, y), (x + 4, y + 1), (x - 2, y + 2), (x - 3, y), (x - width, y + 1), (x - width + 1, y - 2)], p[0], INK)
        poly([(x, peak + 2), (x - 1, peak + 7), (x + 1, peak + 8), (x - 3, y - 2), (x - width + 2, y), (x - width + 4, y - 3)], p[1])
        line((x + 1, y - 1), (x + 3, y - 3), c=p[2])
        dot(x - 2, y - 3, p[2])
def concrete(f):
    deck('#8c8476', '#625951', '#b1a591', 42)
    # Board fence with cut picket tops, show nail heads, timber and a slipped plank.
    for i,x in enumerate(range(4,77,6)):
        y = 26 + [0, 2, 1, 3, 0, 1, 3][i % 7]
        poly([(x, y + 2), (x + 2, y), (x + 4, y), (x + 5, y + 2), (x + 5, 46), (x, 46)], [WOOD, '#92604d', '#a16d50'][i % 3], BARK)
        line((x + 1, y + 3), (x + 1, 43), c=TAN)
        dot(x + 3, y + 6, BARK)
        dot(x + 3, 41, BARK)
    rect(3, 41, 76, 44, BARK, INK)
    line((4, 42), (75, 42), c=TAN)
    for x in [4,40,72]:
        rect(x, 26, x + 3, 48, WOOD, INK)
        rect(x + 1, 27, x + 1, 47, TAN)
    # Fractured old slab contrasts with the cool new pour tucked in its timber form.
    poly([(6, 49), (43, 49), (35, 69), (3, 69)], '#afaa9c', BARK)
    for pts in [[(8,51),(18,53),(17,59),(22,61),(21,69)],[(32,49),(30,55),(23,56),(18,53)],[(36,61),(30,62),(29,65),(21,66)],[(5,63),(11,61),(17,62)]]:
        line(*pts, c='#66645f')
    poly([(46, 49), (75, 49), (69, 68), (39, 68)], TAN, BARK)
    poly([(47, 50), (73, 50), (68, 65), (41, 65)], '#84989b')
    line((49, 51), (69, 51), c='#b5c4bc')
    line((44, 62), (58, 62), (62, 61), (67, 61), c='#abbdba')
    for x,y,s in [(12,56,3),(24,61,5),(14,66,4),(28,54,3),(32,58,3)]:
        poly([(x - s, y), (x - s + 1, y - 2), (x + 1, y - 3), (x + s, y), (x + 1, y + 2)], STEEL, SLATE)
        line((x - s + 1, y - 1), (x + 1, y - 2), c=LIGHT)
    # Shovel leaning against fence; handle is open, blade catches the sky.
    line((61, 45), (69, 23), c=INK, w=3)
    line((61, 45), (69, 24), c=TAN)
    poly([(66, 21), (72, 21), (72, 23), (69, 26), (67, 24)], GOLD, INK)
    line((68, 22), (70, 22), c=BARK)
    poly([(58, 43), (63, 44), (62, 49), (59, 51), (57, 48)], SILVER, INK)
    # Worker in hard hat and staggered stance on a jackhammer.
    if not active:
        j = (0, 1, 0, 1, 0, 0)[f]
        shadow(12, 57, 24, 5, '#858278')
        line((20, 45), (20, 51), (17, 57), c=INK, w=5)
        line((20, 45), (20, 51), (17, 56), c=BLUE, w=3)
        line((22, 46), (26, 50), (27, 56), c=INK, w=5)
        line((22, 47), (25, 51), (26, 55), c=STEEL, w=3)
        rect(13, 56, 18, 58, BARK, INK)
        rect(25, 55, 31, 58, BARK, INK)
        poly([(18, 30 + j), (23, 29 + j), (27, 36 + j), (24, 47), (17, 47), (15, 38 + j)], '#d49545', INK)
        line((19, 32 + j), (21, 42), (24, 42), c=IVORY, w=2)
        line((17, 40), (23, 40), c=GOLD)
        head(22, 24 + j, HAIR, SKINLIGHT, 1)
        poly([(17, 27 + j), (17, 23 + j), (20, 20 + j), (24, 20 + j), (26, 22 + j), (27, 25 + j), (29, 26 + j), (28, 28 + j)], GOLD, INK)
        line((20, 22 + j), (23, 21 + j), (24, 23 + j), c=BUTTER)
        line((23, 36 + j), (27, 39 + j), (32, 38 + j), c=INK, w=4)
        line((24, 36 + j), (27, 38 + j), (32, 38 + j), c=SKINLIGHT, w=2)
        rect(29, 37 + j, 38, 39 + j, SLATE, INK)
        rect(32, 39 + j, 36, 47 + j, GOLD, INK)
        rect(33, 47 + j, 35, 53, STEEL, INK)
        line((34, 53), (33, 58), c=INK)
        line((33, 42 + j), (33, 45 + j), c=BUTTER)
        for i in range(3):
            x = [29, 35, 37][i] + (f + i) % 3
            y = 57 - (f + 2 * i) % 5
            if (f+i)%6!=0:
                line((x, y), (x + 1, y - 1), c=IVORY)
    # The wheelbarrow has a basin with a dark inside, angled shafts and a single tyre.
    line((53, 60), (50, 65), (48, 65), c=INK, w=2)
    line((57, 57), (67, 66), c=INK, w=2)
    oval(62, 62, 70, 70, INK)
    oval(64, 64, 68, 68, STEEL, INK)
    dot(66, 66, LIGHT)
    line((57, 59), (42, 52), (37, 52), c=INK, w=3)
    line((41, 52), (54, 59), c=TAN)
    poly([(46, 52), (66, 52), (63, 58), (59, 61), (52, 60)], '#b75642', INK)
    poly([(45, 52), (49, 49), (67, 49), (66, 53), (48, 54)], '#85594a', INK)
    for x,y in [(54,50),(60,49),(56,48)]:
        poly([(x - 2, y), (x, y - 2), (x + 2, y), (x + 1, y + 1)], SILVER, SLATE)
    line((49, 54), (63, 54), c=CORAL)
    # Finishing float left on the fresh rectangle.
    poly([(57, 63), (65, 63), (63, 65), (54, 65)], LIGHT, SLATE)
    line((58, 62), (61, 61), (63, 62), c=BARK)

def crypto(f):
    deck('#454457', '#302e43', '#676476', 44)
    # Bedroom cutaway with a moon through a blind, picture frame, and a wall light.
    poly([(6, 9), (65, 9), (65, 49), (5, 49)], '#42435b', INK)
    poly([(65, 9), (74, 14), (74, 52), (65, 49)], '#323548', INK)
    line((7, 11), (64, 11), c='#756d83')
    rect(8, 14, 25, 33, BLUE, INK)
    rect(10, 16, 23, 30, NAVY)
    oval(17, 17, 21, 21, BUTTER)
    oval(15, 16, 19, 20, NAVY)
    for x,h in [(11,4),(14,2),(17,6),(20,3)]:
        rect(x, 30 - h, x + 2, 30, '#35465b')
    rect(9, 15, 24, 16, '#9796a7')
    line((17, 17), (17, 30), c=STEEL)
    line((9, 31), (24, 31), c=SILVER)
    rect(51, 15, 61, 26, TAN, INK)
    rect(53, 17, 59, 24, '#856796')
    rect(55, 19, 58, 22, '#f19e71')
    dot(58, 19, INK)
    dot(56, 20, INK)
    line((6, 44), (63, 44), (71, 48), c='#9490c9')
    for i in range(4):
        line((6 + i * 15, 63), (16 + i * 15, 51), c='#59586b')
    # Indigo woven rug with a pair of edge stripes.
    poly([(12, 51), (69, 51), (64, 70), (6, 70)], '#706084', PLUM)
    for offset in [0,3]:
        line((10, 66 + offset), (64, 66 + offset), c='#9985a2')
    shadow(13, 54, 55, 7, '#453e55')
    for x in (11,59):
        rect(x, 47, x + 3, 60, SLATE, INK)
    block(7, 42, 58, 5, 4, '#a77762', '#694953')
    # Three distinct LCDs, with terminals, red/green wicks and screen reflections.
    for i,(x,y,w) in enumerate([(8,29,16),(25,25,22),(48,29,17)]):
        rect(x + w // 2 - 1, y + 13, x + w // 2 + 1, 43, STEEL, INK)
        line((x + w // 2 - 4, 43), (x + w // 2 + 4, 43), c=INK, w=2)
        rect(x, y, x + w, y + 13, SLATE, INK)
        rect(x + 2, y + 2, x + w - 2, y + 10, '#1f3442')
        line((x + 2, y + 3), (x + w - 2, y + 3), c='#435969')
        for j in range(1,(w-3)//3):
            a = (j * 3 + i + f // 2) % 4
            up = (j + i) % 3 != 0
            k = JADE if up else CORAL
            line((x + j * 3, y + 5 + a // 2), (x + j * 3, y + 9 - a // 2), c=k)
            line((x + j * 3 + 1, y + 6 + a // 2), (x + j * 3 + 1, y + 8 - a // 2), c=k)
        dot(x + w - 2, y + 12, ICE)
    # Desktop: tower with fan grilles, mechanical keyboard and mousepad.
    rect(64, 37, 73, 56, '#374251', INK)
    rect(66, 39, 71, 53, '#263541')
    oval(66, 41, 71, 46, '#6b7c92')
    oval(67, 42, 70, 45, '#323a4b')
    dot(68, 43, LILAC)
    line((67, 50), (70, 50), c=ICE)
    poly([(20, 44), (37, 44), (35, 46), (18, 46)], '#a7a6bc', INK)
    rect(42, 44, 49, 46, '#534856')
    rect(44, 43, 46, 45, SILVER, INK)
    rect(8, 40, 11, 45, '#8db8a3', INK)
    dot(9, 41, IVORY)
    # Gaming chair: a leather shell, bolsters, headrest, gas lift and five-point base.
    line((36, 56), (36, 66), c=INK, w=3)
    line((35, 65), (27, 68), c=SLATE, w=2)
    line((35, 65), (44, 67), c=SLATE, w=2)
    for x,y in [(27,68),(44,67),(35,69)]:
        rect(x - 1, y, x + 1, y + 1, INK)
    poly([(29, 44), (30, 41), (39, 41), (42, 44), (42, 49), (40, 55), (42, 57), (40, 60), (31, 60), (27, 58), (28, 54)], '#4d4770', INK)
    poly([(30, 44), (32, 43), (32, 51), (34, 54), (33, 57), (29, 55)], '#8f6ea2')
    line((38, 43), (39, 45), (39, 48), c=LILAC)
    rect(32, 45, 37, 46, '#26283b')
    for x in (26,42):
        rect(x, 53, x + 2, 56, SLATE, INK)
    # Coins rise at different phases. All three monitors emit their own coin.
    for i,x in enumerate((16,36,56)):
        p = (f + 2 * i) % 6
        y = [26, 22, 18, 14, 11, 9][p] - (3 if i == 1 else 0)
        if p==5:
            line((x, y), (x, y + 2), c=IVORY)
            line((x - 1, y + 1), (x + 1, y + 1), c=BUTTER)
            continue
        width = [4, 7, 8, 7, 4][p]
        oval(x - width // 2, y, x + (width - 1) // 2, y + 8, GOLD, INK)
        line((x - 1 if width > 3 else x, y + 1), (x - 1 if width > 3 else x, y + 4), c=BUTTER)
        dot(x + 1, y + 2, IVORY)
        if width>=7:
            line((x - 1, y + 1), (x - 1, y + 7), c='#93562e')
            for row in (2,4,6):
                line((x - 1, y + row), (x + 1, y + row), c='#93562e')
            for row in (3,5):
                dot(x + 2, y + row, '#93562e')
            dot(x - 2, y + 2, IVORY)

def tree_lot(f):
    deck('#354a4c', '#29343b', '#546164', 43)
    for x,y in [(12,68),(24,48),(59,69),(4,62),(40,50),(54,57),(63,63)]:
        line((x, y), (x + 4, y - 1), c='#556956')
    for x in (5,72):
        rect(x, 11, x + 2, 53, BARK, INK)
        line((x + 1, 13), (x + 1, 48), c=TAN)
    for x,y,h,c in [(16,52,31,(GREEN,LEAF,JADE)),(50,51,30,(DEEP,GREEN,LEAF)),(63,53,37,(GREEN,LEAF,JADE)),(32,53,36,(DEEP,GREEN,LEAF))]:
        pine(x, y, h, c)
    line((5, 13), (17, 17), (30, 19), (48, 19), (61, 17), (73, 13), c=INK, w=2)
    for i,(x,y) in enumerate([(8,14),(18,17),(29,19),(40,19),(51,18),(62,16),(71,14)]):
        c = [BUTTER, CORAL, JADE][i % 3]
        line((x, y), (x, y + 2), c=INK)
        oval(x - 1, y + 2, x + 1, y + 5, c)
        if (f+i)%6 in (0,1):
            dot(x, y + 3, IVORY)
            dot(x - 2, y + 3, c)
    # Tan twine on a pine lashed to the roof rack of a brick-red estate car.
    shadow(8, 61, 65, 7, '#25363b')
    poly([(6, 52), (9, 50), (17, 49), (22, 42), (26, 40), (46, 40), (53, 44), (57, 49), (68, 51), (72, 54), (72, 60), (69, 62), (8, 62), (6, 59)], '#aa4e48', INK)
    poly([(17, 49), (23, 42), (45, 42), (51, 45), (55, 50)], '#91b2b2', INK)
    poly([(20, 48), (24, 43), (30, 43), (30, 48)], '#708e94')
    poly([(34, 48), (34, 43), (44, 43), (50, 47), (49, 48)], '#577881')
    line((23, 44), (27, 43), c=LIGHT)
    line((35, 44), (39, 44), c=ICE)
    line((31, 42), (31, 49), c=INK, w=2)
    line((7, 52), (51, 52), (56, 51), (66, 52), c=CORAL)
    line((35, 50), (35, 59), (47, 59), c='#703b3e')
    rect(38, 52, 40, 52, IVORY)
    rect(7, 55, 10, 57, RED, INK)
    rect(67, 53, 70, 55, BUTTER, INK)
    line((8, 60), (67, 60), c=SILVER)
    for x in (18,58):
        oval(x - 5, 57, x + 5, 66, INK)
        oval(x - 3, 59, x + 3, 64, STEEL)
        dot(x, 61, LIGHT)
    rect(21, 39, 49, 40, SLATE, INK)
    if not active:
        poly([(17, 37), (24, 35), (21, 34), (26, 33), (26, 32), (23, 32), (31, 30), (36, 30), (34, 28), (41, 29), (43, 27), (46, 28), (48, 27), (51, 30), (50, 38), (45, 38), (43, 37), (37, 39), (33, 38), (25, 39)], GREEN, INK)
        line((19, 36), (32, 33), (44, 31), (51, 32), c=LEAF)
        line((36, 32), (40, 30), c=JADE)
        line((51, 34), (56, 34), c=TAN, w=2)
        for x,y in [(27,35),(32,34),(37,33),(40,35),(44,33),(47,31),(49,35)]:
            line((x - 2, y + 1), (x, y), (x + 1, y - 1), c=LEAF)
        for x in (28,43):
            line((x, 40), (x - 1, 35), (x + 1, 31), c=BUTTER)
    # Spool of twine and cut stump near the car.
    oval(68, 65, 75, 70, TAN, INK)
    oval(68, 64, 75, 67, SAND, INK)
    dot(72, 65, WOOD)
    line((70, 70), (66, 71), (61, 70), c=SAND)
def auction(f):
    deck('#636779', '#373c4e', '#ac9a80', 41)
    # Steel shed and raised auctioneer's rostrum.
    rect(4, 13, 74, 45, '#526273', INK)
    for x in range(7,73,7):
        line((x, 15), (x, 42), c='#677b87')
        line((x + 1, 15), (x + 1, 42), c='#465467')
    rect(3, 10, 75, 14, SLATE, INK)
    line((4, 11), (74, 11), c=SILVER)
    for x in (6,69):
        rect(x, 15, x + 3, 44, STEEL, INK)
    block(48, 34, 22, 12, 3, '#c98e60', '#805642')
    head(59, 22, HAIR, SKINLIGHT, -1)
    poly([(55, 29), (59, 30), (61, 28), (65, 30), (66, 37), (52, 37), (53, 32)], BLUE, INK)
    poly([(56, 30), (59, 31), (61, 30), (59, 35)], IVORY)
    line((54, 32), (50, 30 - f % 3), (48, 26 - f % 3), c=INK, w=3)
    line((53, 32), (50, 30 - f % 3), (48, 26 - f % 3), c=SKINLIGHT)
    line((62, 33), (63, 30), (62, 28), c=INK, w=2)
    rect(47, 36, 70, 39, WOOD, INK)
    line((49, 37), (68, 37), c=SAND)
    # The bid display is large enough for actual 3x5 numerals.
    rect(9, 17, 44, 33, INK)
    rect(10, 18, 43, 32, STEEL)
    rect(11, 19, 42, 30, NAVY)
    rect(13, 20, 26, 20, LEAF)
    digits(['$12500', '$12500', '$12750', '$12750', '$13000', '$13000'][f], 14, 23, BUTTER)
    dot(40, 29, JADE)
    line((13, 32), (31, 32), c='#63717e')
    # Five lanes in shallow perspective, five queues and a different vehicle in each.
    for i in range(6):
        x = 5 + 14 * i
        line((x + 1, 46), (x - 3, 69), c='#d8be93')
    for i in range(5):
        x = 8 + i * 14
        digits(str(i + 1), x + 1, 44, IVORY)
    for i,(col,hi) in enumerate([('#8e4f59',CORAL),('#7496a4','#bdcfca'),('#67806e',JADE),('#b78d54',BUTTER),('#516181','#97a9cc')]):
        if active and i==1:
            continue
        x = 7 + i * 14
        y = 51 + [1, 4, -1, 3, 0][i] + ([0, 0, 1, 2, 2, 1][f] if i == 1 else 0)
        oval(x - 2, y + 13, x + 11, y + 17, '#484b5a')
        poly([(x - 1, y + 5), (x + 1, y + 1), (x + 3, y), (x + 7, y), (x + 9, y + 2), (x + 10, y + 6), (x + 10, y + 14), (x + 9, y + 15), (x - 1, y + 15), (x - 2, y + 14), (x - 2, y + 7)], col, INK)
        rect(x, y + 5, x + 8, y + 8, NAVY, INK)
        line((x + 1, y + 5), (x + 6, y + 5), c=ICE)
        line((x + 1, y + 3), (x + 7, y + 3), c=hi)
        line((x, y + 10), (x + 8, y + 10), c=hi)
        dot(x - 1, y + 12, IVORY)
        dot(x + 9, y + 12, IVORY)
        rect(x + 2, y + 13, x + 6, y + 13, INK)
        dot(x + 4, y + 14, LIGHT)
def lounge(f):
    # Mirrored, stepped ends on a rust-red woven kilim. Tassels are separate threads.
    for x in range(7,72,3):
        line((x, 70), (x - 1, 73 + x % 2), c=IVORY)
    poly([(10, 42), (74, 42), (77, 45), (72, 70), (6, 70), (2, 67), (7, 44)], '#884d50', INK)
    line((10, 44), (73, 44), (69, 67), (6, 67), c=SAND)
    for x in range(11,69,10):
        poly([(x, 62), (x + 3, 59), (x + 6, 62), (x + 3, 65)], TAN)
        dot(x + 3, 62, '#884d50')
    # Low turntable and framed record sleeves.
    block(11, 34, 28, 8, 3, TAN, WOOD)
    rect(12, 44, 14, 49, BARK, INK)
    rect(32, 43, 34, 48, BARK, INK)
    rect(13, 37, 26, 38, BARK)
    rect(28, 37, 34, 41, '#553e42', INK)
    dot(31, 39, GOLD)
    poly([(14, 31), (31, 31), (34, 34), (31, 36), (12, 36)], '#656274', INK)
    oval(17, 32, 28, 35, INK)
    dot(22, 33, CORAL)
    line((30, 32), (30, 33), (27, 34), c=LIGHT)
    for x,y,c in [(14,26,CORAL),(23,24,JADE),(30,27,LILAC)]:
        rect(x, y, x + 6, 32, c, INK)
        line((x + 1, y + 1), (x + 4, y + 1), c=IVORY)
    # Brass arched floor lamp with a perforated cone shade.
    oval(62, 50, 73, 54, SLATE, INK)
    line((68, 50), (68, 17), (65, 12), (58, 11), (54, 14), c=INK, w=3)
    line((67, 48), (67, 17), (64, 13), (58, 12), (55, 14), c=BUTTER)
    poly([(54, 12), (57, 12), (59, 16), (61, 20), (61, 22), (47, 22), (48, 19), (51, 14)], TAN, INK)
    line((49, 20), (58, 20), c=IVORY)
    rect(53, 22, 56, 23, BUTTER)
    dot(54, 15, IVORY)
    # Curved upholstered lounge chair, wooden shell, bent legs, upholstered footstool.
    shadow(18, 56, 44, 8, '#70464a')
    for x,y in [(24,52),(44,51)]:
        line((x, y), (x - 2, y + 9), c=INK, w=3)
        line((x, y + 1), (x - 2, y + 7), c=TAN)
    poly([(13, 31), (15, 27), (21, 25), (31, 26), (36, 28), (39, 31), (40, 38), (41, 43), (45, 45), (49, 48), (49, 54), (46, 57), (32, 59), (20, 55), (17, 50), (16, 40)], WOOD, INK)
    poly([(15, 31), (17, 28), (22, 27), (32, 28), (36, 31), (37, 37), (37, 41), (33, 45), (24, 46), (19, 42)], '#538c86', INK)
    poly([(17, 31), (21, 29), (31, 30), (33, 32), (26, 32), (21, 34), (19, 40), (17, 37)], '#80b6a0')
    line((21, 43), (25, 44), (33, 41), c='#36716f')
    dot(24, 36, GREEN)
    dot(31, 34, GREEN)
    poly([(23, 47), (36, 42), (42, 43), (46, 46), (46, 49), (42, 51), (29, 54), (23, 52)], '#72ab96', INK)
    line((27, 48), (39, 44), (42, 45), c='#a9cfaf')
    poly([(17, 41), (19, 40), (23, 42), (26, 49), (30, 51), (29, 54), (25, 54), (20, 49)], '#b78763', INK)
    line((19, 42), (21, 43), (24, 49), c=SAND)
    # Small open laptop on the chair's swing-over tray, sale pip rises from its corner.
    if not active:
        poly([(30, 40), (41, 39), (43, 46), (32, 47)], '#566878', INK)
        poly([(32, 41), (40, 40), (41, 45), (33, 46)], '#b2c7b9')
        rect(33, 42, 35, 44, '#6b799b')
        rect(37, 41, 39, 43, '#987e9a')
        poly([(32, 47), (43, 46), (48, 48), (35, 50)], STEEL, INK)
        line((36, 48), (43, 47), c=LIGHT)
        p = (f + 1) % 6
        if p<5:
            y = 36 - p
            poly([(39, y - 1), (41, y - 3), (45, y - 3), (47, y - 1), (46, y + 2), (43, y + 2), (41, y + 3)], BUTTER, INK)
            dot(43, y, GREEN)
    for x in (50,62):
        line((x, 59), (x - 1, 64), c=BARK, w=2)
    poly([(49, 52), (59, 50), (65, 52), (66, 56), (63, 59), (52, 61), (47, 58)], GREEN, INK)
    poly([(48, 54), (57, 51), (63, 52), (65, 54), (62, 56), (53, 58), (48, 57)], '#77a891', INK)
    smallplant(11, 60)
    # Cup and a paper receipt on a round side table.
    line((64, 45), (64, 52), c=INK, w=2)
    oval(58, 43, 70, 47, TAN, INK)
    coffee(60, 39)
def tutor(f):
    deck('#708179', '#4c5e58', '#98a67f', 46)
    for i in range(4):
        line((6, 54 + i * 5), (74, 54 + i * 5), c='#829188')
    # A full-height shelf: a few little books lean against their neighbours.
    block(4, 17, 22, 34, 3, TAN, BARK)
    for row,y in enumerate([23,33,43]):
        rect(7, y - 2, 21, y + 6, '#483a3f')
        for i,(c,h) in enumerate([(SEA,6),(RUST,5),(SAND,7),(LEAF,7),(PURPLE,4)]):
            x = 7 + i * 3
            rect(x, y + 5 - h + (row + i) % 2, x + 1, y + 5, c)
            dot(x, y + 3 - (row + i) % 2, IVORY)
        rect(5, y + 6, 22, y + 7, TAN, BARK)
    # Whiteboard on a visible steel wheeled easel; the graph is actual crossing axes.
    for x in (34,63):
        line((x, 39), (x, 51), c=INK, w=3)
        line((x, 40), (x, 48), c=SILVER)
        line((x - 3, 51), (x + 3, 51), c=DUSK, w=2)
    rect(29, 13, 71, 40, STEEL, INK)
    rect(31, 15, 69, 38, '#dee1ba')
    line((32, 16), (68, 16), c=IVORY)
    if not active:
        line((34, 20), (34, 33), (50, 33), c=BLUE)
        line((36, 31), (47, 21), c=GREEN)
        line((36, 21), (48, 31), c=RUST)
        for i in range(4):
            line((55, 21 + i * 3), (65 - [2, 0, 3, 1][i], 21 + i * 3), c=BLUE if i == 0 else STEEL)
    rect(38, 39, 49, 41, SLATE, INK)
    rect(40, 39, 44, 39, RUST)
    rect(46, 39, 49, 39, BLUE)
    # Student leaning forward from behind the library table, turning a page.
    poly([(49, 47), (52, 43), (58, 42), (64, 45), (65, 53), (48, 53)], '#bd7150', INK)
    head(56, 37, HAIR, '#bd865f', -1)
    line((57, 44), (60, 47), (60, 50), c=SAND)
    for x,y in [(12,58),(64,57),(54,62),(18,62)]:
        rect(x, y, x + 3, y + 8, BARK, INK)
        line((x + 1, y), (x + 1, y + 6), c=TAN)
    block(10, 49, 61, 7, 8, '#c49b70', '#986748')
    line((13, 58), (61, 58), c=SAND)
    # Open book (turn curls over six frames), cup, blue notebook and a pencil case.
    poly([(33, 51), (40, 50), (44, 51), (52, 50), (57, 53), (48, 55), (44, 54), (35, 55)], IVORY, BARK)
    line((44, 51), (47, 54), c=TAN)
    for i in range(2):
        line((37, 52 + i), (41, 51 + i), c=STEEL)
        line((47, 52 + i), (51, 51 + i), c=STEEL)
    if f in (2,3,4):
        poly([(45, 53), (42, 50), (43 + (f - 2) * 2, 47), (49, 51)], LIGHT, BARK)
    line((60, 48), (55, 50), (52, 50), c=INK, w=3)
    line((60, 48), (56, 49), (52, 50), c=SKINLIGHT)
    smallbook(19, 50, 9, '#51877e')
    rect(16, 48, 21, 49, RUST, INK)
    line((60, 52), (65, 51), c=GOLD)
    # A pencilled annotation in the margin progresses as the page turns.
    line((38, 53), (39 + f % 3, 53), c=RUST if f < 3 else STEEL)
    # Foreground empty seat leaves the classroom's working surface visible.
    for x in [23,35]:
        line((x, 63), (x - 1, 71), c=INK, w=2)
    poly([(21, 60), (33, 59), (38, 61), (36, 64), (22, 65), (20, 63)], WOOD, INK)
    rect(21, 57, 23, 66, BARK, INK)
    rect(33, 57, 35, 66, BARK, INK)
    poly([(20, 55), (33, 54), (35, 55), (35, 59), (22, 61), (20, 59)], '#468277', INK)
    line((22, 56), (32, 55), c=JADE)
def film(f):
    deck('#767582', '#514859', '#9698a2', 43)
    for x,y in [(4,67),(17,61),(45,69),(62,54),(48,47)]:
        line((x, y), (x + 7, y), c='#90909b')
    # White holding tent. Canvas breaks into separate triangular folds across the roof.
    for x,y in ((7,28),(53,28),(11,34),(46,34)):
        rect(x, y, x + 1, 54, STEEL, INK)
    poly([(8, 30), (50, 30), (50, 49), (17, 51), (8, 47)], '#858394', INK)
    poly([(10, 30), (27, 30), (24, 39), (18, 43), (17, 48), (8, 48)], '#d8d7cc', INK)
    poly([(39, 30), (52, 30), (53, 48), (47, 49), (44, 41), (41, 39)], '#b0b2ba', INK)
    line((13, 31), (16, 39), (11, 47), c='#aaa6ab')
    line((49, 32), (45, 40), (50, 46), c='#e5dfcf')
    line((24, 33), (24, 48), c=DUSK)
    line((35, 33), (35, 48), c=DUSK)
    poly([(3, 29), (16, 20), (26, 12), (31, 9), (34, 12), (47, 20), (57, 28), (55, 31), (6, 32)], '#d7d5c8', INK)
    poly([(6, 29), (17, 21), (30, 13), (22, 24), (20, 29)], '#f8edcb')
    poly([(31, 12), (34, 15), (47, 22), (54, 28), (41, 29), (38, 22)], '#b3b0b8')
    line((30, 13), (22, 25), (20, 29), c='#a2a2ae')
    rect(4, 29, 55, 33, '#e2dfd1', INK)
    for x in range(6,55,6):
        line((x, 31), (x + 2, 32), c='#b3b1b2')
    # Two timber folding chairs with crossed legs under the canopy.
    for x in (24,35):
        line((x - 2, 41), (x + 4, 52), c=TAN)
        line((x + 4, 41), (x - 2, 52), c=TAN)
        rect(x - 2, 38, x + 4, 41, '#424654', INK)
        line((x - 2, 45), (x + 4, 45), c=INK, w=2)
    # Costume rail and clothes with collars, sleeves and uneven hems.
    for x in [51,72]:
        line((x, 30), (x, 53), c=INK, w=2)
        line((x - 2, 53), (x + 2, 53), c=SLATE, w=2)
    line((50, 30), (73, 30), c=SILVER)
    for x,c,hi in [(54,'#65818d',ICE),(60,'#ac725c',SAND),(66,'#93858c',LILAC)]:
        line((x + 1, 30), (x + 1, 33), c=INK)
        poly([(x + 1, 32), (x + 5, 34), (x + 6, 39), (x + 4, 40), (x + 4, 46), (x - 1, 45), (x, 39), (x - 2, 40), (x - 3, 37), (x - 2, 34)], c, INK)
        line((x, 34), (x + 1, 36), (x + 2, 34), c=hi)
    # Fresnel lamp, barn doors and its spreading tripod.
    for xx,yy in [(5,62),(17,61),(9,63)]:
        line((11, 48), (xx, yy), c=INK, w=2)
    line((11, 35), (11, 54), c=STEEL, w=2)
    poly([(7, 36), (10, 32), (17, 33), (18, 35), (15, 40), (9, 40)], SLATE, INK)
    poly([(13, 34), (18, 30), (20, 32), (17, 35), (21, 36), (20, 40), (15, 38)], '#d4bc8d', INK)
    line((17, 34), (16, 37), c=IVORY)
    # Camera dolly / fluid tripod. Large rear magazine and a red tally lamp.
    shadow(35, 60, 35, 7, '#595967')
    for x,y in [(42,65),(59,64),(67,66)]:
        line((55, 50), (x, y), c=INK, w=3)
        line((55, 52), (x, y - 1), c=STEEL)
    rect(53, 45, 57, 54, SLATE, INK)
    rect(47, 40, 61, 46, '#474d5a', INK)
    oval(47, 35, 54, 42, SLATE, INK)
    oval(54, 34, 62, 42, '#69727c', INK)
    oval(50, 38, 51, 39, STEEL)
    oval(57, 37, 59, 39, STEEL)
    poly([(47, 41), (43, 41), (39, 38), (39, 46), (43, 45), (47, 45)], NAVY, INK)
    line((40, 40), (40, 44), c=ICE)
    rect(61, 41, 64, 43, STEEL, INK)
    dot(59, 43, CORAL if f % 6 < 4 else RUST)
    # Slate snapping at the front of the scene.
    rect(21, 59, 36, 66, NAVY, INK)
    tilt = [0, 2, 4, 3, 1, 0][f]
    poly([(20, 57), (36, 56 - tilt), (37, 58 - tilt), (21, 60)], LIGHT, INK)
    for x in (23,28,33):
        line((x, 58 - tilt * (x - 20) // 16), (x + 1, 57 - tilt * (x - 20) // 16), c=DUSK)
    line((24, 62), (33, 62), c=SILVER)
    line((24, 64), (29, 64), c=STEEL)
def concert(f):
    deck('#50425c', '#373447', '#847280', 42)
    # Stage drape with pleats, cross-braced aluminum truss and hanging PAR cans.
    rect(7, 19, 72, 49, '#30283d', INK)
    for i,x in enumerate(range(9,71,6)):
        poly([(x, 20), (x + 3, 20), (x + 4, 46), (x + 2, 45), (x, 47)], ['#40334b', '#47384f'][i % 2])
    for x in (5,70):
        rect(x, 13, x + 4, 50, STEEL, INK)
        for y in range(15,46,6):
            line((x + 1, y), (x + 3, y + 5), c=INK)
    rect(3, 10, 76, 16, SILVER, INK)
    rect(4, 11, 75, 14, SLATE)
    for x in range(5,71,8):
        line((x, 14), (x + 3, 11), (x + 7, 14), c=SILVER)
    lights = [(15, LILAC, '#655579'), (30, ICE, '#3e606a'), (48, CORAL, '#795366'), (63, BUTTER, '#84745c')]
    for i,(x,c,beam) in enumerate(lights):
        delta = [-4, -1, 1, 4, 1, -1][(f + i * 2) % 6]
        poly([(x - 1, 21), (x + 1, 21), (x + delta + 7, 44), (x + delta - 5, 44)], beam)
        line((x, 16), (x, 18), c=INK)
        poly([(x - 3, 18), (x, 17), (x + 3, 18), (x + 3, 21), (x + 1, 23), (x - 2, 21)], SLATE, INK)
        line((x - 1, 21), (x + 1, 22), (x + 2, 21), c=c)
    # Drum kit and drummer recessed behind the front performer.
    line((47, 31), (44, 43), c=SILVER)
    line((60, 31), (61, 43), c=SILVER)
    oval(42, 29, 50, 31, GOLD, INK)
    oval(56, 30, 64, 32, BUTTER, INK)
    rect(50, 31, 55, 39, '#b789a8', INK)
    oval(50, 26, 55, 32, SKIN, INK)
    rect(50, 26, 55, 28, HAIR)
    line((50, 34), (46, 31 - f % 2), c=TAN)
    line((55, 34), (59, 31 + f % 2), c=TAN)
    oval(46, 35, 53, 40, RUST, INK)
    oval(54, 34, 60, 39, RUST, INK)
    oval(49, 37, 58, 46, SAND, INK)
    oval(51, 39, 56, 44, SLATE, INK)
    # Performer with a pale electric guitar and microphone cable.
    j = [0, 0, 1, 0, 0, 1][f]
    head(32, 27 + j, HAIR, SKINLIGHT, 1)
    poly([(29, 34 + j), (33, 33 + j), (37, 35 + j), (38, 41), (34, 43), (27, 42)], '#90839c', INK)
    line((29, 42), (27, 47), c=INK, w=3)
    line((34, 41), (38, 47), c=INK, w=3)
    line((28, 35 + j), (35, 40), c=TAN)
    oval(28, 37 + j, 34, 43 + j, '#cf9178', INK)
    line((32, 40 + j), (42, 34 + j), c=BUTTER, w=2)
    line((37, 33), (38, 31), (40, 31), c=INK, w=2)
    line((39, 31), (40, 46), c=SILVER)
    for x in (7,64):
        rect(x, 31, x + 8, 47, '#32333d', INK)
        line((x + 1, 32), (x + 7, 32), c=STEEL)
        for y in (34,40):
            oval(x + 1, y, x + 7, y + 6, '#565764', INK)
            dot(x + 4, y + 3, STEEL)
    block(3, 47, 74, 5, 4, '#90718d', '#553b57')
    for x in (8,22,46,63):
        rect(x, 52, x + 4, 53, CORAL if (f + x) % 3 == 0 else LILAC)
    # Front row with staggered body shapes; separate wrists and fingers move to the beat.
    for i,x in enumerate([7,14,21,29,37,45,53,61,69]):
        y = 58 + i % 3 - [1, 0, 0, 1, 2, 1][(f + i) % 6]
        skin = [SKIN, TAN, '#a67269'][i % 3]
        c = [NAVY, '#514054', '#6d5968', BLUE][i % 4]
        if i%2==0:
            line((x - 2, y + 4), (x - 5, y + 1), (x - 5, y - 4), c=INK, w=3)
            line((x - 5, y - 3), (x - 5, y - 5), c=skin, w=2)
            line((x + 2, y + 3), (x + 5, y), (x + 6, y - 5), c=INK, w=3)
            dot(x + 6, y - 5, skin)
        oval(x - 3, y - 3, x + 3, y + 3, skin, INK)
        poly([(x - 3, y - 2), (x - 2, y - 4), (x + 1, y - 4), (x + 3, y - 2), (x + 3, y + 1), (x + 1, y - 1), (x - 2, y)], HAIR)
        poly([(x - 3, y + 2), (x + 2, y + 2), (x + 4, y + 5), (x + 5, 68), (x - 4, 68), (x - 5, y + 5)], c, INK)
    # Steel barrier mesh with an uninterrupted top rail and feet.
    rect(5, 63, 73, 71, '#676c78', INK)
    for i in range(6,67,6):
        line((i, 65), (i + 4, 69), c='#484a57')
        line((i, 69), (i + 4, 65), c='#90939b')
    line((5, 63), (72, 63), c=LIGHT)
    line((6, 70), (72, 70), c=STEEL)
    for x in (6,28,51,71):
        rect(x, 63, x + 2, 72, STEEL, INK)
def exchange(f):
    # Restrained café booth in green leather; no biographical identifiers.
    deck('#8e8278', '#615853', '#b4a18b', 45)
    for i,y in enumerate(range(51,72,6)):
        line((4, y), (72, y), c='#7b726d')
        for x in range(10+8*(i%2),70,18):
            line((x, y), (x - 1, y + 4), c='#7b726d')
    # Two separate banquettes with stitched backs and wooden bases.
    for x,w in [(5,19),(57,17)]:
        poly([(x, 38), (x + 2, 35), (x + w - 2, 35), (x + w, 37), (x + w, 53), (x + w - 2, 56), (x, 56)], GREEN, INK)
        line((x + 2, 37), (x + w - 2, 37), c=JADE)
        for n in range(x+4,x+w-1,4):
            line((n, 40), (n, 48), c=LEAF)
            dot(n, 40, JADE)
        block(x, 51, w, 7, 3, '#8ca38d', '#55463d')
    # Counterpart is simply a buyer in a jacket. He and the seller face each other.
    for x,face,col,skin,hair in [(18,1,'#38424d',SKINLIGHT,HAIR),(63,-1,'#a36c51','#b98263','#40313a')]:
        if active and face==1:
            continue
        head(x, 28, hair, skin, face)
        poly([(x - 3, 36), (x, 38), (x + 4, 35), (x + 6, 38), (x + 6, 47), (x + 3, 51), (x - 6, 50), (x - 7, 46), (x - 6, 39)], col, INK)
        if face==1:
            line((x - 4, 37), (x, 40), (x + 4, 38), c=STEEL)
            line((x - 5, 42), (x - 4, 47), c=SLATE)
        else:
            line((x - 4, 37), (x - 2, 42), (x, 38), c=TAN)
            dot(x + 2, 41, BUTTER)
        line((x, 50), (x + 6 * face, 52), (x + 8 * face, 61), c=INK, w=4)
        line((x, 50), (x + 5 * face, 53), (x + 7 * face, 59), c=BLUE, w=2)
    # Small table with a tulip base, laptop, green sheaf and a single folded receipt.
    oval(27, 64, 53, 68, '#736a66')
    oval(32, 62, 49, 66, SLATE, INK)
    rect(38, 50, 42, 64, STEEL, INK)
    poly([(27, 43), (49, 43), (56, 46), (56, 50), (50, 53), (28, 53), (23, 50), (23, 46)], WOOD, INK)
    poly([(27, 43), (49, 43), (55, 46), (52, 49), (28, 50), (24, 48), (24, 46)], TAN, INK)
    line((28, 51), (49, 51), c=SAND)
    # The laptop slides a couple of pixels as the two hands meet.
    if not active:
        a = [0, 1, 2, 3, 2, 1][f]
        line((21, 40), (25, 45), (29 + a, 45), c=INK, w=4)
        line((25, 44), (29 + a, 45), c=SKINLIGHT, w=2)
        poly([(28 + a, 40), (39 + a, 38), (42 + a, 45), (31 + a, 47)], BLUE, INK)
        poly([(30 + a, 41), (38 + a, 40), (40 + a, 44), (32 + a, 45)], ICE)
        poly([(31 + a, 47), (42 + a, 45), (45 + a, 47), (34 + a, 49)], SILVER, INK)
        line((36 + a, 47), (39 + a, 46), c=STEEL)
        line((32 + a, 42), (36 + a, 41), c=LIGHT)
        line((33 + a, 44), (35 + a, 44), c=SEA)
        dot(38 + a, 42, IVORY if f < 3 else BLUE)
        line((60, 39), (56, 43), (51 - a, 43), c=INK, w=4)
        line((56, 42), (51 - a, 43), c='#bb8b6e', w=2)
        poly([(46 - a, 43), (52 - a, 41), (55 - a, 43), (54 - a, 45), (48 - a, 47), (45 - a, 45)], JADE, INK)
        line((49 - a, 43), (51 - a, 45), c=IVORY)
    # Brass pendant over the exchange and a small warm reflection on the tabletop.
    line((39, 10), (39, 17), c=INK, w=2)
    poly([(38, 16), (41, 16), (46, 22), (46, 24), (32, 24), (32, 22)], '#cb925a', INK)
    line((34, 22), (44, 22), c=BUTTER)
    rect(37, 24, 41, 25, IVORY)

# These stencil layers let the action animator paint behind a chair, awning, or table.
# The coordinates use the same uncropped 80x80 space as the illustrations above.
FOREGROUND = {
    'crypto-nft': [[(29,44),(30,41),(39,41),(42,44),(42,49),(40,55),(42,57),(40,60),(31,60),(27,58),(28,54)]],
    'prompt-templates': [
        [(17,41),(19,40),(23,42),(26,49),(30,51),(29,54),(25,54),(20,49)],
        [(49, 52), (59, 50), (65, 52), (66, 56), (63, 59), (52, 61), (47, 58)]
    ],
    'background-actor': [[(3,29),(16,20),(26,12),(31,9),(34,12),(47,20),(57,28),(55,33),(4,33)]],
    'relaysyn': [[(27,43),(49,43),(56,46),(56,50),(50,53),(28,53),(23,50),(23,46)]],
}

SCENES=[
    ('concrete','donkey-duty',concrete),
    ('monitors','crypto-nft',crypto),
    ('treelot','christmas-trees',tree_lot),
    ('auction','auction-lane-driver',auction),
    ('lounge','prompt-templates',lounge),
    ('whiteboard','tutor',tutor),
    ('filmset','background-actor',film),
    ('concert','csc-security',concert),
    ('handoff','relaysyn',exchange),
]
if __name__=='__main__':
    output = ROOT / 'public/art/side'
    output.mkdir(parents=True, exist_ok=True)
    active_output = output / 'active'
    active_output.mkdir(exist_ok=True)
    meta = []
    for key,name,draw in SCENES:
        frames = []
        for f in range(FRAMES):
            img = Image.new('RGBA', (80, 80))
            d = ImageDraw.Draw(img)
            draw(f)
            frames.append(img)
        top = min((im.getbbox()[1] for im in frames))
        bottom = max((im.getbbox()[3] for im in frames))
        height = bottom - top
        strip = Image.new('RGBA', (80 * FRAMES, height))
        for f,img in enumerate(frames):
            strip.paste(img.crop((0, top, 80, bottom)), (f * 80, 0))
        strip.save(output / (name + '.png'), optimize=True)
        active = True
        img = Image.new('RGBA', (80, 80))
        d = ImageDraw.Draw(img)
        draw(0)
        img.crop((0, top, 80, bottom)).save(active_output / (name + '.png'), optimize=True)
        if name in FOREGROUND:
            layer = Image.new('RGBA', img.size)
            mask = Image.new('L', img.size, 0)
            stencil = ImageDraw.Draw(mask)
            for polygon in FOREGROUND[name]:
                stencil.polygon(polygon, fill=255)
            layer.paste(img, (0, 0), mask)
            if name=='relaysyn':
                brush = ImageDraw.Draw(layer)
                brush.line([(60, 39), (56, 43), (51, 43)], fill=INK, width=4)
                brush.line([(56, 42), (51, 43)], fill='#bb8b6e', width=2)
            foreground_dir = ROOT / 'tools/art/sources/side-front'
            foreground_dir.mkdir(exist_ok=True, parents=True)
            layer.crop((0, top, 80, bottom)).save(foreground_dir / (name + '.png'), optimize=True)
        active = False
        meta.append((key, name, height))
    code = "import type { Sprite } from '../scripts/pixelart';\n\nexport const sideArt: Record<string, Sprite> = {\n"
    for key,name,height in meta:
        code += f"\t{key}: {{ url: '/art/side/{name}.png', w: 80, h: {height}, frames: 6, fps: 5 }},\n"
    code += '};\n'
    (ROOT / 'src/data/side-art.ts').write_text(code)
    print(f'Wrote {len(meta)} side quests and action backgrounds.')
