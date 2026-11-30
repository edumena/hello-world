import math
WALLC='#1b1b1b'
# ---- primitives in local metres (stroke widths in metres) ----
def R(x,y,w,h,fill='none',stroke=None,sw=0.02,extra=''):
    st=f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{st} {extra}/>'
def L(x1,y1,x2,y2,sw=0.02,c='#222',dash=''):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}"{d}/>'
def E(cx,cy,rx,ry,fill='#fff',stroke='#333',sw=0.02):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def W(x1,y1,x2,y2,t=0.2,fill=WALLC,ext=True):
    e=t/2 if ext else 0
    if abs(y1-y2)<1e-9:
        xa,xb=min(x1,x2)-e,max(x1,x2)+e; return R(xa,y1-t/2,xb-xa,t,fill)
    ya,yb=min(y1,y2)-e,max(y1,y2)+e; return R(x1-t/2,ya,t,yb-ya,fill)
def ARC(cx,cy,r,a0,a1,sw=0.02,c='#555'):
    # arc centre (cx,cy), angles in degrees (screen coords, y down), drawn counter-clockwise visually if a1<a0
    x0=cx+r*math.cos(math.radians(a0)); y0=cy+r*math.sin(math.radians(a0))
    x1=cx+r*math.cos(math.radians(a1)); y1=cy+r*math.sin(math.radians(a1))
    sweep=1 if a1>a0 else 0
    return f'<path d="M {x0:.3f} {y0:.3f} A {r} {r} 0 0 {sweep} {x1:.3f} {y1:.3f}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-dasharray="0.06 0.04"/>'
def DOOR(hx,hy,r,a_closed,a_open,sw=0.02):
    """door leaf of length r hinged at (hx,hy); closed angle -> open angle (degrees, screen)"""
    lx=hx+r*math.cos(math.radians(a_open)); ly=hy+r*math.sin(math.radians(a_open))
    return L(hx,hy,lx,ly,0.04,'#444')+ARC(hx,hy,r,a_closed,a_open,sw)
def GAP(x,y,w,h):  # white gap over a wall
    return R(x,y,w,h,'#fff')
# ---- suite (type R: slot on the high-u side, bath on the far low-u side) ----
def suite_R(upper, screen=True):
    s=[]
    s.append(R(0,0,4,7.25,'#ffffff'))
    s.append(R(0,0,2.8,3.4,'#e4eef6'))                       # wet zone
    s.append(R(0,7.25,4,1.5,'#f3efe6','#777',0.03))            # balcony / terrace slab
    # bathroom fixtures
    s.append(R(0.1,0.1,1.2,1.2,'#fff','#333',0.02)); s.append(L(0.1,0.1,1.3,1.3,0.015,'#888')); s.append(E(0.7,0.7,0.05,0.05,'#444','#444',0.01))
    s.append(R(1.5,0.1,1.2,0.5,'#fff','#333',0.02)); s.append(E(1.8,0.38,0.19,0.13)); s.append(E(2.4,0.38,0.19,0.13))
    s.append(R(0.1,1.95,0.2,0.5,'#fff','#333',0.02)); s.append(E(0.6,2.2,0.3,0.2))
    s.append(R(0.1,1.45,0.3,0.3,'none','#8b4a1a',0.02,'stroke-dasharray="0.05 0.03"'))   # shaft
    s.append(f'<circle cx="0.25" cy="1.6" r="0.085" fill="#8b4a1a" stroke="#4a2a0a" stroke-width="0.01"/>')  # soil stack
    # entrance vestibule / wardrobe
    s.append(R(2.9,0.1,1.0,0.55,'#efe7d8','#555',0.02)); s.append(L(2.9,0.1,3.9,0.65,0.01,'#999')); s.append(L(3.9,0.1,2.9,0.65,0.01,'#999'))
    # furniture
    s.append(R(0.1,5.1,2.1,2.0,'#f6f0e4','#444',0.02)); s.append(R(0.14,5.22,0.36,0.72,'#fff','#888',0.01)); s.append(R(0.14,6.26,0.36,0.72,'#fff','#888',0.01))
    s.append(R(0.1,4.65,0.4,0.4,'#e4dccb','#555',0.015))
    s.append(R(3.0,4.1,0.9,1.9,'#e8e0d0','#555',0.02)); s.append(R(3.0,4.1,0.22,1.9,'#d8cfbb','#555',0.015))
    # balcony furniture
    s.append(f'<circle cx="1.2" cy="7.85" r="0.2" fill="#fff" stroke="#555" stroke-width="0.015"/>')
    s.append(R(0.5,7.55,0.35,0.35,'#e4dccb','#555',0.015)); s.append(R(0.5,8.0,0.35,0.35,'#e4dccb','#555',0.015))
    s.append(R(0.1,8.42,3.8,0.28,'#9cc58a','#4d8a3c',0.015))   # planter
    # ---- walls ----
    s.append(W(0,0,4,0))                                         # street wall
    s.append(GAP(1.6,-0.12,0.8,0.24)); s.append(L(1.6,-0.04,2.4,-0.04,0.015,'#2a6f9e')); s.append(L(1.6,0.04,2.4,0.04,0.015,'#2a6f9e'))  # bath window
    s.append(W(0,0,0,7.25))                                      # party / end wall
    if upper:
        s.append(W(4,0,4,2.6)); s.append(W(4,3.5,4,7.25))
        s.append(DOOR(4,3.5,0.9,270,180))                         # main door hinged at south end, opens into suite
    else:
        s.append(W(4,0,4,7.25))
    s.append(W(0,7.25,0.4,7.25)); s.append(W(3.6,7.25,4,7.25))   # piers
    s.append(L(0.4,7.21,3.6,7.21,0.025,'#2a6f9e')); s.append(L(0.4,7.29,3.6,7.29,0.025,'#2a6f9e'))
    s.append(R(0.4,7.21,1.6,0.08,'#cfe6f3')); s.append(R(2.0,7.21,1.6,0.08,'#9cc8e2'))   # sliding glass panels
    # bathroom partition (single wall): L-shape
    s.append(W(0,3.4,1.3,3.4,0.1)); s.append(W(2.1,3.4,2.8,3.4,0.1)); s.append(W(2.8,0,2.8,3.4,0.1))
    s.append(DOOR(1.3,3.4,0.8,0,-90))                            # bath door
    # balcony: railing + privacy screen
    s.append(L(0,8.72,4,8.72,0.05,'#6aa')); s.append(L(4,7.25,4,8.75,0.04,'#6aa'))
    if screen: s.append(R(-0.05,7.25,0.1,1.5,'#b5651d'))
    return ''.join(s)
