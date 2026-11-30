import sys; sys.path.insert(0,'.')
import sheet1 as s1
from common import *
s1.S=22.0; s1.OX=120; s1.OY=170; S=s1.S
s1.o=[]; o=s1.o; add=s1.add; P=s1.P; T=s1.T; PR=s1.PR; PL=s1.PL
dimh=s1.dimh; dimv=s1.dimv; bubble=s1.bubble
MODE=sys.argv[2] if len(sys.argv)>2 else 'gr'
UP=(MODE=='up')
PLUMB=(MODE=='plumb')
SW,SH=48.5,45.25
LXo,BX,RXo=3.0,14.75,45.5
YB0=3.0; YS0=7.75; YS1=30.75
LOB0=30.75
def suite2(upper,gate=True,extra=False):
    s=[]
    s.append(R(0,0,4,7.25,'#ffffff'))
    s.append(R(0,0,4,2.0,'#e4eef6'))
    s.append(R(0,7.25,4,1.5,'#f3efe6','#777',0.03))
    # bath fixtures (walk-in shower without tray, WC, vanity)
    s.append(R(0.1,0.1,1.35,1.8,'#f4f9fc','#555',0.015)); s.append(L(0.1,0.1,1.45,1.9,0.01,'#9ab')); s.append(L(0.1,1.9,1.45,0.1,0.01,'#9ab'))
    s.append(L(1.45,0.1,1.45,1.25,0.045,'#5a9ab8'))                    # fixed glass screen
    s.append(f'<circle cx="0.35" cy="0.5" r="0.06" fill="#444"/>')     # drain / rain head
    s.append(R(1.65,0.05,0.4,0.2,'#fff','#333',0.015)); s.append(E(1.85,0.45,0.17,0.2))       # WC
    s.append(R(2.4,0.05,1.4,0.5,'#fff','#333',0.02)); s.append(E(3.1,0.3,0.2,0.14))          # vanity
    s.append(f'<circle cx="0.0" cy="0.9" r="0.11" fill="#8b4a1a" stroke="#4a2a0a" stroke-width="0.012"/>')   # stack in wet wall
    # room furniture
    s.append(R(0.1,2.15,2.0,0.55,'#efe7d8','#555',0.02)); s.append(L(0.1,2.15,2.1,2.7,0.01,'#999')); s.append(L(2.1,2.15,0.1,2.7,0.01,'#999'))   # wardrobe
    s.append(R(0.1,4.6,2.1,2.0,'#f6f0e4','#444',0.02)); s.append(R(0.14,4.72,0.36,0.72,'#fff','#888',0.01)); s.append(R(0.14,5.76,0.36,0.72,'#fff','#888',0.01))
    s.append(R(0.1,4.1,0.4,0.4,'#e4dccb','#555',0.015)); s.append(R(0.1,6.7,0.4,0.4,'#e4dccb','#555',0.015))
    s.append(R(3.1,4.0,0.8,1.9,'#e8e0d0','#555',0.02)); s.append(R(3.1,4.0,0.2,1.9,'#d8cfbb','#555',0.015))
    s.append(f'<circle cx="1.2" cy="7.9" r="0.2" fill="#fff" stroke="#555" stroke-width="0.015"/>'); s.append(R(0.5,7.55,0.35,0.35,'#e4dccb','#555',0.015)); s.append(R(0.5,8.0,0.35,0.35,'#e4dccb','#555',0.015))
    # planter with gate on ground floor
    if gate and not upper:
        s.append(R(0.1,8.42,1.4,0.28,'#9cc58a','#4d8a3c',0.015)); s.append(R(2.5,8.42,1.4,0.28,'#9cc58a','#4d8a3c',0.015))
        for i in range(4): s.append(L(1.55+i*0.3,8.45,1.55+i*0.3,8.7,0.012,'#999'))   # steps
    else: s.append(R(0.1,8.42,3.8,0.28,'#9cc58a','#4d8a3c',0.015))
    # walls
    if not extra:
        s.append(W(0,0,4,0)); s.append(GAP(2.2,-0.12,1.5,0.24)); s.append(L(2.2,-0.04,3.7,-0.04,0.015,'#2a6f9e')); s.append(L(2.2,0.04,3.7,0.04,0.015,'#2a6f9e'))
        s.append(W(0,0,0,7.25))
    else:
        s.append(R(0,-4,4,4,'#ffffff')); 
        s.append(R(0.1,-3.0,2.1,2.0,'#f6f0e4','#444',0.02)); s.append(R(0.14,-2.88,0.36,0.72,'#fff','#888',0.01)); s.append(R(0.14,-1.84,0.36,0.72,'#fff','#888',0.01))
        s.append(R(2.6,-3.9,1.3,0.55,'#efe7d8','#555',0.02)); s.append(L(2.6,-3.9,3.9,-3.35,0.01,'#999')); s.append(L(3.9,-3.9,2.6,-3.35,0.01,'#999'))
        s.append(W(0,-4,4,-4)); s.append(GAP(1.2,-4.12,1.6,0.24)); s.append(L(1.2,-4.04,2.8,-4.04,0.015,'#2a6f9e')); s.append(L(1.2,-3.96,2.8,-3.96,0.015,'#2a6f9e'))
        s.append(W(0,-4,0,7.25)); s.append(GAP(-0.12,0.3,0.24,1.4)); s.append(L(-0.04,0.3,-0.04,1.7,0.015,'#2a6f9e')); s.append(L(0.04,0.3,0.04,1.7,0.015,'#2a6f9e'))
        s.append(W(4,-4,4,0))
        s.append(W(0,0,2.2,0,0.1)); s.append(W(3.1,0,4,0,0.1)); s.append(R(2.2,-0.05,0.9,0.05,'#8b5a2b','#4a2a0a',0.01)); s.append(R(3.1,-0.12,0.9,0.05,'#c8a070','#8b5a2b',0.01,'stroke-dasharray="0.05 0.03"'))
        pass
    if upper:
        s.append(W(4,0,4,2.15)); s.append(W(4,3.05,4,7.25)); s.append(DOOR(4,3.05,0.9,270,180))
    else: s.append(W(4,0,4,7.25))
    s.append(W(0,7.25,0.4,7.25)); s.append(W(3.6,7.25,4,7.25))
    s.append(L(0.4,7.21,3.6,7.21,0.025,'#2a6f9e')); s.append(L(0.4,7.29,3.6,7.29,0.025,'#2a6f9e')); s.append(R(0.4,7.21,1.6,0.08,'#cfe6f3')); s.append(R(2.0,7.21,1.6,0.08,'#9cc8e2'))
    # bath front partition with sliding door (opens towards slot side wall)
    s.append(W(0,2.0,2.2,2.0,0.1)); s.append(W(3.1,2.0,4,2.0,0.1))
    s.append(R(2.2,1.93,0.9,0.05,'#8b5a2b','#4a2a0a',0.01)); s.append(R(3.1,2.06,0.9,0.05,'#c8a070','#8b5a2b',0.01,'stroke-dasharray="0.05 0.03"')); s.append(L(2.65,2.18,3.5,2.18,0.012,'#8b5a2b'))
    s.append(L(0,8.72,4,8.72,0.05,'#6aa')); s.append(L(4,7.25,4,8.75,0.04,'#6aa'))
    s.append(R(-0.05,7.25,0.1,1.5,'#b5651d'))
    return ''.join(s)
