import html
FX=20070.0
def f(x,d=0):
    s=f'{x:,.{d}f}'; return s.replace(',','X').replace('.',',').replace('X','.')
def eur(idr): return idr/FX
# ---- areas
site=42.5*36.5; are=site/100
suites=24*35.0; stairs=6*(1.2*4.76+1.5*1.6); lobby=190.0; built=suites+stairs+lobby
wings=3*19*8.75; court=19*10.25; pockets=2*8.75*10.0
green=site-wings-lobby-court-pockets
# ---- land
prices=[80e6,150e6,250e6,350e6,450e6]
land=[(p, are*p, eur(are*p)) for p in prices]
# ---- construction (contractor rates PT Bukit Kumin Generations 2026)
r_suite=10.8e6; r_com=10.2e6
c_suites=suites*r_suite; c_stairs=stairs*r_com; c_lobby=lobby*r_com
c_total=c_suites+c_stairs+c_lobby
cons={'base':c_total,'g5':c_total*1.05,'g10':c_total*1.10,'d30':c_total*1.30}
# ---- benchmarks (IDR/m2)
USD=16950.0
bm=[('Hotel 4–5★ (Amoda, Indonesia en general)',8e6,15e6),('Villa calidad media en Lombok (Kingswood / Realtor 001)',10e6,14e6),('Villa de lujo / resort en Lombok (Kingswood)',15e6,22e6),('Construcción llave en mano incl. piscina, FF&E, acometidas y paisajismo (Kingswood: 850 USD/m²)',850*USD,850*USD),('Villa estándar en Lombok (Lombok Investment Hub: 500–700 USD/m²)',500*USD,700*USD),('Resort / complejo de lujo (Lombok Investment Hub: 1.000–1.500 USD/m²)',1000*USD,1500*USD)]
out={}
print('site',site,are,'built',built,'stairs',stairs,'green',green)
print('land',[(f(p/1e6),round(a/1e6),round(e)) for p,a,e in land])
print('cons',{k:(round(v/1e6),round(eur(v))) for k,v in cons.items()}, 'per m2',c_total/built, eur(c_total)/built)
# ---------- HTML ----------
H=[]
css='''<style>@page{size:A4 landscape;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Helvetica,Arial,sans-serif;color:#222}
.pg{width:297mm;height:210mm;page-break-after:always;position:relative;padding:13mm 16mm;overflow:hidden}
h1{font-size:30pt;margin:0 0 4mm}h2{font-size:19pt;margin:0 0 4mm;color:#1f3b2c}h3{font-size:12.5pt;margin:5mm 0 2mm;color:#7a4a1d}
p,li{font-size:10.5pt;line-height:1.45;margin:1.5mm 0}ul{margin:1mm 0;padding-left:5mm}
table{border-collapse:collapse;width:100%;font-size:10pt;margin:2mm 0}td,th{border:1px solid #cfc7b6;padding:1.6mm 2.4mm;text-align:left;vertical-align:top}th{background:#eee5d2}
td.n,th.n{text-align:right;white-space:nowrap}tr.tot td{font-weight:bold;background:#f6f0e2}
.cover{background:#f4eee2;display:flex;flex-direction:column;justify-content:center}.sub{font-size:14pt;color:#6b5330}
.cards{display:flex;gap:6mm;margin:4mm 0}.card{flex:1;background:#f4eee2;border-radius:2mm;padding:4mm 5mm}.card b{display:block;font-size:19pt;color:#1f3b2c;margin-top:1mm}.card span{font-size:9.5pt;color:#555}
.note{font-size:9pt;color:#666}.warn{background:#fdf0e6;border-left:3px solid #c9772b;padding:2.5mm 4mm;font-size:9.5pt}
.plan{width:100%;height:182mm;object-fit:contain}.foot{position:absolute;bottom:6mm;left:16mm;right:16mm;font-size:8pt;color:#888}
a{color:#1a5a99;text-decoration:none}
</style>'''
H.append('<!doctype html><html lang="es"><head><meta charset="utf-8">'+css+'</head><body>')
# 1 cover
H.append(f'''<div class="pg cover"><h1>Q Lombok Living · Yoga Retreat</h1><p class="sub">Dossier de precios de compra y de construcción · complejo de 24 suites con lobby y piscina</p>
<p>Promotor: PT Lombok Harmony Development (PT PMA) · Emplazamiento: Desa Sukadana, Kuta Mandalika, Lombok Tengah (NTB) · 30 de noviembre de 2026</p>
<p style="margin-top:8mm">Este dossier recoge <b>solo precios de compra (terreno) y precios de construcción</b>: investigación de mercado, superficies del proyecto y los planos de anteproyecto que sirven de base. No incluye ventas ni rentabilidad.</p>
<p class="note">Cambio EUR/IDR usado: 20.070 IDR por euro. Precios de mercado extraídos de anuncios y guías web (precios de oferta, no de transacción): sirven de referencia, no de tasación.</p></div>''')
# 2 summary
base_total=land[1][2]+eur(cons['base']); d30_total=land[1][2]+eur(cons['d30'])
H.append(f'''<div class="pg"><h2>Resumen</h2><div class="cards">
<div class="card"><span>Parcela necesaria (sin aparcamiento aparte)</span><b>{f(site)} m² · {f(are,1)} are</b><span>42,50 × 36,50 m, casi un cuadrado</span></div>
<div class="card"><span>Terreno a 150 M IDR/are (precio de referencia)</span><b>{f(eur(land[1][1]))} €</b><span>{f(land[1][1]/1e6)} M IDR · rango de mercado 80–450 M IDR/are: {f(land[0][2])} – {f(land[4][2])} €</span></div>
<div class="card"><span>Construcción, tarifas del contratista (1.079 m²)</span><b>{f(eur(cons['base']))} €</b><span>{f(cons['base']/1e6)} M IDR · con +30 % de desviación: {f(eur(cons['d30']))} €</span></div></div>
<table><tr><th>Concepto</th><th class="n">M IDR</th><th class="n">Euros</th></tr>
<tr><td>Terreno (15,5 are × 150 M IDR/are)</td><td class="n">{f(land[1][1]/1e6)}</td><td class="n">{f(land[1][2])}</td></tr>
<tr><td>Construcción: suites (840 m²) + escaleras (49 m²) + lobby (190 m²), a tarifa del contratista</td><td class="n">{f(cons['base']/1e6)}</td><td class="n">{f(eur(cons['base']))}</td></tr>
<tr class="tot"><td>Compra + construcción, caso base</td><td class="n">{f((land[1][1]+cons['base'])/1e6)}</td><td class="n">{f(base_total)}</td></tr>
<tr><td>Construcción con +30 % de desviación</td><td class="n">{f(cons['d30']/1e6)}</td><td class="n">{f(eur(cons['d30']))}</td></tr>
<tr class="tot"><td>Compra + construcción, con desviación del 30 %</td><td class="n">{f((land[1][1]+cons['d30'])/1e6)}</td><td class="n">{f(d30_total)}</td></tr></table>
<div class="warn"><b>No incluido en estas cifras:</b> mobiliario, piscina, acometidas, paisajismo, licencias y permisos (PBG/SLF), obras previas de ladera y los gastos de gestión del contratista (5–10 %), tal como indica la propia oferta del contratista; tampoco impuestos y gastos de compra del terreno (6,5–9 %, ver página de terreno).</div></div>''')
# 3 areas
H.append(f'''<div class="pg"><h2>Superficies del proyecto</h2>
<p>Complejo en «U» de dos plantas (12 + 12 suites) con lobby de una planta que cierra el frente. El aparcamiento (12 plazas) va en dos bolsas laterales junto al lobby, dentro del mismo cuadrado: no suma superficie de parcela.</p>
<div style="display:flex;gap:8mm"><div style="flex:1"><h3>Superficie construida (a ejes)</h3><table>
<tr><td>24 suites × 35,00 m² (incluye balcón de 6 m²)</td><td class="n">{f(suites,1)} m²</td></tr>
<tr><td>6 escaleras exteriores + rellanos (6 × 8,11 m²)</td><td class="n">{f(stairs,1)} m²</td></tr>
<tr><td>Lobby: restaurante 70 + recepción 50 + spa/yoga 70 m²</td><td class="n">{f(lobby,1)} m²</td></tr><tr class="tot"><td>Total construido</td><td class="n">{f(built,1)} m²</td></tr></table>
<p class="note">Suite de 4,00 × 8,75 m: baño 9,52 m² + vestidor 4,08 m² + dormitorio-sala 15,40 m² + balcón 6,00 m². Baños agrupados en el lado calle y espalda con espalda en parejas de suites (menos tabiques y menos tuberías).</p></div>
<div style="flex:1"><h3>Parcela (42,50 × 36,50 m)</h3><table>
<tr><td>Edificios (3 alas 498,75 + lobby 190)</td><td class="n">{f(wings+lobby,1)} m²</td></tr>
<tr><td>Patio y piscina (19,00 × 10,25 m)</td><td class="n">{f(court,1)} m²</td></tr>
<tr><td>Aparcamiento (2 bolsas laterales de 8,75 × 10,00)</td><td class="n">{f(pockets,1)} m²</td></tr>
<tr><td>Zonas verdes, caminos y llegada (franja perimetral 3 m)</td><td class="n">{f(green,1)} m²</td></tr><tr class="tot"><td>Parcela total</td><td class="n">{f(site,1)} m² = {f(are,2)} are</td></tr></table>
<p class="note">Supuestos de parcela: franja perimetral de 3,0 m en norte, este y oeste, y 4,5 m en el frente para la llegada. Si el terreno real tiene otra forma o hay retranqueos obligatorios, la superficie y el precio cambian.</p></div></div></div>''')
# 4 land market
H.append('''<div class="pg"><h2>Compra del terreno · precios de mercado en Kuta Mandalika</h2>
<p>Búsqueda de anuncios y guías (noviembre 2026). Son <b>precios de oferta</b>, negociables, y varían mucho con la distancia al mar, el acceso, el título y la zonificación. No encontré cifras específicas para Sukadana.</p>
<table><tr><th>Franja (por are = 100 m²)</th><th>Qué se encontró</th><th>Fuente</th></tr>
<tr><td>20–40 M IDR</td><td>Terrenos lejos del centro o de pocos servicios; algún anuncio cerca del circuito a 28 M</td><td><a href="https://www.lamudi.co.id/jual/nusa-tenggara-barat/lombok-tengah/tanah/">Lamudi</a></td></tr>
<tr><td>65–150 M IDR</td><td>Kuta y alrededores: 65, 70, 80, 100 y 135–150 M por are (anuncios de 9 a 58 are)</td><td><a href="https://www.rumah123.com/en/sale/lombok-tengah/kuta/land/">Rumah123</a>, <a href="https://www.99.co/id/jual/tanah/lombok-tengah">99.co</a></td></tr>
<tr><td>175–350 M IDR</td><td>Terrenos con frente a carretera principal o bypass de Mandalika (230 y 350 M/are)</td><td><a href="https://www.rumah123.com/en/sale/lombok-tengah/kuta/land/">Rumah123</a>, Mitula</td></tr>
<tr><td>250–450 M IDR</td><td>Estimación de un análisis de 2026 para Mandalika/Kuta (≈ 17.000–31.000 USD/are)</td><td><a href="https://kinnara.asia/blog/lombok-vs-bali-property-value">Kinnara</a></td></tr>
<tr><td>≈ 580 M IDR</td><td>Anuncio de primera línea de playa en Kuta Mandalika</td><td><a href="https://www.brighton.co.id/cari-properti/view/jl-pariwisata-pantai-kuta-orwe">Brighton</a></td></tr></table>
<p><b>Lectura:</b> los 150 M IDR/are de referencia caen en la parte alta de los terrenos «corrientes» y por debajo de los de carretera principal y playa. Para 15,5 are conviene mirar el rango 80–350 M.</p>
<h3>Título de propiedad (afecta al precio de compra)</h3>
<ul><li>Un extranjero no puede tener propiedad plena (Hak Milik). Una PT PMA puede tener <b>HGB</b> (derecho de edificar), normalmente 30 años prorrogables (<a href="https://www.dfdl.com/insights/content-hub/articles/foreign-investment-indonesia-real-estate/">DFDL 2026</a>, <a href="https://www.aseanbriefing.com/news/understanding-hgb-land-rights-and-other-land-titles-for-foreign-investors-in-indonesia/">ASEAN Briefing</a>).</li>
<li>En la zona económica especial de Mandalika, parte del suelo puede estar bajo HPL (derecho de gestión del Estado) y el HGB depende del consentimiento del titular: verificar antes de pagar. Hay también litigios de propiedad conocidos en la zona.</li></ul></div>''')
# 5 land scenarios
rows=''.join(f'<tr><td class="n">{f(p/1e6)}</td><td class="n">{f(a/1e6)}</td><td class="n">{f(e)}</td><td class="n">{f(e*1.065)} – {f(e*1.09)}</td></tr>' for p,a,e in land)
H.append(f'''<div class="pg"><h2>Compra del terreno · escenarios para {f(are,2)} are ({f(site)} m²)</h2>
<table><tr><th class="n">Precio (M IDR/are)</th><th class="n">Coste del terreno (M IDR)</th><th class="n">Coste del terreno (€)</th><th class="n">Con gastos de compra 6,5–9 % (€)</th></tr>{rows}</table>
<p class="note">Fila de 150 M IDR/are = precio de referencia del proyecto. El cambio usado es 20.070 IDR/€.</p>
<h3>Gastos de compra (aparte del precio)</h3>
<ul><li>Impuesto de adquisición BPHTB: 5 % (sobre el mayor entre el precio y el valor fiscal, con umbral exento local).</li>
<li>Notaría/PPAT: 1–2,5 % y honorarios legales: 0,5–1,5 % (según <a href="https://www.globalpropertyguide.com/Asia/Indonesia/Taxes-and-Costs">Global Property Guide</a>), que estima 6,5–9 % de costes adicionales para el comprador.</li>
<li>El impuesto de transmisión (PPh) lo paga normalmente el vendedor; las fuentes no coinciden en el porcentaje exacto.</li></ul>
<div class="warn">Antes de firmar: certificado del terreno (BPN), zonificación turística (KKPR), comprobación de HGB/HPL y precio contrastado con un tasador local o PPAT. Los precios de oferta suelen negociarse a la baja.</div></div>''')
# 6 construction contractor
H.append(f'''<div class="pg"><h2>Construcción · tarifas del contratista (PT Bukit Kumin Generations, 2026)</h2>
<p>La oferta recibida es de «Estimated Cost of Work» para 60 suites + 8 villas. Aplico sus tarifas por m² a las superficies de este proyecto (mismas partidas: estructura, arquitectura e instalaciones).</p>
<table><tr><th>Tarifa de la oferta</th><th class="n">IDR/m²</th><th class="n">€/m²</th></tr>
<tr><td>Suites (estructura 3,24 M + arquitectura 4,86 M + MEP 2,70 M)</td><td class="n">10.800.000</td><td class="n">{f(10.8e6/FX)}</td></tr>
<tr><td>Pasillos, escaleras, recepción, restaurante y spa</td><td class="n">10.200.000</td><td class="n">{f(10.2e6/FX)}</td></tr></table>
<table><tr><th>Partida de este proyecto</th><th class="n">m²</th><th class="n">M IDR</th><th class="n">Euros</th></tr>
<tr><td>24 suites × 35 m²</td><td class="n">{f(suites,1)}</td><td class="n">{f(c_suites/1e6)}</td><td class="n">{f(eur(c_suites))}</td></tr>
<tr><td>6 escaleras + rellanos</td><td class="n">{f(stairs,1)}</td><td class="n">{f(c_stairs/1e6)}</td><td class="n">{f(eur(c_stairs))}</td></tr>
<tr><td>Lobby (restaurante, recepción, spa/yoga)</td><td class="n">{f(lobby,1)}</td><td class="n">{f(c_lobby/1e6)}</td><td class="n">{f(eur(c_lobby))}</td></tr>
<tr class="tot"><td>Total, tarifas del contratista</td><td class="n">{f(built,1)}</td><td class="n">{f(c_total/1e6)}</td><td class="n">{f(eur(c_total))}</td></tr>
<tr><td>+ 5 % de gastos de gestión (la oferta indica 5–10 %)</td><td class="n"></td><td class="n">{f(cons['g5']/1e6)}</td><td class="n">{f(eur(cons['g5']))}</td></tr>
<tr><td>+ 10 % de gastos de gestión</td><td class="n"></td><td class="n">{f(cons['g10']/1e6)}</td><td class="n">{f(eur(cons['g10']))}</td></tr>
<tr class="tot"><td>+ 30 % de desviación posible (escenario prudente)</td><td class="n"></td><td class="n">{f(cons['d30']/1e6)}</td><td class="n">{f(eur(cons['d30']))}</td></tr></table>
<p class="note">Coste medio: {f(c_total/built/1e6,2)} M IDR/m² = {f(eur(c_total)/built)} €/m². Los balcones (144 m²) se han contado al precio de suite por prudencia. Una obra más pequeña que la presupuestada puede tener un precio unitario mayor: pedir al contratista una oferta nueva con estos planos.</p></div>''')
# 7 benchmarks + exclusions
rows=''.join(f'<tr><td>{t}</td><td class="n">{f(a/1e6,1)}{"" if a==b else " – "+f(b/1e6,1)}</td><td class="n">{f(eur(a*built))}{"" if a==b else " – "+f(eur(b*built))}</td></tr>' for t,a,b in bm)
H.append(f'''<div class="pg"><h2>Construcción · contraste con precios publicados</h2>
<table><tr><th>Referencia</th><th class="n">M IDR/m²</th><th class="n">Para 1.079 m² (€)</th></tr>{rows}
<tr class="tot"><td>Oferta del contratista (esta obra)</td><td class="n">{f(c_total/built/1e6,1)}</td><td class="n">{f(eur(c_total))}</td></tr></table>
<p class="note">Conversión USD→IDR a 16.950 (tipo implícito de un informe de 2026). Fuentes: <a href="https://www.amoda.id/en/articles/simak-biaya-bangun-hotel-dan-vila-di-indonesia">Amoda</a>, <a href="https://kingswoodbalivillas.com/building-a-villa-complex-or-boutique-hotel-in-bali-or-lombok-guide/">Kingswood (complejo/hotel boutique)</a>, <a href="https://kingswoodbalivillas.com/building-lombok-2026-guide-for-investors-developers/">Kingswood (guía Lombok 2026)</a>, <a href="https://lombokinvestmenthub.com/how-to-budget-a-lombok-investment-project-2027-construction/">Lombok Investment Hub</a> y <a href="https://rumavi.com/en/property-guides/lombok-vs-bali-vs-sumba-which-is-better-for-property-investment">Rumavi</a>. Son páginas de agentes y promotores: sirven de orden de magnitud.</p>
<div style="display:flex;gap:8mm"><div style="flex:1"><h3>Lo que la oferta NO incluye</h3><ul><li>Mobiliario (excluido expresamente)</li><li>Piscina (12 × 6 m)</li><li>Acometidas: electricidad, agua, saneamiento/PTAR, telecomunicaciones</li><li>Licencias y permisos (PBG/SLF)</li><li>Paisajismo y jardines</li><li>Obras previas de infraestructura y accesos en terreno de ladera</li><li>Aire acondicionado, equipos de cocina y spa, protección contra incendios, generador</li><li>Gastos de gestión del proyecto: +5–10 %</li></ul></div>
<div style="flex:1"><h3>Cómo leer el contraste</h3><ul><li>La tarifa del contratista ({f(eur(c_total)/built)} €/m²) cae en el tramo medio-bajo de los precios publicados para obra «de calidad media» y por debajo de «resort de lujo».</li><li>La cifra «llave en mano» de Kingswood (850 USD/m²) incluye piscina, mobiliario, acometidas y paisajismo: es la referencia para el total una vez presupuestados los extras.</li><li>Los permisos PBG/SLF no tienen precio fiable publicado: las tasas dependen del m² y de la regencia (Lombok Tengah, Perda 01/2024) y hay que pedirlas a la oficina de licencias.</li></ul></div></div></div>''')
# 8 matrix
def cell(p,k): return f(land[prices.index(p)][2]+eur(cons[k]))
rows=''.join(f'<tr><td class="n">{f(p/1e6)}</td><td class="n">{f(land[i][2])}</td><td class="n">{cell(p,"base")}</td><td class="n">{cell(p,"g10")}</td><td class="n">{cell(p,"d30")}</td></tr>' for i,p in enumerate(prices))
H.append(f'''<div class="pg"><h2>Total compra + construcción (sin extras ni gastos de compra)</h2>
<table><tr><th class="n">Terreno (M IDR/are)</th><th class="n">Terreno (€)</th><th class="n">+ construcción base (€)</th><th class="n">+ construcción +10 % (€)</th><th class="n">+ construcción +30 % (€)</th></tr>{rows}</table>
<p>En el caso de referencia (150 M IDR/are y obra con +30 %): <b>{f(d30_total)} €</b>, es decir <b>{f(d30_total/24)} € por suite</b>; en caso base: <b>{f(base_total)} €</b> ({f(base_total/24)} € por suite).</p>
<h3>Qué falta presupuestar para tener el coste completo</h3><ul><li>Piscina, acometidas, paisajismo, mobiliario y equipamiento (suites, restaurante, spa).</li><li>Permisos PBG/SLF y honorarios de proyecto y dirección de obra.</li><li>Gastos de compra del terreno (6,5–9 % sobre el precio).</li><li>Una oferta firme del contratista para este diseño (tamaño, 2 plantas y 6 escaleras), con precio cerrado o tope de desviación.</li></ul>
<p class="note">Referencia de «llave en mano» de mercado (850 USD/m², con piscina, mobiliario, acometidas y paisajismo): ≈ {f(eur(850*USD*built))} € de obra, a comparar con los {f(eur(c_total))} € de la oferta básica.</p></div>''')
# plans
titles={'01':'A-01 · Planta baja: alas, lobby, patio y aparcamiento lateral','02':'A-02 · Planta alta','03':'A-03 · Suite tipo 1:20 (pared húmeda compartida, bajantes)','04':'A-04 · Lobby 1:50','05':'A-05 · Fontanería y saneamiento (esquema)','06':'A-06 · Alzado y secciones'}
for k,t in titles.items():
    H.append(f'<div class="pg" style="padding:8mm 10mm"><img class="plan" src="plano_sikara/planos/A-{k}.jpg"><div class="foot">{t} · anteproyecto, sujeto a revisión por arquitecto con licencia en Indonesia</div></div>')
