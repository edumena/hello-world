import sys; sys.path.insert(0,'.')
from common import *
import sheet1 as s1
src=open('a01v9.py').read(); a=src.index("def suite2"); b=src.index("def gap_open")
exec(src[a:b])
S=56.0; o=[]; add=o.append; RED='#b3261e'
def Tx(x,y,t,size=11,anchor='middle',fill='#222',weight='normal'): add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{t}</text>')
def hd(x1,x2,y,t,size=10):
    add(f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{RED}" stroke-width="0.8"/>')
    for x in (x1,x2): add(f'<line x1="{x:.1f}" y1="{y-7:.1f}" x2="{x:.1f}" y2="{y+7:.1f}" stroke="{RED}" stroke-width="0.6"/><line x1="{x-4:.1f}" y1="{y+4:.1f}" x2="{x+4:.1f}" y2="{y-4:.1f}" stroke="{RED}" stroke-width="1.2"/>')
    Tx((x1+x2)/2,y-4,t,size,fill=RED,weight='bold')
def vd(x,y1,y2,t,size=10):
    add(f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" stroke="{RED}" stroke-width="0.8"/>')
    for y in (y1,y2): add(f'<line x1="{x-7:.1f}" y1="{y:.1f}" x2="{x+7:.1f}" y2="{y:.1f}" stroke="{RED}" stroke-width="0.6"/><line x1="{x-4:.1f}" y1="{y+4:.1f}" x2="{x+4:.1f}" y2="{y-4:.1f}" stroke="{RED}" stroke-width="1.2"/>')
    add(f'<text x="{x-5:.1f}" y="{(y1+y2)/2:.1f}" font-size="{size}" fill="{RED}" text-anchor="middle" font-weight="bold" transform="rotate(-90 {x-5:.1f} {(y1+y2)/2:.1f})">{t}</text>')
def pair(ox,oy,upper,title):
    g=[f'<g transform="translate(0,0)">{slot(upper)}</g>',f'<g transform="translate(5.5,0) scale(-1,1)">{suite2(upper)}</g>',f'<g transform="translate(5.5,0)">{suite2(upper)}</g>',f'<g transform="translate(9.5,0)">{slot(upper)}</g>']
    add(f'<g transform="matrix({S},0,0,{S},{ox},{oy})">'+''.join(g)+'</g>')
    Tx(ox+5.5*S,oy-135,title,14,weight='bold',fill='#111')
    xs=[0,1.5,5.5,9.5,11]; lab=['1,50','4,00','4,00','1,50']
    for a_,b_,t in zip(xs[:-1],xs[1:],lab): hd(ox+a_*S,ox+b_*S,oy-18,t,10)
    hd(ox,ox+11*S,oy-50,'11,00 (a ejes)',11)
    vd(ox-18,oy,oy+2.0*S,'2,00'); vd(ox-18,oy+2*S,oy+7.25*S,'5,25'); vd(ox-18,oy+7.25*S,oy+8.75*S,'1,50'); vd(ox-45,oy,oy+8.75*S,'8,75',11)
    # callouts
    def co(x,y,tx,ty,t,anc='start'):
        add(f'<line x1="{ox+x*S:.1f}" y1="{oy+y*S:.1f}" x2="{ox+tx*S:.1f}" y2="{oy+ty*S:.1f}" stroke="#333" stroke-width="0.8"/><circle cx="{ox+x*S:.1f}" cy="{oy+y*S:.1f}" r="2.5" fill="#333"/>')
        Tx(ox+tx*S+(5 if anc=='start' else -5),oy+ty*S+4,t,10,anc,'#222')
    return co
co=pair(150,200,False,'PLANTA BAJA · pareja de suites (2 y 3)')
co(5.5,0.9,5.5,-1.45,'bajantes Ø110 (muro húmedo compartido)','middle')
co(8.8,0.3,10.8,-0.2,'ventana alta 1,50 × 0,60')
co(7.6,2.05,10.6,1.9,'puerta corredera 0,90 × 2,10')
co(4.0,0.6,0.2,0.5,'ducha sin plato','end')
co(6.9,4.4,10.7,4.4,'cama 2,00 × 2,10')
co(7.0,7.25,10.7,7.1,'corredera de vidrio 3,20 × 2,55')
co(5.5,8.1,3.0,9.9,'pantalla de lamas de teca entre balcones','end')
co(3.3,8.6,1.0,9.9,'compuerta 1,00 en antepecho (PB)','end') if False else None
co2=pair(150+11*S+190,200,True,'PLANTA ALTA · pareja de suites (18 y 19)')
co2(9.0,2.9,10.8,3.4,'puerta 0,90 en el rellano (+3,00)')
co2(10.3,3.2,10.6,-0.5,'escalera: 19 contrahuellas de 15,8 · huella 31') if False else None
# notes and table
y0=200+8.75*S+110
rows=[('Baño de pared a pared','4,00 × 2,00 = 8,00 m²'),('Habitación abierta','4,00 × 5,25 = 21,00 m²'),('Balcón / terraza','4,00 × 1,50 = 6,00 m²'),('TOTAL SUITE','4,00 × 8,75 = 35,00 m²')]
Tx(150,y0,'SUPERFICIES DE LA SUITE (a ejes)',13,'start','#111','bold')
for i,(a_,b_) in enumerate(rows):
    w='bold' if i==3 else 'normal'
    Tx(150,y0+26+i*22,a_,12,'start','#222',w); Tx(520,y0+26+i*22,b_,12,'end','#222',w)
notes=['• Suite de planta alta: entrada por el rellano de la escalera (muro de escalera). Suite de planta baja: acceso por la terraza (compuerta de 1,00 m en el antepecho).','• El baño ocupa todo el ancho de la suite, al fondo (lado calle), separado de la habitación por el único tabique interior (10 cm), con puerta corredera.','• Baños de suites contiguas espalda con espalda: bajantes Ø110 en el muro húmedo; los baños de planta alta quedan en vertical sobre los de planta baja.','• Muros de 20 cm; carpintería de madera de teca o aluminio imitación madera (a definir); cristal corredero de suelo a techo hacia el balcón.','• Altura entre forjados: 3,00 m; altura libre interior ≈ 2,70 m.']
for i,t in enumerate(notes): Tx(700,y0+i*22,t,10.5,'start','#222')
W_=1760; H_=int(y0+250)
s1.titleblock(W_,H_,'A-03','Suite tipo · detalle','Esc. 1:20 (impresa en A2) · gráfico: 1 m = 56 px','Pareja de suites con muro húmedo compartido · planta baja y alta')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}" viewBox="0 0 {W_} {H_}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(o)+''.join(s1.o)+'</svg>'
open(sys.argv[1],'w').write(svg); print(W_,H_)
