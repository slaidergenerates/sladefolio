"""Paint the portfolio UI and crop its twenty illustrated cards. Run after the world and character artwork."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / 'public/art'
UI = ART / 'ui'
UI.mkdir(exist_ok=True)
INK = '#151b26'
PAPER = '#f9ebce'
GOLD = '#f3be6c'
BRASS = '#b98143'
SLATE = '#4c5e69'
DARK = '#283644'
NAVY = '#202d3b'
JADE = '#82bcac'
letters={
    'S':('011111','110001','110000','011110','000011','100011','111110'),
    'L':('110000','110000','110000','110000','110000','110001','111111'),
    'A':('011110','110011','110011','111111','110011','110011','110011'),
    'D':('111110','110011','110011','110011','110011','110011','111110'),
    'E':('111111','110001','110000','111110','110000','110001','111111'),
    'M':('1100011','1110111','1111111','1101011','1100011','1100011','1100011'),
    'N':('110011','111011','111011','110111','110111','110011','110011'),
    'O':('011110','110011','110011','110011','110011','110011','011110'),
    'Z':('111111','100011','000110','001100','011000','110001','111111'),
    ' ':('00',)*7,
}
def word(s):
    w = sum((len(letters[c][0]) * 2 + 2 for c in s)) - 2
    im = Image.new('RGBA', (w + 6, 21))
    d = ImageDraw.Draw(im)
    mask = Image.new('L', im.size, 0)
    m = ImageDraw.Draw(mask)
    x = 1
    for c in s:
        for y,row in enumerate(letters[c]):
            for dx,p in enumerate(row):
                if p=='1':
                    m.rectangle((x + dx * 2, y * 2 + 1, x + dx * 2 + 1, y * 2 + 2), fill=255)
        x += len(row) * 2 + 2
    rim = mask.filter(ImageFilter.MaxFilter(3))
    for y in range(1,15):
        c = PAPER if y < 8 else '#f8d693' if y < 12 else '#f4bd6b'
        d.line((0, y, im.width, y), fill=c)
    # Confine the four flat paint colours to the letter faces.
    painted = Image.new('RGBA', im.size)
    for off,col in [(4,INK),(3,'#5b4b4b'),(2,'#9a6b4e'),(1,'#a0714e'),(0,INK)]:
        painted.paste(col, (off, off, painted.width + off, painted.height + off), rim)
    painted.paste(im, (0, 0), mask)
    return painted.crop(painted.getbbox())
a = word('SLADE')
b = word('MENDOZA')
title = Image.new('RGBA', (max(a.width, b.width), a.height + b.height + 3))
title.paste(a, ((title.width - a.width) // 2, 0))
title.paste(b, (0, a.height + 3))
title.save(UI / 'title.png', optimize=True)
wide = word('SLADE MENDOZA')
wide.save(UI / 'title-wide.png', optimize=True)
# White cutout lettering lets the badge be tinted with each quest's lane colour.
badge_outline = [(2, 0), (10, 0), (12, 2), (12, 9), (10, 11), (7, 11), (5, 13), (5, 11), (2, 11), (0, 9), (0, 2)]
for kind in ['quest','school','done']:
    im = Image.new('RGBA', (13, 14))
    d = ImageDraw.Draw(im)
    d.polygon(badge_outline, fill=INK)
    d.polygon([(2, 1), (10, 1), (11, 2), (11, 8), (9, 10), (7, 10), (6, 11), (6, 10), (2, 10), (1, 9), (1, 2)], fill='#ffffff')
    if kind=='quest':
        d.rectangle((5, 2, 7, 6), fill=INK)
        d.rectangle((5, 8, 7, 9), fill=INK)
    if kind=='school':
        d.polygon([(6, 2), (7, 4), (10, 4), (8, 6), (9, 9), (6, 7), (3, 9), (4, 6), (2, 4), (5, 4)], fill=INK)
    if kind=='done':
        d.line([(3, 5), (5, 7), (9, 3)], fill=INK, width=2)
    im.save(UI / f'marker-{kind}.png', optimize=True)
# Small illuminated keycap for the start cue.
cue = Image.new('RGBA', (4 * 16, 16))
for f in range(4):
    im = Image.new('RGBA', (16, 16))
    d = ImageDraw.Draw(im)
    d.polygon([(3, 0), (12, 0), (15, 3), (15, 12), (12, 15), (3, 15), (0, 12), (0, 3)], fill=INK)
    d.polygon([(3, 1), (12, 1), (14, 3), (14, 11), (12, 13), (3, 13), (1, 11), (1, 3)], fill=BRASS)
    d.polygon([(3, 1), (12, 1), (14, 3), (14, 10), (12, 12), (3, 12), (1, 10), (1, 3)], fill=GOLD)
    d.line((3, 2, 12, 2), fill=PAPER)
    h = [0, -1, -1, 0][f]
    d.polygon([(4, 7 + h), (7, 4 + h), (8, 4 + h), (11, 7 + h), (10, 8 + h), (9, 7 + h), (9, 10 + h), (6, 10 + h), (6, 7 + h), (5, 8 + h)], fill=INK)
    if f==2:
        d.point((12, 4), fill=PAPER)
    cue.paste(im, (f * 16, 0))
cue.save(UI / 'scroll-hint.png', optimize=True)
# HUD portrait and reading-page / quest log symbols.
face = Image.open(ART / 'character/me.png').crop((4, 0, 28, 24))
avatar = Image.new('RGBA', (25, 25))
d = ImageDraw.Draw(avatar)
d.polygon([(2, 0), (22, 0), (24, 2), (24, 22), (22, 24), (2, 24), (0, 22), (0, 2)], fill=INK)
d.rectangle((1, 2, 23, 22), fill='#bd8e62')
d.line((2, 1, 22, 1), fill=GOLD)
d.rectangle((2, 2, 22, 21), fill='#ddb985')
for y in range(3,22,4):
    d.line((2, y, 22, y), fill='#d5ac77')
avatar.alpha_composite(face, (0, 1))
avatar.save(UI / 'portrait.png', optimize=True)
favicon = Image.new('RGBA', (32, 32), INK)
favicon.alpha_composite(avatar, (3, 4))
favicon.save(UI / 'favicon.png', optimize=True)
touch = Image.new('RGB', (36, 36), INK)
touch.paste(avatar, (5, 5), avatar)
touch.resize((180, 180), Image.Resampling.NEAREST).save(ROOT / 'public/apple-touch-icon.png', optimize=True)
for name in ['writings','resume','contact','calendar','quests']:
    im = Image.new('RGBA', (13, 13))
    d = ImageDraw.Draw(im)
    if name=='writings':
        d.polygon([(1, 10), (2, 7), (9, 0), (12, 2), (11, 5), (4, 11), (0, 12)], fill=GOLD, outline=INK)
        d.line((3, 8, 5, 10), fill=PAPER)
        d.line((6, 6, 10, 2), fill='#fce1a6')
        d.line((4, 12, 12, 12), fill=SLATE)
    if name=='resume':
        d.polygon([(2, 0), (8, 0), (11, 3), (11, 12), (2, 12)], fill=PAPER, outline=INK)
        d.line((8, 1, 8, 3, 10, 3), fill=BRASS)
        for y,w in [(4,3),(6,5),(8,4),(10,3)]:
            d.line((4, y, 4 + w, y), fill=SLATE)
    if name=='contact':
        d.rectangle((0, 2, 12, 10), fill=INK)
        d.rectangle((1, 3, 11, 9), fill=JADE)
        d.line((1, 3, 6, 7, 11, 3), fill=DARK)
        d.line((1, 9, 4, 6), fill='#599a94')
        d.line((11, 9, 8, 6), fill='#599a94')
    if name=='calendar':
        d.rectangle((1, 2, 11, 12), fill=INK)
        d.rectangle((2, 3, 10, 10), fill='#d1c7b4')
        d.rectangle((2, 3, 10, 5), fill='#bb7761')
        d.line((4, 1, 4, 3), fill=PAPER)
        d.line((8, 1, 8, 3), fill=PAPER)
        for x,y in [(4,7),(6,7),(8,7),(4,9),(6,9)]:
            d.point((x, y), fill=SLATE)
    if name=='quests':
        d.polygon([(1, 2), (3, 0), (11, 0), (10, 3), (10, 10), (8, 12), (0, 12), (0, 10), (2, 9), (2, 3)], fill=GOLD, outline=INK)
        d.line((4, 3, 8, 3), fill=PAPER)
        d.line((4, 5, 7, 5), fill=BRASS)
        d.line((4, 7, 6, 7), fill=BRASS)
        d.line((1, 10, 7, 10), fill=PAPER)
    im.save(UI / f'{name}.png', optimize=True)
# Enamel pennant, halyard, brass finial and two-tier cloud-stone footing.
flag = Image.new('RGBA', (36 * 6, 50))
for f in range(6):
    im = Image.new('RGBA', (36, 50))
    d = ImageDraw.Draw(im)
    v = [0, 1, 2, 1, 0, -1][f]
    d.polygon([(4, 45), (7, 41), (17, 41), (22, 44), (23, 46), (18, 49), (4, 49), (1, 47)], fill='#78868f', outline=INK)
    d.polygon([(6, 44), (9, 40), (15, 40), (19, 43), (17, 45), (5, 46)], fill='#c7d7cf', outline=INK)
    d.rectangle((10, 6, 13, 41), fill='#b78b5a', outline=INK)
    d.line((11, 6, 11, 40), fill='#f4d48c')
    d.polygon([(9, 4), (9, 2), (11, 0), (13, 0), (15, 2), (15, 4), (13, 6), (11, 6)], fill=GOLD, outline=INK)
    d.point((11, 2), fill=PAPER)
    d.line((14, 7, 14, 34, 12, 36), fill='#826859')
    d.polygon([(12, 7), (17, 6), (23, 7 + v), (27, 9 + v), (34, 9 + v), (31, 13 + v), (34, 16 + v), (28, 18 + v), (23, 17 + v), (18, 16), (12, 17)], fill='#dba554', outline=INK)
    d.line((14, 8, 18, 7, 23, 8 + v, 28, 10 + v, 32, 10 + v), fill=PAPER)
    d.polygon([(15, 14), (15, 13), (17, 11), (19, 12), (21, 9), (25, 14 + v), (21, 13 + v), (19, 14), (17, 13)], fill='#3e5360')
    d.line((26, 11 + v, 27, 15 + v), fill='#b57745')
    d.point((31, 13 + v), fill='#f2c879')
    flag.paste(im, (36 * f, 0))
out = ART / 'worlds/summit/large/flag.png'
out.parent.mkdir(exist_ok=True, parents=True)
flag.save(out, optimize=True)
# A card is a separate crop of its place, at the same pixel scale as its outfit.
# The 160x64 frame gives the sprite one side and the landmark the other.
scenes=[
('retail-arbitrage','stockroom','retail',False,'stockroom/props/shoebox',-27),
('car-flipping','driveway','cars',False,'driveway/props/toolbox',-9),
('donkey-duty','driveway','donkey',True,None,4),
('crypto-nft','driveway','crypto',True,None,-7),
('christmas-trees','driveway','xmas',True,None,-2),
('high-school','highschool','highschool',False,'highschool/props/burgundy-banner',-7),
('auction-lane-driver','highschool','auction',True,None,-4),
('notary','conference','notary',False,'conference/props/briefcase',-15),
('prompt-templates','conference','prompts',True,None,0),
('tutor','conference','tutor',True,None,-1),
('background-actor','conference','actor',True,None,-6),
('csc-security','conference','csc',True,None,-4),
('mt-sac','mtsac','mtsac',False,'mtsac/props/bookbag',-8),
('paratus-capital','office','paratus',False,'office/props/water-cooler',-22),
('ucla','ucla','ucla-grad',False,'ucla/props/blue-banner',-16),
('private-client-writer','desk','writer',False,'desk/props/book-stack',-15),
('sam-fulfillment','townhouse','sam',False,'townhouse/props/tape-dispenser',-24),
('apex-academy','classroom','apex',False,'classroom/props/pixel-cursor',-12),
('relaysyn','classroom','me',True,None,-3),
('confidential','summit','confidential',False,'summit/props/sky-cloud-2',-20)]
colors={
'stockroom':('#52605d','#77857a','#a3b09b'),'driveway':('#71848a','#9caaa3','#d7c697'),'highschool':('#7c959e','#a4b4b1','#e4d8aa'),
'conference':('#666b74','#8c9594','#c9bc9c'),'mtsac':('#829ea8','#b1c1bc','#e8d8af'),'office':('#677a89','#95acb3','#d8cab7'),
'ucla':('#779da9','#a6c1c2','#e4dbbb'),'desk':('#3a4052','#596573','#a8b9aa'),'townhouse':('#758577','#b0b6a0','#dece9d'),
'classroom':('#304b5d','#3c6478','#719b9f'),'summit':('#607f9c','#a8c3cc','#dce9d7')}
side_colors={'crypto-nft':('#3e3d58','#57516c','#958da5'),'christmas-trees':('#344c50','#516966','#98aa84'),
'prompt-templates':('#5f5266','#87788b','#c6ab99'),'background-actor':('#58677a','#91a5af','#c3c6b3'),'csc-security':('#44374f','#655472','#a48ba1'),
'relaysyn':('#566858','#81927d','#c2c1a3')}
card_folder = UI / 'card'
card_folder.mkdir(exist_ok=True)
for key,world,outfit,side,prop,hero_y in scenes:
    (sky, wall, hi) = side_colors.get(key, colors[world])
    img = Image.new('RGBA', (160, 64), sky)
    d = ImageDraw.Draw(img)
    outside = key in ('car-flipping', 'donkey-duty', 'christmas-trees', 'high-school', 'mt-sac', 'ucla', 'sam-fulfillment', 'confidential')
    if outside:
        # Far skyline stripped to a few flat bands. The foreground landmark owns the detail.
        for x,y,w in [(2,7,19),(25,12,10),(48,6,28),(73,11,21),(119,4,21)]:
            d.polygon([(x, y + 3), (x + 4, y + 3), (x + 6, y + 1), (x + 12, y + 1), (x + 14, y), (x + w, y), (x + w + 2, y + 2), (x + w + 6, y + 3)], fill=hi)
        d.polygon([(0, 32), (13, 27), (21, 27), (30, 23), (46, 30), (57, 29), (74, 21), (90, 23), (101, 27), (130, 22), (159, 31), (159, 43), (0, 43)], fill=wall)
    else:
        d.rectangle((0, 0, 159, 36), fill=wall)
        for x in range(0,160,23):
            d.line((x, 0, x, 35), fill=sky)
        d.rectangle((5, 4, 60, 25), fill=sky)
        d.rectangle((7, 6, 58, 23), fill=hi)
        for x,h in [(9,4),(15,7),(20,6),(27,9),(35,5),(40,7),(46,4),(51,7)]:
            d.rectangle((x, 23 - h, x + 4, 23), fill=wall)
        for x in (24,43):
            d.line((x, 4, x, 25), fill=sky, width=2)
        d.line((6, 15, 59, 15), fill=sky)
        d.rectangle((4, 25, 61, 26), fill=sky)
        d.rectangle((0, 32, 159, 35), fill=sky)
    floor = Image.open(ART / f'worlds/{world}/floor.png').convert('RGBA')
    start = 36
    for x in range(0,160,floor.width):
        for y in range(start,64,floor.height):
            img.alpha_composite(floor, (x, y))
    # Cooler grade on the distant floor helps the warm skin and object outlines read.
    if outside:
        d.line((0, 35, 159, 35), fill=wall)
    path = ART / f'side/{key}.png' if side else ART / f'worlds/{world}/hero.png'
    w = 80 if side else 96
    sheet = Image.open(path).convert('RGBA')
    scene = sheet.crop((0, 0, w, sheet.height))
    if prop:
        item = Image.open(ART / f'worlds/{prop}.png').convert('RGBA')
        # Some of the props animate. Their first frame is sufficient in this print-style crop.
        if item.width>75:
            item = item.crop((0, 0, item.width // 4, item.height))
        img.alpha_composite(item, (-max(1, item.width // 3), 61 - item.height))
    img.alpha_composite(scene, (77 if side else 67, hero_y))
    character = Image.open(ART / f'character/{outfit}.png').convert('RGBA').crop((0, 0, 32, 64))
    d.ellipse((28, 60, 55, 64), fill='#41474d')
    img.alpha_composite(character, (26, 2))
    img.convert('RGB').save(card_folder / (key + '.png'), optimize=True)

# The two lines use a 5-by-7 alphabet on the same grid as the portrait.
share_letters = {
    ' ': ['000'] * 7,
    'S': ['01111', '10000', '10000', '01110', '00001', '00001', '11110'],
    'M': ['10001', '11011', '10101', '10101', '10001', '10001', '10001'],
    'I': ['111', '010', '010', '010', '010', '010', '111'],
    'a': ['0000', '0000', '0110', '0001', '0111', '1001', '0111'],
    'b': ['1000', '1000', '1010', '1101', '1001', '1001', '1110'],
    'd': ['0001', '0001', '0101', '1011', '1001', '1001', '0111'],
    'e': ['0000', '0000', '0110', '1001', '1111', '1000', '0111'],
    'f': ['0011', '0100', '1110', '0100', '0100', '0100', '0100'],
    'g': ['0000', '0000', '0111', '1001', '1001', '0111', '0001', '1110'],
    'h': ['1000', '1000', '1010', '1101', '1001', '1001', '1001'],
    'i': ['1', '0', '1', '1', '1', '1', '1'],
    'l': ['10', '10', '10', '10', '10', '10', '01'],
    'm': ['00000', '00000', '11010', '10101', '10101', '10101', '10101'],
    'n': ['0000', '0000', '1010', '1101', '1001', '1001', '1001'],
    'o': ['0000', '0000', '0110', '1001', '1001', '1001', '0110'],
    'r': ['000', '000', '101', '110', '100', '100', '100'],
    's': ['0000', '0000', '0111', '1000', '0110', '0001', '1110'],
    't': ['0100', '0100', '1110', '0100', '0100', '0100', '0011'],
    'u': ['0000', '0000', '1001', '1001', '1001', '1001', '0111'],
    'z': ['0000', '0000', '1111', '0010', '0100', '1000', '1111'],
}


def share_line(text, scale, color):
    width = sum(len(share_letters[c][0]) + 1 for c in text) - 1
    line = Image.new('RGBA', (width, 8))
    pixels = ImageDraw.Draw(line)
    x = 0
    for char in text:
        for y, row in enumerate(share_letters[char]):
            for i, bit in enumerate(row):
                if bit == '1':
                    pixels.point((x + i, y), fill=color)
        x += len(share_letters[char][0]) + 1
    return line.resize((width * scale, line.height * scale), Image.Resampling.NEAREST)


def render_share_card():
    # Keep all lettering and Slade inside the central 210x210 square.
    card = Image.new('RGBA', (400, 210), '#273147')
    draw = ImageDraw.Draw(card)
    draw.rectangle((0, 48, 399, 79), fill='#37425a')
    draw.rectangle((0, 80, 399, 99), fill='#555869')

    # Sunset and foothills behind the three objects, using flat colour steps.
    draw.ellipse((176, 12, 224, 60), fill='#f1b977')
    draw.ellipse((181, 14, 219, 54), fill='#f6cb8b')
    for x,y,width in [(40, 34, 33), (84, 45, 18), (252, 32, 19), (304, 21, 32), (366, 44, 18)]:
        draw.polygon([(x,y), (x+3,y), (x+5,y-2), (x+11,y-2), (x+13,y-3),
                      (x+width-3,y-3), (x+width-1,y-1), (x+width+4,y-1),
                      (x+width+7,y+1), (x,y+1)], fill='#707281')
    draw.polygon([(0,69),(22,59),(45,65),(78,52),(113,64),(147,57),(184,74),
                  (213,75),(255,58),(278,68),(302,57),(324,63),(356,48),
                  (379,56),(400,52),(400,104),(0,104)], fill='#434e60')
    draw.polygon([(0,83),(31,80),(65,72),(89,77),(116,68),(146,80),(179,83),
                  (213,78),(243,79),(275,69),(301,72),(336,61),(368,72),
                  (400,65),(400,104),(0,104)], fill='#334451')
    for x,y in [(24,19),(72,26),(126,16),(157,33),(242,13),(282,20),(350,14),(388,25)]:
        draw.point((x,y), fill='#a7bbb9')
    # Narrow brick terrace and a dark lower field keep the typography legible.
    draw.rectangle((0, 90, 399, 100), fill='#46525a')
    draw.line((0, 90, 399, 90), fill='#768081')
    for x in range(-4, 401, 21):
        draw.line((x,91,x,94), fill='#33404b')
        draw.line((x+10,97,x+10,100), fill='#33404b')
    draw.line((0,95,399,95), fill='#3a464e')
    draw.rectangle((0, 101, 399, 209), fill='#1c2835')
    draw.line((0, 101, 399, 101), fill='#121d2a')
    for asset, frame_width, x, foot in [
        ('worlds/mtsac/props/campus-palm.png', 42, -9, 95),
        ('worlds/driveway/large/vw-bug-1974-orange.png', 69, 28, 102),
        ('worlds/mtsac/props/campus-palm.png', 42, 370, 94),
        ('worlds/spawn/large/shoebox-tower.png', 55, 313, 101),
        ('character/me.png', 32, 184, 99),
    ]:
        sheet = Image.open(ART / asset).convert('RGBA')
        height = 64 if asset == 'character/me.png' else sheet.height
        card.alpha_composite(sheet.crop((0, 0, frame_width, height)), (x, foot - height))

    name = share_line('Slade Mendoza', 3, '#ffdf9c')
    x = (400 - name.width) // 2
    shadow = Image.new('RGBA', name.size, '#9a674b')
    shadow.putalpha(name.getchannel('A'))
    card.alpha_composite(shadow, (x + 1, 114))
    card.alpha_composite(name, (x, 112))
    for y, phrase in [(146, 'resumes are boring af'), (165, 'so I made this')]:
        line = share_line(phrase, 2, '#faf1d8')
        card.alpha_composite(line, ((400 - line.width) // 2, y))

    card.convert('RGB').resize((1200, 630), Image.Resampling.NEAREST).save(
        ROOT / 'public/og-image.png', optimize=True
    )


render_share_card()
