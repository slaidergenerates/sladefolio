"""Side-quest performances. Stage coordinates refer to the original 80px dioramas."""
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw
import action_drawing as a

ROOT = Path(__file__).resolve().parents[2]
INK, CREAM = '#191824', '#ffedc2'
TEAL, CORAL = '#84c297', '#f78c70'
# Original stage pixels removed from the top of each ambient plate on export.
CROPS = dict(zip(
    ('donkey-duty','crypto-nft','christmas-trees','auction-lane-driver','prompt-templates',
     'tutor','background-actor','csc-security','relaysyn'),
    (20,6,11,10,10,13,9,10,10)))
# The x position and baseline where Slade first finishes walking into the scene.
CONTACTS = {
    'donkey-duty': (30,67), 'crypto-nft': (35,67), 'christmas-trees': (24,69),
    'auction-lane-driver': (32,72), 'prompt-templates': (32,67), 'tutor': (27,65),
    'background-actor': (33,68), 'csc-security': (39,74), 'relaysyn': (19,65),
}
SIDE_ANCHORS = {key: (x,y-CROPS[key]) for key,(x,y) in CONTACTS.items()}
SIDE_SCALES = dict(zip(CROPS,(39/64,43/64,41/64,31/64,40/64,42/64,35/64,39/64,37/64)))
SIDE_BACKDROPS = {key:f'/art/side/active/{key}.png' for key in CROPS}


class Stage(a.Cel):
    def __init__(self):
        self.im=Image.new('RGBA',(80,80))
        self.draw=ImageDraw.Draw(self.im)
        self.width=80


