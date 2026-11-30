import sys, math
o=[]
def add(s): o.append(s)
RED='#b3261e'
def T(x,y,t,size=11,anchor='middle',fill='#222',weight='normal'):
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{t}</text>')
def R(x,y,w,h,fill,stroke='#333',sw=1,extra=''):
    add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def L(x1,y1,x2,y2,c='#333',sw=1,extra=''):
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{sw}" {extra}/>')
def hdim(x1,x2,y,label,size=11):
    L(x1,y,x2,y,RED); L(x1,y-5,x1,y+5,RED); L(x2,y-5,x2,y+5,RED); T((x1+x2)/2,y-5,label,size,fill=RED,weight='bold')
def vdim(x,y1,y2,label,size=11):
    L(x,y1,x,y2,RED); L(x-5,y1,x+5,y1,RED); L(x-5,y2,x+5,y2,RED)
    add(f'<text x="{x-6}" y="{(y1+y2)/2}" font-size="{size}" fill="{RED}" text-anchor="middle" font-weight="bold" transform="rotate(-90 {x-6} {(y1+y2)/2})">{label}</text>')
add('''<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#e9efe0"/><line x1="0" y1="0" x2="0" y2="6" stroke="#9db28a" stroke-width="1.2"/></pattern>
<pattern id="slat" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="5" height="5" fill="#c58a4a"/><line x1="2.5" y1="0" x2="2.5" y2="5" stroke="#8a5a2a" stroke-width="1"/></pattern></defs>''')
T(40,34,'Alzado y secciones · ala tipo (8 suites)',22,'start','#111','bold')
T(40,56,'Medidas en metros, brutas a ejes · 3 alas iguales (izquierda, fondo, derecha) · altura entre forjados 3,0 m · solo 2 plantas',13,'start','#444')
SEQ=['S','C','S','S','C','S']
WD=8.75
def wing_plan(x0,y0,K,upper):
    u=0
    for i,k in enumerate(SEQ):
        X=x0+u*K
        if k=='S':
            slot_hi=(i+1<len(SEQ) and SEQ[i+1]=='C')
            R(X,y0,4*K,WD*K,'#fff','#333',2.5)
            bu,cu=(0,2.8) if slot_hi else (1.2,0)
            R(X+cu*K,y0,1.2*K,2.75*K,'#f3e9d2','#333',1)
            R(X+bu*K,y0,2.8*K,2.75*K,'#d6e8f5','#333',1)
            R(X,y0+2.75*K,4*K,4.5*K,'#fbf8f2','#333',1)
            R(X,y0+7.25*K,4*K,1.5*K,'url(#hatch)','#333',1,'stroke-dasharray="5 3"')
            ge=X+4*K if slot_hi else X
            if upper: L(ge,y0+2.8*K,ge,y0+3.7*K,'#b5651d',4)
            else: L(X+1.5*K,y0+7.25*K,X+2.5*K,y0+7.25*K,'#b5651d',4)
            u+=4
        else:
            R(X,y0,1.5*K,WD*K,'#f4f4f1','#999',1,'stroke-dasharray="5 3"')
            R(X,y0+2.39*K,1.5*K,1.6*K,'#d9d9d9','#333',1.5)
            R(X+0.15*K,y0+3.99*K,1.2*K,4.76*K,'#e3e3e3','#333',2)
            for j in range(1,17):
                yy=y0+(3.99+j*0.28)*K; L(X+0.15*K,yy,X+1.35*K,yy,'#777',0.6)
            u+=1.5
    # labels
    n=[1,2,3,4] if not upper else [5,6,7,8]
    uc=[2,7.5,11.5,17]
    for nn,c in zip(n,uc): 
        R(x0+(c-0.5)*K,y0+4.1*K,1.0*K,0.7*K,'#e4dccb','#888',0.6); T(x0+c*K,y0+4.62*K,str(nn),12,fill='#7a1f1f',weight='bold')
    # dims
    xs=[0,4,5.5,9.5,13.5,15,19]; lab=['4,0','1,5','4,0','4,0','1,5','4,0']
    for a,b,t in zip(xs[:-1],xs[1:],lab): hdim(x0+a*K,x0+b*K,y0-14,t,10)
    hdim(x0,x0+19*K,y0-40,'19,0 m (un ala = 8 suites)',12)
    vdim(x0-16,y0,y0+2.75*K,'2,75',10); vdim(x0-16,y0+2.75*K,y0+7.25*K,'4,5',10); vdim(x0-16,y0+7.25*K,y0+WD*K,'1,5',10); vdim(x0-40,y0,y0+WD*K,'8,75',11)
    T(x0+9.5*K,y0-62,'CALLE / ACCESO',10,fill='#666'); T(x0+9.5*K,y0+WD*K+18,'LADO PATIO Y PISCINA',10,fill='#666')
