import sys; sys.path.insert(0,'.')
import bil
from bil import tr, num, titleblock2
bil.LANG=sys.argv[2] if len(sys.argv)>2 else 'es'
import math
o=[]; add=o.append
RED='#b3261e'
CREAM='#f1e8d6'; TEAK='#b57a3c'; GL='#bfe3f0'
def T(x,y,t,size=11,anchor='middle',fill='#222',weight='normal'): add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{t}</text>')
def R(x,y,w,h,fill='none',stroke='#333',sw=1,extra=''): add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def L(x1,y1,x2,y2,c='#333',sw=1,dash=''): add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def hd(x1,x2,y,t,size=10):
    L(x1,y,x2,y,RED,0.8); [L(x,y-7,x,y+7,RED,0.6) or L(x-4,y+4,x+4,y-4,RED,1.2) for x in (x1,x2)]; T((x1+x2)/2,y-4,t,size,fill=RED,weight='bold')
def vd(x,y1,y2,t,size=10):
    L(x,y1,x,y2,RED,0.8); [L(x-7,y,x+7,y,RED,0.6) or L(x-4,y+4,x+4,y-4,RED,1.2) for y in (y1,y2)]
    add(f'<text x="{x-5}" y="{(y1+y2)/2}" font-size="{size}" fill="{RED}" text-anchor="middle" font-weight="bold" transform="rotate(-90 {x-5} {(y1+y2)/2})">{t}</text>')
def level(x,y,txt):
    L(x-14,y,x+14,y,'#333',1); add(f'<polygon points="{x},{y} {x-6},{y-9} {x+6},{y-9}" fill="#333"/>'); T(x+20,y-2,txt,10,'start','#333','bold')
def wavy_edge(x0,x1,ytop,amp=3):
    pts=[]; n=int(x1-x0)
    for i in range(n+1): pts.append((x0+i, ytop-amp*math.sin(i/(x1-x0)*2*math.pi*2)))
    return ' '.join(f'{a:.1f},{b:.1f}' for a,b in pts)
W_=1500
# ---------- 1. SOUTH (arrival) ----------
S=30; ox=130; g=330   # ground y
def X(x): return ox+(x-3.0)*S
def Z(z): return g-z*S
T(40,34,tr('Alzados exteriores · llegada (sur) · lado calle de las alas · lado patio del lobby','Exterior elevations · arrival (south) · street side of the wings · patio side of the lobby'),20,'start','#111','bold')
T(40,56,tr('Dimensiones en metros · cotas de nivel respecto a ±0,00 (planta baja) · acabados indicativos (ver A-08)','Dimensions in metres · levels relative to ±0.00 (ground floor) · finishes indicative (see A-08)'),12,'start','#444')
T(ox,100,tr('ALZADO SUR · fachada de llegada (lobby en primer plano, alas al fondo)','SOUTH ELEVATION · arrival façade (lobby in front, wings behind)'),14,'start','#111','bold')
# back wing silhouette
R(X(11.75),Z(6.3),19*S,6.3*S,'#e9e3d6','#999',0.8)
# side wings end walls (blind)
for (a,b) in ((3.0,11.75),(30.75,39.5)):
    R(X(a),Z(6.3),(b-a)*S,6.3*S,CREAM,'#333',1.6)
    L(X(a),Z(3.0),X(b),Z(3.0),'#999',0.8,'4 3')
    T(X((a+b)/2),Z(3.2),tr('testero ciego (muro de 20 cm)','blind gable wall (20 cm)'),10,fill='#777')
# lobby
R(X(11.75),Z(3.8),19*S,3.8*S,CREAM,'#333',1.6)
for i in range(24):
    x=11.75+0.4+i*0.3
    if x<11.75+7.2 or (11.75+12.0<=x<11.75+18.6): R(X(x),Z(3.5),0.1*S,3.2*S,TEAK,'#8a5a2a',0.4)
