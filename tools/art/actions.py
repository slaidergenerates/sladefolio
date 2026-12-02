"""Draw the native pixel action cels. Run from any directory after character.py is available."""
from pathlib import Path
from functools import lru_cache
from math import cos, radians, sin
from PIL import Image, ImageDraw, ImageChops
from action_drawing import Cel, INK, PAPER, SKIN, arm, base, limb, pose, spark
from side_actions import SIDE_ACTIONS, SIDE_ANCHORS, SIDE_BACKDROPS, SIDE_SCALES

ROOT = Path(__file__).resolve().parents[2]
def carton(c,x,y,width=17,height=10,shoe=False,color='#b37c4e'):
    # x, y are the upper left of the top face.
    c.poly([(x,y+2),(x+3,y),(x+width-2,y),(x+width,y+2),(x+width,y+height-1),
            (x+width-3,y+height),(x,y+height)],color)
    c.line([(x+1,y+2),(x+width-4,y+2),(x+width-1,y+1)],'#f0c794')
    c.line([(x+width-4,y+3),(x+width-4,y+height-1)],'#7c5242')
    if shoe:
        c.box((x+1,y+3,x+width-4,y+4),'#d75d58')
        c.box((x+2,y+height-4,x+6,y+height-2),'#f9ead1')
        c.line([(x+3,y+height-3),(x+5,y+height-3)],'#575567')
    else:
        c.box((x+width//2-2,y+1,x+width//2,y+4),'#e4bd88')
        c.box((x+2,y+5,x+5,y+7),'#f8e8c8')


def paper(c,x,y,w=11,h=13):
    c.box((x,y,x+w,y+h),PAPER,'#514552')
    c.box((x+2,y+2,x+w-3,y+2),'#688b9c')
    for dy in range(5,h-1,3):
        c.line([(x+2,y+dy),(x+w-2-(dy%3),y+dy)],'#b3b3ad')


def retail(c,k):
    cx=c.width//2
    bx=[cx-9,cx-9,cx-9,cx-9,cx-7,cx-3,cx+4,cx+12,cx+10,cx+11][k]
    by=[34,34,34,34,32,30,32,36,35,36][k]
    phone=[(cx+6,28),(cx+9,27),(cx+9,27),(cx+8,29),(cx+8,31),(cx+9,35),(cx+10,37),(cx+9,33),(cx+10,34),(cx+7,32)][k]
    pose(c,'retail',cx,((cx-11,35),(min(cx+9,bx+3),by+5)),((cx+12,35),phone),lean=1 if k in (5,6,7) else 0)
    carton(c,bx,by,17,8,True,'#bc6458')
    x,y=phone
    if k<5 or k==9:
        c.box((x-2,y-5,x+2,y+2),'#344459',INK)
        c.box((x-1,y-4,x+1,y),'#b6e1dd')
        if k in (2,3):
            c.line([(x-1,y+3),(bx+10,by+3)],'#acede0')
            spark(c,bx+9,by+4)


@lru_cache(maxsize=None)
def hero_frame(world):
    with Image.open(ROOT/f'public/art/worlds/{world}/hero.png') as sheet:
        return sheet.crop((0,0,96,sheet.height)).convert('RGBA')


def foreground(c,world,anchor,shape):
    """Place existing foreground furniture in front of the actor exactly where their pixels intersect."""
    source=hero_frame(world)
    masked=Image.new('L',source.size)
    ImageDraw.Draw(masked).polygon(shape,fill=255)
    fg=source.copy()
    fg.putalpha(ImageChops.multiply(source.getchannel('A'),masked))
    layer=Image.new('RGBA',c.im.size)
    layer.alpha_composite(fg,(c.width//2-anchor[0],64-anchor[1]))
    layer.putalpha(ImageChops.multiply(layer.getchannel('A'),c.im.getchannel('A')))
    c.paste(layer,0,0)


def mechanic(c, frame):
    # The approach and departure share the left-facing walk sheet's exact sole mark.
    # The creeper is angled out from the BMW. Its casters roll into the bay and back.
    cx = c.width // 2
    roll = [(0, 0)] * 5 + [(-3, -1), (-6, -2), (-3, -1)] + [(0, 0)] * 4
    dx, dy = roll[frame]
    def board_point(x, y):
        return cx + dx + x, dy + y

    c.poly([board_point(-27, 56), board_point(-20, 53), board_point(27, 56),
            board_point(26, 59), board_point(20, 61), board_point(-27, 59)], '#964337')
    c.line([board_point(-25, 56), board_point(19, 58), board_point(24, 56)], '#df8261')
    for x, y in [(-23, 59), (19, 61), (25, 59)]:
        wx, wy = board_point(x, y)
        c.box((wx, wy, wx + 2, wy + 2), '#494854', INK)
        c.dot((wx + 1, wy + 1), '#9a9391')

    bumper = [(43,64),(49,56),(62,53),(76,54),(84,59),(83,76),(78,79),(48,79),(44,76)]
    foreground(c, 'driveway', MAIN_ANCHORS['car-flipping'], bumper)

    if frame in (0, 11):
        c.paste(base('cars', 1, 0, True, True, False), cx - 16, 0)
        return

    # Pelvis, torso pitch, front knee and ankle. Both boots stay planted as the
    # hips drop. Once aboard, the knees extend and the boots travel with the deck.
    hip_x, hip_y, tilt, knee_x, knee_y, boot_x, boot_y = (
        (1, 44, 9, -5, 51, 0, 60),
        (3, 48, 21, -5, 52, 0, 60),
        (7, 52, 48, 1, 53, 8, 60),
        (11, 55, 90, 15, 52, 21, 59),
        (7, 54, 86, 14, 50, 23, 57),
        (3, 49, 79, 11, 48, 20, 55),
        (8, 54, 91, 13, 50, 20, 57),
        (8, 53, 46, 9, 51, 14, 59),
        (5, 48, 23, -3, 52, 3, 60),
        (1, 43, 8, -4, 51, 0, 60),
    )[frame - 1]
    hip = (cx + hip_x, hip_y)
    for offset in (-3, 0):
        knee = (cx + knee_x + offset, knee_y - int(offset != 0))
        ankle = (cx + boot_x + offset, boot_y - int(offset != 0))
        cloth = '#33485c' if offset else '#44637d'
        limb(c, [hip, knee, ankle], cloth, '#698299', 5)
        bx, by = ankle
        toe = 4 if frame in (4, 5, 6, 7) else -4
        c.poly([(bx-2,by-2),(bx+2,by-2),(bx+2,by),(bx+toe,by+1),
                (bx+toe,by+3),(bx-2,by+3)], '#4c3b36')
        c.line([(min(bx-1,bx+toe),by+2),(max(bx+1,bx+toe),by+2)], '#a68a70')

    # Rotate the native torso about its hip, rather than re-centering a newly
    # cropped bounding box on every cel. The face stays attached to the shoulders.
    angle = radians(tilt)
    co, si = cos(angle), sin(angle)
    # He turns to face up beneath the bumper, with his head towards the bay.
    direction = (1, 0, 2, 2, 2, 2, 2, 2, 0, 1)[frame - 1]
    side = base('cars', direction, 0, False, True, False).crop((0, 0, 32, 41))
    perspective = 1 - 0.16 * si
    # The far edge of the low deck is viewed at a shallow angle.
    vertical = 1 - 0.32 * si * si
    tx, ty = hip
    torso = side.transform(c.im.size, Image.Transform.AFFINE,
        (co, -si/vertical, 16 - tx*co + ty*si/vertical, si/perspective, co/(perspective*vertical),
         40 - (tx*si + ty*co/vertical)/perspective), Image.Resampling.NEAREST)
    if frame in (4, 5, 6, 7):
        # The back of his head rests against the pad, above its near edge.
        ImageDraw.Draw(torso).rectangle((0, 59 + dy, c.width - 1, 63), fill=(0,0,0,0))
    c.paste(torso, 0, 0)
    def joint(x, y):
        return round(tx + x*co + y*si*perspective), round(ty + vertical * (-x*si + y*co*perspective))

    shoulder = joint(1, -17)
    elbow = joint(3, -8)
    hand = joint(-2, -3)
    if frame in (4, 5, 6, 7):
        elbow, hand = joint(1, -7), joint(7, -14)
        x, y = hand
        c.line([(x,y),(x-3,y-8)], '#a3b1ab', 2)
        c.line([(x-5,y-9),(x-4,y-7),(x-2,y-7),(x-1,y-9)], '#d8dbbe')
    elif frame in (8, 9, 10):
        ox, oy = joint(2 + frame % 2, -7)
        elbow, hand = (ox+7,oy+3), (ox,oy)
        arm(c, 'cars', joint(-2,-16), (ox-4,oy-5), (ox+2,oy-1))
        c.poly([(ox-3,oy-2),(ox+3,oy-3),(ox+7,oy+2),(ox+6,oy+9),
                (ox+2,oy+6),(ox-2,oy+7)], '#c66c56')
        c.line([(ox+1,oy),(ox+4,oy+4)], '#edaa7d')
    arm(c, 'cars', shoulder, elbow, hand)

    if frame in (4, 5, 6, 7):
        foreground(c, 'driveway', MAIN_ANCHORS['car-flipping'], bumper)


def cap(c,x,y,outfit,tilt=0):
    col='#752743' if outfit=='highschool' else '#30333f'
    lit='#b85568' if outfit=='highschool' else '#494c57'
    c.poly([(x-6,y+1),(x+3,y-1+tilt),(x+3,y+3),(x-1,y+5),(x-5,y+4)],col)
    c.poly([(x-9,y),(x,y-3-tilt),(x+8,y),(x,y+3+tilt)],lit)
    c.line([(x,y),(x+5,y+1),(x+6,y+5)],'#efbe55')
    c.dot((x+6,y+6),'#ffe285')


def graduation(c,k,outfit):
    cx=c.width//2
    hand_x=[cx+4,cx+7,cx+10,cx+13,cx+12,cx+10,cx+11,cx+12,cx+11,cx+9][k]
    hand_y=[25,22,17,12,11,13,15,17,19,23][k]
    pose(c,outfit,cx,((cx-11,35),(cx-6,39)),((cx+12,28 if k==0 else 20),(hand_x,hand_y)),
         crouch=2 if k in (0,1,9) else 0,hat=False)
    x=cx+[4,7,11,15,19,23,23,20,15,9][k]
    y=[22,19,13,8,4,3,5,8,13,20][k]
    cap(c,x,y,outfit,k%2)
    if k in (4,5,6):
        for i,j in [(-4,12),(0,16),(4,13)]:
            c.dot((x+i,y+j),'#f7d884')
    if outfit=='ucla-grad':
        # A blue ribbon around the diploma in his left hand.
        c.poly([(cx-12,39),(cx-4,35),(cx-2,38),(cx-10,42)],PAPER)
        c.line([(cx-7,37),(cx-6,40)],'#487da0',2)


def notary(c,k):
    cx=c.width//2
    # The open loan packet sits on the actual conference table at (45, 47).
    tx,ty=[(12,27),(14,24),(16,21),(17,26),(18,29),(14,23),(16,21),(17,25),(17,28),(16,23)][k]
    # The front-left visitor chair is at (27, 72); lean into the original
    # sheet without crossing the front edge of the conference table.
    sy=ty-7
    pose(c,'notary',cx,((cx+2,35),(cx+14,24)),((cx+13,29),(cx+tx+3,sy)),
         direction=2,lean=3,seated=True)
    tx,ty=tx+3,sy
    if k in (1,2,3):
        c.poly([(cx+12,24),(cx+13,18-k),(cx+24,19-k),(cx+22,24)],PAPER)
        c.line([(cx+15,19-k),(cx+21,19-k)],'#91979a')
    if k>=5 or k==0:
        c.box((cx+tx-2,ty-1,cx+tx+1,ty+2),'#945c45',INK)
        c.box((cx+tx-3,ty+2,cx+tx+3,ty+4),'#384353',INK)
        c.line([(cx+tx-2,ty+3),(cx+tx+2,ty+3)],'#657a84')
    if k>=8:
        c.oval((cx+17,23,cx+22,26),None,'#65798a')
    foreground(c,'conference',MAIN_ANCHORS['notary'],[(11,65),(35,66),(38,70),(34,78),(15,81),(11,80)])


def transfer(c,k):
    cx=c.width//2
    y=[35,31,26,22,20,19,19,20,23,30][k]
    x=cx+[0,0,1,2,2,2,2,2,1,0][k]
    pose(c,'mtsac',cx,((cx-11,32),(x-6,y+7)),((cx+11,31),(x+6,y+6)),lean=-1 if k>2 and k<8 else 0)
    paper(c,x-6,y,12,11)
    c.box((x-4,y+2,x-1,y+4),'#b24654')
    c.line([(x+1,y+3),(x+4,y+3)],'#647782')
    c.oval((x+1,y+6,x+3,y+8),'#ceaa69','#996e4b')
    if k in (4,6):
        spark(c,x+10,y+1,'#eccc79')


def finance(c,k):
    cx=c.width//2
    # He sits inside the painted office chair and reaches toward the keyboard.
    pose(c,'paratus',cx,((cx-10,34),(cx-18,26+(k%2))),
         ((cx-9,32),(cx-13,25+(k+1)%2)),direction=1,seated=True,lean=-3)
    for i in range(1+k):
        x=cx-40+(i%4)*4
        y=-2+(i//4)*3
        if 0<=y<64:
            c.box((x,y,x+2,y+1),'#9bd6b3')
            c.dot((x,y),'#cee6c1')
    foreground(c,'office',MAIN_ANCHORS['paratus-capital'],
               [(74,58),(92,52),(94,56),(86,81),(73,84),(68,80)])


def writing(c,k):
    cx=c.width//2
    bx=cx+35
    c.poly([(bx-5,54),(bx+6,54),(bx+4,63),(bx-3,63)],'#63787b')
    c.oval((bx-6,52,bx+6,56),'#354552')
    c.line([(bx-4,53),(bx+4,53)],'#b8c4ae')
    throwing=[(cx+12,28),(cx+14,27),(cx+10,29),(cx+8,26),(cx+5,22),
              (cx+7,20),(cx+13,22),(cx+16,26),(cx+11,29),(cx+8,31)][k]
    pose(c,'writer',cx,((cx+4,34),(cx+11,28)),((cx+10,32),throwing),
         seated=True,direction=2,lean=-2 if k in (4,5) else 2)
    if 2<=k<=3:
        paper(c,cx+7,throwing[1]-3,6,7)
    if 4<=k:
        x,y=[(cx+5,22),(cx+9,18),(cx+17,16),(cx+26,18),(cx+32,30),(bx,51)][k-4]
        c.poly([(x-2,y),(x-1,y-2),(x+2,y-2),(x+3,y+1),(x,y+3),(x-2,y+2)],PAPER)
        c.dot((x,y+1),'#baac9c')
    foreground(c,'desk',MAIN_ANCHORS['private-client-writer'],
               [(38,72),(61,68),(64,70),(63,73),(38,76)])
    for x in (40,44,49,54,59):
        foreground(c,'desk',MAIN_ANCHORS['private-client-writer'],[(x,74),(x+1,74),(x+1,89),(x,89)])


def pack(c,k):
    cx=c.width//2
    box_x=cx+[-8,-8,-8,-8,-8,-8,-5,3,11,15][k]
    box_y=[36,36,36,36,36,36,32,28,32,42][k]
    pose(c,'sam',cx,((cx-9,35),(min(cx+8,box_x+2),box_y+5)),
         ((cx+12,34),(min(cx+15,box_x+8+k%3),box_y+2)),direction=0,lean=1 if k>5 else 0)
    carton(c,box_x,box_y,16,10)
    if k<4:
        # The tape tail adheres to the seam, with the roller traveling along it.
        x=box_x+3+k*3
        c.line([(box_x+1,box_y+2),(x,box_y+2)],'#f0cf9b',2)
        c.poly([(x-1,box_y-3),(x+4,box_y-2),(x+4,box_y),(x+1,box_y),(x-1,box_y+2)],'#ad5347')
        c.oval((x-2,box_y-6,x+2,box_y-2),'#dfc69b')
        c.dot((x,box_y-4),'#675348')
    if k>=4:
        c.box((box_x+4,box_y+4,box_x+10,box_y+8),PAPER)
        for dx in (5,7,8):
            c.line([(box_x+dx,box_y+5),(box_x+dx,box_y+7)],'#4e4b55')


def teaching(c,k):
    cx=c.width//2
    # Point to the life-size projected tiles. Small hand indicators appear at
    # the lower right of two actual student tiles as their students respond.
    pointer=[(cx+10,36),(cx+12,32),(cx+15,28),(cx+18,24),(cx+17,26),
             (cx+13,29),(cx+9,27),(cx+8,23),(cx+9,24),(cx+12,29)][k]
    pose(c,'apex',cx,((cx-9,34),(cx-4,38)),((cx+12,31),pointer),direction=2,lean=1)
    c.line([pointer,(pointer[0]+2,pointer[1]-1)],SKIN,2)
    if k>5:
        for x in [cx+15]+([cx+31] if k>7 else []):
            c.poly([(x,29),(x+1,29),(x+1,27),(x+2,27),(x+3,29),(x+4,28),
                    (x+4,31),(x+2,32),(x,31)],'#edc879')


def covert(c,k):
    cx=c.width//2
    gx=cx+[6,6,5,4,2,0,0,0,0,0][k]
    gy=[30,27,23,19,16,15,15,15,15,15][k]
    pose(c,'confidential',cx,((cx-10,35),(cx-7,40)),((cx+11,30),(gx+7,gy+1 if k<6 else 19+k)),
         hat=False)
    c.line([(gx-7,gy-1),(gx+7,gy-1)],INK)
    for dx in (-6,1):
        c.poly([(gx+dx,gy),(gx+dx+5,gy),(gx+dx+4,gy+3),(gx+dx+1,gy+3)],'#282c3a')
        c.dot((gx+dx+2,gy),'#879aa7')
    c.line([(gx-1,gy),(gx+1,gy)],INK)
    if k>=6:
        width=[6,17,27,15][k-6]
        c.box((cx-width//2,28,cx+(width-1)//2,33),'#11131c')
        c.line([(cx-width//2+1,28),(cx+(width-1)//2-1,28)],'#363748')


# Native landmark positions where the soles meet the world. Keep actions tied
# to their actual counter, chair, doorway, or ground in every viewport.
MAIN_ANCHORS = {
    'retail-arbitrage': (-4,102), 'car-flipping': (75,91),
    'high-school': (104,76), 'notary': (27,91), 'mt-sac': (102,78),
    'paratus-capital': (67,94), 'ucla': (103,95),
    'private-client-writer': (47,93), 'sam-fulfillment': (44,93),
    'apex-academy': (-4,75), 'confidential': (-1,99),
}

# Each cel lasts 1/7 second, leaving a held contact or follow-through before the
# card opens. Width varies so the car and the outstretched tools are never cut.
ACTIONS = {
    'retail-arbitrage': (68,retail),
    'car-flipping': (106,mechanic),
    'high-school': (68,lambda c,k: graduation(c,k,'highschool')),
    'notary': (64,notary),
    'mt-sac': (48,transfer),
    'paratus-capital': (98,finance),
    'ucla': (68,lambda c,k: graduation(c,k,'ucla-grad')),
    'private-client-writer': (88,writing),
    'sam-fulfillment': (72,pack),
    'apex-academy': (80,teaching),
    'confidential': (48,covert),
}


def generate():
    stops = {**ACTIONS, **SIDE_ACTIONS}
    anchors = {**MAIN_ANCHORS, **SIDE_ANCHORS}
    assets = ROOT / 'public/art/actions'
    assets.mkdir(parents=True, exist_ok=True)
    records = []
    for stop,(width,draw_action) in stops.items():
        frames = []
        for k in range(12 if stop == 'car-flipping' else 10):
            cel = Cel(width)
            draw_action(cel,k)
            image=cel.im
            if stop == 'sam-fulfillment':
                image=image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            frames.append(image)
        strip = Image.new('RGBA', (width*len(frames),64))
        for k,frame in enumerate(frames):
            strip.alpha_composite(frame,(k*width,0))
        strip.save(assets/f'{stop}.png',optimize=True)
        x,y=anchors[stop]
        attachment=f", anchor: {{ x: {x}, y: {y} }}"
        if stop == 'car-flipping':
            attachment += ", holdLast: true"
        if stop in SIDE_BACKDROPS:
            attachment+=f", scene: '{SIDE_BACKDROPS[stop]}', approachScale: {SIDE_SCALES[stop]:.7g}"
        records.append(f"\t'{stop}': {{ sheet: '/art/actions/{stop}.png', frames: {len(frames)}, fps: 7, frameW: {width}{attachment} }},")
    (ROOT / 'src/data/action-art.ts').write_text(
        "/** Native 64-pixel-high stop performances, drawn by tools/art/actions.py. */\n"
        "export const actionArt: Record<string, { sheet: string; frames: number; fps: number; frameW: number; anchor?: { x: number; y: number }; scene?: string; approachScale?: number; holdLast?: boolean }> = {\n"
        + "\n".join(records) + "\n};\n")


if __name__ == '__main__':
    generate()
