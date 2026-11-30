import sys; sys.path.insert(0,'.')
from common import *
S=22.0; OX=110; OY=150
M=3.0; LXo=3.0; BX=11.75; RXo=39.5; TY=3.0; WL=19.0
SW,SH=42.5,36.5
o=[]
def add(s): o.append(s)
def P(x,y): return OX+x*S, OY+y*S
def T(x,y,t,size=11,anchor='middle',fill='#222',weight='normal',rot=0):
    X,Y=P(x,y); tr=f' transform="rotate({rot} {X:.1f} {Y:.1f})"' if rot else ''
    add(f'<text x="{X:.1f}" y="{Y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{tr}>{t}</text>')
def PR(x,y,w,h,fill,stroke='none',sw=1,extra=''):
    X,Y=P(x,y); add(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{w*S:.1f}" height="{h*S:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def PL(x1,y1,x2,y2,c='#333',sw=1,dash=''):
    X1,Y1=P(x1,y1); X2,Y2=P(x2,y2); d=f' stroke-dasharray="{dash}"' if dash else ''
    add(f'<line x1="{X1:.1f}" y1="{Y1:.1f}" x2="{X2:.1f}" y2="{Y2:.1f}" stroke="{c}" stroke-width="{sw}"{d}/>')
RED='#b3261e'
def dimh(x1,x2,y,label,off,size=10):
    X1,Y1=P(x1,y); X2,Y2=P(x2,y); Y1+=off; Y2+=off
    add(f'<line x1="{X1:.1f}" y1="{Y1:.1f}" x2="{X2:.1f}" y2="{Y2:.1f}" stroke="{RED}" stroke-width="0.8"/>')
    for X in (X1,X2): add(f'<line x1="{X-4:.1f}" y1="{Y1+4:.1f}" x2="{X+4:.1f}" y2="{Y1-4:.1f}" stroke="{RED}" stroke-width="1.2"/>'); add(f'<line x1="{X:.1f}" y1="{Y1-9:.1f}" x2="{X:.1f}" y2="{Y1+9:.1f}" stroke="{RED}" stroke-width="0.5"/>')
    add(f'<text x="{(X1+X2)/2:.1f}" y="{Y1-4:.1f}" font-size="{size}" fill="{RED}" text-anchor="middle" font-weight="bold">{label}</text>')
def dimv(x,y1,y2,label,off,size=10):
    X1,Y1=P(x,y1); X2,Y2=P(x,y2); X1+=off; X2+=off
    add(f'<line x1="{X1:.1f}" y1="{Y1:.1f}" x2="{X2:.1f}" y2="{Y2:.1f}" stroke="{RED}" stroke-width="0.8"/>')
    for Y in (Y1,Y2): add(f'<line x1="{X1-4:.1f}" y1="{Y+4:.1f}" x2="{X1+4:.1f}" y2="{Y-4:.1f}" stroke="{RED}" stroke-width="1.2"/>'); add(f'<line x1="{X1-9:.1f}" y1="{Y:.1f}" x2="{X1+9:.1f}" y2="{Y:.1f}" stroke="{RED}" stroke-width="0.5"/>')
    add(f'<text x="{X1-4:.1f}" y="{(Y1+Y2)/2:.1f}" font-size="{size}" fill="{RED}" text-anchor="middle" font-weight="bold" transform="rotate(-90 {X1-4:.1f} {(Y1+Y2)/2:.1f})">{label}</text>')
def bubble(x,y,txt):
    X,Y=P(x,y); add(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="11" fill="#fff" stroke="#111" stroke-width="1.2"/><text x="{X:.1f}" y="{Y+4:.1f}" font-size="12" text-anchor="middle" font-weight="bold">{txt}</text>')
def titleblock(W,H,hoja,titulo,escala,extra=''):
    x0=40; y0=H-130; w=W-80
    add(f'<rect x="{x0}" y="{y0}" width="{w}" height="100" fill="#fff" stroke="#111" stroke-width="1.5"/>')
    add(f'<line x1="{x0+w*0.55}" y1="{y0}" x2="{x0+w*0.55}" y2="{y0+100}" stroke="#111"/><line x1="{x0+w*0.78}" y1="{y0}" x2="{x0+w*0.78}" y2="{y0+100}" stroke="#111"/>')
    add(f'<text x="{x0+12}" y="{y0+22}" font-size="11" fill="#555">PROYECTO</text><text x="{x0+12}" y="{y0+44}" font-size="17" font-weight="bold">Q Lombok Living · Yoga Retreat 24 suites</text>')
    add(f'<text x="{x0+12}" y="{y0+64}" font-size="11" fill="#333">Promotor: PT Lombok Harmony Development (PT PMA) · Emplazamiento: Desa Sukadana, Kuta Mandalika, Lombok Tengah, NTB</text>')
    add(f'<text x="{x0+12}" y="{y0+84}" font-size="10.5" fill="#a33">ANTEPROYECTO · No es documento de ejecución: debe ser revisado y firmado por arquitecto con licencia en Indonesia</text>')
    add(f'<text x="{x0+w*0.55+12}" y="{y0+22}" font-size="11" fill="#555">PLANO</text><text x="{x0+w*0.55+12}" y="{y0+46}" font-size="16" font-weight="bold">{titulo}</text>')
    add(f'<text x="{x0+w*0.55+12}" y="{y0+72}" font-size="11" fill="#333">{extra}</text>')
    add(f'<text x="{x0+w*0.78+12}" y="{y0+22}" font-size="11" fill="#555">HOJA / ESCALA / FECHA</text><text x="{x0+w*0.78+12}" y="{y0+52}" font-size="26" font-weight="bold">{hoja}</text>')
    add(f'<text x="{x0+w*0.78+12}" y="{y0+74}" font-size="11">{escala}</text><text x="{x0+w*0.78+12}" y="{y0+90}" font-size="11">30/11/2026 · cotas en metros, a ejes</text>')
def north(x,y):
    X,Y=P(x,y); add(f'<circle cx="{X}" cy="{Y}" r="22" fill="#fff" stroke="#111" stroke-width="1.2"/><polygon points="{X},{Y-18} {X-7},{Y+8} {X},{Y+3} {X+7},{Y+8}" fill="#111"/><text x="{X}" y="{Y-26}" font-size="12" text-anchor="middle" font-weight="bold">N</text>')
add('<defs><pattern id="grass" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#eef5e6"/><circle cx="2" cy="2" r="0.8" fill="#d6e8c8"/><circle cx="6" cy="6" r="0.8" fill="#d6e8c8"/></pattern><pattern id="deck" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#ead9bc"/><line x1="0" y1="4" x2="8" y2="4" stroke="#d6bf9a" stroke-width="0.8"/></pattern><pattern id="trav" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#efe9dd"/><path d="M0 14H14V0" fill="none" stroke="#d9d0bf" stroke-width="0.6"/></pattern></defs>')

def build(upper):
    # site
    PR(0,0,SW,SH,'url(#grass)','#b3261e',1.2,'stroke-dasharray="8 4"')
    # courtyard paving, deck, pool
    PR(BX,TY+8.75,19,10.25,'url(#trav)')
    if not upper:
        PR(12.25,12.75,18.0,9.25,'url(#deck)','#a98b5e',0.8)
        PR(15.25,13.95,12,6,'#bfe0f0','#2a6f9e',1.6)
        T(21.25,17.2,'PISCINA 12,00 × 6,00 = 72,0 m²',10.5,fill='#0b3d5c',weight='bold'); T(21.25,18.6,'prof. 1,40 m',9,fill='#0b3d5c')
        T(21.25,21.4,'terraza 18,0 × 9,25 m',9,fill='#6b5330')
        # parking pockets beside the lobby
        for (x0) in (3.0, 30.75):
            PR(x0,22.0,8.75,10.0,'#cfcfcf','#999',0.8)
            for r in range(2):
                for c in range(3):
                    X,Y=P(x0+0.475+c*2.6,22.0+0.0+r*5.0)
                    add(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{2.6*S:.1f}" height="{5.0*S:.1f}" fill="none" stroke="#fff" stroke-width="1"/>')
            T(x0+4.375,27.2,'6 plazas',9.5,fill='#333'); T(x0+4.375,28.4,'2,6 × 5,0 m',8.5,fill='#333')
        PR(BX,32.0,19,4.5,'#dedede','#aaa',0.6); T(BX+9.5,34.4,'zona de llegada / bajada de clientes',9.5,fill='#555')
    # wings
    mats=[(S,0,0,S,OX+BX*S,OY+TY*S),                              # back (N): u east, v south
          (0,-S,S,0,OX+LXo*S,OY+(TY+WL)*S),                       # left (O): u from south to north, v east
          (0,S,-S,0,OX+RXo*S,OY+TY*S)]                            # right (E): u south, v west
    for m in (mats[1],mats[0],mats[2]): add(wing_group(upper,m))
    # lobby
    if not upper:
        add(f'<g transform="matrix({S},0,0,{-S},{OX+BX*S:.2f},{OY+32.0*S:.2f})">{lobby()}</g>')
        for (lx,ly,t1,t2) in ((3.5,1.9,'COCINA','25,2 m²'),(3.9,7.0,'COMEDOR / BAR','44,8 m²'),(9.7,9.0,'HALL · RECEPCIÓN','37,0 m²'),(7.7,1.3,'ALM.',''),(9.5,1.3,'ENTRADA',''),(11.3,1.3,'WC',''),(13.2,1.6,'VEST.',''),(15.55,2.7,'TRAT.1',''),(17.85,2.7,'TRAT.2',''),(15.5,3.7,'SALA DE YOGA · SPA','49,0 m²')):
            T(BX+lx,32.0-ly,t1,8.5,fill='#3b2410',weight='bold')
            if t2: T(BX+lx,32.0-ly+0.65,t2,8,fill='#3b2410')
    else:
        PR(BX,22.0,19,10.0,'#f4f1ea','#555',1,'stroke-dasharray="6 4"'); T(BX+9.5,27.0,'CUBIERTA PLANA DEL LOBBY (+3,80 m)',10,fill='#555',weight='bold'); T(BX+9.5,28.3,'sin uso · acceso solo mantenimiento',9,fill='#777')
        PR(BX,TY+8.75,19,10.25,'none')
        T(21.25,16.6,'PATIO (vacío sobre planta baja)',10,fill='#777')
    # suite numbers
    seqS=[0,5.5,9.5,15.0]    # u of suites
    num0=13 if upper else 1
    n=num0
    for wname,tf in (('O',lambda u,v:(LXo+v,TY+WL-u)),('N',lambda u,v:(BX+u,TY+v)),('E',lambda u,v:(RXo-v,TY+u))):
        for u in (2.0,7.5,11.5,17.0):
            x,y=tf(u,4.5); X,Y=P(x,y)
            add(f'<rect x="{X-13:.1f}" y="{Y-9:.1f}" width="26" height="18" fill="#fff" stroke="#7a1f1f" stroke-width="0.8"/><text x="{X:.1f}" y="{Y+4.5:.1f}" font-size="12" text-anchor="middle" fill="#7a1f1f" font-weight="bold">{n}</text>')
            n+=1
    # grid axes + dims
    xs=[LXo,BX,BX+19,RXo]; ys=[TY,TY+8.75,TY+WL,32.0]
    for lab,x in zip('ABCD',xs): bubble(x,-0.9,lab)
    for lab,y in zip('1234',ys): bubble(-1.0,y,lab)
    dimh(LXo,RXo,TY,'36,50',-62); dimh(LXo,BX,TY,'8,75',-40); dimh(BX,BX+19,TY,'19,00',-40); dimh(BX+19,RXo,TY,'8,75',-40)
    ub=[0,4,5.5,9.5,13.5,15,19]; lab=['4,00','1,50','4,00','4,00','1,50','4,00']
    for a,b,t in zip(ub[:-1],ub[1:],lab): dimh(BX+a,BX+b,TY,t,-18,9)
    dimv(LXo,TY,32.0,'29,00',-52); dimv(LXo,TY,TY+WL,'19,00',-30); dimv(LXo,TY+WL,32.0,'10,00',-30)
    for a,b,t in zip(ub[:-1],ub[1:],lab): dimv(LXo,TY+WL-b,TY+WL-a,t,-12,9)
    dimv(RXo,TY,TY+8.75,'8,75',36); dimv(RXo,TY+8.75,TY+WL,'10,25',36)
    dimh(0,SW,SH,'parcela 42,50',30); dimv(SW,0,SH,'36,50',70)
    north(SW+1.5,-3.2)
    T(21.25,-3.9,('PLANTA ALTA · nivel +3,00 m' if upper else 'PLANTA BAJA · nivel ±0,00 m (3 alas + lobby + patio)'),16,fill='#111',weight='bold')