def slot(upper):
    s=[R(0,0,1.5,8.75,'#eceae4')]
    s.append(R(0,2.39,1.5,1.6,'#d9d9d9' if upper else '#eceae4','#222' if upper else '#999',0.03 if upper else 0.02,'' if upper else 'stroke-dasharray="0.08 0.05"'))
    s.append(R(0.15,3.99,1.2,4.76,'#e8e8e8','#222',0.03))
    for i in range(1,17): s.append(L(0.15,3.99+i*0.28,1.35,3.99+i*0.28,0.012,'#777'))
    # arrow (up direction = towards v smaller)
    ax=0.75
    if upper: s.append(L(ax,4.6,ax,8.2,0.03,'#b3261e'));  s.append(f'<polygon points="{ax-0.14},{8.05} {ax+0.14},{8.05} {ax},{8.35}" fill="#b3261e"/>')
    else: s.append(L(ax,8.2,ax,4.6,0.03,'#b3261e')); s.append(f'<polygon points="{ax-0.14},{4.75} {ax+0.14},{4.75} {ax},{4.45}" fill="#b3261e"/>')
    return ''.join(s)
SEQ=['S','C','S','S','C','S']
def wing_group(upper, matrix, stroke_scale=1):
    """matrix: (a,b,c,d,e,f) mapping local metres to px"""
    parts=[]; u=0
    for i,k in enumerate(SEQ):
        if k=='S':
            slot_hi=(i+1<len(SEQ) and SEQ[i+1]=='C')
            sc=suite_R(upper, screen=True)
            if slot_hi: parts.append(f'<g transform="translate({u},0)">{sc}</g>')
            else: parts.append(f'<g transform="translate({u+4},0) scale(-1,1)">{sc}</g>')
            u+=4
        else:
            parts.append(f'<g transform="translate({u},0)">{slot(upper)}</g>'); u+=1.5
    a,b,c,d,e,f=matrix
    return f'<g transform="matrix({a},{b},{c},{d},{e:.2f},{f:.2f})">'+''.join(parts)+'</g>'