def T_(x,y,a,b): return f'<text x="{x}" y="{y}" font-size="0.3" text-anchor="middle" fill="#7a1f1f" font-weight="bold">{a}</text><text x="{x}" y="{y+0.38}" font-size="0.26" text-anchor="middle" fill="#555">{b}</text>'
def gap_open(): return GAP(-0.13,3.2,0.26,0.9)+L(-0.1,3.2,0.1,3.2,0.02,'#666')+L(-0.1,4.1,0.1,4.1,0.02,'#666')
def wing(seq,matrix,upper):
    parts=[]; u=0; toks=[]
    for t in seq: toks+= ['DM','DN'] if t=='D' else [t]
    for i,t in enumerate(toks):
        if t=='S':
            nxt=toks[i+1] if i+1<len(toks) else None; hi=(nxt=='C')
            sc=suite2(upper)
            parts.append(f'<g transform="translate({u},0)">{sc}</g>' if hi else f'<g transform="translate({u+4},0) scale(-1,1)">{sc}</g>'); u+=4
        elif t=='DM': parts.append(f'<g transform="translate({u+4},0) scale(-1,1)">{suite2(upper)}{gap_open()}</g>'); u+=4
        elif t=='DN': parts.append(f'<g transform="translate({u},0)">{suite2(upper)}{gap_open()}</g>'); u+=4
        else: parts.append(f'<g transform="translate({u},0)">{slot(upper)}</g>'); u+=1.5
    a_,b_,c_,d_,e_,f_=matrix
    return f'<g transform="matrix({a_},{b_},{c_},{d_},{e_:.2f},{f_:.2f})">'+''.join(parts)+'</g>'
