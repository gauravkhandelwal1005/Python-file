"""Orbit | Python desktop planetarium. Install with python -m pip install numpy Pillow"""
import math
import random
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 600
# Name, orbit radius, planet radius, colour, angular speed, starting angle
planets = [
    ('Mercury', 71, 6, (202,182,164), 1.55, 2.7),
    ('Venus', 106, 10, (255,179,80), 1.05, 5.9),
    ('Earth', 145, 12, (55,149,255), .75, 1.1),
    ('Mars', 186, 9, (242,99,56), .57, 3.7),
    ('Jupiter', 252, 29, (241,188,140), .32, .25),
    ('Saturn', 327, 23, (255,217,150), .23, 2.8),
    ('Uranus', 391, 16, (116,231,236), .17, 5.0),
    ('Neptune', 456, 15, (62,108,255), .13, 3.85)
]

def font(size):
    for face in ('DejaVuSans.ttf', 'arial.ttf'):
        try:
            return ImageFont.truetype(face, size)
        except OSError:
            pass
    return ImageFont.load_default()

title, small = font(25), font(13)
sky = Image.new('RGB', (W,H), '#040919')
stars = ImageDraw.Draw(sky)
rng = random.Random(12)
for _ in range(1500):
    x, y = rng.randrange(W), rng.randrange(H)
    v = rng.randint(45,180)
    stars.point((x,y), (v,v,v+55))
    if v > 176:
        stars.ellipse((x-1,y-1,x+1,y+1), fill='#adc8ed')

def sphere(name, r, colour, angle, tilt, t):
    # Recover the visible hemisphere and illuminate it from the Sun.
    y, x = np.mgrid[-r:r+1,-r:r+1] / r
    z = np.sqrt(np.maximum(0, 1-x*x-y*y))
    light = (-x*math.cos(angle) - y*math.sin(angle)*math.sin(tilt)
             - z*math.sin(angle)*math.cos(tilt))
    shade = .19 + .91*np.maximum(light,0) + .16*(1-z)**3
    lon = np.arctan2(x,z) + t*.7
    rgb = np.full((*x.shape,3), colour, dtype=float)
    if name == 'Sun':
        shade = .83 + .32*z + .09*np.sin(16*lon+np.sin(22*y)*3)*np.cos(20*y)
    elif name == 'Jupiter':
        shade *= .94 + .15*np.sin(25*y+.5*np.sin(3*lon)) + .08*np.cos(49*y)
    elif name == 'Earth':
        land = np.sin(4*lon+5*y)+np.cos(9*y+lon)+.5*np.sin(11*lon)
        rgb[land>.58] = (91,203,135)
        rgb[abs(y)>.83] = (228,248,255)
    pixels = np.clip(rgb*shade[...,None],0,255).astype('uint8')
    return Image.fromarray(np.dstack((pixels,255*(x*x+y*y<=1))).astype('uint8'))

def render(t, yaw=0, tilt=.51, zoom=1, labels=True, speed=1):
    frame = sky.copy()
    pen = ImageDraw.Draw(frame)
    cx, cy = W//2, H//2
    s = math.sin(tilt)
    bodies = [(0,'Sun',cx,cy,round(38*zoom),(255,175,47),0)]
    for name, orbit, radius, colour, rate, phase in planets:
        a = phase + t*rate + yaw
        d = orbit*zoom
        # Rotate the orbital plane about X, then project onto the screen.
        x = round(cx+d*math.cos(a))
        y = round(cy+d*math.sin(a)*s)
        depth = d*math.sin(a)*math.cos(tilt)
        pen.ellipse((cx-d,cy-d*s,cx+d,cy+d*s), outline='#243956')
        bodies.append((depth,name,x,y,round(radius*zoom),colour,a))
    captions = []
    for _, name, x, y, r, colour, a in sorted(bodies):
        if name == 'Sun':
            glow = ImageDraw.Draw(frame,'RGBA')
            for k in range(55,0,-1):
                b = r + k*zoom
                glow.ellipse((x-b,y-b,x+b,y+b),fill=(255,109,15,3))
        if name == 'Saturn':
            rings = [(x-r*f,y-r*f*.34,x+r*f,y+r*f*.34) for f in (1.55,1.72,1.94)]
            for box in rings:
                pen.arc(box,180,360,'#aa9477',max(1,r//9))
        ball = sphere(name,r,colour,a,tilt,t)
        frame.paste(ball,(x-r,y-r),ball)
        if name == 'Saturn':
            for box in rings:
                pen.arc(box,0,180,'#f4d8a8',max(1,r//9))
        if name != 'Sun':
            captions.append((x,y+r+12,name))
    if labels:
        for x,y,name in captions:
            pen.text((x,y),name,'#e1ecff',small,anchor='mm',stroke_width=2,stroke_fill='#040919')
    pen.text((24,17),'O R B I T', '#f2f7ff',title)
    pen.text((26,52),'SOLAR SYSTEM   /   ILLUSTRATIVE SCALE','#82cbff',small)
    pen.text((974,30),f'{speed:g}x' if speed else 'PAUSED','#ffca72',title,anchor='rm')
    pen.text((500,577),'SPACE  pause     |     Arrows  rotate & tilt     |     +/-  zoom     |     [ ]  speed     |     L  labels     |     R  reset',
             '#afc4df',small,anchor='mm')
    return frame

def main():
    import tkinter as tk
    from PIL import ImageTk
    root = tk.Tk()
    root.title('Orbit - 3D Solar System')
    screen = tk.Label(root, borderwidth=0)
    screen.pack()
    t, yaw, tilt, zoom, speed, labels, paused = 0, 0, .51, 1, 1, True, False

    def key(event):
        nonlocal t, yaw, tilt, zoom, speed, labels, paused
        k = event.keysym.lower()
        if k == 'space': paused = not paused
        if k == 'l': labels = not labels
        if k == 'left': yaw -= .1
        if k == 'right': yaw += .1
        if k == 'up': tilt = min(1.57,tilt+.05)
        if k == 'down': tilt = max(.1,tilt-.05)
        if k in ('plus','equal','kp_add'): zoom = min(3,zoom*1.1)
        if k in ('minus','kp_subtract'): zoom = max(.45,zoom/1.1)
        if k == 'bracketleft': speed = max(.125,speed/2)
        if k == 'bracketright': speed = min(8,speed*2)
        if k == 'r':
            t, yaw, tilt, zoom, speed, labels, paused = 0, 0, .51, 1, 1, True, False

    last = time.perf_counter()
    def tick():
        nonlocal t, last
        now = time.perf_counter()
        if not paused:
            t += (now-last)*speed
        last = now
        screen.image = ImageTk.PhotoImage(render(t,yaw,tilt,zoom,labels,0 if paused else speed))
        screen.configure(image=screen.image)
        root.after(16,tick)

    root.bind('<KeyPress>', key)
    tick()
    root.mainloop()

if __name__ == '__main__':
    main()