R(X(11.75+8.4),Z(2.7),2.2*S,2.65*S,GL,'#2a6f9e',1.5); L(X(11.75+9.5),Z(2.7),X(11.75+9.5),Z(0.05),'#2a6f9e',1.2)
R(X(11.75+7.4),Z(3.45),4.2*S,0.2*S,CREAM,'#333',1.2); R(X(11.75+7.5),Z(3.25),0.2*S,3.25*S,TEAK,'#8a5a2a',0.5); R(X(11.75+11.3),Z(3.25),0.2*S,3.25*S,TEAK,'#8a5a2a',0.5)
R(X(11.75+0.8),Z(2.1),1.0*S,2.1*S,'#a77849','#6b4a2a',1)
R(X(11.75)-8,Z(4.1),19*S+16,0.3*S,CREAM,'#333',1.4)
L(X(3.0)-10,g,X(39.5)+10,g,'#222',3)
# dims
hd(X(3.0),X(11.75),g+34,'8,75'.replace(',',',' if bil.LANG=='es' else '.')); hd(X(11.75),X(30.75),g+34,num(19,2)); hd(X(30.75),X(39.5),g+34,num(8.75,2)); hd(X(3.0),X(39.5),g+62,num(36.5,2)+tr(' (conjunto)',' (overall)'),11)
vd(X(3.0)-30,Z(3.0),Z(0),num(3.0,2)); vd(X(3.0)-30,Z(6.3),Z(3.0),num(3.3,2)); vd(X(39.5)+34,Z(3.8),Z(0),num(3.8,2)+tr(' lobby',' lobby'))
for z,t in ((0,'±0,00'),(3.0,'+3,00'),(3.8,tr('+3,80 cubierta lobby','+3.80 lobby roof')),(6.3,tr('+6,30 cubierta alas','+6.30 wing roof'))):
    level(X(39.5)+110,Z(z),t.replace(',','.') if bil.LANG=='en' else t)
T(X(21.25),Z(3.95),tr('ENTRADA 2,20 m','ENTRANCE 2.20 m'),9,fill='#2a6f9e',weight='bold')
# ---------- 2. NORTH / outer side of a wing ----------
S2=40; ox2=150; g2=g+420
def X2(u): return ox2+u*S2
def Z2(z): return g2-z*S2
T(ox,g+110,tr('ALZADO LADO CALLE · cara exterior de cada ala (igual en las 3 alas) · 19,00 m','STREET-SIDE ELEVATION · outer face of each wing (same on all 3 wings) · 19.00 m'),14,'start','#111','bold')
R(X2(0),Z2(6.3),19*S2,6.3*S2,CREAM,'#333',1.6)
L(X2(0),Z2(3.0),X2(19),Z2(3.0),'#999',0.8,'4 3')
for (a,b) in ((4,5.5),(13.5,15)):
    R(X2(a),Z2(6.3),(b-a)*S2,6.3*S2,'#3a3a3a','#222',1.2)
    R(X2(a)+2,Z2(3.0)+0,(b-a)*S2-4,3.0*S2,'#555','none',0); T(X2((a+b)/2),Z2(3.2),tr('hueco 1,50','void 1.50'),8.5,fill='#ddd')
for u in (1.6,7.1,11.1,16.6):
    for z0 in (1.8,4.8):
        R(X2(u),Z2(z0+0.6),0.8*S2,0.6*S2,GL,'#2a6f9e',1.4)
