"""Paint the small props, machinery and architectural materials on a native pixel grid."""
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
WORLDS = ROOT / 'public/art/worlds'
INK = '#22202c'
SHADOW = '#373441'
PAPER = '#f1dfbc'
GOLD = '#eebd72'
TEAL = '#57928d'
STEEL = '#789297'
WOOD = '#b37955'
ART = {}
WORLD = {}


class Canvas:
    """A small set of pixel primitives. Coordinates are always in source pixels."""
    def __init__(self, w, h, bg=None):
        self.im = Image.new('RGBA', (w, h), bg or (0, 0, 0, 0))
        self.draw = ImageDraw.Draw(self.im)

    def rect(self, x, y, w, h, color, edge=None):
        self.draw.rectangle((x,y,x+w-1,y+h-1), fill=color, outline=edge)

    def poly(self, points, color, edge=None):
        self.draw.polygon(points, fill=color, outline=edge)

    def line(self, points, color, width=1):
        self.draw.line(points, fill=color, width=width)

    def oval(self, x, y, w, h, color, edge=None):
        self.draw.ellipse((x,y,x+w-1,y+h-1), fill=color, outline=edge)

    def paste(self, other, x=0, y=0):
        self.im.alpha_composite(other.im,(x,y))

    def box(self, x,y,w,h,depth, top,face,side):
        """Cabinetry, books and boxes share the same shallow oblique projection."""
        self.poly([(x,y),(x+depth,y-depth),(x+w+depth,y-depth),(x+w,y)],top, INK)
        self.poly([(x+w,y),(x+w+depth,y-depth),(x+w+depth,y+h-depth),(x+w,y+h)],side,INK)
        self.rect(x,y,w+1,h+1,face,INK)
        self.line([(x+1,y),(x+w-1,y)],top)