y2=0
K=34
# ------------- ALZADO
ey=170
T(100,ey-24,'ALZADO de un ala visto desde la piscina (lado patio)',15,'start','#111','bold')
ex=100; EK=34; zg=ey+7.2*EK
def Z(z): return zg-z*EK
u=0; num=[1,2,3,4]; k_i=0
for i,k in enumerate(SEQ):
    X=ex+u*EK
    if k=='S':
        for fl,z0 in enumerate((0,3.0)):
            R(X,Z(z0+3.0),4*EK,3.0*EK,'#f1e8d6','#333',1.5)
            R(X+0.35*EK,Z(z0+2.7),3.3*EK,2.55*EK,'#bfe3f0','#7a4a1d',2)
            L(X+2.0*EK,Z(z0+2.7),X+2.0*EK,Z(z0+0.15),'#7a4a1d',1.5)
            T(X+2.0*EK,Z(z0+1.5)+4,str(num[k_i]+4*fl),13,fill='#7a1f1f',weight='bold')
        R(X,Z(3.0)-4,4*EK,10,'#e8dcc4','#333',1)      # balcony slab
        R(X,Z(3.0)-26,4*EK,22,'rgba(150,200,225,0.35)','#6aa',1)   # glass railing
        R(X,Z(3.0)-8,4*EK,8,'#5f9a4a','#3b6a2c',1)    # planter
        R(X,Z(5.9),0.3*EK,5.8*EK,'url(#slat)','#8a5a2a',0.5); R(X+3.7*EK,Z(5.9),0.3*EK,5.8*EK,'url(#slat)','#8a5a2a',0.5)
        k_i+=1; u+=4
    else:
        R(X,Z(6.0),1.5*EK,6.0*EK,'#d8d5cf','#333',1,'stroke-dasharray="4 3"')
        R(X+0.15*EK,Z(3.0),1.2*EK,3.0*EK,'#e3e3e3','#333',2)
        for j in range(1,17): 
            yy=Z(j*3.0/17); L(X+0.15*EK,yy,X+1.35*EK,yy,'#777',0.6)
        R(X,Z(3.0)-4,1.5*EK,6,'#d9d9d9','#333',1)       # landing
        R(X,Z(5.9),0.12*EK,5.8*EK,'url(#slat)','#8a5a2a',0.5); R(X+1.38*EK,Z(5.9),0.12*EK,5.8*EK,'url(#slat)','#8a5a2a',0.5)
        T(X+0.75*EK,Z(4.8),'ESC.',9.5,fill=RED,weight='bold')
        u+=1.5
# wavy roof slab
pts=[]
for i in range(0,191):
    x=ex+i*0.1*EK; pts.append((x, Z(6.3)-6*math.sin(i*0.1/19*2*math.pi*2)))
d='M '+' L '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f' L {ex+19*EK:.1f},{Z(6.0):.1f} L {ex:.1f},{Z(6.0):.1f} Z'
add(f'<path d="{d}" fill="#f1e8d6" stroke="#333" stroke-width="2"/>')
L(ex-10,zg,ex+19*EK+10,zg,'#333',3)
xs=[0,4,5.5,9.5,13.5,15,19]
for a,b,t in zip(xs[:-1],xs[1:],['4,0','1,5','4,0','4,0','1,5','4,0']): hdim(ex+a*EK,ex+b*EK,zg+26,t,10)
vdim(ex-24,Z(3.0),zg,'3,0'); vdim(ex-24,Z(6.0),Z(3.0),'3,0'); vdim(ex-48,Z(6.3),zg,'6,3 m',11)
T(ex+9.5*EK,zg+58,'Suites 1, 2 | ESCALERA | 2, 3 comparten pared | ESCALERA | 4 — la planta alta repite la secuencia (5 a 8). Cubierta plana con borde ondulado.',11,fill='#444')
# ------------- SECCIONES
sy=zg+120
SK=40; 
def section_base(sx,title):
    T(sx,sy-26,title,15,'start','#111','bold')
