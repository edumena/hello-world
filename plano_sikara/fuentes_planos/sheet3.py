import sys; sys.path.insert(0,'.')
import sheet1 as s1
from sheet1 import *
from common import *
s1.S=62.0; s1.OX=330; s1.OY=230; S=s1.S
s1.o=[]; o=s1.o
add=s1.add; P=s1.P; T=s1.T
W_=1500; H_=1650
add('<defs><pattern id="grass" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#eef5e6"/></pattern></defs>')
T(5.5,-3.0,'SUITE TIPO · pareja de suites con pared húmeda compartida (p. ej. suites 18 y 19; igual en todas las alas) · PLANTA ALTA',15,fill='#111',weight='bold')
# group: slot | suite L | suite R | slot
g=[f'<g transform="translate(0,0)">{slot(True)}</g>',
   f'<g transform="translate(5.5,0) scale(-1,1)">{suite_R(True)}</g>',
   f'<g transform="translate(5.5,0)">{suite_R(True)}</g>',
   f'<g transform="translate(9.5,0)">{slot(True)}</g>']
add(f'<g transform="matrix({S},0,0,{S},{s1.OX},{s1.OY})">'+''.join(g)+'</g>')
RED='#b3261e'
# dims
for a,b,t in ((0,1.5,'1,50'),(1.5,5.5,'4,00'),(5.5,9.5,'4,00'),(9.5,11.0,'1,50')): dimh(a,b,0,t,-26,11)
dimh(0,11.0,0,'11,00 (a ejes)',-58,12)
dimv(0,0,3.4,'3,40',-30,11); dimv(0,3.4,7.25,'3,85',-30,11); dimv(0,7.25,8.75,'1,50',-30,11); dimv(0,0,8.75,'8,75',-62,12)
dimh(5.5,8.3,8.75,'2,80 baño',64,10); dimh(8.3,9.5,8.75,'1,20 vestidor',64,10); dimh(2.7,5.5,8.75,'2,80 baño',64,10); dimh(1.5,2.7,8.75,'1,20',64,10)
dimv(9.5,0,3.4,'3,40 (baño)',34,10)
# room names (suite R at x 5.5..9.5)
def lab(x,y,t1,t2='',size=10,w='bold',fill='#222'):
    T(x,y,t1,size,fill=fill,weight=w)
    if t2: T(x,y+0.28,t2,9,fill='#555')
for (x0,mir) in ((5.5,False),(5.5,True)):
    if not mir:
        lab(5.5+1.4,1.25,'BAÑO','9,52 m²'); lab(5.5+3.4,2.05,'VESTIDOR','4,08 m²',9); lab(5.5+2.0,5.9-0.2,'DORMITORIO-SALA','15,40 m² (abierto)',9.5); lab(5.5+2.0,8.2,'BALCÓN 6,00 m²','',9)
    else:
        lab(5.5-1.4,1.25,'BAÑO','9,52 m²'); lab(5.5-3.4,2.05,'VESTIDOR','4,08 m²',9); lab(5.5-2.0,5.9-0.2,'DORMITORIO-SALA','15,40 m² (abierto)',9.5); lab(5.5-2.0,8.2,'BALCÓN 6,00 m²','',9)
