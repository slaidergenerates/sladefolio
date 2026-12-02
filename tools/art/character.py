"""Draw Slade's four-direction wardrobe on the native 32 by 64 pixel grid."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
INK = '#18151d'
SKIN = ('#995438', '#d48956', '#f5ae70', '#ffcc8b')
HAIR = ('#211b20', '#342425', '#49302e', '#604039')
GOLD = '#efbb53'
PAPER = '#f7ebd3'

# Each cloth dye has a shadow, base and light. Materials and tailoring use separate patterns.
DYES = {
    'coal': ('#282631','#39363d','#55515a'), 'denim': ('#465168','#626d83','#8795a2'),
    'grey': ('#41414e','#646570','#96979d'), 'berry': ('#7d2a36','#b84444','#e86a55'),
    'navy': ('#263751','#385575','#60809a'), 'indigo': ('#24364a','#3f5272','#71839b'),
    'khaki': ('#806748','#ac926b','#cfb68d'), 'stone': ('#817361','#b6a991','#d5cab1'),
    'violet': ('#47384f','#665279','#957eaa'), 'ice': ('#576b89','#899fbb','#b9caca'),
    'pine': ('#29464a','#417365','#78a08a'), 'claret': ('#572239','#872d41','#b8555a'),
    'tan': ('#886848','#b69062','#e3c296'), 'snow': ('#a4a7ae','#d4d8d2','#f8f1da'),
    'pool': ('#52778b','#81a2b2','#c0d1d0'), 'saffron': ('#b17b32','#e2ae40','#ffdc65'),
    'sand': ('#7b4e3b','#ac7653','#d69b6e'), 'olive': ('#42574c','#62715b','#929d75'),
    'teal': ('#285d66','#348386','#65b2a4'), 'blue': ('#244e7b','#326fa2','#629bd1'),
    'black': ('#22242f','#30333f','#494c57'), 'brown': ('#443437','#695044','#ab7c56'),
    'lime': ('#94a83b','#cbda54','#e7ed91'), 'steel': ('#586571','#8995a3','#bdcccf'),
}
# top, bottoms, shoe, arm style. Uniform details below are cut for each garment.
WARDROBE = {
    'me': ('coal','grey','sneaker','hood'), 'retail': ('berry','coal','white','hood'),
    'cars': ('navy','navy','boot','utility'), 'donkey': ('stone','denim','boot','tee'),
    'crypto': ('violet','ice','slipper','hood'), 'xmas': ('berry','denim','boot','flannel'),
    'highschool': ('claret','coal','dress','gown'), 'auction': ('snow','khaki','boot','polo'),
    'notary': ('indigo','black','dress','blazer'), 'prompts': ('pool','grey','sock','tee'),
    'tutor': ('pine','denim','white','sweater'), 'actor': ('tan','coal','dress','coat'),
    'csc': ('saffron','black','dress','polo'), 'mtsac': ('claret','denim','white','tee'),
    'paratus': ('snow','grey','dress','fleece'), 'ucla': ('blue','khaki','white','hood'),
    'writer': ('sand','indigo','dress','sweater'), 'sam': ('snow','olive','white','tee'),
    'apex': ('teal','indigo','white','polo'), 'confidential': ('black','black','dress','jacket'),
    'ucla-grad': ('black','coal','dress','gown'),
}

# The two tails of the UCLA stole are blue silk bound in yellow.
UCLA_STOLE = ('#348aca', '#ffd04c')


class Pen:
    def __init__(self, image, x=0, y=0):
        self.image = image
        self.d = ImageDraw.Draw(image)
        self.x, self.y = x, y

    def points(self, pts):
        return [(x + self.x, y + self.y) for x, y in pts]

    def poly(self, pts, color, edge=INK):
        self.d.polygon(self.points(pts), fill=color, outline=edge)

    def line(self, pts, color, width=1):
        self.d.line(self.points(pts), fill=color, width=width)

    def rect(self, x, y, w, h, color):
        if w > 0 and h > 0:
            self.d.rectangle((x+self.x,y+self.y,x+w-1+self.x,y+h-1+self.y),fill=color)

    def at(self, dx=0, dy=0):
        return Pen(self.image, self.x+dx, self.y+dy)


# The front portrait is a cleaned pixel drawing of Slade's original 25x63 reference.
# Profiles and rear have their own volume, fringe, ear, nape and lighting.
PORTRAITS = [
    [
        '.............kkk.........','.......kkkaakkbbk........','........bbkkkabbk........',
        '....kkkkkbbbbaabk.kk.....','...kbbbaaaabaaaakkabk....','....kbbbbbaaaaaaabbbk....',
        '..kkaabbbaaaaaaabbbabkk..','..kaabbaaaaabbbaaabbbak..','...kbbaaaaaabbaaaaaabk...',
        '..kaaaaaaSabbbaaSaaaak...','..kkkaabSSSaSsaSSSaakk...','....kabSkkaSSSkkkSbak....',
        '.....bbSSSSSSSSSSSbb.....','....bSSSSkSSSSSkSSSSb....','....bSsSSkSSSSSkSSsSb....',
        '....kSSSSSSSSSSSSSSSk....','.....kkSSSkwwwkSSSkk.....','......kSSSSkkkSSSSk......',
        '.......kkSSSSSSSSkk......','.........kksss kk........'.replace(' ','k'),
    ],
    [
        '.............kkk.........','.......kkkaakkbbk........','........bbkkkabbk........',
        '....kkkkkbbbbaabkkkk.....','...kbbbaaaabaaaakbbbk....','....kbbbbbaaaaaab1bbk....',
        '...kaaabbbaaaaaabbabkk...','...kabbbbaaaabbaaabbak...','....kbaaaaaabbbbaabk.....',
        '...kaaaaaaaabbaaSbkk.....','...kkaabbaaabaSSSSk......','.....kabbbbaaSSkkSk......',
        '.....kababbSSSSSSSk......','.....kaaaSssSSSSkSk......','......kaaSsSSSSSkSSk.....',
        '......kaaasSSSSSSSSk.....','.......kbaaSSSSSSkk......','........kkksSSSSwSk......',
        '..........ksSSSSSk.......','..........kksskkk........',
    ],
    [
        '............kkkk.........','.......kkkaakabkk........','........abkkkabbk........',
        '....kkkkkbbbbaabk.kk.....','...kbbbaaaabaaaakkabk....','....kbb1bbaaaaaaabbbk....',
        '..kkaabbbbaaaaaabbbabkk..','..kaabbbaaaabbbaaabbbak..','...kbbaaaabbbbbaaaaabk...',
        '..kaaaabbabbaaaabbbaak...','...kkbaabbaaabbbbaabkk...','....kaabaabbaabbaaaak....',
        '.....kaabbaaabbaaabk.....','....bSaabaaabbaaabSSb....','....bsaaabaaaabaaabSb....',
        '.....kSaabaaabaaaask.....','......kkaabaaabaaakk.....','........kaaabaaaak.......',
        '.........kbkaakbk........','..........kssssk.........',
    ],
]
FACE_PAL = {'k':INK, 'a':HAIR[0], 'b':HAIR[2], '1':HAIR[3], 'S':SKIN[2],
            's':SKIN[1], 'w':PAPER}


def portrait(pen, side, rear, outfit, with_headgear):
    # Keep the portrait clear of the torso outline and give the collar its own neck.
    p = pen.at(3,1)
    if side:
        p.poly([(10,17),(15,17),(15,21),(14,22),(11,21)],SKIN[1])
    elif rear:
        p.poly([(10,17),(15,17),(15,20),(13,21),(10,20)],SKIN[1])
    else:
        p.poly([(10,17),(15,17),(15,20),(13,22),(11,21)],SKIN[1])
    data = PORTRAITS[1 if side else (2 if rear else 0)]
    for y,row in enumerate(data):
        for x,pixel in enumerate(row):
            if pixel in FACE_PAL:
                p.rect(x,y,1,1,FACE_PAL[pixel])
    if not with_headgear:
        return
    if outfit in ('highschool','ucla-grad'):
        s,b,h = DYES[WARDROBE[outfit][0]]
        p.poly([(4,5),(13,2),(21,5),(20,10),(15,12),(6,10)],s)
        p.poly([(1,5),(12,1),(15,1),(24,4),(24,5),(13,8),(2,6)],b)
        p.line([(3,5),(13,2),(21,4)],h)
        p.line([(13,4),(21,5),(22,6),(22,12)],GOLD)
        p.rect(21,11,2,3,'#e4a548')
    elif outfit == 'xmas':
        s,b,h=DYES['pine']
        p.poly([(2,8),(4,4),(7,2),(10,1),(14,1),(19,3),(21,6),(22,10),(20,12),(4,11)],b)
        p.line([(4,8),(6,4),(9,3)],h)
        p.poly([(2,8),(7,7),(18,8),(22,9),(21,12),(3,11)],s)
        p.line([(4,9),(8,8),(17,9),(20,10)],h)
        p.rect(16,9,2,2,'#d5b187')
    elif outfit == 'actor':
        s,b,h=DYES['brown']
        p.poly([(4,7),(7,6),(8,2),(12,2),(14,3),(17,2),(19,3),(19,7),(23,8),(23,9),(19,10),(3,9)],b)
        p.line([(7,7),(18,8)],INK,2)
        p.line([(9,3),(13,4),(16,3)],h)
        p.line([(3,8),(10,8),(15,9)],'#997959')
    elif outfit in ('donkey','crypto','apex'):
        band = GOLD if outfit=='donkey' else '#8698aa'
        p.line([(4,12),(4,6),(7,3),(16,3),(19,5),(20,11)],INK,2)
        p.line([(5,8),(5,6),(8,3),(15,3),(18,5)],band)
        for x in ([10] if side else [3,19]):
            p.rect(x,10,4,6,INK)
            p.rect(x+1,11,2,4,band)
            p.rect(x+1,12,1,3,DYES['saffron'][0] if outfit=='donkey' else '#49617e')
        if outfit!='donkey' and not rear:
            start=13 if side else 21
            p.line([(start,14),(start+1,16),(start-2,17)],INK)
            p.rect(start-3,17,2,1,'#75858c')
    elif outfit == 'confidential' and not rear:
        if side:
            p.line([(10,12),(19,12)],INK)
            p.rect(16,12,4,3,INK)
            p.rect(17,12,2,1,'#8293a0')
        else:
            p.line([(5,12),(19,12)],INK)
            p.rect(6,12,6,3,INK)
            p.rect(14,12,5,3,INK)
            p.rect(7,12,3,1,'#617987')
            p.rect(15,12,2,1,'#617987')
    elif outfit == 'writer':
        p.line([(7,11),(5,15)],'#885c35')
        p.rect(7,11,1,1,GOLD)


def leg(p, outfit, view, x, knee, foot, y, toe, far=False):
    sid = view=='side'
    rear = view=='back'
    dye = DYES[WARDROBE[outfit][1]]
    s,b,h = dye
    if far and sid:
        b,h=s,b
    xk,xf = knee,foot
    shorts=outfit=='sam'
    wide=outfit in ('me','donkey','cars','crypto','mtsac','ucla')
    width=3 if wide and not sid else 2
    waist=38
    k=49 if shorts else 50
    if shorts:
        p.poly([(xk-2,47),(xk+2,48),(xf+2,y-2),(xf-2,y-2),(xf-3,y-5)],SKIN[2])
        p.line([(xk-1,50),(xf-2,y-7),(xf-1,y-6)],SKIN[1])
        p.poly([(xf-3,y-7),(xf+2,y-7),(xf+2,y-2),(xf-3,y-3)],DYES['snow'][1])
        p.rect(xf-2,y-6,4,1,DYES['teal'][0])
    end=k+1 if shorts else y-4
    endx=xk if shorts else xf
    p.poly([(x-4,waist),(x+3,waist),(x+3,waist+4),(xk+width,k-2),(endx+width+1,end-1),
            (endx+width,end+1),(endx-width,end+1),(endx-width-1,end-1),(xk-width-1,k),(x-4,waist+4)], b)
    p.line([(x+2,42),(xk+width-1,k),(endx+width,end-1)],s)
    if not shorts:
        p.line([(xk-2,k+1),(xk,k),(xk+1,k)],s)
        p.line([(endx-2,end-1),(endx+1,end-1)],s)
        if WARDROBE[outfit][1]!='black':
            p.rect(xk-2,k-1,2,1,h)
    if rear and not sid:
        p.line([(x-2,42),(x+2,42),(x+1,45),(x-1,45)],s)
        p.line([(x-2,43),(x-1,44)],h)
    elif not sid:
        p.line([(x-2,41),(x-2,43),(x,42)],h)
    else:
        p.line([(x-2,42),(x-2,44),(x,44)],s)
    if outfit=='crypto':
        for yy in (46,52,56):
            if yy < end:
                xx=round(x+(endx-x)*(yy-waist)/max(1,end-waist))
                p.line([(xx-width,yy),(xx+width-1,yy)],s)
        p.line([(x-1,45),(xk-2,50),(endx-1,end-1)],h)
    if outfit=='cars':
        p.line([(xk-2,50),(xk,51),(xk+1,51)],'#29394a')
        p.rect(x-2,44,2,2,'#727969')
    if shorts:
        p.line([(xk-3,end-1),(xk+2,end-1)],h)
    footwear(p, WARDROBE[outfit][2], view, xf, y, toe, far)


def footwear(p, style, view, x, y, toe, far):
    sid=view=='side'
    rear=view=='back'
    # Right-facing profile has projecting toes. Back shoes show narrow heel cups
    # and the lower outsole; face-on shoes show the tongue and lace bands.
    material={
        'sneaker':('#28252e','#46444d','#e4e1df'), 'white':('#a7abae','#d7dbd6','#fff6d9'),
        'boot':('#674534','#966646','#ce9862'), 'dress':('#302b32','#4c4147','#847165'),
        'sock':('#b4b7b8','#dedfd4','#fff1dc'), 'slipper':('#504760','#766f83','#b3a1ac'),
    }[style]
    s,b,h=material
    if sid and far:
        b,h=s,b
    if sid:
        end = x+5 if toe else x+4
        p.poly([(x-3,y-5),(x+1,y-5),(x+2,y-3),(end,y-2),(end+1,y-1),(end,y),(x-3,y)],b)
        p.line([(x-2,y-1),(end,y-1)],h if style in ('white','sneaker') else s)
        p.line([(x,y-4),(x+2,y-3)],h)
        p.rect(x-2,y-4,1,2,s)
    elif rear:
        p.poly([(x-2,y-5),(x+2,y-5),(x+3,y-3),(x+3,y-1),(x+2,y),(x-2,y),(x-3,y-1),(x-3,y-3)],b)
        p.line([(x-2,y-4),(x+1,y-4)],s)
        p.rect(x-1,y-4,2,1,h if style in ('white','sneaker') else b)
        p.rect(x-1,y-3,2,1,s)
        if style in ('white','sneaker'):
            p.rect(x-2,y-2,1,1,'#9ca0a4')
        p.line([(x-2,y-1),(x+2,y-1)],h if style in ('white','sneaker') else s)
        if y<62: # lifted heel reveals its rubber tread
            p.rect(x-2,y-1,5,1,'#a29286' if style!='sock' else h)
            p.rect(x,y-1,1,1,s)
    else:
        outer=x-4 if x<16 else x+4
        l,r=min(x-3,outer),max(x+3,outer)
        p.poly([(x-2,y-5),(x+2,y-5),(x+2,y-4),(r,y-2),(r,y),(l,y),(l,y-2),(x-3,y-3)],b)
        p.rect(x-2,y-4,3,1,h)
        if style=='sneaker':
            p.rect(x-1,y-2,2,1,h)
            p.rect(outer+1 if x<16 else outer-1,y-1,1,1,'#817d85')
        p.rect(x-1,y-3,3,1,h if style in ('sneaker','boot','white') else b)
        p.line([(l+1,y-1),(r-1,y-1)],s)
        if style=='white':
            p.rect(l+1,y-2,3,1,h)


def torso(p, outfit, view, phase):
    side,back=view=='side',view=='back'
    top,_,_,cut=WARDROBE[outfit]
    s,b,h=DYES[top]
    loose=cut in ('hood','gown','coat')
    x0,x1=(11,20) if side else (8,23)
    if outfit=='retail' and not side:
        x0,x1=7,24
    middle=(x0+x1)//2
    hem={'hood':39,'tee':39,'flannel':40,'polo':38,'utility':40,'gown':53,'coat':49,'blazer':42,'jacket':41,'fleece':38,'sweater':39}[cut]
    if cut in ('gown','coat'):
        swing=(0,-1,-1,0,0,1,1,0)[phase]
        p.poly([(x0+2,21),(middle,20),(x1-2,21),(x1,23),(x1-1,36),
                (x1+1+swing,hem-1),(x1-1,hem),(middle+1,hem-1),(middle-2,hem),(x0-2+swing,hem-1),
                (x0,37),(x0-1,25)],b)
        p.poly([(x0+2,28),(x0+4,32),(x0+3,43),(x0+1+swing,hem-2),(x0,hem-2),(x0+2,39)],s,None)
        p.line([(middle,37),(middle-1,hem-3)],s)
        p.line([(x1-4,33),(x1-3,hem-3)],h)
        p.line([(x0,hem-2),(x0+2,hem-1),(middle-2,hem-1)],s)
    else:
        p.poly([(x0+2,21),(middle,20),(x1-2,21),(x1,23),(x1+1,26),(x1,28),
                (x1,hem-2),(x1-1,hem),(x0+1,hem),(x0,hem-1),(x0,31),(x0-1,26)],b)
        p.line([(x1-1,27),(x1-1,hem-2),(x0+2,hem-1)],s)
        p.line([(x0+1,25),(x0+2,23),(x0+3,23)],h)
    if side:
        if cut=='hood':
            p.poly([(12,20),(17,20),(18,23),(16,25),(11,26),(9,24)],s)
            p.line([(11,23),(13,24),(16,22)],h)
            p.line([(18,34),(20,33)],s)
        elif cut in ('blazer','coat','fleece','utility','jacket','polo','flannel'):
            p.poly([(15,20),(19,21),(21,24),(18,24),(17,26)],h)
            if cut in ('coat','blazer'):
                p.line([(19,25),(21,26),(19,31)],s)
        if cut in ('coat','utility','jacket','flannel'):
            p.rect(12,36,8,2,s)
        if outfit in ('mtsac','ucla'):
            backpack(p,outfit,view)
        if outfit=='auction':
            p.poly([(12,21),(16,21),(17,25),(20,26),(21,36),(12,37),(11,34)],DYES['lime'][1])
            p.rect(12,31,8,2,PAPER)
            p.line([(13,23),(13,27)],PAPER)
        if outfit=='paratus':
            p.poly([(12,21),(16,21),(16,25),(19,27),(20,37),(11,37),(11,31)],DYES['indigo'][1])
            p.line([(13,23),(14,25),(17,27)],DYES['indigo'][2])
        if cut=='gown':
            if outfit == 'ucla-grad':
                silk, binding = UCLA_STOLE
                p.poly([(15,21),(19,21),(21,24),(22,43),(19,45),(18,28)],silk)
                p.line([(20,25),(21,41),(19,43)],binding)
            else:
                p.poly([(16,21),(19,21),(20,24),(21,43),(19,42),(18,28)],GOLD)
        return
    if cut=='hood':
        if back:
            p.poly([(9,21),(12,20),(20,20),(23,22),(22,26),(18,30),(15,30),(10,26)],s)
            p.line([(10,22),(13,25),(16,26),(20,23)],h)
            p.line([(11,23),(14,24),(17,24)],b)
            p.line([(13,27),(16,29),(20,26)],b)
            p.line([(10,34),(11,36),(16,37)],s)
        else:
            p.poly([(9,21),(12,20),(15,22),(17,22),(20,20),(23,21),(22,24),(18,26),(14,26),(10,24)],s)
            p.line([(10,21),(13,23),(16,24),(20,22)],h)
            p.line([(10,35),(12,32),(19,32),(22,35),(21,36),(10,36)],s)
            p.line([(12,32),(19,32)],h)
            p.line([(10,35),(11,33),(12,32)],h)
            p.line([(20,33),(21,34),(21,35)],h)
            p.line([(11,36),(20,36)],h)
            if outfit == 'me':
                p.rect(11,39,9,1,'#dedbd7')
            if outfit!='me':
                p.line([(13,25),(13,29)],PAPER)
                p.line([(18,25),(18,28)],PAPER)
            if outfit=='retail':
                p.rect(12,28,8,3,'#8e2738')
                p.rect(13,29,5,1,'#f7dbcb')
            elif outfit=='ucla':
                p.line([(12,28),(12,30),(14,30),(14,28)],GOLD)
                p.line([(18,28),(16,28),(16,30),(18,30)],GOLD)
    elif cut in ('tee','sweater'):
        p.line([(12,21),(14,23),(17,23),(20,21)],s)
        p.line([(13,21),(15,22),(17,22),(18,21)],h)
        p.line([(x0+2,hem-3),(x0+4,hem-2),(x1-2,hem-2)],s)
        if outfit=='writer':
            for x,y in [(10,26),(15,25),(19,27),(12,30),(17,32),(12,35)]:
                p.line([(x,y),(x+1,y+1),(x+2,y)],h)
            for x in (10,13,16,19,22):
                p.rect(x,37,1,2,s)
        elif outfit=='donkey':
            for x,y in [(10,28),(11,29),(17,34),(19,31),(18,34),(20,35),(13,32)]:
                p.rect(x,y,1,1,'#dfc9a8')
            p.line([(18,25),(21,25),(21,29),(19,30),(17,28)],s)
        elif outfit=='prompts' and not back:
            p.poly([(17,26),(21,26),(21,29),(19,30),(17,29)],s)
        elif outfit=='sam' and not back:
            p.line([(10,26),(13,26),(13,29),(11,30),(10,29)],DYES['steel'][0])
        elif outfit=='mtsac' and not back:
            p.line([(13,29),(13,26),(15,28),(17,26),(17,29)],PAPER)
    elif cut=='gown':
        silk, binding = UCLA_STOLE if outfit == 'ucla-grad' else (GOLD, '#f9d888')
        if back:
            p.poly([(10,21),(21,21),(22,24),(16,30),(9,24)],silk)
            if outfit == 'ucla-grad':
                p.line([(10,24),(16,29),(21,24)],binding)
            else:
                p.line([(11,22),(16,26),(20,22)],h)
        else:
            p.poly([(10,21),(13,20),(15,25),(13,43),(10,45),(11,27)],silk)
            p.poly([(18,20),(21,21),(21,26),(22,43),(19,45),(17,25)],silk)
            p.line([(11,24),(12,28),(11,42)],binding)
            p.line([(19,24),(20,28),(20,41)],binding)
            if outfit == 'ucla-grad':
                p.line([(11,43),(13,42)],binding)
                p.line([(19,43),(21,42)],binding)
            p.line([(15,26),(16,29),(16,42)],s)
    elif cut in ('polo','blazer','fleece','coat','utility','flannel','jacket'):
        if cut=='flannel':
            for x in (10,15,20):
                p.line([(x,23),(x,38)],s,2)
            for y in (25,30,35):
                p.line([(x0+1,y),(x1-1,y)],s)
                p.line([(x0+2,y+1),(x1-2,y+1)],'#c77a67')
        if cut=='utility':
            p.rect(9,36,14,2,DYES['brown'][0])
            p.rect(15,36,3,2,DYES['steel'][2])
            p.line([(10,24),(10,34)],h)
            if back:
                p.line([(10,24),(20,24),(22,23)],h)
                p.rect(13,26,6,3,DYES['indigo'][0])
            else:
                for x in (10,18):
                    p.line([(x,26),(x+3,26),(x+3,29),(x+1,30),(x,29)],s)
                    p.line([(x,26),(x+2,26)],h)
                p.line([(16,24),(16,35)],DYES['steel'][1])
                p.rect(17,31,2,2,'#2b3945')
        if not back:
            if cut in ('blazer','coat'):
                p.poly([(12,21),(18,21),(16,34)],DYES['snow'][1])
                p.poly([(15,23),(17,23),(17,26),(16,29),(15,28)],'#764452')
                p.poly([(10,22),(12,20),(15,23),(16,32),(11,26),(13,25)],h)
                p.poly([(19,20),(22,22),(19,25),(21,26),(16,32),(17,25)],s)
                p.line([(16,32),(16,hem-2)],s)
                p.rect(18,29,3,1,h)
                p.rect(11,37,3,1,s)
            else:
                p.poly([(11,21),(13,20),(16,22),(14,25)],h)
                p.poly([(17,22),(19,20),(21,21),(18,25)],h)
                p.line([(16,24),(16,27)],s)
            if cut in ('coat','jacket'):
                p.rect(9,35,14,2,s)
                p.rect(15,35,3,2,GOLD if cut=='coat' else DYES['steel'][1])
            if cut in ('coat','flannel'):
                for yy in (28,32,37,41):
                    if yy<hem:
                        p.rect(15,yy,1,1,INK)
        else:
            p.line([(10,23),(13,24),(19,24),(22,23)],s)
            if cut in ('blazer','coat','jacket'):
                p.line([(16,26),(16,hem-3)],s)
        if outfit in ('auction','paratus'):
            ds,db,dh = DYES['lime' if outfit=='auction' else 'indigo']
            p.poly([(9,22),(12,20),(14,22),(17,22),(19,20),(22,22),(21,26),
                    (23,29),(23,37),(9,37),(9,29),(11,26)],db)
            if back:
                p.line([(11,22),(12,25),(20,25),(21,22)],dh)
            else:
                p.poly([(13,20),(19,20),(16,27)],DYES['snow'][1])
                p.line([(16,26),(16,36)],ds)
                p.line([(11,21),(12,26),(10,29)],dh)
                p.rect(18,28,3,1,dh)
            if outfit=='auction':
                for x in (11,19):
                    p.rect(x,24,2,7,PAPER)
                p.rect(10,31,12,2,PAPER)
                p.rect(10,34,12,1,PAPER)
        if outfit=='csc':
            if back:
                p.rect(11,25,10,4,DYES['indigo'][0])
                p.line([(13,27),(19,27)],'#f1c859')
            else:
                p.rect(18,26,3,3,INK)
                p.rect(19,26,1,1,GOLD)
                p.line([(11,23),(12,24),(12,29),(13,30),(13,34),(16,35),(19,34),(21,35)],'#5e5441')
        if outfit=='confidential' and not back:
            p.rect(17,26,5,2,'#141018')
            p.rect(17,26,3,1,'#696674')
    if outfit in ('ucla','mtsac'):
        backpack(p,outfit,view)
    if outfit in ('auction','tutor') and not back:
        p.line([(12,22),(13,25),(16,29),(19,23)],INK)
        p.rect(14,29,4,5,INK)
        p.rect(15,30,2,3,PAPER)
        p.rect(15,30,2,1,'#7cb6b5')


def backpack(p,outfit,view):
    s,b,h = DYES['sand' if outfit=='ucla' else 'indigo']
    if view=='front':
        for x,sl in ((10,1),(21,-1)):
            p.line([(x,22),(x+sl,27),(x,31)],s,2)
            p.rect(x,25,1,3,h)
            p.rect(x,30,1,1,'#d5b67f')
    elif view=='side':
        p.poly([(7,23),(11,22),(13,25),(13,35),(11,38),(6,37),(5,34),(5,27)],b)
        p.line([(6,28),(7,25),(10,24)],h)
        p.poly([(5,29),(8,29),(9,31),(8,35),(5,35)],s)
        p.rect(6,30,2,1,'#d1af7b')
        p.line([(12,23),(15,22),(18,24)],s,2)
    else:
        p.poly([(9,24),(11,22),(13,22),(13,21),(18,21),(18,22),(21,23),(23,26),
                (23,35),(21,38),(11,38),(8,36),(8,27)],b)
        p.line([(10,27),(11,25),(14,24),(19,24)],h)
        p.poly([(10,30),(12,29),(20,29),(21,31),(20,35),(11,36),(10,34)],s)
        p.line([(11,31),(13,30),(20,30)],h)
        p.rect(18,30,1,3,'#c1b691')
        p.rect(14,26,3,2,'#debb86')


def arm(p,outfit,view,shoulder,elbow,hand):
    top,_,_,cut=WARDROBE[outfit]
    side,back=view=='side',view=='back'
    s,b,h=DYES['indigo' if outfit=='csc' else top]
    xs,ys=shoulder
    xe,ye=elbow
    xh,yh=hand
    short=cut in ('tee','polo')
    bare=short
    handpal=DYES['brown'] if outfit in ('donkey','xmas') else (SKIN[0],SKIN[2],SKIN[3])
    # Bend both forearm and sleeve at the elbow; the fist has a separate knuckle and thumb.
    if short:
        p.poly([(xe-2,ye-3),(xe+1,ye-3),(xe+2,ye),(xh+1,yh-2),(xh-2,yh-2),
                (xe-2,ye+1)],SKIN[2])
        p.line([(xe+1,ye),(xh+1,yh-3)],SKIN[1])
    cuff_y=ye-2 if bare else yh-3
    cuff_x=xe if bare else xh
    sleeve_w=3 if cut in ('gown','hood','coat') and not short else 2
    p.poly([(xs-1,ys),(xs+1,ys),(xs+2,ys+2),(xe+2,ye-2),
            (cuff_x+sleeve_w,cuff_y),(cuff_x+sleeve_w-1,cuff_y+1),
            (cuff_x-sleeve_w,cuff_y+1),(xe-2,ye-2),(xs-2,ys+3)],b)
    p.line([(xs-1,ys+2),(xs-1,ys+4),(xe-1,ye-3)],h)
    p.line([(cuff_x-sleeve_w+1,cuff_y),(cuff_x+sleeve_w-1,cuff_y)],s)
    if not short:
        p.line([(xe-1,ye+1),(xe+1,ye)],s)
    if outfit=='xmas':
        p.rect(xe-1,ye-1,3,1,'#cc7865')
        p.line([(xs,ys+3),(xe,ye),(xh,yh-4)],s)
    if cut=='gown':
        p.rect(cuff_x-1,cuff_y-1,3,1,GOLD)
    if cut in ('blazer','fleece','coat'):
        p.rect(cuff_x-1,cuff_y+1,3,1,DYES['snow'][1])
    if outfit=='donkey':
        p.rect(xe-1,ye-2,2,1,'#e0d2b8')
    p.poly([(xh-2,yh-2),(xh+1,yh-2),(xh+2,yh-1),(xh+2,yh+1),
            (xh,yh+2),(xh-2,yh+1)],handpal[1])
    p.rect(xh-1,yh-1,2,1,handpal[2])
    p.rect(xh+1,yh,1,1,handpal[0])


def accessory(p,outfit,view,x,y):
    right=view=='side'
    if outfit=='retail':
        p.poly([(x-6,y-6),(x-2,y-8),(x+5,y-7),(x+6,y-6),(x+6,y-1),
                (x+3,y+1),(x-6,y)],'#ba5944')
        p.poly([(x-6,y-6),(x-2,y-8),(x+5,y-7),(x+6,y-6),(x+2,y-4)],'#ea8963')
        p.line([(x-5,y-5),(x+2,y-4),(x+5,y-5)],'#753c3b')
        p.rect(x-4,y-3,4,2,PAPER)
        p.rect(x-3,y-2,2,1,'#747476')
        p.rect(x+2,y-1,2,1,SKIN[2])
    elif outfit=='writer':
        p.poly([(x-3,y-5),(x+2,y-5),(x+3,y-4),(x+5,y-4),(x+5,y-1),
                (x+2,y),(x+1,y+1),(x-2,y+1)],'#d4d6c4')
        p.rect(x-2,y-4,4,1,'#71483a')
        p.rect(x+3,y-3,1,2,INK)
        p.rect(x-2,y-2,1,2,'#f7eacb')
    elif outfit=='notary':
        p.rect(x-1,y-4,3,4,INK)
        p.rect(x-2,y-5,4,2,'#99574d')
        p.rect(x-3,y,6,2,INK)
        p.rect(x-2,y,4,1,'#738393')
    elif outfit=='tutor':
        p.line([(x-2,y+1),(x+2,y-4)],INK,2)
        p.line([(x-1,y),(x+1,y-3)],'#d2cebb')
        p.rect(x+1,y-4,1,1,'#0c86a1')
    elif outfit=='sam':
        x,y=((20,38) if right else (22,38))
        p.poly([(x-2,y-1),(x-1,y-4),(x+3,y-4),(x+5,y-2),(x+4,y),
                (x+2,y),(x+1,y+4),(x-1,y+3),(x,y)],'#cd7751')
        p.rect(x,y-3,3,2,'#e9c084')
        p.rect(x+1,y-3,1,1,'#705341')
    elif outfit=='csc':
        x,y=((18,38) if right else (23,38))
        p.rect(x-2,y-4,4,6,INK)
        p.rect(x-1,y-7,1,4,INK)
        p.rect(x-1,y-3,2,1,'#809391')
        p.rect(x-1,y-1,2,1,'#515864')


# Distances are in art pixels. The two tracks form contact, load, passing and lift
# poses. Articulating at the knees prevents either leg from sliding like a piston.
STEP = (0, .66, 1, .58, 0, -.66, -1, -.58)
BOB = (0, 0, 1, 1, -1, 0, 1, 1)
FRONT_LIFT = (0, 3, 5, 3, 0, 0, 0, 0)
SIDE_LIFT = (0, 3, 0, 0, 0, 0, 0, 3)


def render(outfit_id, direction, frame, arms=True, headgear=True, gear=True, idle=0):
    """Render a single outfit pose. Direction is down, left, right, up (0–3)."""
    if outfit_id not in WARDROBE:
        raise ValueError(outfit_id)
    frame %= 8
    pic=Image.new('RGBA',(32,64))
    p=Pen(pic)
    side=direction in (1,2)
    back=direction==3
    view='side' if side else ('back' if back else 'front')
    swing=STEP[frame]
    bob=BOB[frame]+(1 if idle else 0)
    body=p.at(0,bob)
    head_x=round(abs(swing)) if side else round(swing)
    if side:
        for limb,far in ((-1,True),(1,False)):
            legphase=(frame + (4 if far else 0))%8
            # The taller step has a bent knee passing the ankle of the planted leg.
            stride=STEP[legphase]
            hip=15 if far else 16
            ankle=hip+round(8*stride)
            knee=hip+round(5*stride)+ (3 if SIDE_LIFT[legphase] else 1)
            bottom=63-SIDE_LIFT[legphase]-(1 if far and not SIDE_LIFT[frame] else 0)
            if frame == 4 and not far:
                ankle-=2
                knee+=2
                bottom-=2
            if frame == 4 and far:
                bottom=63
            leg(p,outfit_id,view,hip,knee,ankle,bottom,stride>=0,far)
        if arms:
            other_hand=(15+round(7*swing),39-round(4*abs(swing)))
            arm(body,outfit_id,view,(15,23),(15+round(4*swing),31),other_hand)
        torso(body,outfit_id,view,frame)
        if arms:
            hx=17-round(8*swing)
            hy=38-round(5*abs(swing))
            if gear and outfit_id in ('retail','writer','notary','tutor'):
                hx,hy=20,35 + round(-swing)
            elbow=(14-round(4*swing),31+round(swing))
            arm(body,outfit_id,view,(15,23),elbow,(hx,hy))
            if gear:
                accessory(body,outfit_id,view,hx,hy)
    else:
        # The back row has the advancing foot higher on screen and shows only its
        # heel. Neither of these shoes uses the front view's splayed toe silhouette.
        for sign in (-1,1):
            phase=(frame+(4 if sign==1 else 0)+(4 if back else 0))%8
            lift=FRONT_LIFT[phase]+(2 if frame==4 and sign==(1 if back else -1) else 0)
            hip=16+sign*4
            step=STEP[phase]
            ankle=hip+sign*(1 if frame in (0,4) else (1 if step<0 else 0))
            knee=hip+sign*(2 if step>.2 else -1 if step<-.8 else 0)
            leg(p,outfit_id,view,hip,knee,ankle,63-lift,step<0)
        hands=[]
        for sign in (-1,1):
            armstride=sign*swing*(-1 if back else 1)
            hx=16+sign*(11-round(2*abs(armstride)))
            hy=39+round(armstride)-round(4*abs(armstride))
            if gear and outfit_id in ('retail','writer','notary','tutor') and sign==(1 if not back else -1):
                hx=24 if not back else 7
                hy=35+round(armstride)
            elbow=(16+sign*(10+round(abs(armstride))),31+round(2*armstride))
            hands.append((sign,hx,hy,elbow,armstride))
            if arms:
                arm(body,outfit_id,view,(16+sign*8,23),elbow,(hx,hy))
        torso(body,outfit_id,view,frame)
        for sign,hx,hy,elbow,reach in hands:
            if arms and reach < -.2:
                arm(body,outfit_id,view,(16+sign*8,23),elbow,(hx,hy))
        if gear and arms:
            _,hx,hy,_,_=hands[0 if back else 1]
            accessory(body,outfit_id,view,hx,hy)
    portrait(body.at(head_x,0),side,back,outfit_id,headgear)
    if idle==2 and direction==0 and not (outfit_id=='confidential' and headgear):
        for x in (12,18):
            body.rect(x,14,1,2,SKIN[2])
            body.rect(x,15,2,1,HAIR[1])
    if direction==1:
        pic=pic.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return pic


def main():
    directory=ROOT/'public'/'art'/'character'
    (directory/'idle').mkdir(parents=True,exist_ok=True)
    for outfit in WARDROBE:
        sheet=Image.new('RGBA',(256,256))
        for direction in range(4):
            for step in range(8):
                sheet.paste(render(outfit,direction,step),(step*32,direction*64))
        sheet.save(directory/f'{outfit}.png',optimize=True)
        idle_sheet=Image.new('RGBA',(96,64))
        for i in range(3):
            idle_sheet.paste(render(outfit,0,0,idle=i),(i*32,0))
        idle_sheet.save(directory/'idle'/f'{outfit}.png',optimize=True)


if __name__=='__main__':
    main()