secx=100; section_base(secx,'SECCIÓN A-A por la escalera (de calle a patio)')
sg=sy+7.4*SK
def SZ(z): return sg-z*SK
def SV(v): return secx+v*SK
L(SV(-0.5),sg,SV(11.5),sg,'#333',3)
# walls of the slot side screens (dashed)
R(SV(0),SZ(6.0),0.0001,6.0*SK,'none','#333',1)
# stair polygon
pts=[(SV(8.75),SZ(0))]
for i in range(17):
    v1=8.75-i*0.28; v0=v1-0.28; z=(i+1)*0.1765
    pts+=[(SV(v1),SZ(z)),(SV(v0),SZ(z))]
pts+=[(SV(3.99),SZ(0))]
add('<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'" fill="#d9d4c7" stroke="#333" stroke-width="1.5"/>')
R(SV(2.39),SZ(3.0),1.6*SK,0.15*SK,'#bbb','#333',1.5)   # landing slab
R(SV(-0.25),SZ(6.3),9.75*SK+0.5*SK,0.3*SK,'#f1e8d6','#333',2)      # roof
L(SV(0),SZ(6.0),SV(0),sg,'#999',1,'stroke-dasharray="4 3"'); 
L(SV(8.75),SZ(3.0),SV(8.75),SZ(4.1),'#6aa',2)
T(SV(5.2),SZ(4.6),'17 peldaños · contrahuella 17,6 cm · huella 28 cm',10,fill='#333')
T(SV(3.2),SZ(3.4),'rellano +3,0',10,fill='#333')
hdim(SV(3.99),SV(8.75),sg+26,'4,76 m de recorrido',10); hdim(SV(2.39),SV(3.99),sg+26,'1,6',10)
vdim(SV(-0.9),SZ(3.0),sg,'3,0 m'); 
T(SV(-0.3),sg+44,'CALLE',10,'start','#666'); T(SV(11.5),sg+44,'PISCINA',10,'end','#666')
# Section B-B: through suite
bx=secx+560
T(bx,sy-26,'SECCIÓN B-B por una suite (de calle a patio)',15,'start','#111','bold')
def BV(v): return bx+v*SK
L(BV(-0.5),sg,BV(11.0),sg,'#333',3)
for fl in (0,1):
    z0=fl*3.0
    R(BV(0),SZ(z0+3.0)+0,7.25*SK,3.0*SK,'#fbf8f2','#333',1.5)
    R(BV(0),SZ(z0+3.0),3.4*SK,3.0*SK,'#d6e8f5','#333',1)
    T(BV(1.7),SZ(z0+1.5)+4,'baño + vestidor',9.5); T(BV(5.3),SZ(z0+1.5)+4,'dormitorio-sala (abierto)',10.5,weight='bold')
    R(BV(7.2),SZ(z0+2.7),0.1*SK,2.55*SK,'#bfe3f0','#7a4a1d',2)
R(BV(-0.1),SZ(3.0)-3,8.85*SK,0.15*SK+6,'#e8dcc4','#333',1.5)  # intermediate slab with balcony
R(BV(7.25),SZ(3.0)-3,1.5*SK,0.15*SK+6,'#e8dcc4','#333',1.5)
R(BV(-0.25),SZ(6.3),9.75*SK+0.5*SK,0.3*SK,'#f1e8d6','#333',2)
L(BV(8.75),SZ(3.0),BV(8.75),SZ(4.1),'#6aa',3)
R(BV(8.35),SZ(3.45),0.4*SK,0.45*SK,'#5f9a4a','#3b6a2c',1)
T(BV(8.0),SZ(0.3),'terraza',9.5); T(BV(8.0),SZ(3.5),'balcón',9.5)
hdim(BV(0),BV(3.4),sg+26,'3,40',10); hdim(BV(3.4),BV(7.25),sg+26,'3,85',10); hdim(BV(7.25),BV(8.75),sg+26,'1,5',10)
vdim(BV(-0.9),SZ(3.0),sg,'3,0'); vdim(BV(-0.9),SZ(6.0),SZ(3.0),'3,0')
vdim(BV(9.4),SZ(2.7)-0, sg,'2,7 libre',10)
T(BV(-0.3),sg+44,'CALLE',10,'start','#666'); T(BV(11.0),sg+44,'PISCINA',10,'end','#666')
H=int(sg+240)
import sheet1 as s1
s1.o=o
s1.titleblock(1500,H,'A-06','Alzado y secciones','Esc. 1:100 alzado · 1:40 secciones (A2)','Alzado lado patio · sección A-A (escalera) · sección B-B (suite)')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="{H}" viewBox="0 0 1500 {H}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(o)+'</svg>'
open(sys.argv[1],'w').write(svg); print(H)