# ---------------- LOBBY (local: x east 0-19, y from south/arrival 0 to north/patio 10) ----------------
def lobby():
    s=[]
    s.append(R(0,0,19,10,'#faf8f3'))
    for (x,y,w,h) in ((0,0,7,3.6),(10.6,0,1.4,2.6),(12,0,2.4,3.0),(7,0,1.4,2.6)): s.append(R(x,y,w,h,'#e4eef6'))
    # equipment / furniture
    s.append(R(1.0,0.45,3.0,1.0,'#fff','#555',0.02,'stroke-dasharray="0.08 0.05"'))      # hood
    s.append(R(1.5,2.0,2.5,0.8,'#fff','#444',0.025)); s.append(R(5.2,0.4,1.5,0.7,'#fff','#444',0.025)); s.append(E(5.6,0.75,0.2,0.2)); s.append(E(6.3,0.75,0.2,0.2))
    for (x,y) in ((2.8,1.7),(5.9,1.9)): s.append(f'<circle cx="{x}" cy="{y}" r="0.06" fill="#555"/>')
    s.append(R(0.2,4.2,0.6,3.2,'#cdb89a','#444',0.02))                                     # bar
    for (x,y) in ((2.2,5.2),(4.2,5.2),(2.2,8.3),(4.2,8.3),(6.1,9.0),(6.1,4.4)): s.append(f'<circle cx="{x}" cy="{y}" r="0.45" fill="#fff" stroke="#555" stroke-width="0.02"/>')
    s.append(R(8.4,5.0,2.2,0.7,'#cdb89a','#444',0.02))                                     # reception desk
    s.append(R(7.3,8.2,1.5,0.8,'#e8e0d0','#555',0.02)); s.append(R(9.6,8.4,0.9,0.9,'#e8e0d0','#555',0.02))
    s.append(R(10.7,0.1,0.25,0.5,'#fff','#333',0.015)); s.append(E(11.15,0.35,0.22,0.17)); s.append(R(11.5,1.7,0.4,0.5,'#fff','#333',0.015)) # accessible WC
    s.append(R(12.1,0.1,1.0,1.0,'#fff','#333',0.02)); s.append(L(12.1,0.1,13.1,1.1,0.012,'#888')); s.append(R(13.3,0.1,0.25,0.5,'#fff','#333',0.015)); s.append(E(13.8,0.35,0.22,0.17)) # spa wet
    s.append(R(15.15,0.55,0.8,2.0,'#f1e6d3','#555',0.02)); s.append(R(17.45,0.55,0.8,2.0,'#f1e6d3','#555',0.02))   # treatment tables
    for r in range(2):
        for i in range(6): s.append(R(12.9+i*0.95,4.2+r*2.7,0.65,1.9,'#e9efe0','#6a8a5a',0.015))                    # yoga mats
    # ---- walls ----
    T=0.25
    s.append(W(0,0,0.8,0,T)); s.append(W(1.8,0,8.4,0,T)); s.append(W(10.6,0,19,0,T))     # south wall (arrival side)
    s.append(W(0,0,0,10,T)); s.append(W(19,0,19,10,T))                                       # side walls
    for (a,b) in ((0,0.5),(6.5,8.4),(10.6,12.5),(18.5,19)): s.append(W(a,10,b,10,T))      # north piers
    for (a,b) in ((0.5,6.5),(12.5,18.5)):
        s.append(L(a,9.93,b,9.93,0.03,'#2a6f9e')); s.append(L(a,10.07,b,10.07,0.03,'#2a6f9e')); s.append(R(a,9.93,(b-a)/2,0.14,'#cfe6f3')); s.append(R((a+b)/2,9.93,(b-a)/2,0.14,'#9cc8e2'))
    s.append(L(8.4,9.93,10.6,9.93,0.03,'#2a6f9e')); s.append(L(8.4,10.07,10.6,10.07,0.03,'#2a6f9e'))   # patio entrance (double door)
    s.append(L(8.4,-0.07,10.6,-0.07,0.03,'#2a6f9e')); s.append(L(8.4,0.07,10.6,0.07,0.03,'#2a6f9e'))   # main entrance
    s.append(DOOR(8.4,0,1.1,0,90)); s.append(DOOR(10.6,0,1.1,180,90))                       # entrance double leaf
    s.append(DOOR(0.8,0,1.0,0,90))                                                        # kitchen service door
    # interior walls
    s.append(W(0,3.6,3.0,3.6,0.15)); s.append(W(4.6,3.6,5.6,3.6,0.15)); s.append(W(6.6,3.6,7,3.6,0.15))
    s.append(W(7,0,7,5.5,0.15)); s.append(W(7,7.3,7,10,0.15))
    s.append(W(12,0,12,5.0,0.15)); s.append(W(12,6.6,12,10,0.15))
    s.append(W(7,2.6,7.4,2.6,0.1)); s.append(W(8.2,2.6,8.4,2.6,0.1)); s.append(W(8.4,0,8.4,2.6,0.1))
    s.append(W(10.6,2.6,10.8,2.6,0.1)); s.append(W(11.6,2.6,12,2.6,0.1)); s.append(W(10.6,0,10.6,2.6,0.1))
    s.append(W(10.6,5.6,10.8,5.6,0.1)); s.append(W(11.6,5.6,12,5.6,0.1)); s.append(W(10.6,5.6,10.6,8.2,0.1)); s.append(W(10.6,8.2,12,8.2,0.1))
    s.append(W(12,3.0,12.4,3.0,0.1)); s.append(W(13.2,3.0,15.0,3.0,0.1)); s.append(W(15.8,3.0,17.3,3.0,0.1)); s.append(W(18.1,3.0,19,3.0,0.1))
    s.append(W(14.4,0,14.4,3.0,0.1)); s.append(W(16.7,0,16.7,3.0,0.1))
    for (hx,hy,a0,a1) in ((7.4,2.6,0,90),(10.8,2.6,0,90),(10.8,5.6,0,-90),(12.4,3.0,0,90),(15.0,3.0,0,90),(17.3,3.0,0,90),(5.6,3.6,180,270)):
        s.append(DOOR(hx,hy,0.8 if hx!=5.6 else 1.0,a0,a1))
    return ''.join(s)
