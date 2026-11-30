import sys; sys.path.insert(0,'.')
import sheet1 as s1
from sheet1 import *
from common import *
s1.S=46.0; s1.OX=130; s1.OY=210; S=s1.S
s1.o=[]; o=s1.o; add=s1.add; P=s1.P; T=s1.T
W_=1500; H_=1120
def LP(x,y): return P(x,10-y)         # lobby local (x east, y from south) -> sheet px
def LT(x,y,t,size=10,anchor='middle',fill='#3b2410',weight='bold'):
    X,Y=LP(x,y); add(f'<text x="{X:.1f}" y="{Y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{t}</text>')
T(9.5,-3.9,'LOBBY · planta baja (nivel ±0,00) · comedor, recepción y spa/yoga · altura libre 3,40 m',15,fill='#111',weight='bold')
add(f'<g transform="matrix({S},0,0,{-S},{s1.OX},{s1.OY+10*S})">{lobby()}</g>')
rooms=[(5.6,2.75,'COCINA','7,00 × 3,60 = 25,2 m²'),(3.5,7.0,'COMEDOR / BAR','7,00 × 6,40 = 44,8 m²'),(9.5,1.3,'ENTRADA','2,2 × 2,6'),(7.7,1.1,'ALMACÉN','1,4 × 2,6'),(11.3,1.1,'WC','1,4 × 2,6'),(9.2,7.3,'HALL · RECEPCIÓN','5,00 × 7,40 = 37,0 m²'),(13.2,2.2,'VESTUARIO','2,4 × 3,0'),(15.55,2.9,'TRATAM. 1','2,3 × 3,0'),(17.85,2.9,'TRATAM. 2','2,3 × 3,0'),(15.5,6.55,'SALA DE YOGA','7,00 × 7,00 = 49,0 m²')]
for (x,y,a,b) in rooms:
    LT(x,y,a,9.5); LT(x,y-0.38,b,8.2,fill='#555',weight='normal')
# plumbing marks
for (x,y,t) in ((6.6,0.35,'bajante cocina + trampa de grasa'),(11.85,2.25,'bajante WC'),(14.2,1.3,'bajante spa')):
    X,Y=LP(x,y); add(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="7" fill="#8b4a1a" stroke="#4a2a0a" stroke-width="1.2"/>')
# dims
dimh(0,7,0,'7,00',-44,11); dimh(7,12,0,'5,00',-44,11); dimh(12,19,0,'7,00',-44,11); dimh(0,19,0,'19,00 (a ejes)',-76,12)
dimv(0,0,3.6,'3,60',-34,10); dimv(0,3.6,10,'6,40',-34,10); dimv(0,0,10,'10,00',-66,12)
# bottom dims (south wall openings)
b0=10  # south wall is local y=0 -> at px y = OY+10*S ; draw dims below using y=10 in P coordinates
for (a,b,t) in ((0.8,1.8,'1,00 serv.'),(8.4,10.6,'2,20 acceso'),):
    dimh(a,b,10,t,38,10)
dimh(0,19,10,'19,00',74,11)
dimv(19,0,3.0,'3,00',44,10) if False else None
# notes + schedule
y0=840
add(f'<text x="130" y="{y0}" font-size="14" font-weight="bold">CUADRO DE SUPERFICIES DEL LOBBY (a ejes)</text>')
rows=[('Restaurante: cocina 25,2 + comedor/bar 44,8','70,0'),('Recepción: entrada 5,7 + almacén 3,6 + WC 3,6 + hall (incl. oficina 3,6) 37,0','50,0'),('Spa/yoga: vestuario 7,2 + 2 tratamientos 13,8 + sala de yoga 49,0','70,0'),('TOTAL (19,00 × 10,00)','190,0')]
for i,(a,b) in enumerate(rows):
    yy=y0+26+i*24; w='bold' if i==3 else 'normal'
    add(f'<text x="130" y="{yy}" font-size="12" font-weight="{w}">{a}</text><text x="900" y="{yy}" font-size="12" font-weight="{w}" text-anchor="end">{b} m²</text>')
nt=['• Zonas húmedas (cocina, WC, vestuario del spa, tratamientos) agrupadas en la banda sur (lado llegada) para un único colector Ø160 bajo solera hacia la planta de tratamiento.',
'• Cocina con salida de servicio independiente (puerta 1,00 m, lado oeste) y campana con extracción a cubierta.',
'• Fachada norte (patio): corredera de vidrio 6,00 m en comedor y 6,00 m en sala de yoga; puerta doble 2,20 m en el eje de la recepción (paso a la piscina).',
'• Cubierta plana a +3,80 m con voladizo y borde ondulado; altura libre interior 3,40 m. Aparcamiento: 2 bolsas laterales de 8,75 × 10,00 m (6 plazas c/u).']
for i,t in enumerate(nt): add(f'<text x="130" y="{y0+140+i*22}" font-size="11.5" fill="#222">{t}</text>')
s1.titleblock(W_,H_,'A-04','Lobby · planta baja 1:50','Esc. 1:50 (impresa en A1) · gráfico: 1 m = 46 px','Comedor · recepción · spa/yoga')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(o)+'</svg>'
open(sys.argv[1],'w').write(svg); print(W_,H_)