def perform(outfit, x, foot, height, direction, left=None, right=None, **pose):
    """Draw Slade at the seat or work surface, mapping hand targets to scene coordinates."""
    fig=a.Cel(96)
    shoulder_x,shoulder_y=a.actor(fig,outfit,48,direction=direction,arms=left is None,**pose)
    def local(point):
        px,py=point
        return 48+round((px-x)*64/height), 63+round((py-foot)*64/height)
    if left:
        for sign,joints in ((-1,left),(1,right)):
            sx=shoulder_x+sign*(2 if direction in (1,2) else 6)
            a.arm(fig,outfit,(sx,shoulder_y),*map(local,joints),glove=outfit in ('donkey','xmas'))
    width=round(96*height/64)
    return fig.im.resize((width,height),Image.Resampling.NEAREST), (x-width//2,foot-height+1)


def person(c,*args,**kwargs):
    image,xy=perform(*args,**kwargs)
    c.paste(image,*xy)


@lru_cache(maxsize=None)
def foreground(stop):
    return Image.open(ROOT/'tools/art/sources/side-front'/f'{stop}.png').convert('RGBA')


def overlap(c,stop):
    """Restore only pieces that actually occlude an actor, preserving the active backdrop."""
    layer=foreground(stop)
    # Keep our overlay transparent wherever we have contributed no pixels.
    clip=Image.composite(layer,Image.new('RGBA',layer.size),c.im.crop((0,CROPS[stop],80,CROPS[stop]+layer.height)).getchannel('A'))
    c.paste(clip,0,CROPS[stop])


def concrete(c,k):
    if k<4:
        n=k%2
        person(c,'donkey',29,66,39,2,((29,45+n),(33,49+n)),((35,43+n),(38,49+n)),crouch=4+n)
        c.line([(31,49+n),(40,49+n)],INK,3)
        c.box((33,50+n,38,57+n),'#e4a740',INK)
        c.box((34,51+n,35,55+n),'#ffcf77')
        c.line([(36,58+n),(35,63)],'#4f5c69',2)
        for x,y in ((32,61),(38,62),(40,60)):
            c.dot((x+n,y-n),'#e7d6a6')
    elif k<7:
        j=k-4
        foot=66
        point=[(28,62),(44,48),(51,47)][j]
        end=[(38,44),(31,49),(32,51)][j]
        m=((point[0]+end[0])//2,(point[1]+end[1])//2)
        person(c,'donkey',31+j,foot,39,2,
               ((29,49),(end[0],end[1])),((36,47),m),crouch=3-j)
        c.line([end,point],INK,3)
        c.line([end,point],'#bf9866')
        x,y=point
        c.poly([(x-3,y),(x+1,y-2),(x+4,y),(x+3,y+3),(x,y+4)],'#8d9da0')
        for dx,dy in ((-2,-1),(1,-2),(3,-1)):
            c.dot((x+dx,y+dy),'#ecdfc0')
    else:
        x=[42,46,50][k-7]
        person(c,'donkey',35,66,39,2,((33,51),(37,55)),((38,52),(x,58)),lean=4,crouch=9)
        c.poly([(x-4,61),(x+4,59),(x+7,60),(x,63)],'#bac9c0')
        c.line([(x-1,59),(x+1,57),(x+3,58)],'#795745',2)
        c.line([(40,64),(x+1,63)],'#cbd8c8')


def crypto(c,k):
    # The player looks into the three LCDs. The chair back passes in front of his waist.
    h=43
    fist=[(42,45),(42,44),(41,43),(43,37),(46,30),(46,27),(46,30),(43,36),(42,42),(42,45)][k]
    person(c,'crypto',35,66,h,3,((29,47),(26,44+(k%2))),((41,45),fist),seated=True,
           crouch=2 if k>=7 else 0)
    overlap(c,'crypto-nft')
    x=52+k%5
    c.line([(x,36),(x,33-(k%3))],TEAL if 2<=k<=6 else CORAL)
    if k in (4,5):
        a.spark(c,47,25+(k%2),'#f9d17c')


def spruce(c,x,y):
    # Same horizontal cut fir as the one ordinarily lashed to the station wagon.
    pts=[(0,10),(7,8),(4,7),(9,6),(6,5),(14,3),(19,3),(17,1),(24,2),(26,0),
         (29,1),(31,0),(34,3),(33,11),(28,11),(26,10),(20,12),(16,11),(8,12)]
    c.poly([(x+i,y+j) for i,j in pts],'#31645a')
    for dx,dy in ((5,8),(10,7),(16,6),(19,8),(24,5),(28,4),(31,7)):
        c.line([(x+dx-2,y+dy+1),(x+dx,y+dy),(x+dx+1,y+dy-1)],'#599475')
    c.line([(x+34,y+7),(x+39,y+7)],'#c89167',2)


def christmas(c,k):
    x=[11,12,13,14,15,16,17,17,17,17][k]
    y=[41,37,31,25,21,23,27,27,27,27][k]
    body=23+[0,0,0,0,0,0,1,2,2,2][k]
    val=(x+21,y+9)
    if k>6:val=(29+(k==8),42-(k==9)*2)
    person(c,'xmas',body,68,41,2,((body-4,48-k//3),(x+9,y+10)),
           ((body+8,42-min(k,4)),val),crouch=max(0,5-k*2))
    spruce(c,x,y)
    if k>=7:
        for rx in [29,43]:
            c.line([(rx,39),(rx-1,34),(rx+1,30)],'#ffd688')
        c.line([(28,34),(26,39),(val[0],val[1])],'#bd9866')
        if k==8:
            c.oval((28,39,32,42),None,'#ffd48c')


def bid(c,num):
    bits={'1':['010','110','010','010','111'],'2':['111','001','111','100','111'],
          '3':['111','001','111','001','111'],'0':['111','101','101','101','111'],
          '5':['111','100','111','001','111'],'7':['111','001','001','010','010']}
    c.box((18,22,38,28),'#28384a')
    for i,ch in enumerate(num):
        for y,row in enumerate(bits[ch]):
            for x,b in enumerate(row):
                if b=='1':c.dot((18+i*4+x,23+y),'#ffcd73')


def auction(c,k):
    shift=[0,0,0,0,0,-1,-2,-3,-4,-5][k]
    x,y=21,54+shift
    if k<5:
        h=[31,30,29,25,17][k]
        person(c,'auction',32-[0,1,3,5,6][k],70-k,h,1,frame=[0,1,2,4,6][k],gear=True)
    c.oval((x-3,y+13,x+12,y+17),'#484b5a',None)
    c.poly([(x-1,y+5),(x+1,y+1),(x+3,y),(x+7,y),(x+9,y+2),(x+10,y+6),
            (x+10,y+14),(x+9,y+15),(x-1,y+15),(x-2,y+14),(x-2,y+7)],'#7496a4')
    c.box((x,y+5,x+8,y+8),'#28384a',INK)
    c.line([(x+1,y+5),(x+6,y+5)],'#95d3cf')
    c.line([(x+1,y+3),(x+7,y+3)],'#bdcfca')
    c.line([(x,y+10),(x+8,y+10)],'#bdcfca')
    for dx in (-1,9): c.dot((x+dx,y+12),CREAM)
    c.box((x+2,y+13,x+6,y+13),INK)
    if k>=4:
        c.dot((x+6,y+6),'#613e35')
        c.dot((x+6,y+7),'#f3ad76')
        c.dot((x+5,y+8),'#ced95c')
    if 1<=k<=3:
        c.poly([(x+10,y+4),(x+14,y+2),(x+14,y+8),(x+10,y+11)],'#86a5b0')
    bid(c,['12500','12500','12500','12750','12750','12750','13000','13000','13000','13000'][k])


def lounge(c,k):
    if k<=1:
        person(c,'prompts',32-k*2,66-k,40,1,frame=2*k,gear=False)
        return
    # Slade reclines in the bentwood chair and puts his socked feet on the ottoman.
    for dx,dy in ((-2,0),(1,2)):
        pts=[(30+dx,48+dy),(40+dx,50+dy),(53+dx,52+dy)]
        c.line(pts,INK,5)
        c.line(pts,'#777b88',3)
        c.line([(50+dx,52+dy),(57+dx,50+dy)],INK,4)
        c.line([(50+dx,51+dy),(56+dx,50+dy)],'#d1d3cd',2)
    height=40
    x=29
    figure,xy=perform('prompts',x,61,height,2,((28,40),(34,45)),((35,39),(39,44-(k%2))),
                       seated=True,lean=-2 if k==2 else -5)
    c.paste(figure.crop((0,0,figure.width,30)),*xy)
    overlap(c,'prompt-templates')
    a.laptop(c,30,46,[1,1,1,2,4,6,7,7,7,7][k])
    if k>=7:
        y=36-(k-7)*2
        c.box((44,y,50,y+4),'#d9b577',INK)
        c.line([(46,y+2),(47,y+3),(49,y+1)],'#426763')


def tutor(c,k):
    point=[(36,31),(39,28),(43,24),(47,21),(36,21),(40,24),(44,27),
           (48,31),(52,30),(59,30)][k]
    c.line([(34,20),(34,33),(50,33)],'#3d6275')
    if k<=3:c.line([(36,31),point],'#31645a')
    else:
        c.line([(36,31),(47,21)],'#31645a')
        c.line([(36,21),point if k<=7 else (48,31)],'#b4613e')
    for y,length in [(20,9),(24,7),(27,9)]:
        c.line([(53,y),(53+length,y)],'#65818c')
    if k>=8:c.line([(52,30),point],'#9e5860')
    x=[26,26,28,31,28,28,30,33,36,42][k]
    person(c,'tutor',x,64,42,2,((x-3,45),(x+2,47)),((x+8,37),(point[0]-2,point[1]+2)),lean=2)
    c.line([(point[0]-4,point[1]+4),point],INK,2)
    c.dot((point[0]-1,point[1]+1),'#e0edda')


def film(c,k):
    x=[34,32,30,29,29,29,30,32,34,36][k]
    y=[66,63,59,54,49,49,53,58,63,66][k]
    h=[35,33,32,30,27,27,29,31,34,35][k]
    outfit='me' if k<5 else 'actor'
    direction=[3,3,3,3,3,0,0,0,0,0][k]
    c.line([(34,65),(39,67)],'#dabb72')
    c.line([(35,67),(39,64)],'#dabb72')
    person(c,outfit,x,y,h,direction,frame=(k*2)%8,gear=True,crouch=3 if k in (3,4,5,6) else 0)
    if k in (2,3,4,5,6,7): overlap(c,'background-actor')


def security(c,k):
    turn=[0,1,1,0,0,2,2,0,0,0][k]
    person(c,'csc',39,73,39,0,((33,55),(42,54)),((45,56),(36,54)),mirror_head=turn)
    c.box((33,57,36,61),'#353b46',INK)
    c.line([(34,58),(34,55)],INK)
    c.dot((35,59),'#efcb78' if k in (6,7) else '#83af9e')


def exchange(c,k):
    # One seller and one buyer share the actual café table. Arm and device positions
    # cross paths above its top plane, with the buyer's hand visible at the far edge.
    person(c,'me',18,64,37,2,((19,44),(26,47)),((24,42),(30,43)),seated=True,lean=2)
    overlap(c,'relaysyn')
    px=[25,27,29,31,33,35,37,39,41,42][k]
    cash=[51,50,48,46,44,42,39,36,33,30][k]
    c.line([(22,41),(26,45),(min(px+2,35),45)],INK,3)
    c.line([(26,45),(min(px+2,35),45)],'#f1aa72',2)
    c.line([(57,42),(54,44),(max(cash+1,45),44)],'#493c3d',3)
    c.line([(55,43),(max(cash+1,45),43)],'#c08a68',2)
    c.poly([(px,44),(px+10,42),(px+14,45),(px+3,48)],'#879aa6')
    c.line([(px+2,44),(px+9,43),(px+11,44)],'#c9d3cd')
    c.dot((px+7,45),'#ece5ce')
    c.poly([(cash-2,41),(cash+3,40),(cash+6,42),(cash,45),(cash-3,43)],'#84ad8a')
    c.line([(cash+1,41),(cash+3,43)],'#f2deb4')


def local_action(stop,paint):
    # Mount the scene on a 64-pixel-high action frame around the exact destination.
    def draw(c,k):
        stage=Stage()
        paint(stage,k)
        x,y=CONTACTS[stop]
        c.paste(stage.im,c.width//2-x,64-y)
    return draw


SIDE_ACTIONS = {stop: (width,local_action(stop,paint)) for stop,width,paint in [
    ('donkey-duty',64,concrete),('crypto-nft',60,crypto),('christmas-trees',72,christmas),
    ('auction-lane-driver',52,auction),('prompt-templates',64,lounge),('tutor',80,tutor),
    ('background-actor',64,film),('csc-security',48,security),('relaysyn',88,exchange),
]}