# sources / limits
H.append('''<div class="pg"><h2>Supuestos, límites y fuentes</h2>
<ul><li><b>Precios de terreno:</b> son precios de oferta de portales y agentes, sin datos de transacción; no hay cifras propias de Sukadana. Verificar con tasador local, PPAT y notario.</li>
<li><b>Precios de construcción:</b> las tarifas por m² de la oferta del contratista se han aplicado a un diseño más pequeño que el presupuestado; las referencias publicadas proceden de páginas comerciales. Pedir oferta firme.</li>
<li><b>Superficies:</b> a ejes, de los planos adjuntos (suite 35,00 m² incluido balcón; escaleras y rellanos exteriores incluidos en el construido a tarifa de zonas comunes).</li>
<li><b>Cambios:</b> 20.070 IDR/€ (el del proyecto) y 16.950 IDR/USD (tipo implícito en un informe de 2026).</li>
<li><b>Planos:</b> anteproyecto; las instalaciones (fontanería, saneamiento, estructura) requieren cálculo por técnico competente.</li></ul>
<h3>Fuentes consultadas</h3><ul>
<li><a href="https://www.rumah123.com/en/sale/lombok-tengah/kuta/land/">Rumah123 · terrenos en Kuta</a> · <a href="https://www.99.co/id/jual/tanah/lombok-tengah">99.co · terrenos en Lombok Tengah</a> · <a href="https://www.lamudi.co.id/jual/nusa-tenggara-barat/lombok-tengah/tanah/">Lamudi</a> · <a href="https://www.brighton.co.id/cari-properti/view/jl-pariwisata-pantai-kuta-orwe">Brighton</a> · <a href="https://kinnara.asia/blog/lombok-vs-bali-property-value">Kinnara</a></li>
<li><a href="https://www.globalpropertyguide.com/Asia/Indonesia/Taxes-and-Costs">Global Property Guide · impuestos y costes</a> · <a href="https://www.dfdl.com/insights/content-hub/articles/foreign-investment-indonesia-real-estate/">DFDL 2026</a> · <a href="https://www.aseanbriefing.com/news/understanding-hgb-land-rights-and-other-land-titles-for-foreign-investors-in-indonesia/">ASEAN Briefing (HGB)</a></li>
<li><a href="https://www.amoda.id/en/articles/simak-biaya-bangun-hotel-dan-vila-di-indonesia">Amoda</a> · <a href="https://kingswoodbalivillas.com/building-lombok-2026-guide-for-investors-developers/">Kingswood Lombok 2026</a> · <a href="https://lombokinvestmenthub.com/how-to-budget-a-lombok-investment-project-2027-construction/">Lombok Investment Hub</a> · <a href="https://rumavi.com/en/property-guides/lombok-vs-bali-vs-sumba-which-is-better-for-property-investment">Rumavi</a></li>
<li>Oferta «Estimated Cost of Work» de PT Bukit Kumin Generations (documento del promotor, 2026).</li></ul>
<p class="note">Algunas páginas (p. ej. guías de precios por zona) no pudieron abrirse desde el entorno de trabajo; las cifras se han tomado de resultados de búsqueda y se indican como tales.</p></div>''')
H.append('</body></html>')
open('/home/user/hello-world/dossier.html','w').write('\n'.join(H))
