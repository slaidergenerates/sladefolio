"""Shared pixel poses, garments and handheld objects for stop animations."""
from functools import lru_cache
from PIL import Image, ImageDraw
from character import render

INK = '#191824'
PAPER = '#faf0d7'
SKIN = '#eca264'
SHADOW = '#a45b40'

# Upper sleeve, cuff highlight, trouser and shoe colour. Small props and sleeves
# are redrawn here because the hands have a different job in every action.
WARDROBE = {
    'me': ('#292831','#484754','#666574','#292632'),
    'retail': ('#b93f43','#ef6860','#535866','#e6ded0'),
    'cars': ('#365578','#688793','#35526e','#433c3a'),
    'donkey': ('#a08870','#cab295','#425671','#795239'),
    'crypto': ('#5d4d78','#8b7198','#657da4','#333147'),
    'xmas': ('#a33a40','#e06755','#4d5862','#765037'),
    'highschool': ('#792a43','#ad4c60','#382b3b','#302b39'),
    'auction': ('#efeee2','#f5c66a','#a78d68','#58483e'),
    'notary': ('#343b50','#637085','#4b4c59','#35323b'),
    'prompts': ('#819cac','#b7ced1','#777b88','#d1d3cd'),
    'tutor': ('#47765f','#76a687','#596774','#35303d'),
    'actor': ('#ae8659','#d5aa75','#4f4850','#483a34'),
    'csc': ('#263854','#445c77','#2c2d38','#31323d'),
    'mtsac': ('#73394d','#a95462','#5e6575','#33343d'),
    'paratus': ('#d3dbe0','#eef2e5','#4c5c70','#403835'),
    'ucla-grad': ('#30333f','#494c57','#484b59','#37333b'),
    'writer': ('#9d6b51','#d1996f','#656774','#473d38'),
    'sam': ('#d6d2bf','#faf0d7','#626d54','#e1ddce'),
    'apex': ('#307f82','#60ada2','#566575','#44505f'),
    'confidential': ('#272832','#464654','#2d303b','#383641'),
}
SHORT = {'prompts','sam','auction','apex','mtsac','donkey','csc'}


class Cel:
    def __init__(self, width):
        self.im = Image.new('RGBA', (width, 64))
        self.draw = ImageDraw.Draw(self.im)
        self.width = width

    def line(self, points, color, width=1):
        self.draw.line(points, fill=color, width=width, joint='curve')

    def box(self, coords, fill, edge=None):
        self.draw.rectangle(coords, fill=fill, outline=edge)

    def poly(self, points, fill, edge=INK):
        self.draw.polygon(points, fill=fill, outline=edge)

    def oval(self, coords, fill, edge=INK):
        self.draw.ellipse(coords, fill=fill, outline=edge)

    def dot(self, point, color):
        self.draw.point(point, fill=color)

    def paste(self, image, x, y):
        self.im.alpha_composite(image, (x, y))


@lru_cache(maxsize=None)
def base(outfit, direction, step, arms, hat, gear):
    return render(outfit, direction, step, arms=arms, headgear=hat, gear=gear)


def limb(c, joints, dark, light, thickness):
    """One-pixel contour around articulated segments, with a small lit edge."""
    c.line(joints, INK, thickness + 2)
    c.line(joints, dark, thickness)
    first, elbow = joints[:2]
    c.line([(first[0],first[1]-1),(elbow[0],elbow[1]-1)], light)


def arm(c, outfit, shoulder, elbow, hand, glove=False):
    cloth, lit = WARDROBE[outfit][:2]
    reach = ((elbow[0]+2*hand[0])//3, (elbow[1]+2*hand[1])//3)
    if outfit in SHORT:
        limb(c, [shoulder, elbow, hand], SKIN, '#ffcb8a', 3)
        mid = ((shoulder[0]+elbow[0])//2, (shoulder[1]+elbow[1])//2)
        limb(c, [shoulder, mid], cloth, lit, 5)
    else:
        limb(c, [shoulder, elbow, reach], cloth, lit, 4)
        c.line([reach,hand], SHADOW, 3)
    x,y = hand
    c.oval((x-2,y-2,x+2,y+2), '#a17e54' if glove else SHADOW)
    c.box((x-1,y-1,x+1,y), '#e0b876' if glove else SKIN)
    c.dot((x,y-1), '#f9c787' if not glove else '#f6d092')


def actor(c, outfit, center, direction=0, frame=0, lean=0, crouch=0, seated=False,
          arms=False, hat=True, gear=False, mirror_head=None):
    """Keep planted boots in place. A bent upper body keeps the native pixel grid."""
    source = base(outfit, direction, frame, arms, hat, gear).copy()
    if mirror_head is not None:
        source.paste((0,0,0,0),(0,0,32,21))
        head = base(outfit, mirror_head, 0, arms, hat, gear).crop((0,0,32,21))
        source.alpha_composite(head)
    if seated:
        # Hips drop, the thighs turn horizontally, and the shins fall below the seat.
        facing = -1 if direction == 1 else 1
        for offset in [-3,2]:
            hip = (center+offset,44)
            knee = (center+facing*11+offset,47)
            ankle = (center+facing*11+offset,58+(offset>0)*2)
            limb(c,[hip,knee,ankle],WARDROBE[outfit][2], '#79818a',5)
            x,y = ankle
            c.poly([(x-3,y-1),(x+2,y-1),(x+facing*5,y+1),(x+facing*5,y+3),(x-3,y+3)],WARDROBE[outfit][3])
            c.line([(min(x-2,x+facing*5),y+2),(max(x+2,x+facing*4),y+2)],'#b9b5ad')
        crouch += 6
    for y in range(42 if seated else 64):
        # Preserve head shape through body lean. Forehead and neck move together.
        shift = round(lean*min(1,max(0,(41-y)/20)))
        dy = crouch if y<=40 else round(crouch*((63-y)/23))
        c.paste(source.crop((0,y,32,y+1)),center-16+shift,y+dy)
    return (center+lean, 23+crouch)


def pose(c, outfit, cx, left, right, **kwargs):
    sx,sy=actor(c,outfit,cx,**kwargs)
    side=kwargs.get('direction') in (1,2)
    arm(c,outfit,(sx-2 if side else sx-6,sy),*left,glove=outfit in {'donkey','xmas'})
    arm(c,outfit,(sx+2 if side else sx+6,sy),*right,glove=outfit in {'donkey','xmas'})


def spark(c,x,y,color='#fff2ba'):
    c.line([(x-2,y),(x+2,y)],color)
    c.line([(x,y-2),(x,y+2)],color)
    c.dot((x,y),'#ffffff')


def laptop(c,x,y,opening=7):
    c.poly([(x-1,y),(x+9,y),(x+14,y+3),(x+1,y+3)],'#9da8b0')
    c.line([(x+2,y+1),(x+9,y+1)],'#586676')
    if opening>1:
        c.poly([(x+4,y-opening),(x+14,y-opening),(x+12,y),(x+1,y)],'#748a9b')
        if opening>=5:
            c.poly([(x+5,y-opening+2),(x+12,y-opening+2),(x+11,y-2),(x+3,y-2)],'#a9d8cb')
            c.line([(x+6,y-opening+3),(x+10,y-opening+3)],'#5b8e91')
    else:
        c.box((x+1,y-1,x+12,y+1),'#a2b0bc',INK)