def shipbox(c,x,y,w,h,d=3, red=False):
    top, face, side = ('#ef9076','#ae514a','#843f43') if red else ('#ecc68a','#bc8c62','#805847')
    c.box(x,y,w,h,d,top,face,side)
    mid=x+w//2
    c.poly([(mid-2,y),(mid+d-2,y-d+1),(mid+d+1,y-d+1),(mid+1,y)],'#ffe1a6')
    c.rect(mid-2,y+1,4,max(2,h//2),'#d6ab7f')
    if w>=12:
        c.rect(x+2,y+h-5,6,4,PAPER)
        for q in (1,3,4): c.rect(x+2+q,y+h-4,1,2,'#59545a')
        c.line([(x+w-5,y+h-2),(x+w-2,y+h-2)],'#815946')


def paper(c,x,y,w,h,mark='#828389'):
    c.rect(x,y,w,h,'#e7d9bb',INK)
    for i in range(3,h-1,3):
        c.rect(x+2,y+i,w-5-(i%2),1,mark)


def shadow(c,x,y,w,h):
    c.oval(x,y,w,h,SHADOW)


def save_sprite(world, id, w,h, paint, frames=1,fps=3, group='props',filename=None):
    name=filename or id
    out=WORLDS/world/group/(name+'.png')
    out.parent.mkdir(parents=True,exist_ok=True)
    sheet=Image.new('RGBA',(w*frames,h))
    for f in range(frames):
        c=Canvas(w,h)
        paint(c,f)
        sheet.paste(c.im,(w*f,0))
    sheet.save(out,optimize=True)
    sprite={'url':f'/art/worlds/{world}/{group}/{name}.png','w':w,'h':h}
    if frames>1: sprite.update(frames=frames,fps=fps)
    ART[id]=sprite


# Muted materials are deliberately quieter than the objects or colored job lanes.
MATERIALS={
    'spawn': ('boards','#936747','#9b6d4a','#80583e','#a57751'),
    'stockroom':('slab','#637179','#65747b','#55656c','#758086'),
    'driveway':('slab','#777981','#7b7d84','#686c74','#898b90'),
    'highschool':('pavers','#9d826d','#a18770','#8e7564','#ae937c'),
    'conference':('weave','#3d5662','#415966','#384f5a','#47606b'),
    'mtsac':('pavers','#a37661','#a97d67','#916b59','#b48870'),
    'office':('weave','#5f717b','#657781','#556873','#697e86'),
    'ucla':('brick','#9d6b58','#a5745e','#885f52','#b07e68'),
    'desk':('boards','#775244','#815947','#65473c','#89634e'),
    'townhouse':('road','#5d6069','#62656e','#545963','#666a72'),
    'classroom':('circuit','#273648','#2e4253','#223244','#3a5364'),
    'summit':('pavers','#87938d','#919c94','#73817b','#a5afa1'),
}

def floor(world):
    kind, ground, light, dark, edge=MATERIALS[world]
    c=Canvas(64,64,ground)
    rng=Random(world)
    if kind in ('pavers','brick','boards'):
        step=8 if kind=='boards' else 8 if kind=='brick' else 16
        width=48 if kind=='boards' else 16 if kind=='brick' else 32
        for row,y in enumerate(range(0,64,step)):
            offset=[0,8,40,24,16,48,24,56][row] if kind=='boards' else width//2*(row%2)
            if kind=='boards': width=64
            for x in range(-offset-64,65,width):
                tone=rng.choice([ground,ground,light])
                c.rect(x,y,width,step,dark)
                c.rect(x+1,y+1,width-1,step-1,tone)
                c.line([(x+2,y+1),(x+width-3,y+1)],light)
                if kind=='boards':
                    c.line([(x+4,y+4),(x+12,y+4),(x+14,y+3),(x+21,y+3)],edge)
                    c.rect(x+2,y+2,1,1,dark)
                    c.rect(x+1,y+6,1,1,dark)
                elif (row+x)%4==0:
                    c.rect(x+3,y+2,3,1,edge)
    elif kind in ('slab','road'):
        for _ in range(43):
            x,y=rng.randrange(64),rng.randrange(64)
            c.rect(x,y,rng.choice([1,2,3]),1,rng.choice([light,edge,dark]))
        if kind=='slab':
            c.rect(0,0,64,1,dark)
            c.rect(0,1,64,1,light)
            c.rect(1,0,1,64,dark)
            c.line([(2,37),(5,39),(8,39),(10,41),(12,41)],dark)
            c.line([(46,16),(50,16),(54,14)],light)
        else:
            c.line([(9,36),(13,34),(18,34),(21,32),(23,32)], dark)
    elif kind=='weave':
        for row in range(2):
            for col in range(2):
                x,y=32*col,32*row
                c.rect(x,y,32,32,ground if (col+row)%2==0 else light)
                for i in range(2,32,4):
                    if (col+row)%2==0: c.rect(x+i,y+1,1,30,light)
                    else: c.rect(x+1,y+i,30,1,ground)
    elif kind=='circuit':
        for k in [0,32]:
            c.rect(k,0,1,64,light)
            c.rect(0,k,64,1,light)
        for x,y,d in [(4,7,1),(43,42,-1)]:
            c.line([(x,y),(x+6,y),(x+10,y+d*4),(x+16,y+d*4)],light)
            c.rect(x+15,y+d*4-1,3,3,edge)
            c.rect(x+16,y+d*4,1,1,ground)
    return c


def threshold(world):
    c=Canvas(32,16)
    d=Canvas(40,16)
    if world in ('office','conference','classroom'):
        jamb='#3e525c' if world!='classroom' else '#3a4969'
        pane='#66898c' if world!='classroom' else '#38576b'
        c.rect(0,0,32,16,jamb)
        c.rect(1,2,30,10,pane)
        for x in [2,16,25]:
            c.line([(x,10),(x+5,4)],'#82a1a0')
        c.rect(10,2,2,11,jamb)
        c.rect(0,11,32,2,'#334851'); c.rect(0,13,32,1,'#9aada6'); c.rect(0,15,32,1,INK)
    elif world=='stockroom':
        jamb='#5c6671'
        c.rect(0,0,32,16,'#626974')
        for y in (1,7):
            c.rect(0,y,32,1,'#81888c')
            for x in range((y%3)*4,32,16):
                c.rect(x,y+1,1,5,'#4d5761')
        c.rect(0,13,32,2,'#b49359');c.rect(0,15,32,1,INK)
        for x in range(0,32,8):
            c.poly([(x,13),(x+2,13),(x,14),(x-2,14)],'#494651')
    else:
        jamb='#74594e'
        c.rect(0,0,32,16,'#887259' if world=='spawn' else '#4d6764')
        c.rect(0,1,32,1,'#b69671' if world=='spawn' else '#73918a')
        c.rect(2,3,12,8,'#745e50' if world=='spawn' else '#3e5555')
        c.rect(18,3,12,8,'#745e50' if world=='spawn' else '#3e5555')
        c.rect(0,12,32,2,'#987154');c.rect(0,14,32,2,'#4d413c')
    # Transparent lane through the middle; only raised jambs on the left and right.
    for x in (0,36):
        d.rect(x,0,4,15,jamb,INK);d.rect(x+1,1,1,12,'#b7b1a1')
        d.rect(x,13,4,2,'#585563')
    return c,d


def stockroom():
    def boxes(c,f):
        shadow(c,1,22,32,7)
        shipbox(c,2,16,17,9)
        shipbox(c,14,12,15,10)
        shipbox(c,5,5,16,10,3,True)
    def kicks(c,f):
        shadow(c,0,15,28,5)
        c.box(1,13,22,4,3,'#fd9b78','#bf5349','#854049')
        c.rect(2,13,20,1,'#efb197');c.rect(16,15,5,2,PAPER)
        c.poly([(5,5),(8,4),(11,7),(13,5),(15,6),(16,8),(21,9),(23,11),(21,12),(4,12),(3,10)],'#e6d8b8',INK)
        c.line([(4,10),(8,11),(20,11)],'#ada693')
        c.line([(8,7),(11,9),(17,7)],'#518182')
        c.rect(5,7,2,3,'#c18b67')
    def pool(c,f):
        shadow(c,0,29,51,8)
        c.box(1,8,44,25,5,'#eee2bf','#ccb492','#967b68')
        c.rect(3,10,39,20,'#dfd3b2','#a18d79')
        c.rect(4,11,37,4,'#4a7092')
        c.rect(6,12,11,1,'#ebdfbd')
        c.oval(7,17,31,12,'#568a9b','#3d5e6f')
        c.rect(7,21,31,4,'#759dae')
        c.oval(7,16,31,9,'#c6d9cc','#48798f')
        c.oval(10,18,25,5,'#75b5bd')
        for x in [9,15,24,33,36]: c.rect(x,22,1,6,'#c7d7c7')
        c.rect(29,29,10,2,PAPER)
        for x in [30,32,33,36]: c.rect(x,29,1,2,INK)
        c.rect(20,4,5,3,'#c79b6d')
    def trolley(c,f):
        shadow(c,2,31,31,7)
        c.line([(5,31),(7,8),(10,3),(13,3)],INK,3)
        c.line([(5,30),(8,8),(11,4)],'#809092')
        shipbox(c,9,20,16,11)
        shipbox(c,10,11,12,8,3,True)
        c.line([(5,32),(28,32),(31,29)],'#c99055',2)
        for x in (5,24):
            c.oval(x,30,6,6,INK);c.rect(x+2,32,2,2,STEEL)
    def printer(c,f):
        shadow(c,1,17,24,7)
        c.box(2,8,17,12,4,'#d7d5b9','#879399','#5a6b77')
        c.poly([(2,9),(5,5),(7,3),(18,3),(21,5),(18,9)],'#bbc4b9',INK)
        c.rect(3,11,14,2,INK)
        c.rect(6,13,9,3+f,PAPER)
        c.rect(7,14,6,1,'#6c7480')
        c.rect(14,8,2,1,'#d7e8a1' if f<2 else '#669381')
    def rolls(c,f):
        shadow(c,1,15,25,5)
        for x,y in [(2,8),(10,11),(6,5)]:
            c.poly([(x,y),(x+9,y-4),(x+13,y-3),(x+14,y+2),(x+5,y+8),(x,y+6)],'#e4dbc1',INK)
            c.oval(x-1,y,8,9,'#bcb49e',INK)
            c.oval(x+1,y+2,4,5,'#7a6556',INK)
    def rack(c,f):
        shadow(c,2,30,42,6)
        c.line([(3,32),(3,5),(8,2),(43,2),(43,29)],INK,3)
        c.line([(3,30),(3,5),(8,3),(42,3)],'#9ea5a1')
        for x,col,hi in [(7,'#7f5369','#bb8390'),(15,'#577681','#9fb9b1'),(23,'#ac584b','#dc9071'),(31,'#4c5468','#8792a3')]:
            c.line([(x+3,3),(x+3,6),(x,8)],'#d5bda1')
            c.poly([(x,8),(x+2,7),(x+4,8),(x+6,7),(x+9,9),(x+10,13),(x+8,15),(x+7,14),(x+7,24),(x,24),(x,14),(x-2,15),(x-3,12)],col,INK)
            c.line([(x+1,10),(x+2,12),(x+3,12)],hi)
            c.rect(x+2,22,4,1,hi)
        for x in [2,41]:c.oval(x,29,5,6,INK);c.rect(x+1,30,2,2,STEEL)
    def binders(c,f):
        shadow(c,2,12,24,6)
        for i in range(3):
            x,y=2+i,12-i*3
            c.box(x,y,17,2,4,'#517993' if i==2 else '#997153', '#e4d8b8','#426476')
        for x,col in [(9,'#dd9d52'),(15,'#9cbec0')]:
            c.poly([(x,5),(x+2,3),(x+6,3),(x+4,5)],col)
        c.rect(4,7,2,2,'#e3c98f')
    for id,w,h,p,n in [('stock-crates',34,30,boxes,1),('shoebox',28,21,kicks,1),('label-printer',26,25,printer,4),('mailer-rolls',27,21,rolls,1),('card-binders',28,20,binders,1)]:
        save_sprite('stockroom',id,w,h,p,n)
    for id,w,h,p in [('pool-box',53,38,pool),('hand-truck',34,39,trolley),('garment-rack',47,37,rack)]:
        save_sprite('stockroom',id,w,h,p,group='large')

def wheel(c,x,y,size=10):
    c.oval(x,y,size,size+1,'#2a2934',INK)
    c.oval(x+2,y+2,size-4,size-3,'#a2a4a1','#555967')
    if size>7:
        c.line([(x+3,y+4),(x+size-4,y+size-4)],'#d2cfc0')
        c.line([(x+size-4,y+4),(x+3,y+size-4)],'#70767c')
    c.rect(x+size//2-1,y+size//2,2,2,'#565969')


def bmw(model):
    # Nose is seen from its left front corner: hood, kidney grille, lamps, two doors and wheels.
    def paint(c,f):
        palettes={'e30':('#c2c5b9','#8997a3','#6c7887','#edebd6'),
                  'e28':('#7993a1','#526e80','#3f5364','#a7b5b2'),
                  'e36':('#c26759','#984844','#753b41','#e99b77')}
        top,side,nose,trim=palettes[model]
        roofx={'e28':35,'e36':31,'e30':33}[model]
        roofend={'e28':57,'e36':51,'e30':54}[model]
        nosey={'e28':20,'e36':23,'e30':21}[model]
        tail={'e28':77,'e36':73,'e30':74}[model]
        shadow(c,3,26,tail-1,11)
        c.poly([(2,nosey),(8,nosey-4),(22,15),(roofx-2,6),(roofx+2,5),(roofend,5),(roofend+4,7),(63,13),(tail-4,14),(tail,16),(tail,25),(68,28),(18,33),(3,30)],side,INK)
        c.poly([(22,15),(roofx-2,7),(roofx+2,6),(roofend-1,6),(roofend+2,8),(roofx+3,9),(28,17)],top)
        c.poly([(21,16),(roofx-2,8),(roofx+2,8),(27,17)],'#67848e',INK)
        c.line([(24,15),(roofx-2,9)],'#b3c7c4')
        c.poly([(29,17),(roofx+4,9),(roofend+2,8),(62,14),(60,16)],'#334654',INK)
        c.poly([(32,15),(roofx+5,10),(roofx+10,10),(roofx+8,15)],'#80999b')
        c.poly([(roofx+12,10),(roofend+1,9),(58,13),(roofx+11,14)],'#667e86')
        c.line([(roofx+9,9),(roofx+8,16)],INK)
        c.poly([(3,nosey),(9,nosey-3),(22,16),(28,17),(18,22)],top,INK)
        c.line([(7,nosey-1),(20,17)],trim)
        c.poly([(3,nosey),(18,22),(19,29),(4,28)],nose,INK)
        c.line([(20,20),(61,16),(tail-3,17)],trim)
        c.line([(20,26),(67,20),(tail-1,20)],'#443e48')
        c.line([(22,30),(62,25)],side)
        for cx in ([37,51] if model=='e28' else [46]):
            c.line([(cx,17),(cx,23),(cx-2,26)],nose)
            c.rect(cx-3,18,3,1,INK)
        c.rect(28,16,4,2,side,INK)
        wheel(c,16,25,10);wheel(c,60,20,9)
        c.rect(4,nosey+2,13,4,INK)
        lamp='#fbc86d' if f==3 else '#e7dfb8'
        if model=='e36':
            c.rect(4,nosey+2,4,2,'#dcdccb'); c.rect(14,nosey+2,3,2,lamp)
        else:
            for x in [4,7,13,16]:c.rect(x,nosey+2,2,2,lamp if x==16 else '#d7ddc8')
        c.rect(10,nosey+2,1,2,'#9ba8ab');c.rect(12,nosey+2,1,2,'#9ba8ab')
        c.rect(5,28,12,2,INK);c.rect(8,28,5,1,PAPER)
        c.rect(tail-3,17,3,2,'#e99370' if f==3 else '#994e4b')
        if model=='e28': c.rect(39,11,5,3,PAPER);c.rect(40,12,3,1,'#b05b51')
    return paint


def bug(c,f):
    shadow(c,2,28,67,10)
    c.poly([(1,24),(3,20),(7,17),(17,14),(21,10),(25,7),(31,4),(39,3),(46,4),(50,6),(55,11),(59,13),(64,17),(66,22),(65,27),(59,30),(15,34),(4,31)],'#b8683c',INK)
    c.poly([(8,18),(17,15),(21,11),(25,8),(31,5),(38,4),(44,5),(47,7),(35,8),(26,14),(23,18),(16,19),(9,20)],'#f4b26c')
    c.poly([(19,15),(24,10),(29,7),(31,7),(29,10),(25,15),(22,17)],'#70919b',INK)
    c.line([(22,14),(26,10)],'#d1d9c2')
    c.poly([(29,16),(34,9),(39,7),(44,7),(49,10),(52,14),(51,16),(30,18)],'#485f6e',INK)
    c.poly([(32,16),(35,11),(39,9),(41,9),(41,15)],'#97b3b3')
    c.poly([(43,9),(46,10),(49,14),(43,15)],'#7598a1')
    c.line([(42,8),(42,16)],INK)
    c.line([(30,19),(31,25),(33,27),(46,25),(48,22),(49,17)],'#895338')
    c.rect(44,18,3,1,INK)
    c.poly([(3,26),(4,22),(9,19),(17,18),(20,20),(19,24),(13,28),(7,29)],'#e89c5b',INK)
    c.poly([(14,30),(15,26),(19,22),(23,21),(27,22),(29,26),(28,29),(26,30)],'#d98548',INK)
    c.oval(15,22,6,7,'#eabb82',INK)
    c.oval(3,21,5,6,'#e3d7bc',INK)
    wheel(c,17,27,10)
    c.poly([(50,27),(50,22),(54,19),(59,18),(63,20),(65,22),(64,25)],'#dc8c4c',INK)
    wheel(c,53,23,10)
    c.line([(27,29),(49,26)],INK,2);c.line([(29,28),(48,26)],'#b8b3aa')
    c.line([(2,28),(7,30),(16,30)],INK,3);c.line([(2,27),(8,29),(15,29)],'#c9cdbe')
    c.rect(8,29,4,2,PAPER);c.rect(63,21,2,2,'#ffca77' if f==2 else '#994845')


def driveway():
    def wheels(c,f):
        shadow(c,1,17,24,7)
        for y in [11,5]:
            c.oval(1,y+2,17,9,'#373b43',INK)
            c.oval(1,y,17,8,'#5a6167',INK)
            c.oval(6,y+2,7,4,'#282e35')
            for x in [4,8,13]: c.rect(x,y+7,1,2,'#697178')
        c.oval(14,7,8,14,'#3b4147',INK); c.oval(16,10,4,7,'#9da9a6','#596267')
    def jack(c,f):
        shadow(c,1,16,27,7)
        c.line([(5,17),(3,3)],INK,3);c.line([(5,16),(3,3)],'#a9b1a8')
        c.rect(2,1,3,6,'#454c55')
        c.poly([(2,17),(9,14),(17,12),(19,8),(22,7),(24,10),(22,15),(14,20),(6,21)],'#bd6550',INK)
        c.line([(8,17),(16,14),(20,10)],'#e29964')
        c.rect(19,6,6,3,'#54636c',INK)
        for x in (4,18):c.oval(x,17,5,5,INK);c.rect(x+2,19,1,1,'#959b96')
    def pan(c,f):
        shadow(c,1,12,24,5)
        c.oval(2,6,19,9,'#495b5e',INK);c.oval(3,5,17,7,'#657777',INK)
        c.oval(5,6,13,4,'#343945');c.rect(7,7,4,1,'#6b6d67')
        c.poly([(18,7),(21,5),(23,6),(23,8),(19,10)],'#8b9a8d',INK)
        c.rect(11,[2,4,7,1][f],1,2,'#30313a')
    def cone(c,f):
        shadow(c,1,17,18,5)
        c.poly([(1,17),(6,15),(16,15),(18,18),(14,20),(2,20)],'#a35e43',INK)
        c.poly([(5,16),(8,3),(10,2),(12,5),(15,16),(12,18),(7,18)],'#e68f59',INK)
        c.poly([(7,10),(13,10),(13,12),(7,13)],'#dfdbbd')
        c.rect(8,6,1,3,'#ffc383')
    def toolbox(c,f):
        shadow(c,1,15,24,5)
        c.box(2,8,18,9,3,'#d79670','#a95649','#814848')
        c.rect(7,2,8,4,INK);c.rect(9,3,4,2,'#8c9691')
        c.rect(3,10,16,2,'#753d3b')
        for x in (5,15):c.rect(x,9,2,4,'#d6c69d')
    def bucket(c,f):
        shadow(c,1,17,18,4)
        c.poly([(3,9),(17,9),(15,18),(7,19),(4,16)],TEAL,INK)
        c.oval(2,6,16,7,'#a0b4a7',INK); c.oval(4,8,12,3,'#4a716f')
        c.line([(3,11),(2,5),(5,1),(12,1),(16,7)],'#7c8a8c')
        c.rect(7,7,6,3,'#e6b764',INK)
    for id,w,h,p,n in [('spare-wheels',26,24,wheels,1),('floor-jack',28,24,jack,1),('drip-pan',26,18,pan,4),('traffic-cone',20,23,cone,1),('toolbox',26,21,toolbox,1),('wash-bucket',21,22,bucket,1)]:
        save_sprite('driveway',id,w,h,p,n)
    for model in ('e28','e30','e36'):
        save_sprite('driveway','bmw-'+model,80,39,bmw(model),4,2,'large')
    save_sprite('driveway','vw-bug-1974-orange',69,39,bug,4,2,'large')

def planter(c,x,y,w,stone=False):
    top,body,shade=('#c4bbae','#aaa295','#837e7a') if stone else ('#dea47e','#b97959','#925c49')
    c.poly([(x+1,y),(x+w,y),(x+w-3,y+10),(x+w//2,y+12),(x+4,y+10)],body,INK)
    c.poly([(x+w-5,y+1),(x+w-1,y+1),(x+w-4,y+9),(x+w//2,y+11),(x+w//2,y+9)],shade)
    c.oval(x,y-3,w+1,7,top,INK)
    c.oval(x+2,y-1,w-3,3,'#524c45')


def leaves(c,x,y,palette,sway=0):
    """Strands of separate pointed leaves, with filled silhouettes and a lit centre vein."""
    deep,base,hi=palette
    for dx,dy,k in [(-9,-13,3),(9,-16,3),(-5,-24,3),(5,-27,3),(-12,-6,3),(13,-9,3),(1,-18,3),(-7,-6,2),(7,-5,2)]:
        end=(x+dx+sway,y+dy)
        mid=(x+dx//2,y+dy//2-3)
        c.line([(x,y),mid],deep,2)
        c.poly([(mid[0]-2,mid[1]+2),(mid[0]-k,mid[1]-4),end,(mid[0]+3,mid[1]-2),(mid[0]+2,mid[1]+1)],base,deep)
        c.line([(mid[0],mid[1]),(end[0],end[1]+1)],hi)
def plant(c,f):
    shadow(c,3,39,26,6)
    planter(c,9,30,14)
    leaves(c,16,31,('#334844','#557d66','#98ac7a'),int(f==2))


def person(c,x,y,f,kind='reader',skin='#c99475',coat='#626f84',hair='#453e40'):
    """Small NPCs share the Slade sprite's scale cues: side parted hair, cuff, sole and eye."""
    hi='#d4d4b9'
    c.poly([(x+4,y+28),(x+14,y+27),(x+13,y+37),(x+11,y+43),(x+8,y+43),(x+8,y+34),(x+6,y+42),(x+2,y+42)],'#494755',INK)
    c.rect(x+1,y+41,6,3,INK); c.rect(x+9,y+42,6,3,INK)
    c.rect(x+1,y+43,5,1,'#b9aca0');c.rect(x+11,y+44,4,1,'#b9aca0')
    c.poly([(x+4,y+14),(x+11,y+13),(x+15,y+15),(x+17,y+24),(x+15,y+26),(x+13,y+25),(x+14,y+30),(x+3,y+30),(x+2,y+22),(x,y+23),(x,y+19)],coat,INK)
    c.line([(x+4,y+16),(x+3,y+23)],'#a29ea0')
    c.rect(x+6,y+11,5,5,skin,INK)
    c.poly([(x+2,y+3),(x+5,y+1),(x+11,y+1),(x+14,y+4),(x+13,y+9),(x+11,y+13),(x+7,y+14),(x+4,y+12),(x+2,y+8)],skin,INK)
    c.poly([(x+2,y+2),(x+5,y),(x+10,y),(x+13,y+2),(x+14,y+4),(x+10,y+5),(x+8,y+4),(x+5,y+7),(x+4,y+10),(x+2,y+9),(x+1,y+6)],hair,INK)
    c.rect(x+9,y+7,1,1,INK);c.rect(x+13,y+7,1,1,INK)
    c.rect(x+10,y+11,2,1,'#925e52')
    lift=1 if f==2 else 0
    if kind=='reader':
        c.poly([(x+7,y+19),(x+11,y+20),(x+16,y+18),(x+19,y+18),(x+17,y+24),(x+12,y+26),(x+7,y+24)],hi,INK)
        c.line([(x+11,y+21),(x+12,y+24)],'#8c8b80')
        c.rect(x+5,y+22,4,3,skin,INK);c.rect(x+16,y+21-lift,3,3,skin,INK)
    elif kind=='camera':
        c.line([(x+3,y+18),(x+7,y+21-lift),(x+11,y+16-lift)],skin,3)
        c.rect(x+8,y+12-lift,9,5,'#353d48',INK);c.oval(x+13,y+13-lift,4,4,'#899f9b',INK)
        c.rect(x+9,y+13-lift,2,1,'#fff0b7' if f==2 else '#9ea7a0')
    else:
        c.rect(x+3,y+24,4,4,skin,INK)
        c.line([(x+14,y+19),(x+18,y+23-lift),(x+19,y+21-lift)],skin,3)


def bench(c,f):
    shadow(c,0,22,42,8)
    for x in (4,33):
        c.rect(x,9,3,17,'#52625e',INK);c.line([(x,24),(x-2,27)],INK,2)
    c.box(3,7,32,3,3,'#dea779','#a16e51','#715346')
    c.box(3,12,32,3,3,'#d09e76','#aa7756','#705249')
    c.box(1,18,34,3,5,'#dca879','#9c6d54','#765145')
    for x in (4,32): c.rect(x,8,1,1,'#e6ceaa');c.rect(x,13,1,1,'#dfc4a3')


def banner(fabric,trim):
    def paint(c,f):
        shadow(c,0,48,17,5)
        c.rect(5,7,3,42,'#657277',INK); c.rect(6,9,1,35,'#a7b0a3')
        c.poly([(3,47),(9,47),(11,50),(1,50)],'#677376',INK)
        c.rect(2,4,9,3,'#52615e',INK)
        c.poly([(2,3),(5,0),(8,0),(11,3),(9,7),(4,7)],'#f4d99c',INK)
        c.rect(8,11,15,2,INK)
        n=[0,1,1,0][f]
        c.poly([(10,13),(22,13),(22+n,29),(19+n,28),(16+n,32),(12,29),(10,29)],fabric,INK)
        c.line([(12,15),(20,15)],trim)
        c.line([(12,26),(16+n,29),(20+n,26)],trim)
        c.poly([(14,19),(16,17),(18,19),(16,22)],trim)
    return paint


def bike(c,f):
    shadow(c,0,18,39,7)
    for x in [1,24]:
        c.oval(x,10,13,13,'#b4b3a3',INK)
        c.oval(x+2,12,9,9,'#555f62',INK)
        c.line([(x+2,16),(x+10,16)],'#aab5a9');c.line([(x+6,13),(x+6,20)],'#aab5a9')
    c.line([(7,16),(13,9),(19,17),(7,16),(21,9),(28,7),(30,16)],'#282f38',3)
    c.line([(7,16),(13,9),(19,17),(7,16),(21,9),(28,7),(30,16)],'#ba6957')
    c.line([(13,8),(12,5),(9,5)],INK,2);c.line([(28,8),(26,3),(29,2)],INK,2)
    c.rect(8,4,7,2,'#725a4b');c.rect(18,17,4,2,STEEL)


def backpack(c,f):
    shadow(c,0,20,20,5)
    c.oval(6,1,8,7,'#48565f',INK)
    c.poly([(4,6),(7,4),(12,4),(16,6),(18,12),(17,21),(14,23),(3,22),(1,19),(2,10)],'#587781',INK)
    c.line([(4,8),(7,6),(13,6),(15,8)],'#9cae9b')
    c.rect(4,14,10,6,'#789198',INK)
    c.rect(6,15,6,1,PAPER); c.rect(11,16,1,2,'#abac91')
    c.rect(15,9,2,7,'#405b61')


def ficus(c,f):
    shadow(c,2,42,35,6)
    planter(c,10,33,17,True)
    c.line([(18,33),(17,16),(10,10)],'#5b5145',3)
    c.line([(18,27),(24,21),(26,12)],'#665947',2)
    for x,y,w,h in [(1,10,15,12),(3,5,15,14),(14,2,14,15),(21,8,14,12),(12,12,18,14),(4,17,14,10),(23,17,12,8)]:
        c.oval(x,y,w,h,'#476957','#374a43');c.oval(x+1,y+1,w-4,h-4,'#66866a')
        c.rect(x+3,y+2,4,2,'#94a781')
    c.rect(18,25,2,6,'#97816a')


def palm(c,f):
    shadow(c,2,48,35,7)
    c.oval(7,46,26,8,'#a79c86','#6a675b')
    c.oval(10,47,20,4,'#6f705d')
    c.poly([(17,49),(18,35),(19,18),(23,15),(22,32),(22,48)],'#987e5e',INK)
    for y in range(21,48,4): c.line([(18,y+2),(21,y)],'#6f5c4d')
    for dx,dy in [(-18,-1),(-15,-9),(-8,-14),(4,-15),(14,-12),(19,-5),(18,3),(-15,8),(-4,10),(9,8)]:
        end=(21+dx,16+dy)
        c.poly([(20,17),(20+dx//2,13+dy//2),end,(21+dx//2,17+dy//2),(21,19)],'#5d7d62','#405b4f')
        c.line([(21,16),(21+dx//2,14+dy//2),end],'#8ba777')
        for k in (0.5,0.75):
            x,y=int(21+dx*k),int(14+dy*k)
            c.line([(x,y),(x-1 if dx<0 else x+1,y+3)],'#58775b')


def campus():
    def chair(c,f):
        shadow(c,1,21,20,6)
        c.poly([(3,5),(15,5),(17,13),(6,13)],'#bc9a74',INK)
        c.line([(4,7),(14,7)],'#e0c69b');c.line([(5,9),(15,9)],'#896d5b')
        c.poly([(3,16),(7,13),(18,13),(15,17),(3,18)],'#cba277',INK)
        for x in (4,15):c.line([(x,18),(x+2,24)],INK,2);c.line([(x+1,14),(x-2,23)],'#697570',2)
    def graduate(c,f):
        shadow(c,0,43,27,8)
        person(c,2,4,f,'camera',coat='#784758')
        c.poly([(1,7),(11,2),(22,5),(12,10)],'#7f4352',INK)
        c.line([(18,6),(21,8),(21,13)],GOLD);c.rect(20,13,3,3,GOLD)
    def statue(c,f):
        shadow(c,1,38,63,8)
        c.box(4,36,51,7,6,'#c8be9f','#a69d8b','#7c7c73')
        c.rect(20,37,16,4,'#88745a',INK);c.rect(23,38,10,1,'#d4bd88')
        # The Bruin is on all fours, long muzzle to the left, massive shoulders and small round ears.
        c.poly([(4,21),(8,17),(12,13),(13,9),(15,8),(18,10),(22,6),(28,6),(33,9),(42,10),(48,12),(52,16),(55,22),(54,27),(55,31),(52,32),(48,29),(46,25),(41,24),(39,30),(40,32),(35,34),(32,32),(33,25),(26,25),(23,31),(24,33),(18,34),(16,32),(17,24),(14,21),(10,24),(5,24)],'#7a6950',INK)
        c.poly([(7,20),(11,16),(17,14),(21,10),(27,8),(31,10),(28,14),(24,16),(20,20),(18,17),(13,17),(9,21)],'#b1996b')
        c.poly([(30,11),(40,12),(47,14),(51,18),(53,22),(49,20),(44,17),(36,17),(31,19),(27,18)],'#98825a')
        c.poly([(21,23),(25,19),(31,18),(38,18),(39,20),(34,24),(26,24),(22,30),(20,30)],'#635d4c')
        c.line([(14,15),(15,14),(18,15)],'#c1ab7c');c.rect(14,16,2,1,INK)
        c.oval(17,9,5,5,'#8a7656',INK);c.rect(18,10,2,1,'#bba27a')
        c.rect(4,20,4,2,INK);c.line([(8,23),(13,20)],'#4b463d')
        c.line([(47,20),(45,23),(48,29)],'#504e43')
        c.line([(17,33),(23,32)],'#a9986e')
    def bookswap(c,f):
        shadow(c,1,29,33,7)
        c.rect(15,22,5,10,'#7e6b55',INK)
        c.box(4,10,20,16,4,'#ccaa79','#9b7861','#746656')
        c.poly([(1,10),(15,1),(31,7),(26,11),(15,5),(5,12)],'#a66759',INK)
        c.rect(7,12,14,11,'#4b525b',INK)
        for x,h,col in [(8,7,'#dba66e'),(10,9,'#79999a'),(13,8,'#c6bda1'),(16,6,'#a37777'),(18,8,'#e6cc96')]:
            c.rect(x,22-h,2,h,col);c.rect(x,22-h+2,2,1,PAPER)
    def finch(c,f):
        shadow(c,1,9,17,5)
        c.line([(8,8),(7,11),(5,11)],INK);c.line([(11,8),(12,11)],INK)
        c.poly([(1,5),(6,6),(8,3),(11,2),(14,3),(15,5),(17,6),(14,7),(13,9),(8,10),(5,8)],'#a69475',INK)
        c.poly([(4,6),(10,5),(9,8),(6,8)],'#7a7467');c.rect(12,4,1,1,INK)
        if f==2: c.rect(14,6,2,1,GOLD)
    def register(world,props):
        for id,w,h,p,n in props:save_sprite(world,id,w,h,p,n,2)
    register('highschool',[('folding-chair',20,28,chair,1),('graduate',27,52,graduate,4),('burgundy-banner',25,55,banner('#864350','#e6c081'),4)])
    register('mtsac',[('swap-library',36,37,bookswap,1),('campus-finch',19,15,finch,4),('bookbag',21,27,backpack,1),('campus-palm',42,56,palm,1)])
    register('ucla',[('blue-banner',25,55,banner('#406d91','#edbc65'),4),('campus-bike',40,26,bike,1),('plaza-bench',44,31,bench,1),('plaza-ficus',38,50,ficus,1)])
    save_sprite('ucla','bruin-statue',66,47,statue,group='large')
    def student(c,f):
        shadow(c,1,43,25,7)
        person(c,4,2,f,'reader',skin='#af7559',coat='#6b8992',hair='#373137')
    save_sprite('mtsac','reading-student',27,52,student,4,2)

def task_chair(c,f):
    shadow(c,0,29,26,7)
    c.line([(12,21),(12,30),(4,32)],INK,3);c.line([(12,30),(22,32)],INK,2)
    for x in (2,12,21):c.oval(x,31,4,4,INK)
    c.poly([(4,5),(7,3),(18,3),(21,5),(21,14),(18,17),(8,18),(5,16)],'#59727b',INK)
    c.line([(6,6),(8,5),(17,5)],'#98aaa3');c.rect(8,13,9,2,'#4c6369')
    c.poly([(5,20),(8,17),(19,16),(23,19),(20,23),(6,24),(4,22)],'#627e84',INK)
    c.line([(6,19),(10,18),(18,18)],'#9caea4')
    c.line([(2,16),(2,19),(5,22)],INK,2); c.line([(21,15),(23,15),(23,19)],INK,2)


def cooler(c,f):
    shadow(c,1,32,22,6)
    c.box(4,17,13,16,3,'#e1ded0','#bbc5be','#829298')
    c.rect(6,21,9,7,'#6d8088',INK)
    c.rect(7,21,2,2,'#be776a');c.rect(12,21,2,2,'#769eaf')
    c.rect(9,26,4,2,PAPER)
    c.poly([(7,3),(10,1),(15,1),(18,3),(18,10),(16,13),(15,16),(9,16),(8,13),(6,11),(6,5)],'#8cb4bd',INK)
    c.line([(8,4),(10,3),(13,3)],'#d1ded2')
    for y in (6,10):c.rect(8,y,8,1,'#69959e')
    c.rect(13,[11,9,7,4][f],2,1,'#d2dfd3')


def filebox(c,f):
    shadow(c,1,16,29,7)
    c.box(2,10,20,10,4,'#ccb8a1','#a48e80','#746b6b')
    c.rect(3,9,18,2,'#efe2ca')
    for x,h,col in [(4,7,'#bd9b6b'),(7,8,'#e0c28a'),(10,10,'#d3b680'),(14,7,'#b19b76'),(17,8,'#e2c98e')]:
        c.rect(x,10-h,3,h,col,INK);c.rect(x+1,11-h,2,1,col)
    c.rect(8,12,8,4,'#e8ddc4',INK);c.rect(10,14,4,1,'#927f72')


def briefcase(c,f):
    shadow(c,0,15,26,6)
    c.rect(8,1,10,6,'#654e44',INK); c.rect(10,3,6,3,'#a09685')
    c.box(1,8,20,10,3,'#b38c67','#846148','#654c43')
    c.line([(2,10),(7,13),(16,13),(20,11)],'#543f38')
    c.rect(9,11,4,4,GOLD,INK)


def board(c,f):
    shadow(c,0,29,32,7)
    for x in [4,23]: c.line([(x,17),(x,32)],INK,2); c.rect(x-2,32,6,2,STEEL)
    c.box(1,4,26,20,3,'#cacdc1','#e1ddca','#798581')
    c.rect(3,6,22,15,'#dddccb')
    c.line([(5,9),(5,18),(17,18)],'#75858b')
    c.line([(6,16),(9,14),(12,15),(16,11)],'#a45d57')
    c.line([(8,10),(17,16)],TEAL);c.rect(19,8,4,1,'#88939a');c.rect(19,11,3,1,'#a29885')
    c.rect(7,23,10,1,'#685c61')


def clock(c,f):
    shadow(c,1,15,18,5)
    c.oval(2,1,16,16,'#68645e',INK)
    c.oval(4,3,12,12,'#e7dbc1','#9a8b75')
    c.rect(9,4,1,2,INK);c.rect(14,8,1,1,INK);c.rect(5,8,1,1,INK);c.rect(9,13,1,1,INK)
    c.line([(9,9),(8,6)],'#61575a');c.line([(9,9),[(13,7),(13,8),(13,10),(12,11)][f]],'#a76851')


def workspaces():
    def coffee(c,f):
        shadow(c,1,30,59,9)
        c.box(1,18,51,16,5,'#ccac83','#9b7659','#6f594d')
        c.rect(2,20,48,2,'#856550')
        for x in [3,27]:
            c.rect(x,23,22,9,'#846452','#6e544a')
            c.rect(x+2,24,18,7,'#977155');c.rect(x+8,24,6,1,'#e3c899')
        c.rect(3,34,4,2,INK);c.rect(46,34,4,2,INK)
        # Espresso machine with a group head, the portafilter and a striped demitasse.
        c.box(5,7,17,10,3,'#dad4bb','#738184','#4d5c66')
        c.rect(7,10,12,6,'#424b52',INK);c.rect(9,8,6,2,'#dfc695');c.rect(15,8,5,1,'#655660')
        c.rect(10,12,6,4,PAPER,INK);c.rect(11,14,4,1,'#a86c5b')
        c.oval(21,6,5,4,'#bdada0',INK)
        for x in [33,38,44]:c.oval(x,14,6,4,'#a98f73',INK);c.rect(x,11,4,5,PAPER,INK)
        c.line([(12,6),(12+int(f==2),4),(10+f%2,2)],'#c2c0af')
    def meeting(c,f):
        shadow(c,0,35,65,9)
        c.box(1,8,56,31,5,'#d3d0b8','#576e77','#455963')
        c.rect(4,11,50,23,'#8bacae',INK)
        # Buildings outside are drawn in three short silhouettes behind the tinted partition.
        for x,h in [(5,10),(11,13),(17,7),(23,10),(28,15),(34,12),(39,8),(45,16),(50,10)]:
            c.rect(x,30-h,4,h,'#718f96');c.rect(x+1,31-h,1,2,'#acc0b4')
        c.rect(4,30,50,4,'#657c80')
        for x in (7,27,48):c.rect(x,10,2,25,'#b8c6bb')
        c.line([(11,20),(18,13)],'#adc1bb');c.line([(36,17),(40,13)],'#b4c9c1')
        c.poly([(10,28),(18,25),(42,25),(47,28),(40,31),(11,31)],'#c4aa85',INK)
        for x in [13,37]: c.rect(x,31,2,5,INK)
        c.rect(22,19,9,7,'#92a8a8',INK);c.rect(23,20,6,4,'#496c79')
        c.rect(24,21,1+f,1,'#c3d0b2')
    def copier(c,f):
        shadow(c,1,25,31,7)
        c.box(3,14,20,14,5,'#cacec0','#9ba9a7','#6d7e83')
        c.rect(5,15,15,4,'#505e69',INK);c.rect(6,17,10,2+f,PAPER)
        c.rect(5,23,15,2,'#73858a');c.rect(10,23,6,1,'#b8c2b6')
        c.box(3,6,19,6,4,'#d6d5c4','#b8c1b8','#7f8e90')
        c.rect(5,6,14,1,'#606f74')
        c.rect(20,9,4,3,INK);c.rect(21,10,2,1,'#95c7a1')
    for id,w,h,p,n in [('signing-chair',27,37,task_chair,1),('document-files',31,24,filebox,1),('briefcase',28,22,briefcase,1),('floor-plant',32,47,plant,4),('flipchart',34,37,board,1),('desk-clock',21,22,clock,4)]:
        save_sprite('conference',id,w,h,p,n,2)
    save_sprite('conference','credenza',61,40,coffee,4,3,'large')
    save_sprite('office','meeting-room',66,46,meeting,4,2,'large')
    save_sprite('office','water-cooler',25,40,cooler,4,2)
    save_sprite('office','copier',34,34,copier,4,3)
    def colleague(c,f):
        shadow(c,2,42,24,8)
        person(c,4,2,f,kind='reader',skin='#aa745a',coat='#797b87',hair='#464043')
    save_sprite('office','analyst',28,52,colleague,4,2)


def writing():
    def book(c,x,y,w,col):
        c.box(x,y,w,3,4,'#c6af87',col,'#8c8274')
        c.rect(x+2,y+1,w-3,1,'#e0ceb0')
        c.rect(x+2,y+2,3,1,col)
    def stack(c,f):
        shadow(c,0,18,29,6)
        for i,col in enumerate(['#8a624a','#72857c','#aa6b56','#567486']):
            book(c,1+i%2*2,15-i*4,20-i%2*2,col)
    def shelf(c,f):
        shadow(c,0,38,57,9)
        c.box(2,7,46,34,4,'#bd9368','#9a7355','#705647')
        for y in [8,24]:
            c.rect(5,y,40,13,'#604e46',INK)
            x=7
            for j,col in enumerate(['#a36759','#879d91','#c4a875','#70677d','#9ba9a9','#b08060','#bfa782','#6d8881']):
                h=8+(x+j+y)%4
                c.rect(x,y+12-h,3+j%2,h,col,INK)
                c.rect(x+1,y+13-h,2,2,col)
                c.rect(x+1,y+16-h,1+j%2,1,'#d6c299')
                x+=4+j%2
            c.rect(3,y+13,44,2,'#d1a67a')
        c.rect(4,42,4,2,INK);c.rect(43,42,4,2,INK)
    def lamp(c,f):
        shadow(c,0,37,24,7)
        c.oval(5,35,15,6,'#836e54',INK)
        c.rect(10,12,3,24,'#b79867',INK)
        c.poly([(4,4),(7,1),(16,1),(19,4),(23,13),(21,16),(3,16),(1,14)],'#dabc82',INK)
        c.poly([(8,3),(11,3),(9,13),(4,13)],'#f0d59a')
        c.poly([(15,3),(17,4),(20,13),(17,13)],'#ab895d')
        c.rect(4,14,16,1,'#f2dfa3');c.rect(15,17,1,4,'#ba9c6f')
    def record(c,f):
        shadow(c,0,19,32,6)
        c.box(1,14,24,7,5,'#bd9270','#96725a','#6d5c52')
        c.poly([(5,10),(4,2),(27,1),(30,8),(27,10)],'#b0b6a7',INK)
        c.oval(7,10,17,7,'#363c42',INK)
        c.oval(13,12,5,3,'#ba7c67')
        j=[0,2,4,2][f]; c.rect(10+j,12,2,1,'#6f7980')
        c.line([(25,10),(26,12),(22,15)],'#d8cbae')
        c.rect(5,17,10,2,'#695852');c.oval(19,16,4,4,'#c9c3a9',INK)
    def draft(c,f):
        shadow(c,1,13,26,5)
        c.poly([(1,12),(9,3),(24,4),(16,15),(3,15)],'#cdbfa5',INK)
        c.poly([(3,10),(9,1),(25,2),(17,13),(5,13)],PAPER,INK)
        for i in (0,2,4):c.rect(10-i//2,4+i,10-i,1,'#82878a')
        c.line([(12,8),(15,6),(17,6)],'#af6655')
    for id,w,h,p,n in [('book-stack',30,25,stack,1),('reading-lamp',25,46,lamp,1),('turntable',33,26,record,4),('edited-drafts',27,19,draft,1)]:
        save_sprite('desk',id,w,h,p,n,3)
    save_sprite('desk','bookshelf',58,48,shelf,group='large')

def shipping():
    def pallet(c,x,y,w):
        c.box(x,y,w,3,4,'#bda078','#977957','#786650')
        for dx in (2,w//2,w-3):
            c.rect(x+dx,y+2,3,3,'#775f48',INK)
        for k in range(x+3,x+w,6):
            c.line([(k,y-1),(k+2,y-3)],'#897357')
    def palletjack(c,f):
        shadow(c,0,27,43,7)
        pallet(c,12,24,24)
        c.line([(3,20),(6,19),(8,25),(12,28),(32,27)],INK,4)
        c.line([(4,20),(6,20),(8,25),(12,27),(32,26)],'#d89f58',2)
        c.oval(0,7,10,8,'#5f6c6c',INK);c.oval(2,9,6,4,'#b5b1a1',INK);c.line([(5,14),(5,20)],INK,2)
        shipbox(c,14,15,18,8)
        shipbox(c,17,9,12,5)
        c.rect(18,10,2,12,'#d6d7ba');c.rect(27,10,2,12,'#d6d7ba')
        c.oval(5,26,6,6,INK);c.rect(7,28,2,2,STEEL)
    def truck(c,f):
        shadow(c,0,34,86,9)
        # A tilt of the tail lift and a pallet moving with it form one complete lift cycle.
        y=[0,2,5,2][f]
        c.line([(62,30),(68,33+y),(79,34+y)],INK,3)
        c.line([(62,29),(68,32+y),(79,33+y)],'#93a4a1')
        c.poly([(0,25),(5,19),(9,12),(19,10),(26,11),(27,31),(21,34),(3,34),(0,31)],'#648e98',INK)
        c.poly([(4,23),(10,14),(18,13),(18,22)],'#506875',INK)
        c.poly([(6,21),(11,15),(15,15),(11,20)],'#b5cbc3')
        c.line([(0,26),(10,25),(19,22)],'#aac0b1')
        c.rect(1,27,3,2,PAPER);c.rect(20,18,3,2,'#92a8a1')
        c.box(24,6,38,23,5,'#ece6cf','#c6c8bb','#829399')
        c.rect(26,22,35,3,'#537e89');c.rect(26,26,35,1,'#cea776')
        for x in range(28,61,7):
            c.rect(x,9,1,12,'#afbaaf');c.rect(x,6,1,1,STEEL)
        c.rect(24,30,37,3,'#586269',INK)
        wheel(c,8,29,10);wheel(c,49,28,10)
        c.rect(61,27,2,3,'#fbc170' if f%2 else '#a95f4c')
        pallet(c,67,29+y,13)
        shipbox(c,69,21+y,10,7,2)
    def folded(c,f):
        shadow(c,2,15,29,7)
        for i in range(3):
            c.poly([(2+i,15-i*3),(11+i,9-i*3),(25+i,11-i*3),(22+i,13-i*3),(28+i,15-i*3),(19+i,19-i*3),(13+i,17-i*3),(8+i,19-i*3)],'#bd9973',INK)
        c.line([(13,7),(20,9)],'#e1bb87')
    def tape(c,f):
        shadow(c,0,12,22,5)
        c.poly([(3,6),(8,3),(14,4),(19,8),(18,11),(11,11),(8,15),(5,14),(6,10),(2,10)],'#a75d4b',INK)
        c.oval(3,1,10,10,'#d5b47d',INK);c.oval(6,4,4,4,PAPER,INK)
        c.line([(13,6),(18,8),(21,7)],'#9bacaa')
    def neighbor(c,f):
        shadow(c,0,33,36,7)
        person(c,7,0,f,kind='wave',skin='#b87f61',coat='#a07469')
        # Lean over the hedge and lift a hand from chest height to eye level.
        hand=[(25,15),(26,12),(24,9),(26,12)][f]
        c.line([(22,17),(26,19),hand], INK,4)
        c.line([(22,17),(26,19),hand], '#c99575',2)
        c.rect(hand[0]-1,hand[1]-1,3,3,'#d4a382')
        # A neighbour peers above a clipped hedge.
        c.poly([(0,24),(3,22),(5,22),(7,20),(14,21),(18,20),(23,21),(28,19),(34,21),(36,24),(35,36),(31,38),(3,37),(0,35)],'#55765e',INK)
        for x,y in [(3,24),(8,22),(15,23),(22,22),(29,22)]:
            c.line([(x,y+2),(x+2,y),(x+5,y)],'#8da279',2)
        c.rect(4,35,27,2,'#465f53')
    for id,w,h,p,n in [('flattened-cartons',34,23,folded,1),('tape-dispenser',24,18,tape,1),('neighbour',38,41,neighbor,4)]:
        save_sprite('townhouse',id,w,h,p,n,2)
    save_sprite('townhouse','pallet-jack',45,35,palletjack,group='large')
    save_sprite('townhouse','truck',87,45,truck,4,2,'large')


def rounded_panel(c,x,y,w,h,face,edge=INK):
    c.poly([(x+2,y),(x+w-3,y),(x+w-1,y+2),(x+w-1,y+h-3),(x+w-3,y+h-1),(x+2,y+h-1),(x,y+h-3),(x,y+2)],face,edge)


def digital():
    def lessons(c,f):
        shadow(c,4,32,45,5)
        for x,y,col in [(11,2,'#696989'),(7,5,'#68838e'),(2,8,'#b4c4bb')]:
            rounded_panel(c,x,y,38,24,col)
        c.rect(5,11,30,2,'#527986');c.rect(5,16,16,10,'#577085',INK)
        c.poly([(7,24),(10,19),(12,21),(15,17),(19,24)],'#c3bd9f')
        for i in range(3):c.rect(24,16+i*4,8-i,1,'#677588')
        c.rect(24,24,4+f,2,'#cb9264')
    def chat(c,f):
        shadow(c,2,23,25,4)
        rounded_panel(c,4,2,22,12,'#789cac')
        c.poly([(18,13),(24,13),(22,17)],'#789cac',INK)
        for i in range(3):c.rect(9+i*5,7-int(f==i),2,2,PAPER)
        rounded_panel(c,0,13,18,9,'#829788')
        c.poly([(2,21),(7,21),(2,25)],'#829788',INK)
        c.rect(4,16,10,1,'#d7d5ac');c.rect(4,19,7,1,'#c2ceb3')
    def pointer(c,f):
        shadow(c,3,18,16,4)
        c.poly([(3,2),(16,11),(11,12),(14,17),(11,19),(8,13),(4,16)],'#dcc79f',INK)
        c.line([(5,5),(5,11)],'#f6dfac')
    def webcam(c,f):
        shadow(c,1,18,23,5)
        c.rect(10,11,4,7,'#7b8e95',INK);c.rect(5,18,15,3,'#687786',INK)
        rounded_panel(c,1,3,22,11,'#738591')
        c.oval(8,4,10,9,'#4a6575',INK);c.oval(11,6,5,5,'#92abad',INK)
        c.rect(4,7,2,2,'#ee9677' if f==2 else '#8a696e')
    def note(c,f):
        shadow(c,1,17,19,4)
        c.poly([(2,1),(19,2),(18,15),(14,18),(1,16)],'#d8bb79',INK)
        c.poly([(15,13),(18,14),(14,17)],'#b88754',INK)
        c.line([(5,6),(15,7)],'#9a815b');c.line([(5,9),(11,9)],'#a28a6a')
    def attendee(c,f):
        rounded_panel(c,1,1,30,29,'#647988')
        c.rect(4,4,24,19,'#adc2b8',INK)
        c.oval(10,6,10,12,'#bf9072',INK)
        c.poly([(9,10),(10,6),(14,4),(18,5),(20,7),(18,9),(15,8),(12,11)],'#514349',INK)
        c.rect(15,11,1,1,INK)
        c.poly([(7,23),(9,18),(12,17),(16,19),(20,17),(24,20),(25,23)],'#77779b',INK)
        if f in (1,2):
            c.line([(21,21),(25,15),(24,11)],'#bc8a71',3)
        c.rect(7,26,3,1,'#bfd29b');c.rect(12,25,2,2,'#bfd29b');c.rect(16,25-int(f==1),2,2+int(f==1),'#bfd29b')
    for id,w,h,p,n in [('chat-bubbles',28,29,chat,4),('pixel-cursor',21,24,pointer,1),('session-webcam',26,24,webcam,4),('sticky-note',22,23,note,1),('student-tile',33,32,attendee,4)]:
        save_sprite('classroom',id,w,h,p,n,3)
    save_sprite('classroom','lesson-cards',52,38,lessons,4,2,'large')


def cloud(shape):
    # Silhouettes use hand-stepped cumulus banks with a common blue underside.
    def paint(c,f):
        configs=[
          [(1,13,13,8),(7,9,14,11),(12,3,17,17),(21,8,15,12),(29,12,14,9),(36,15,10,6)],
          [(0,13,12,7),(5,9,13,10),(14,7,14,13),(23,2,17,18),(33,8,14,12),(41,12,15,8)],
          [(0,10,11,8),(6,5,14,12),(14,2,15,15),(24,7,13,10),(33,11,10,7)],
        ]
        lobes=configs[shape]
        # Paint the outline once so adjoining lobes don't read as individual circles.
        mask=Canvas(*c.im.size)
        for x,y,w,h in lobes:mask.oval(x,y,w,h,'#abbfcb')
        for x,y,w,h in lobes:mask.oval(x+1,y+1,w-2,h-4,'#c6d1d0')
        for x,y,w,h in lobes[1:-1]:
            mask.line([(x+2,y+5),(x+4,y+3),(x+7,y+2)],'#e1dfd1')
        c.paste(mask)
        x,y,w,h=lobes[-2];c.rect(x+6,y+h-3,5,1,'#9aaebe')
    return paint


def summit():
    for i,(w,h) in enumerate([(48,24),(56,23),(45,20)]):
        save_sprite('summit','sky-cloud-'+str(i+1),w,h,cloud(i))
    def birds(c,f):
        for i,(x,y) in enumerate([(0,5),(13,0),(25,7)]):
            d=(f+i)%4
            wing=[-2,0,2,0][d]
            c.line([(x,y+3+wing),(x+2,y+3+wing),(x+5,y+5),(x+7,y+3),(x+10,y+3+wing)],'#485968')
            c.rect(x+4,y+5,3,1,'#667c88')
    save_sprite('summit','distant-birds',37,17,birds,4,3)


def workshop_details():
    def stock_worker(c,f):
        shadow(c,0,43,30,7)
        person(c,6,2,f,kind='wave',skin='#c58b65',coat='#8b8a78',hair='#65493d')
        c.poly([(10,5),(13,2),(19,2),(22,5),(25,6),(25,7),(16,7),(11,9)],'#657581',INK)
        c.rect(11,16,2,5,'#546872');c.rect(17,17,2,6,'#546872')
        c.rect(11,21,9,9,'#5d7280',INK);c.rect(13,22,5,3,'#798a8d')
        # The handheld scanner turns down to a barcode as the box is lifted.
        height=int(f==2)
        shipbox(c,9,27-height,15,8,2)
        c.line([(20,23),(23,22-height),(25,21-height)],INK,3)
        c.rect(24,19-height,5,3,'#547478',INK)
        if f==2: c.rect(24,25,1,4,'#df9575')
        c.rect(8,27-height,4,3,'#c99475',INK)
    def garage_cart(c,f):
        shadow(c,0,30,38,7)
        for x in (4,29):
            c.oval(x,29,5,6,INK);c.rect(x+2,31,1,2,STEEL)
        c.box(2,18,28,11,4,'#bb7a66','#9e5d52','#734c49')
        for y in (20,24): c.rect(4,y,24,1,'#74494a'); c.rect(12,y+1,10,1,'#ccb298')
        for x in (3,29): c.rect(x,10,2,10,'#63656a',INK)
        c.box(1,11,29,3,4,'#cd8e73','#a35d51','#78534d')
        for x,y,col in [(5,6,'#697f78'),(9,3,'#a27759'),(14,6,'#888d95')]:
            c.rect(x,y,4,5,col,INK);c.rect(x+1,y-2,2,2,'#aeb8a8')
        c.oval(20,5,7,5,'#a8aaa2',INK);c.line([(23,7),(28,8),(31,6)],'#7b8c90')
    def oil_spill(c,f):
        c.poly([(0,8),(4,5),(11,5),(14,2),(20,3),(23,5),(28,6),(27,8),(23,9),(15,9),(11,11),(5,11)],'#51555d')
        c.line([(4,8),(9,7),(14,7)],'#686a71')
        c.rect(24,11,4,1,'#56575e')
    def night_window(c,f):
        shadow(c,1,34,46,5)
        c.box(1,5,40,30,3,'#c3a685','#805f59','#574c50')
        c.rect(4,8,35,23,'#374657',INK)
        c.oval(28,9,6,6,'#dfc89b')
        c.rect(31,8,4,5,'#374657')
        for x,h,w in [(5,8,6),(11,11,5),(17,7,6),(22,13,5),(28,8,5),(34,5,4)]:
            c.rect(x,30-h,w,h,'#263544')
            for yy in range(31-h,30,3):
                c.rect(x+1,yy,1,1,'#bc9f75' if (yy+x)%3<2 else '#5a7181')
        c.rect(7+f,16,1,1,'#ceae90')
        c.line([(21,8),(21,30)],'#947469',2);c.rect(4,20,35,2,'#8e7065')
        for x in (2,35):
            c.poly([(x,6),(x+7,6),(x+5,15),(x+3,20),(x+6,31),(x,31)],'#aa7966',INK)
            c.rect(x+2,18,3,2,GOLD)
        c.rect(1,32,42,2,'#b18b6c')
    def mail_table(c,f):
        shadow(c,0,28,44,9)
        for x in [5,34]:
            c.line([(x,15),(x+2,30)],INK,2);c.line([(x+5,14),(x,29)],'#777f7c',2)
        c.box(1,15,36,3,5,'#cfb28b','#967c65','#6a615b')
        paper(c,5,11,12,5)
        c.box(20,7,11,7,3,'#c9c9ad','#95a29d','#718085')
        c.rect(22,10,7,2,INK);c.rect(23,12,5,3+f,'#ebd9b7')
        c.oval(9,8,6,4,'#c7a277',INK); c.rect(11,9,2,1,'#876e5c')
    def fountain(c,f):
        shadow(c,0,22,41,7)
        c.oval(2,15,35,11,'#8b9088',INK)
        c.oval(1,12,37,11,'#bcb8a4',INK)
        c.oval(4,14,31,7,'#648a92',INK)
        c.oval(8,15,23,4,'#8bb2b2')
        c.oval(15,13,10,6,'#899d99',INK)
        y=[0,1,2,1][f]
        c.line([(19,15),(19,7-y),(17,3-y),(16,4-y)],'#ccdbcb',2)
        c.line([(18,6-y),(15,9-y),(14,14)],'#aac8c0')
        c.line([(20,6-y),(23,5-y),(25,8-y),(26,13)],'#cbdbcf')
        c.rect(11,17,4,1,'#c3d3c2');c.rect(26,16,3,1,'#d2d9c4')
    def credenza_prints(c,f):
        shadow(c,0,36,44,6)
        c.box(1,5,35,33,3,'#bcb1a0','#837d78','#626367')
        c.rect(4,8,29,23,'#5c7886',INK)
        for x,y,h in [(5,14,10),(9,17,9),(13,12,14),(18,18,8),(21,11,17),(26,14,12),(30,17,10)]:
            c.rect(x,y,3,h,'#899ea3');c.rect(x+1,y+2,1,2,'#ced0b6')
        c.rect(4,27,28,3,'#58717b')
        c.rect(17,8,2,22,'#c0c9b8')
        c.rect(3,29,30,2,'#b8c2b1')
        for y in [8,11,14]:
            c.rect(3,y,30,1,'#a1b0ae')
        c.rect(4,33,29,3,'#746a63');c.rect(9,33,2,3,'#94887a');c.rect(25,33,2,3,'#94887a')
    save_sprite('stockroom','stock-worker',32,52,stock_worker,4,3)
    save_sprite('driveway','work-cart',40,39,garage_cart)
    save_sprite('driveway','oil-spot',30,13,oil_spill)
    save_sprite('desk','night-window',49,41,night_window,4,2,'large')
    save_sprite('townhouse','labelling-table',47,39,mail_table,4,3)
    save_sprite('mtsac','plaza-fountain',43,31,fountain,4,3)
    save_sprite('conference','skyline-window',46,44,credenza_prints)


# Coordinates measured from the bottom of each world; large props change sides with the trail.
LAYOUT = {
    'spawn': ([], {}),
    'stockroom': ([('pool-box',.23,.84),('garment-rack',.79,.18),('hand-truck',.78,.74)],
        {'stock-crates':1.5,'shoebox':1.3,'label-printer':.85,'card-binders':1,'mailer-rolls':.9,'tape-dispenser':.65,'stock-worker':.65}),
    'driveway': ([('vw-bug-1974-orange',.23,.025),('bmw-e30',.79,.47),('bmw-e36',.22,.645),('bmw-e28',.79,.91)],
        {'floor-jack':.75,'spare-wheels':1,'drip-pan':1,'traffic-cone':.75,'toolbox':.75,'wash-bucket':.65,'work-cart':.6,'oil-spot':.9}),
    'highschool': ([('graduate',.82,.60),('burgundy-banner',.18,.91)],
        {'folding-chair':1,'burgundy-banner':.7,'plaza-bench':.75,'plaza-ficus':1,'campus-finch':1,'bookbag':.7}),
    'conference': ([('credenza',.21,.17),('flipchart',.79,.35),('briefcase',.14,.73),('water-cooler',.86,.93),('skyline-window',.17,.55)],
        {'signing-chair':.8,'document-files':.65,'briefcase':.65,'floor-plant':.7,'copier':.6,'desk-clock':.55}),
    'mtsac': ([('swap-library',.84,.26),('reading-student',.21,.81),('plaza-fountain',.17,.19)],
        {'campus-palm':1,'campus-finch':1.4,'plaza-bench':.8,'bookbag':1,'campus-bike':.75,'plaza-ficus':.7}),
    'office': ([('meeting-room',.78,.17),('analyst',.18,.80)],
        {'water-cooler':.85,'copier':.9,'signing-chair':.8,'floor-plant':1,'document-files':.75,'flipchart':.65}),
    'ucla': ([('bruin-statue',.22,.79),('blue-banner',.83,.15)],
        {'blue-banner':.8,'plaza-bench':1,'campus-bike':1.1,'campus-palm':1,'reading-student':.8,'campus-finch':1}),
    'desk': ([('bookshelf',.78,.17),('turntable',.17,.79),('night-window',.80,.85)],
        {'edited-drafts':1.5,'book-stack':1,'reading-lamp':1.1,'floor-plant':1,'briefcase':.6,'desk-clock':.7}),
    'townhouse': ([('truck',.23,.15),('pallet-jack',.8,.68),('neighbour',.19,.84)],
        {'stock-crates':1.1,'mailer-rolls':.9,'label-printer':.65,'flattened-cartons':1.2,'tape-dispenser':.85,'hand-truck':.75,'labelling-table':.7}),
    'classroom': ([('lesson-cards',.82,.5),('student-tile',.80,.86)],
        {'student-tile':.85,'chat-bubbles':.9,'pixel-cursor':1.3,'sticky-note':1,'session-webcam':.9,'lesson-cards':.6}),
    'summit': ([('flag',.66,.58),('plaza-bench',.2,.27),('plaza-ficus',.83,.33)], {}),
}

def manifest():
    import json
    lines=[
        '// Native-pixel scenery. The source palette and geometry live in tools/art/scenery.py.',
        "import type { Decor } from './journey';",
        '',
        'type ScenerySprite = { url: string; w: number; h: number; frames?: number; fps?: number };',
        '',
        'export const sceneryArt: Record<string, ScenerySprite> = {'
    ]
    def js(obj):
        if isinstance(obj,dict):
            return '{ ' + ', '.join((k if k.isidentifier() else repr(k))+': '+js(v) for k,v in obj.items()) + ' }'
        if isinstance(obj,str):return repr(obj)
        return json.dumps(obj)
    for key,val in ART.items():lines.append(f'\t{key!r}: {js(val)},')
    lines.extend(['};','','interface WorldScenery {','\tground: string;','\ttile: string;','\ttileSize: number;',
        '\twallTile?: string;','\tdoorTile?: string;','\tdecor: Decor[];','\tscatter: Record<string, number>;','}','','export const worldScenery: Record<string, WorldScenery> = {'])
    for world,(decor,scatter) in LAYOUT.items():
        lines+=['\t'+world+': {',f"\t\tground: '{MATERIALS[world][1]}',",f"\t\ttile: '/art/worlds/{world}/floor.png',",'\t\ttileSize: 64,']
        if world in ('stockroom','office','conference','desk','spawn','classroom'):
            lines+=[f"\t\twallTile: '/art/worlds/{world}/wall.png',",f"\t\tdoorTile: '/art/worlds/{world}/door.png',"]
        lines+=['\t\tdecor: [']
        for key,x,y in decor:
            assert key in ART or key=='flag', key
            lines+=['\t\t\t'+js({'sprite':key,'x':x,'y':y})+',']
        assert all(key in ART for key in scatter)
        lines+=['\t\t],','\t\tscatter: '+js(scatter)+',','\t},']
    lines+=['};','']
    (ROOT/'src/data/scenery-art.ts').write_text('\n'.join(lines))


def build():
    stockroom()
    driveway()
    campus()
    workspaces()
    writing()
    shipping()
    digital()
    summit()
    workshop_details()
    for world in MATERIALS:
        dest=WORLDS/world
        dest.mkdir(parents=True,exist_ok=True)
        floor(world).im.save(dest/'floor.png',optimize=True)
        if world in ('stockroom','office','conference','desk','spawn','classroom'):
            for img,basename in zip(threshold(world),('wall','door')):
                img.im.save(dest/(basename+'.png'),optimize=True)
    manifest()


if __name__=='__main__':
    build()