add(f'<polygon points="{wavy_edge(X2(0)-4,X2(19)+4,Z2(6.3),2)} {X2(19)+4:.1f},{Z2(6.0):.1f} {X2(0)-4:.1f},{Z2(6.0):.1f}" fill="{CREAM}" stroke="#333" stroke-width="1.6"/>')
L(X2(0)-10,g2,X2(19)+10,g2,'#222',3)
xs=[0,4,5.5,9.5,13.5,15,19]
for a,b in zip(xs[:-1],xs[1:]): hd(X2(a),X2(b),g2+30,num(b-a,2),9)
hd(X2(0),X2(19),g2+58,num(19,2)+tr(' (a ejes)',' (axis to axis)'),11)
vd(X2(0)-30,Z2(3.0),Z2(0),num(3.0,2)); vd(X2(0)-30,Z2(6.3),Z2(3.0),num(3.3,2))
for z,t in ((0,'±0,00'),(3.0,'+3,00'),(6.3,'+6,30')): level(X2(19)+80,Z2(z),t.replace(',','.') if bil.LANG=='en' else t)
T(X2(0),g2+88,tr('Ventanas altas de baño 0,80 × 0,60 m (antepecho +1,80 m en ambas plantas) · huecos de escalera de 1,50 m libres entre suites.','High bath windows 0.80 × 0.60 m (sill +1.80 m on both floors) · 1.50 m stair voids between suites.'),10.5,'start','#2a6f9e')
# ---------- 3. LOBBY patio side ----------
S3=40; ox3=ox2+19*S2+330; g3=g2
if ox3+19*S3>W_-40: S3=30; ox3=ox2+19*S2+260
# place under instead
y3=g2+190; g3=y3+3.8*40+30
ox3=150; S3=40
def X3(x): return ox3+x*S3
def Z3(z): return g3-z*S3
T(ox,y3-20,tr('ALZADO DEL LOBBY · lado patio/piscina · 19,00 m','LOBBY ELEVATION · patio/pool side · 19.00 m'),14,'start','#111','bold')
R(X3(0),Z3(3.8),19*S3,3.8*S3,CREAM,'#333',1.6)
for (a,b) in ((0.5,6.5),(12.5,18.5)):
    R(X3(a),Z3(2.6),(b-a)*S3,2.55*S3,GL,'#2a6f9e',1.4); L(X3((a+b)/2),Z3(2.6),X3((a+b)/2),Z3(0.05),'#2a6f9e',1.2)
    T(X3((a+b)/2),Z3(1.3),tr('corredera de vidrio 6,00 × 2,60','sliding glass 6.00 × 2.60'),9,fill='#2a6f9e')
R(X3(8.4),Z3(2.6),2.2*S3,2.55*S3,GL,'#2a6f9e',1.4); L(X3(9.5),Z3(2.6),X3(9.5),Z3(0.05),'#2a6f9e',1.2); T(X3(9.5),Z3(1.3),tr('puerta doble 2,20','double door 2.20'),8.5,fill='#2a6f9e')
R(X3(-0.4),Z3(4.1),19.8*S3,0.3*S3,CREAM,'#333',1.4)
L(X3(-0.5),g3,X3(19.5),g3,'#222',3)
for a,b in ((0,0.5),(0.5,6.5),(6.5,8.4),(8.4,10.6),(10.6,12.5),(12.5,18.5),(18.5,19)): hd(X3(a),X3(b),g3+28,num(b-a,2),8.5)
hd(X3(0),X3(19),g3+54,num(19,2),11)
vd(X3(0)-26,Z3(3.8),Z3(0),num(3.8,2)); level(X3(19)+70,Z3(0),'±0,00'.replace(',','.') if bil.LANG=='en' else '±0,00'); level(X3(19)+70,Z3(3.8),'+3,80'.replace(',','.') if bil.LANG=='en' else '+3,80')
H_=int(g3+250)
titleblock2(add,W_,H_,'A-07',tr('Alzados exteriores','Exterior elevations'),tr('Sur (llegada) · lado calle de las alas · lobby lado patio','South (arrival) · street side of wings · lobby patio side'),tr('Esc. 1:100 · 1:75 (impresa en A1)','Scale 1:100 · 1:75 (A1 print)'))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(o)+'</svg>'
open(sys.argv[1],'w').write(svg); print(W_,H_)
