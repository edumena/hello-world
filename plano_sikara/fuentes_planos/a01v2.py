import sys; sys.path.insert(0,'.')
import sheet1 as s1
from common import *
s1.S=22.0; s1.OX=120; s1.OY=170; S=s1.S
s1.o=[]; o=s1.o; add=s1.add; P=s1.P; T=s1.T; PR=s1.PR; PL=s1.PL
dimh=s1.dimh; dimv=s1.dimv; bubble=s1.bubble
UP=(len(sys.argv)>2 and sys.argv[2]=='up')
SW,SH=42.5,44.0
LXo,BX,RXo=3.0,11.75,39.5
YB0=3.0; YS0=7.75; YS1=30.75          # back wing north face; side wings north/south ends
LOB0=20.75
def suite2(upper,gate=True):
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
    s.append(W(0,0,4,0)); s.append(GAP(2.2,-0.12,1.5,0.24)); s.append(L(2.2,-0.04,3.7,-0.04,0.015,'#2a6f9e')); s.append(L(2.2,0.04,3.7,0.04,0.015,'#2a6f9e'))
    s.append(W(0,0,0,7.25))
    if upper:
        s.append(W(4,0,4,2.5)); s.append(W(4,3.4,4,7.25)); s.append(DOOR(4,3.4,0.9,270,180))
    else: s.append(W(4,0,4,7.25))
    s.append(W(0,7.25,0.4,7.25)); s.append(W(3.6,7.25,4,7.25))
    s.append(L(0.4,7.21,3.6,7.21,0.025,'#2a6f9e')); s.append(L(0.4,7.29,3.6,7.29,0.025,'#2a6f9e')); s.append(R(0.4,7.21,1.6,0.08,'#cfe6f3')); s.append(R(2.0,7.21,1.6,0.08,'#9cc8e2'))
    # bath front partition with sliding door (opens towards slot side wall)
    s.append(W(0,2.0,2.2,2.0,0.1)); s.append(W(3.1,2.0,4,2.0,0.1))
    s.append(R(2.2,1.93,0.9,0.05,'#8b5a2b','#4a2a0a',0.01)); s.append(R(3.1,2.06,0.9,0.05,'#c8a070','#8b5a2b',0.01,'stroke-dasharray="0.05 0.03"')); s.append(L(2.65,2.18,3.5,2.18,0.012,'#8b5a2b'))
    s.append(L(0,8.72,4,8.72,0.05,'#6aa')); s.append(L(4,7.25,4,8.75,0.04,'#6aa'))
    s.append(R(-0.05,7.25,0.1,1.5,'#b5651d'))
    return ''.join(s)
def gap_open(): return GAP(-0.13,3.2,0.26,0.9)+L(-0.1,3.2,0.1,3.2,0.02,'#666')+L(-0.1,4.1,0.1,4.1,0.02,'#666')
def wing(seq,matrix,upper):
    parts=[]; u=0; n=len(seq); k=0
    toks=[]
    for t in seq:
        if t=='D': toks+=['DM','DN']
        else: toks.append(t)
    for i,t in enumerate(toks):
        if t=='S':
            nxt=toks[i+1] if i+1<len(toks) else None
            hi=(nxt=='C')
            sc=suite2(upper)
            parts.append(f'<g transform="translate({u},0)">{sc}</g>' if hi else f'<g transform="translate({u+4},0) scale(-1,1)">{sc}</g>'); u+=4
        elif t=='DM':
            parts.append(f'<g transform="translate({u+4},0) scale(-1,1)">{suite2(upper)}{gap_open()}</g>'); u+=4
        elif t=='DN':
            parts.append(f'<g transform="translate({u},0)">{suite2(upper)}{gap_open()}</g>'); u+=4
        else:
            parts.append(f'<g transform="translate({u},0)">{slot(upper)}</g>'); u+=1.5
    a,b,c,d,e,f=matrix
    return f'<g transform="matrix({a},{b},{c},{d},{e:.2f},{f:.2f})">'+''.join(parts)+'</g>'