# plumbing stacks highlighted
for x in (5.25,5.75):
    X,Y=P(x,1.6); add(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="8" fill="#8b4a1a" stroke="#4a2a0a" stroke-width="1.5"/>')
X,Y=P(5.5,1.6); add(f'<rect x="{X-22:.1f}" y="{Y-16:.1f}" width="44" height="32" fill="none" stroke="#8b4a1a" stroke-width="1.5" stroke-dasharray="4 3"/>')
# callouts
def callout(x,y,tx,ty,text,anchor='start'):
    X,Y=P(x,y); X2,Y2=P(tx,ty)
    add(f'<line x1="{X:.1f}" y1="{Y:.1f}" x2="{X2:.1f}" y2="{Y2:.1f}" stroke="#333" stroke-width="0.8"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="2.5" fill="#333"/><text x="{X2+(6 if anchor=="start" else -6):.1f}" y="{Y2+4:.1f}" font-size="10.5" text-anchor="{anchor}" fill="#222">{text}</text>')
callout(5.5,1.6,5.5,-1.9,'pared húmeda compartida: 2 bajantes Ø110 a 0,50 m → un único hueco técnico (registro 0,60 × 0,60)','middle')
callout(7.0,0.35,10.4,-1.3,'lavabo doble 1,20 × 0,50 (AF + ACS)')
callout(4.8,0.7,0.9,-1.3,'ducha 1,20 × 1,20 (desagüe central Ø50)','end')
callout(4.9,2.2,0.7,3.2,'inodoro suspendido + cisterna empotrada','end')
callout(8.0,0.0,10.4,0.2,'ventana alta de ventilación 0,80 × 0,60 (muro de calle)')
callout(9.0,0.35,10.4,1.1,'armario 1,00 × 0,55')
callout(8.2,3.05,10.4,2.2,'puerta de baño 0,80 (tabique de 10 cm, único)')
callout(9.5,3.05,11.0,3.4,'puerta de entrada 0,90 desde el rellano')
callout(4.0,6.1,0.5,5.6,'cama 2,00 × 2,10 (cabecero en el muro medianero)','end')
callout(8.7,5.0,10.4,5.4,'sofá 0,90 × 1,90')
callout(7.3,7.25,10.4,7.0,'puerta corredera de vidrio 3,20 m (piso a techo)')
callout(5.5,8.1,0.5,9.3,'pantalla de lamas de teca entre balcones (muro medianero)','end')
# notes block
y0=11.3
notes=['DISTRIBUCIÓN: se entra por la puerta del rellano (muro de escalera) a un pequeño vestidor; de frente queda el baño, separado por el único tabique interior de la suite (en L, 10 cm).',
'Al girar a la izquierda se abre el espacio único: dormitorio al fondo, balcón junto a la cama (fachada de cristal al patio) y zona de estar.',
'Los baños de las suites contiguas quedan espalda con espalda sobre el muro medianero (2|3, 6|7, 10|11 …) y en vertical entre planta baja y alta:',
'  → 9 bajantes en total para 24 baños (3 por ala), colector enterrado por el lado calle y ventilación en cubierta. Ahorro de tuberías y de tabiques.',
'Planta baja: igual distribución; el acceso se hace por la puerta corredera desde la terraza (el muro del lado escalera no lleva puerta).']
for i,t in enumerate(notes): T(-4.0,y0+i*0.36,t,11,'start','#222','normal' if i not in (3,) else 'bold')
# legend table (right)
lx=330; ly=1130
add(f'<text x="{lx}" y="{ly-20}" font-size="14" font-weight="bold">CUADRO DE SUPERFICIES DE LA SUITE (a ejes)</text>')
rows=[('Baño','2,80 × 3,40','9,52'),('Vestidor / entrada','1,20 × 3,40','4,08'),('Dormitorio-sala (abierto)','4,00 × 3,85','15,40'),('Balcón (terraza en PB)','4,00 × 1,50','6,00'),('TOTAL SUITE','4,00 × 8,75','35,00')]
for i,(a,b,c) in enumerate(rows):
    yy=ly+i*26; w='bold' if i==4 else 'normal'
    add(f'<text x="{lx}" y="{yy}" font-size="12" font-weight="{w}">{a}</text><text x="{lx+230}" y="{yy}" font-size="12" font-weight="{w}">{b} m</text><text x="{lx+380}" y="{yy}" font-size="12" font-weight="{w}" text-anchor="end">{c} m²</text>')
H_=1520
s1.titleblock(W_,H_,'A-03','Suite tipo · detalle 1:20','Esc. 1:20 (impresa en A2) · gráfico: 1 m = 62 px','Pared húmeda compartida y situación de bajantes')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(o)+'</svg>'
open(sys.argv[1],'w').write(svg); print(W_,H_)
