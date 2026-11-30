import sys; sys.path.insert(0,'.')
import sheet1 as s1
from sheet1 import *
from common import *
S=s1.S; P=s1.P; add=s1.add; T=s1.T
build(False)
base=''.join(s1.o); s1.o.clear()
add(f'<g opacity="0.30">{base}</g>')
LXo,BX,RXo,TY,WL=s1.LXo,s1.BX,s1.RXo,s1.TY,s1.WL
BR='#8b4a1a'; BL='#1f6fb5'
def pl(pts,c,sw,dash='',op=1):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    add('<polyline points="'+' '.join(f'{P(x,y)[0]:.1f},{P(x,y)[1]:.1f}' for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="{sw}"{d} stroke-linejoin="round" opacity="{op}"/>')
def dot(x,y,r,c,txt=None):
    X,Y=P(x,y); add(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r}" fill="{c}" stroke="#222" stroke-width="1"/>')
    if txt: add(f'<text x="{X:.1f}" y="{Y+3.5:.1f}" font-size="8" fill="#fff" text-anchor="middle" font-weight="bold">{txt}</text>')
tfs={'O':lambda u,v:(LXo+v,TY+WL-u),'N':lambda u,v:(BX+u,TY+v),'E':lambda u,v:(RXo-v,TY+u)}
CX_L,CY_T,CX_R,CY_B=1.8,1.8,40.7,34.3
# collector ring (sanitary)
pl([(CX_L,CY_T),(CX_L,CY_B),(37.2,CY_B)],BR,3.2,'8 4')
pl([(21.25,CY_T),(CX_L,CY_T)],BR,3.2,'8 4'); pl([(21.25,CY_T),(CX_R,CY_T),(CX_R,CY_B),(37.2,CY_B)],BR,3.2,'8 4')
# flow arrows
def arrow(x,y,dx,dy,c=BR):
    X,Y=P(x,y); 
    if dx: add(f'<polygon points="{X},{Y-5} {X+ (9 if dx>0 else -9)},{Y} {X},{Y+5}" fill="{c}"/>')
    else: add(f'<polygon points="{X-5},{Y} {X},{Y+(9 if dy>0 else -9)} {X+5},{Y}" fill="{c}"/>')
arrow(10,CY_T,-1,0); arrow(32,CY_T,1,0); arrow(CX_L,16,0,1); arrow(CX_R,16,0,1); arrow(20,CY_B,1,0); arrow(CX_R,28,0,1)
# stacks per wing + connectors
n=0
for w,tf in tfs.items():
    for u in (0.25,9.5,18.75):
        n+=1
        x,y=tf(u,1.6)
        if w=='O': pl([(x,y),(CX_L,y)],BR,2.2,'5 3')
        if w=='N': pl([(x,y),(x,CY_T)],BR,2.2,'5 3')
        if w=='E': pl([(x,y),(CX_R,y)],BR,2.2,'5 3')
        dot(x,y,8,BR,str(n))
    # wet-wall highlight for the pair
    xa,ya=tf(6.7,0); xb,yb=tf(12.3,3.4)
    X1,Y1=P(min(xa,xb),min(ya,yb)); X2,Y2=P(max(xa,xb),max(ya,yb))
    add(f'<rect x="{X1:.1f}" y="{Y1:.1f}" width="{X2-X1:.1f}" height="{Y2-Y1:.1f}" fill="none" stroke="#b3261e" stroke-width="1.6" stroke-dasharray="5 3"/>')
# lobby stacks
for (lx,ly,t) in ((6.6,0.35,'L1'),(11.85,2.25,'L2'),(14.2,1.3,'L3')):
    x=BX+lx; y=32.0-ly
    pl([(x,y),(x,CY_B)],BR,2.2,'5 3'); dot(x,y,8,BR,t)
# STP
X,Y=P(37.2,33.4); add(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{3.2*S:.1f}" height="{2.0*S:.1f}" fill="#d7e8d0" stroke="#3b6a2c" stroke-width="1.6"/><text x="{X+3.2*S/2:.1f}" y="{Y+2.0*S/2-2:.1f}" font-size="9" text-anchor="middle" font-weight="bold" fill="#2d5a1f">PTAR</text><text x="{X+3.2*S/2:.1f}" y="{Y+2.0*S/2+10:.1f}" font-size="8" text-anchor="middle" fill="#2d5a1f">a dimensionar</text>')
# water supply (blue): acometida at south boundary, ring 0.6 m inside collector
pl([(21.25,36.5),(21.25,CY_B+1.0)],BL,2.4); dot(21.25,36.5,5,BL)
RB=(2.5,2.5,40.0,33.2)
pl([(21.25,33.3),(2.5,33.3),(2.5,2.5),(40.0,2.5),(40.0,33.3),(21.25,33.3)],BL,2.0,'10 4')
for w,tf in tfs.items():
    for u in (0.25,9.5,18.75):
        x,y=tf(u,1.6)
        # branch to bath
        if w=='O': pl([(2.5,y),(x-0.6,y)],BL,1.4)
        if w=='N': pl([(x,2.5),(x,y-0.6)],BL,1.4)
        if w=='E': pl([(40.0,y),(x+0.6,y)],BL,1.4)
for lx in (6.6,11.85,14.2): 
    x=BX+lx; pl([(x+0.6,33.3),(x+0.6,31.0)],BL,1.4)
# labels
T(21.25,0.7,'colector perimetral Ø160 PVC bajo solera (pendiente ≥ 1 %) → PTAR',10,fill=BR,weight='bold')
T(21.25,34.0+0.0,'',9)
T(10.0,34.9,'colector general Ø160 →',9.5,fill=BR,weight='bold')
T(21.25,37.2,'acometida agua (AF) + depósito y grupo de presión (a dimensionar)',9.5,fill=BL,weight='bold')
T(21.25,15.2,'RED DE FONTANERÍA Y SANEAMIENTO · esquema (planta baja; las alturas repiten el trazado)',11,fill='#222',weight='bold')
T(21.25,24.0,'',9)
# panel
W_=1500; H_=int(s1.OY+s1.SH*S+250)
px=s1.OX+s1.SW*S+95
pn=[]
def pt(y,t,size=12,w='normal',fill='#222'): pn.append(f'<text x="{px}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}">{t}</text>')
pt(170,'LEYENDA',14,'bold')
yy=196
pn.append(f'<line x1="{px}" y1="{yy-4}" x2="{px+40}" y2="{yy-4}" stroke="{BR}" stroke-width="3.2" stroke-dasharray="8 4"/>'); pt(yy,'colector Ø160 PVC (pendiente ≥ 1 %)',11.5).__class__; pn[-1]=pn[-1].replace(f'x="{px}"',f'x="{px+50}"')
yy+=26
pn.append(f'<line x1="{px}" y1="{yy-4}" x2="{px+40}" y2="{yy-4}" stroke="{BR}" stroke-width="2.2" stroke-dasharray="5 3"/>'); pt(yy,'ramal Ø110 / bajante a colector',11.5); pn[-1]=pn[-1].replace(f'x="{px}"',f'x="{px+50}"')
yy+=26
pn.append(f'<circle cx="{px+20}" cy="{yy-4}" r="8" fill="{BR}" stroke="#222"/>'); pt(yy,'bajante Ø110 (1-9 alas · L1-L3 lobby)',11.5); pn[-1]=pn[-1].replace(f'x="{px}"',f'x="{px+50}"')
yy+=26
pn.append(f'<line x1="{px}" y1="{yy-4}" x2="{px+40}" y2="{yy-4}" stroke="{BL}" stroke-width="2" stroke-dasharray="10 4"/>'); pt(yy,'anillo de agua fría Ø32 PEAD',11.5); pn[-1]=pn[-1].replace(f'x="{px}"',f'x="{px+50}"')
yy+=26
pn.append(f'<line x1="{px}" y1="{yy-4}" x2="{px+40}" y2="{yy-4}" stroke="{BL}" stroke-width="1.4"/>'); pt(yy,'derivación Ø20 a cada baño',11.5); pn[-1]=pn[-1].replace(f'x="{px}"',f'x="{px+50}"')
yy+=26
pn.append(f'<rect x="{px}" y="{yy-12}" width="40" height="14" fill="none" stroke="#b3261e" stroke-width="1.6" stroke-dasharray="5 3"/>'); pt(yy,'pared húmeda compartida (2|3)',11.5); pn[-1]=pn[-1].replace(f'x="{px}"',f'x="{px+50}"')
yy+=44
pt(yy,'CRITERIOS DE DISEÑO',14,'bold'); yy+=24
for t in ('· Los 24 baños se agrupan en el lado calle de cada ala',' (muro exterior), alineados en vertical.','· 3 bajantes por ala sirven los 8 baños (2 plantas): 9 en total,','  más 3 en el lobby (cocina, WC, spa).','· Baños de suites contiguas espalda con espalda: un hueco','  técnico compartido por 4 baños (2 por planta).','· Colector perimetral al exterior de los muros de calle:','  registros accesibles desde fuera, sin entrar en las suites.','· Ventilación primaria de bajantes a cubierta (Ø75-110).','· ACS por equipo individual o central (a definir con la','  ingeniería MEP); todo sujeto a cálculo y normativa local.'):
    pt(yy,t,11.5); yy+=19
add(''.join(pn))
s1.titleblock(W_,H_,'A-05','Fontanería y saneamiento · esquema','Esc. 1:100 (impresa en A1) · gráfico: 10 m = 220 px','Situación de baños, bajantes y colectores')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(s1.o)+'</svg>'
open(sys.argv[1],'w').write(svg); print(W_,H_)