def corner(matrix,upper):
    k=1.09375
    p=f'<g transform="translate(4.375,0) scale(-{k},1)">{suite2(upper)}{gap_open()}</g><g transform="translate(4.375,0) scale({k},1)">{suite2(upper)}{gap_open()}</g>'
    a_,b_,c_,d_,e_,f_=matrix
    return f'<g transform="matrix({a_},{b_},{c_},{d_},{e_:.2f},{f_:.2f})">{p}</g>'
add('<defs><pattern id="grass" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#eef5e6"/><circle cx="2" cy="2" r="0.8" fill="#d6e8c8"/><circle cx="6" cy="6" r="0.8" fill="#d6e8c8"/></pattern><pattern id="deck" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#ead9bc"/><line x1="0" y1="4" x2="8" y2="4" stroke="#d6bf9a" stroke-width="0.8"/></pattern><pattern id="trav" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#efe9dd"/><path d="M0 14H14V0" fill="none" stroke="#d9d0bf" stroke-width="0.6"/></pattern></defs>')
PR(0,0,SW,SH,'url(#grass)','#b3261e',1.2,'stroke-dasharray="8 4"')
PR(14.75,11.75,19.0,19.0,'url(#trav)'); PR(11.75,3.0,1.5,27.75,'url(#trav)'); PR(35.25,3.0,1.5,27.75,'url(#trav)')
for yy in range(6,30,4):
    for xx in (14.2,34.2):
        X_,Y_=P(xx,yy); add(f'<circle cx="{X_:.1f}" cy="{Y_:.1f}" r="{0.55*S:.1f}" fill="#8fc27a" stroke="#4d8a3c" stroke-width="1"/>')