add('<defs><pattern id="grass" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#eef5e6"/><circle cx="2" cy="2" r="0.8" fill="#d6e8c8"/><circle cx="6" cy="6" r="0.8" fill="#d6e8c8"/></pattern><pattern id="deck" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#ead9bc"/><line x1="0" y1="4" x2="8" y2="4" stroke="#d6bf9a" stroke-width="0.8"/></pattern><pattern id="trav" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#efe9dd"/><path d="M0 14H14V0" fill="none" stroke="#d9d0bf" stroke-width="0.6"/></pattern></defs>')
PR(0,0,SW,SH,'url(#grass)','#b3261e',1.2,'stroke-dasharray="8 4"')
PR(BX,11.75,19,9.0,'url(#trav)')
# south strip + parking
PR(3.0,30.75,36.5,2.25,'#e4e1da','#bbb',0.6); T(21.25,32.3,'acera / llegada de clientes',9,fill='#666')
PR(3.0,33.0,15.6,5.0,'#cfcfcf','#999',0.8)
for i in range(6):
    X,Y=P(3.0+i*2.6,33.0); add(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{2.6*S:.1f}" height="{5.0*S:.1f}" fill="none" stroke="#fff" stroke-width="1"/>')
    cx,cy=P(3.0+i*2.6+1.3,35.5); add(f'<rect x="{cx-0.8*S:.1f}" y="{cy-2.0*S:.1f}" width="{1.6*S:.1f}" height="{4.0*S:.1f}" rx="6" fill="{["#dedede","#444","#8a2a2a","#cfcfcf","#2a4a6a","#bbb"][i]}" opacity="0.85"/>') if i in (0,2,5) else None
T(10.8,38.9,'APARCAMIENTO COCHES · 6 plazas 2,60 × 5,00 m',9.5,fill='#333',weight='bold')
PR(26.0,33.0,12.6,2.4,'#cfcfcf','#999',0.8)
for i in range(14):
    X,Y=P(26.0+i*0.9,33.0); add(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{0.9*S:.1f}" height="{2.4*S:.1f}" fill="none" stroke="#fff" stroke-width="0.8"/>')
    if i in (1,4,5,9,12): cx,cy=P(26.0+i*0.9+0.45,34.2); add(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{0.2*S:.1f}" ry="{0.9*S:.1f}" fill="#333" opacity="0.8"/>')
T(32.3,36.2,'APARCAMIENTO MOTOS · 14 plazas 0,90 × 2,40 m',9.5,fill='#333',weight='bold')
PR(3.0,38.0,36.5,4.5,'#d9d9d9','#aaa',0.6); T(21.25,40.6,'calzada de acceso y maniobra 4,50 m',9.5,fill='#555')
T(21.25,36.8,'recogida',9,fill='#666'); T(21.25,37.6,'de clientes',9,fill='#666')
# wings
mO=(0,-S,S,0,s1.OX+LXo*S,s1.OY+YS1*S)
mE=(0,S,-S,0,s1.OX+RXo*S,s1.OY+YS0*S)
mN=(S,0,0,S,s1.OX+BX*S,s1.OY+YB0*S)
add(wing(['S','C','S','S','C','D'],mO,UP)); add(wing(['D','C','S','S','C','S'],mE,UP)); add(wing(['S','C','S','S','C','S'],mN,UP))
# lobby
add(f'<g transform="matrix({S},0,0,{-S},{s1.OX+BX*S:.2f},{s1.OY+30.75*S:.2f})">{lobby()}</g>')
for (lx,ly,t1,t2) in ((5.6,2.75,'COCINA','25,2 m²'),(3.6,7.0,'COMEDOR / BAR','44,8 m²'),(9.2,7.3,'HALL · RECEPCIÓN','37,0 m²'),(7.7,1.3,'ALM.',''),(9.5,1.3,'ENTRADA',''),(11.3,1.3,'WC',''),(13.2,1.6,'VEST.',''),(15.55,2.9,'TRAT.1',''),(17.85,2.9,'TRAT.2',''),(15.5,6.55,'SALA YOGA','49,0 m²')):
    T(BX+lx,30.75-ly,t1,8.3,fill='#3b2410',weight='bold')
    if t2: T(BX+lx,30.75-ly+0.65,t2,7.8,fill='#3b2410')
# pool + deck
PR(13.5,12.0,15.5,8.2,'url(#deck)','#a98b5e',0.8); PR(15.25,13.1,12,6,'#bfe0f0','#2a6f9e',1.6)
T(21.25,16.2,'PISCINA 12,00 × 6,00 = 72,0 m²',10.5,fill='#0b3d5c',weight='bold'); T(21.25,17.4,'prof. 1,40 m',9,fill='#0b3d5c')
# numbers
nums=[]
def tf_O(u,v): return (LXo+v,YS1-u)
def tf_N(u,v): return (BX+u,YB0+v)
def tf_E(u,v): return (RXo-v,YS0+u)
base=13 if UP else 1
n=base
# left wing centres from south: 2,7.5,11.5,(17.0 double -> two modules) ; unit 4 centre u=19
for (tf,cs) in ((tf_O,[2,7.5,11.5,19.0]),(tf_N,[2,7.5,11.5,17.0]),(tf_E,[4.0,11.5,15.5,21.0])):
    for u in cs:
        x,y=tf(u,4.5); X,Y=P(x,y); add(f'<rect x="{X-13:.1f}" y="{Y-9:.1f}" width="26" height="18" fill="#fff" stroke="#7a1f1f" stroke-width="0.8"/><text x="{X:.1f}" y="{Y+4.5:.1f}" font-size="12" text-anchor="middle" fill="#7a1f1f" font-weight="bold">{n}</text>')
        n+=1
for (tf,u) in ((tf_O,19.0),(tf_E,4.0)):
    x,y=tf(u,5.6); X,Y=P(x,y); add(f'<text x="{X:.1f}" y="{Y+14:.1f}" font-size="8.5" text-anchor="middle" fill="#7a1f1f" font-weight="bold">2 hab. · 70 m²</text>')
# axes + dims
xs=[LXo,BX,BX+19,RXo]; 
for lab,x in zip('ABCD',xs): bubble(x,-0.9,lab)
for lab,y in zip('1234',[YB0,YS0,LOB0,YS1]): bubble(-1.2,y,lab)
dimh(LXo,RXo,YB0,'36,50',-62); dimh(LXo,BX,YB0,'8,75',-40); dimh(BX,BX+19,YB0,'19,00',-40); dimh(BX+19,RXo,YB0,'8,75',-40)
ub=[0,4,5.5,9.5,13.5,15,19]; lab=['4,00','1,50','4,00','4,00','1,50','4,00']
for a,b,t in zip(ub[:-1],ub[1:],lab): dimh(BX+a,BX+b,YB0,t,-18,9)
dimv(LXo,YB0,YS1,'27,75',-78); dimv(LXo,YS0,YS1,'23,00 (ala lateral)',-52)
uo=[0,4,5.5,9.5,13.5,15,23]; lo=['4,00','1,50','4,00','4,00','1,50','8,00']
for a,b,t in zip(uo[:-1],uo[1:],lo): dimv(LXo,YS1-b,YS1-a,t,-24,9)
dimv(RXo,YB0,YS0,'4,75',36); dimv(RXo,YS0,LOB0,'13,00',36); dimv(RXo,LOB0,YS1,'10,00 lobby',36); dimv(BX+19+0.0,11.75,LOB0,'9,00 patio',-6) if False else None
dimh(0,SW,SH,'parcela 42,50',30); dimv(SW,0,SH,'44,00',70)
T(21.25,-3.2,'PLANTA ALTA · nivel +3,00 m' if UP else 'PLANTA BAJA · nivel ±0,00 m · propuesta v2',16,fill='#111',weight='bold')
# panel
W_=1500; H_=int(s1.OY+SH*S+240)
px=s1.OX+SW*S+95
pn=[]
def pt(y,t,size=11.5,w='normal',fill='#222'): pn.append(f'<text x="{px}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}">{t}</text>')
pt(150,'CUADRO DE SUPERFICIES (a ejes)',13.5,'bold')
rows=[('Módulo / suite estándar','4,00 × 8,75 = 35,00 m²'),('  · baño de pared a pared','4,00 × 2,00 = 8,00 m²'),('  · habitación abierta','4,00 × 5,25 = 21,00 m²'),('  · balcón / terraza','4,00 × 1,50 = 6,00 m²'),('Unidad 2 hab. (esquinas 4 y 9)','8,00 × 8,75 = 70,00 m²'),('Planta baja: 14 módulos','490,00 m²'),('Lobby (19,00 × 10,00)','190,00 m²'),('Huella edificada (3 alas + lobby)','758,75 m²'),('Patio y piscina 19,00 × 9,00','171,00 m²'),('Parcela 42,50 × 44,00','1.870,00 m² = 18,7 are')]
y=174
for a,b in rows:
    bold=a.startswith('Módulo') or a.startswith('Unidad') or a.startswith('Parcela')
    pt(y,a,11,'bold' if bold else 'normal'); pt(y+14,b,11,'bold' if bold else 'normal','#444'); y+=33
y+=6; pt(y,'CAMBIOS RESPECTO A LA VERSIÓN ANTERIOR',12.5,'bold'); y+=20
for t in ('· Baño de pared a pared al fondo (lado calle): 8,00 m²','  en lugar de 13,6 m² baño+vestidor. Ducha sin plato,','  puerta corredera en el lateral, ventana alta al exterior.','· Ala del fondo retrasada 4,75 m: las alas laterales','  terminan en el patio y todas las habitaciones de PB','  se abren a su terraza (compuerta de 1,00 m).','· Esquinas 4 y 9: dos módulos unidos (2 habitaciones,','  2 baños, terraza privada de 12 m²).','· Aparcamiento: coches (6) y motos (14) delante.'):
    pt(y,t,10.5); y+=16
add(''.join(pn))
s1.titleblock(W_,H_,'A-01 v2','Planta baja · propuesta v2','Esc. 1:100 (impresa en A1) · gráfico: 10 m = 220 px','Baño al fondo · esquinas 2 hab. · aparcamiento coches/motos')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(o)+'</svg>'
open(sys.argv[1],'w').write(svg); print(W_,H_)
