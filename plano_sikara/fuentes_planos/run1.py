import sys; sys.path.insert(0,'.')
import sheet1 as s
from sheet1 import *
upper = (sys.argv[3]=='up')
build(upper)
W=1500; H=int(OY+SH*S+250)
# right panel
px=OX+SW*S+95
panel=[]
def pt(y,t,size=12,w='normal',fill='#222'): panel.append(f'<text x="{px}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}">{t}</text>')
pt(170,'CUADRO DE SUPERFICIES (a ejes)',14,'bold')
rows=[('Suite tipo (incl. balcón/terraza)','4,00 × 8,75 = 35,00 m²'),('  · baño','2,80 × 3,40 = 9,52 m²'),('  · vestidor / entrada','1,20 × 3,40 = 4,08 m²'),('  · dormitorio-sala (abierto)','4,00 × 3,85 = 15,40 m²'),('  · balcón / terraza','4,00 × 1,50 = 6,00 m²'),('24 suites × 35,00','840,00 m²'),('6 escaleras + rellanos','≈ 48,7 m²'),('Lobby (1 planta)','19,00 × 10,00 = 190,00 m²'),('TOTAL CONSTRUIDO','≈ 1.078,7 m²'),('Huella (3 alas 498,75 + lobby 190)','688,75 m²'),('Patio y piscina','194,75 m²'),('Parcela 42,50 × 36,50','1.551,25 m²')]
y=195
for a,b in rows:
    bold = a.startswith('TOTAL') or a.startswith('Parcela') or a.startswith('Suite tipo')
    pt(y,a,11.5,'bold' if bold else 'normal'); pt(y+15,b,11.5,'bold' if bold else 'normal','#444'); y+=36
y+=10; pt(y,'LEYENDA',14,'bold'); y+=22
for t in ('■ muro 20 cm (hormigón/ladrillo)','▬ tabique de baño 10 cm (único tabique interior)','▣ zona húmeda (baño)','● bajante Ø110 (fontanería: ver A-05)','◔ giro de puerta','▭ acristalamiento corredero','[n]  número de suite (1–12 baja, 13–24 alta)'):
    pt(y,t,11); y+=18
add(''.join(panel))
T(SW+1.5,-0.9,'norte de proyecto',9,fill='#555')
titleblock(W,H,sys.argv[1],('Planta alta (alas) · cubierta del lobby' if upper else 'Planta baja · alas, lobby y patio'),'Esc. 1:100 (impresa en A1) · gráfico: 10 m = 220 px','Anteproyecto de arquitectura · suites de 35,0 m² incl. balcón')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(s.o)+'</svg>'
open(sys.argv[2],'w').write(svg); print(W,H)