PR(3.0,30.75,8.75,10.0,'#cfcfcf','#999',0.8)
for r in range(2):
    for i in range(9):
        X,Y=P(3.0+i*0.97,31.25+r*4.6); add(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{0.97*S:.1f}" height="{2.4*S:.1f}" fill="none" stroke="#fff" stroke-width="0.8"/>')
        if (i+r)%3==0: cx,cy=P(3.0+i*0.97+0.48,31.25+r*4.6+1.2); add(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{0.2*S:.1f}" ry="{0.9*S:.1f}" fill="#333" opacity="0.8"/>')
T(7.4,39.7,'MOTOS · 18 plazas',9.5,fill='#333',weight='bold')
PR(36.75,30.75,8.75,10.0,'#cfcfcf','#999',0.8)
for r in range(2):
    for i in range(3):
        X,Y=P(36.75+i*2.6,30.75+r*5.0); add(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{2.6*S:.1f}" height="{5.0*S:.1f}" fill="none" stroke="#fff" stroke-width="1"/>')
        if (i+r)%2==0: cx,cy=P(36.75+i*2.6+1.3,30.75+r*5.0+2.5); add(f'<rect x="{cx-0.8*S:.1f}" y="{cy-2.0*S:.1f}" width="{1.6*S:.1f}" height="{4.0*S:.1f}" rx="6" fill="{["#dedede","#444","#8a2a2a","#cfcfcf"][(i+r)%4]}" opacity="0.85"/>')
T(41.1,39.7,'COCHES · 6 plazas',9.5,fill='#333',weight='bold')
PR(14.75,40.75,19.0,4.5,'#e4e1da','#bbb',0.6); T(24.25,43.2,'acceso y llegada de clientes · calzada',9.5,fill='#666')
# wings
mO=(0,-S,S,0,s1.OX+LXo*S,s1.OY+YS1*S)
mE=(0,S,-S,0,s1.OX+RXo*S,s1.OY+11.75*S)
mN=(S,0,0,S,s1.OX+BX*S,s1.OY+YB0*S)
mCL=(0,-S,S,0,s1.OX+LXo*S,s1.OY+11.75*S)
mCR=(0,S,-S,0,s1.OX+RXo*S,s1.OY+3.0*S)
add(wing(['S','C','S','S','C','S'],mO,UP)); add(wing(['S','C','S','S','C','S'],mE,UP)); add(wing(['S','C','S','S','C','S'],mN,UP))
import math as _m
def palm(x,y,r=1.1):
    X,Y=P(x,y)
    for k in range(9):
        ang=_m.radians(k*40+10); ex=X+r*S*_m.cos(ang); ey=Y+r*S*_m.sin(ang)
        add(f'<path d="M {X:.1f} {Y:.1f} Q {X+0.55*r*S*_m.cos(ang+0.35):.1f} {Y+0.55*r*S*_m.sin(ang+0.35):.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="#3f7d32" stroke-width="4" stroke-linecap="round"/>')
    add(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="4" fill="#6b4a2a"/>')
def tree(x,y,r,fill='#9fcf86'):
    X,Y=P(x,y); add(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r*S:.1f}" fill="{fill}" fill-opacity="0.8" stroke="#4d8a3c" stroke-width="1.2"/>')
def stones(pts):
    for (x,y) in pts:
        X,Y=P(x,y); add(f'<ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="{0.3*S:.1f}" ry="{0.22*S:.1f}" fill="#d8d2c2" stroke="#aaa" stroke-width="0.8"/>')
# --- IZQUIERDA: zona de meditación con tatami de madera y gong
PR(3.5,3.5,7.75,7.75,'#efe8d6','#d6cba8',0.8); PR(10.0,6.9,1.75,1.4,'#e4dcc6')
PR(4.6,4.7,5.5,5.5,'url(#deck)','#a98b5e',1.0)
for r_ in range(2):
    for i_ in range(6):
        PR(4.75+i_*0.88,5.7+r_*2.3,0.78,1.9,'#e9efe0','#6a8a5a',0.8)
PR(6.9,4.85,0.9,0.6,'#e9efe0','#6a8a5a',0.8)
gx,gy=P(7.35,4.95); add(f'<line x1="{gx-0.5*S:.1f}" y1="{gy+0.35*S:.1f}" x2="{gx-0.5*S:.1f}" y2="{gy-0.45*S:.1f}" stroke="#6b4a2a" stroke-width="3"/><line x1="{gx+0.5*S:.1f}" y1="{gy+0.35*S:.1f}" x2="{gx+0.5*S:.1f}" y2="{gy-0.45*S:.1f}" stroke="#6b4a2a" stroke-width="3"/><line x1="{gx-0.5*S:.1f}" y1="{gy-0.45*S:.1f}" x2="{gx+0.5*S:.1f}" y2="{gy-0.45*S:.1f}" stroke="#6b4a2a" stroke-width="3"/><circle cx="{gx:.1f}" cy="{gy:.1f}" r="{0.36*S:.1f}" fill="#d9b44a" stroke="#8a6d1a" stroke-width="1.5"/>')
for (x,y) in ((4.0,4.0),(10.8,4.0)): palm(x,y)
T(7.4,2.5,'ZONA DE MEDITACIÓN · clases al amanecer',9,fill='#4d7a3c',weight='bold'); T(7.4,11.5,'tatami de madera 5,5 × 5,5 m + gong',8.5,fill='#4d7a3c')
# --- DERECHA: jardín de descanso con columpio, bancos y hamacas
PR(37.0,3.5,7.75,7.75,'#eef5e6','#c7dcb5',0.8)
tree(41.1,6.4,2.3)
sx,sy=P(41.1,6.4)
add(f'<line x1="{sx-0.8*S:.1f}" y1="{sy-0.5*S:.1f}" x2="{sx+0.8*S:.1f}" y2="{sy-0.5*S:.1f}" stroke="#6b4a2a" stroke-width="3"/><line x1="{sx-0.35*S:.1f}" y1="{sy-0.5*S:.1f}" x2="{sx-0.35*S:.1f}" y2="{sy+0.6*S:.1f}" stroke="#555" stroke-width="1"/><line x1="{sx+0.35*S:.1f}" y1="{sy-0.5*S:.1f}" x2="{sx+0.35*S:.1f}" y2="{sy+0.6*S:.1f}" stroke="#555" stroke-width="1"/><rect x="{sx-0.45*S:.1f}" y="{sy+0.55*S:.1f}" width="{0.9*S:.1f}" height="{0.25*S:.1f}" fill="#b58a52" stroke="#6b4a2a"/>')
palm(38.2,4.3); palm(44.0,4.3)
h1,h2=P(38.2,4.3),P(44.0,4.3)
add(f'<path d="M {h1[0]:.1f} {h1[1]:.1f} Q {(h1[0]+h2[0])/2:.1f} {h1[1]+1.4*S:.1f} {h2[0]:.1f} {h2[1]:.1f}" fill="none" stroke="#c0392b" stroke-width="3" stroke-dasharray="6 3"/>')
PR(38.0,9.9,2.4,0.55,'#b58a52','#6b4a2a',1); PR(42.3,9.9,2.4,0.55,'#b58a52','#6b4a2a',1)
stones([(36.9+i*0.9,8.6+ (0.15 if i%2 else -0.15)) for i in range(5)])
for (x,y) in ((37.6,10.6),(44.4,10.6),(37.6,3.8),(44.5,7.6)):
    X_,Y_=P(x,y); add(f'<circle cx="{X_:.1f}" cy="{Y_:.1f}" r="{0.28*S:.1f}" fill="#f4a6c0" stroke="#c0607a"/>')
T(41.1,2.5,'JARDÍN DE DESCANSO · sombra y columpio',9,fill='#4d7a3c',weight='bold'); T(41.1,11.5,'columpio, bancos, hamacas y palmeras',8.5,fill='#4d7a3c')

# lobby
if not UP:
    add(f'<g transform="matrix({S},0,0,{-S},{s1.OX+BX*S:.2f},{s1.OY+40.75*S:.2f})">{lobby()}</g>')
    for (lx,ly,t1,t2) in ((5.6,2.75,'COCINA','25,2 m²'),(3.6,7.0,'COMEDOR / BAR','44,8 m²'),(9.2,7.3,'HALL · RECEPCIÓN','37,0 m²'),(7.7,1.3,'ALM.',''),(9.5,1.3,'ENTRADA',''),(11.3,1.3,'WC',''),(13.2,1.6,'VEST.',''),(15.55,2.9,'TRAT.1',''),(17.85,2.9,'TRAT.2',''),(15.5,6.55,'SALA YOGA','49,0 m²')):
        T(BX+lx,40.75-ly,t1,8.3,fill='#3b2410',weight='bold')
        if t2: T(BX+lx,40.75-ly+0.65,t2,7.8,fill='#3b2410')
# pool + deck
if not UP:
    PR(16.25,13.0,16.0,9.0,'url(#deck)','#a98b5e',0.8); PR(18.25,14.5,12,6,'#bfe0f0','#2a6f9e',1.6); PR(16.25,23.5,16.0,6.0,'url(#deck)','#a98b5e',0.8); PR(18.25,24.0,12,5.0,'#e9efe0','#6a8a5a',1)
    T(24.25,17.4,'PISCINA 12,00 × 6,00 = 72,0 m²',10.5,fill='#0b3d5c',weight='bold'); T(24.25,18.6,'prof. 1,40 m',9,fill='#0b3d5c')
    # numbers
else:
    PR(BX,30.75,19.0,10.0,'#f4f1ea','#555',1,'stroke-dasharray="6 4"'); T(BX+9.5,35.5,'CUBIERTA PLANA DEL LOBBY (+3,80 m)',10,fill='#555',weight='bold'); T(BX+9.5,36.8,'sin uso · acceso solo mantenimiento',9,fill='#777')
    T(24.25,20.5,'PATIO · VACÍO SOBRE PLANTA BAJA',11,fill='#777',weight='bold'); T(24.25,21.8,'(piscina y plataforma de yoga a nivel ±0,00)',9,fill='#888')
def tf_O(u,v): return (LXo+v,YS1-u)
def tf_N(u,v): return (BX+u,YB0+v)
def tf_E(u,v): return (RXo-v,11.75+u)
def tf_CL(u,v): return (LXo+v,11.75-u)
def tf_CR(u,v): return (RXo-v,3.0+u)
base=14 if UP else 0
order=[(tf_O,[2,7.5,11.5,17.0]),(tf_N,[2,7.5,11.5,17.0]),(tf_E,[2,7.5,11.5,17.0])]
n=1+(12 if UP else 0)
for (tf,cs) in order:
    for u in cs:
        x,y=tf(u,4.5); X,Y=P(x,y); add(f'<rect x="{X-13:.1f}" y="{Y-9:.1f}" width="26" height="18" fill="#fff" stroke="#7a1f1f" stroke-width="0.8"/><text x="{X:.1f}" y="{Y+4.5:.1f}" font-size="12" text-anchor="middle" fill="#7a1f1f" font-weight="bold">{n}</text>')
        n+=1
# axes + dims
xs=[LXo,LXo+8.75,BX,BX+19,BX+22,RXo]
for lab,x in zip('ABCDEF',xs): bubble(x,0.2,lab)
dimh(LXo,RXo,YB0,'42,50',-58); dimh(LXo,LXo+8.75,YB0,'8,75',-36); dimh(LXo+8.75,BX,YB0,'3,00',-36); dimh(BX,BX+19,YB0,'19,00',-36); dimh(BX+19,BX+22,YB0,'3,00',-36); dimh(BX+22,RXo,YB0,'8,75',-36)
ub=[0,4,5.5,9.5,13.5,15,19]; lab=['4,00','1,50','4,00','4,00','1,50','4,00']
for a_,b_,t in zip(ub[:-1],ub[1:],lab): dimv(LXo,YS1-b_,YS1-a_,t,-20,9)
dimv(LXo,11.75,YS1,'19,00 (ala lateral)',-46)
dimv(RXo,YB0,YB0+8.75,'8,75 (ala del fondo)',30); dimv(RXo,11.75,YS1,'19,00 (ala lateral)',30); dimv(RXo,YS1,40.75,'10,00 lobby',30)
dimh(0,SW,SH,'parcela 48,50',30); dimv(SW,0,SH,'45,25',70)
TT={'gr':'PLANTA BAJA · nivel ±0,00 m','up':'PLANTA ALTA · nivel +3,00 m','plumb':'SANEAMIENTO Y FONTANERÍA · esquema de principio (planta baja)'}[MODE]

if PLUMB:
    base=''.join(o); o.clear(); o.append('<g opacity="0.28">'+base+'</g>')
    BR='#8b4a1a'; BL='#1f6fb5'
    def pl(pts,c,sw,dash=''):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        add('<polyline points="'+' '.join(f'{P(x,y)[0]:.1f},{P(x,y)[1]:.1f}' for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="{sw}"{d} stroke-linejoin="round"/>')
    def dot(x,y,txt):
        X_,Y_=P(x,y); add(f'<circle cx="{X_:.1f}" cy="{Y_:.1f}" r="8" fill="{BR}" stroke="#222"/><text x="{X_:.1f}" y="{Y_+3.5:.1f}" font-size="8" fill="#fff" text-anchor="middle" font-weight="bold">{txt}</text>')
    CL,CT,CR,CB=1.8,2.0,46.6,42.0
    pl([(CL,CT),(CL,CB),(41.0,CB)],BR,3.2,'8 4'); pl([(CL,CT),(CR,CT),(CR,CB),(44.5,CB)],BR,3.2,'8 4')
    n_=0
    for fn,xy in ((tf_O,lambda u:(3.9,30.75-u)),(tf_N,lambda u:(14.75+u,3.9)),(tf_E,lambda u:(44.6,11.75+u))):
        for u in (0.0,9.5,19.0):
            n_+=1; x,y=xy(u)
            if fn is tf_O: pl([(x,y),(CL,y)],BR,2.2,'5 3')
            elif fn is tf_N: pl([(x,y),(x,CT)],BR,2.2,'5 3')
            else: pl([(x,y),(CR,y)],BR,2.2,'5 3')
            dot(x,y,str(n_))
    for k_,(lx,ly) in enumerate(((6.6,0.35),(11.85,2.25),(14.2,1.3))):
        x=BX+lx; y=40.75-ly; pl([(x,y),(x,CB)],BR,2.2,'5 3'); dot(x,y,f'L{k_+1}')
    X_,Y_=P(41.0,41.2); add(f'<rect x="{X_:.1f}" y="{Y_:.1f}" width="{3.5*S:.1f}" height="{3.0*S:.1f}" fill="#d7e8d0" stroke="#3b6a2c" stroke-width="1.6"/><text x="{X_+1.75*S:.1f}" y="{Y_+1.6*S:.1f}" font-size="10" text-anchor="middle" font-weight="bold" fill="#2d5a1f">PTAR</text>')
    A1,A2,A3,A4=2.6,2.9,45.8,42.9
    pl([(A1,A2),(A1,A4),(A3,A4),(A3,A2),(A1,A2)],BL,2.0,'10 4')
    pl([(24.25,45.25),(24.25,A4)],BL,2.6); dot(24.25,45.25,'AF')
    for fn,xy in ((tf_O,lambda u:(3.9,30.75-u)),(tf_N,lambda u:(14.75+u,3.9)),(tf_E,lambda u:(44.6,11.75+u))):
        for u in (0.0,9.5,19.0):
            x,y=xy(u)
            if fn is tf_O: pl([(A1,y),(x-0.2,y)],BL,1.4)
            elif fn is tf_N: pl([(x,A2),(x,y-0.2)],BL,1.4)
            else: pl([(A3,y),(x+0.2,y)],BL,1.4)
T(24.25,-3.2,TT,16,fill='#111',weight='bold')
W_=1720; H_=int(s1.OY+SH*S+240)
px=s1.OX+SW*S+95
pn=[]
def pt(y,t,size=11.5,w='normal',fill='#222'): pn.append(f'<text x="{px}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}">{t}</text>')
if PLUMB:
    pt(150,'LEYENDA',13.5,'bold'); y=176
    for c,d,t in (('#8b4a1a','8 4','Colector Ø160 PVC (pendiente ≥ 1 %)'),('#8b4a1a','5 3','Ramal Ø110 / bajante a colector'),('#1f6fb5','10 4','Anillo de agua fría Ø32 PEAD'),('#1f6fb5','','Derivación Ø20 a cada baño')):
        pn.append(f'<line x1="{px}" y1="{y-4}" x2="{px+40}" y2="{y-4}" stroke="{c}" stroke-width="3" stroke-dasharray="{d}"/><text x="{px+50}" y="{y}" font-size="11">{t}</text>'); y+=24
    y+=10; pt(y,'CRITERIOS',13.5,'bold'); y+=22
    for t in ('· 24 baños en el lado calle de cada ala, alineados','  en vertical entre planta baja y alta.','· Baños de suites contiguas espalda con espalda:','  9 bajantes Ø110 en las alas (3 por ala) + 3 en el lobby.','· Colector perimetral por fuera de los muros de calle','  con registros accesibles desde el exterior.','· Ventilación primaria de bajantes a cubierta.','· Depuradora (PTAR) y depósito de agua: a dimensionar','  por la ingeniería de instalaciones.','· Acometida de agua en el frente sur.'):
        pt(y,t,10.5); y+=16
else:
    pt(150,'CUADRO DE SUPERFICIES (a ejes)',13.5,'bold')
    rows=[('Suite estándar (incl. balcón)','4,00 × 8,75 = 35,00 m²'),('  baño 4,00 × 2,00 · hab. 4,00 × 5,25 · balcón 4,00 × 1,50','8,00 + 21,00 + 6,00 m²'),('Planta: 12 suites','420,00 m²'),('Lobby (planta baja)','19,00 × 10,00 = 190,00 m²'),('6 escaleras exteriores y rellanos','≈ 54,6 m²'),('Construido total (2 plantas + escaleras + lobby)','≈ 1.084,6 m²'),('Patio central (piscina + plataforma yoga)','19,00 × 19,00 = 361,00 m²'),('Parcela 48,50 × 45,25','2.194,6 m² = 21,9 are')]
    y=174
    for a_,b_ in rows:
        bold=a_.startswith('Suite') or a_.startswith('Parcela') or a_.startswith('Construido')
        pt(y,a_,10.5,'bold' if bold else 'normal'); pt(y+14,b_,10.5,'bold' if bold else 'normal','#444'); y+=31
    y+=6; pt(y,'ESCALERA EXTERIOR',12.5,'bold'); y+=20
    for t in ('· 19 contrahuellas de 15,8 cm · huella 31 cm','· 2R + H = 62,6 cm · ancho 1,20 m','· Recorrido 5,58 m + rellano 1,50 × 1,60 m (+3,00 m)','· Puerta de la suite: 0,90 m en el rellano','· Hueco entre suites: 1,50 m'):
        pt(y,t,10.5); y+=16
    y+=8; pt(y,'NOTAS',12.5,'bold'); y+=20
    for t in ('· Cotas en metros, a ejes. Muros de 20 cm; único','  tabique interior de suite de 10 cm (baño).','· Todas las suites de planta baja abren a su terraza','  y al patio (compuerta de 1,00 m).','· Jardines posteriores: tatami y columpio, sin obra civil.'):
        pt(y,t,10.5); y+=16
add(''.join(pn))
s1.titleblock(W_,H_,{'gr':'A-01','up':'A-02','plumb':'A-05'}[MODE],{'gr':'Planta baja','up':'Planta alta','plumb':'Saneamiento y fontanería'}[MODE],'Esc. 1:100 (impresa en A1) · gráfico: 10 m = 220 px','Petición de presupuesto · anteproyecto')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(o)+'</svg>'
open(sys.argv[1],'w').write(svg); print(W_,H_)
