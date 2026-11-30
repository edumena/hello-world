import sys
LANG=sys.argv[1]
def L(es,en): return en if LANG=='en' else es
D='/tmp/claude-0/-home-user-hello-world/85593f7b-942f-53b5-a36b-e93208719dac/scratchpad/dos/'
R='/tmp/claude-0/-home-user-hello-world/85593f7b-942f-53b5-a36b-e93208719dac/scratchpad/rf/'.replace('5-a36b-e93208719dac/scratchpad/rf','5-a36b-e93208719dac/scratchpad/rf')
R='/tmp/claude-0/-home-user-hello-world/85593f7b-942f-53b5-a36b-e93208719dac/scratchpad/rf/'
css='''<style>@page{size:A4 landscape;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Helvetica,Arial,sans-serif;color:#222}
.pg{width:297mm;height:210mm;page-break-after:always;position:relative;padding:12mm 15mm;overflow:hidden}
h1{font-size:30pt;margin:0 0 3mm}h2{font-size:18pt;margin:0 0 3mm;color:#1f3b2c}h3{font-size:11.5pt;margin:3mm 0 1.5mm;color:#7a4a1d}
p,li{font-size:10pt;line-height:1.4;margin:1.1mm 0}ul{padding-left:5mm;margin:1mm 0}
table{border-collapse:collapse;width:100%;font-size:9.2pt}td,th{border:1px solid #cfc7b6;padding:1.2mm 2mm;text-align:left;vertical-align:top}th{background:#eee5d2}td.n,th.n{text-align:right;white-space:nowrap}tr.t td{font-weight:bold;background:#f6f0e2}tr.c td{background:#e4ecd9;font-weight:bold}
.two{display:flex;gap:6mm}.two>div{flex:1}.w{background:#fdf0e6;border-left:3px solid #c9772b;padding:2mm 4mm;font-size:9.3pt;margin:2.5mm 0}
.cover{padding:0;background:#1f2a22}.cover img{width:100%;height:210mm;object-fit:cover;opacity:.85}.cover .t{position:absolute;left:18mm;bottom:18mm;right:18mm;color:#fff;text-shadow:0 1px 8px rgba(0,0,0,.8)}
.row{display:flex;gap:6mm;align-items:center;margin-bottom:3mm}.row img{width:150mm;border-radius:2mm}.row .tx{flex:1}.plan{width:100%;height:182mm;object-fit:contain}
.foot{position:absolute;bottom:5mm;left:15mm;right:15mm;font-size:8pt;color:#888;display:flex;justify-content:space-between}.blank{background:#fffbe8}
</style>'''
n=[0]
def pg(body):
    n[0]+=1
    return f'<div class="pg">{body}<div class="foot"><span>Q Lombok Living · '+L('Petición de presupuesto','Request for quotation')+f'</span><span>{n[0]}</span></div></div>'
H=['<!doctype html><html lang="'+LANG+'"><head><meta charset="utf-8">'+css+'</head><body>']
H.append(f'<div class="pg cover"><img src="{D}01_vista_aerea.jpg"><div class="t"><h1>'+L('Petición de presupuesto de construcción','Construction Request for Quotation')+'</h1><p style="font-size:15pt">'+L('Yoga Retreat · 24 suites + lobby · Kuta Mandalika, Lombok','Yoga Retreat · 24 suites + lobby · Kuta Mandalika, Lombok')+'</p><p style="font-size:11pt">'+L('Cliente: PT Lombok Harmony Development (PT PMA) · Preparado para el arquitecto, para su envío al constructor · Noviembre 2026','Client: PT Lombok Harmony Development (PT PMA) · Prepared for the architect, to be forwarded to the contractor · November 2026')+'</p></div></div>')
# letter
H.append(pg('<h2>'+L('Carta de petición','Request letter')+'</h2><div class="two"><div>'+L('''<p>Estimado constructor:</p><p>Les solicitamos un <b>presupuesto cerrado, desglosado y llave en mano</b> para construir un complejo de <b>24 suites de 35 m²</b> y un lobby de una planta, con piscina y jardines, en Desa Sukadana, Kuta Mandalika (Lombok Tengah, NTB). Este dossier contiene los planos de anteproyecto, imágenes de referencia y las especificaciones de partida.</p><p>Para poder comparar ofertas con precisión, les pedimos:</p><ul><li>Presupuesto <b>capítulo por capítulo</b> con mediciones, precios unitarios y totales, usando la plantilla de la página «Mediciones».</li><li>Indicar <b>todas las hipótesis</b> que han tomado donde falte información (cimentación, estructura, acabados).</li><li>Precio por separado de las <b>exclusiones y opciones</b>.</li><li>Programa de obra, forma de pago, garantías y seguros.</li></ul>''','''<p>Dear contractor,</p><p>We request a <b>fixed-price, itemised, turnkey quotation</b> to build a complex of <b>24 suites of 35 m²</b> and a single-storey lobby, with pool and gardens, in Desa Sukadana, Kuta Mandalika (Central Lombok, NTB). This dossier contains the preliminary drawings, reference images and the starting specifications.</p><p>To compare offers accurately, please provide:</p><ul><li>A quotation <b>chapter by chapter</b> with quantities, unit rates and totals, using the template on the “Bill of quantities” page.</li><li>All <b>assumptions</b> you made where information is missing (foundations, structure, finishes).</li><li>Separate prices for <b>exclusions and options</b>.</li><li>Construction programme, payment terms, warranties and insurances.</li></ul>''')+'</div><div><h3>'+L('Datos de la petición','RFQ details')+'</h3><table><tr><td>'+L('Cliente','Client')+'</td><td>PT Lombok Harmony Development (PT PMA)</td></tr><tr><td>'+L('Arquitecto / contacto','Architect / contact')+'</td><td class="blank">[ '+L('nombre, teléfono, e-mail de Tamara','Tamara: name, phone, e-mail')+' ]</td></tr><tr><td>'+L('Fecha de envío','Date issued')+'</td><td class="blank">[ __ / __ / 2026 ]</td></tr><tr><td>'+L('Fecha límite de oferta','Quotation deadline')+'</td><td class="blank">[ __ / __ / 2026 ]</td></tr><tr><td>'+L('Visita de obra','Site visit')+'</td><td class="blank">[ '+L('fecha a acordar','date to be agreed')+' ]</td></tr><tr><td>'+L('Moneda','Currency')+'</td><td>IDR ('+L('rupias indonesias','Indonesian rupiah')+')</td></tr><tr><td>'+L('Validez de la oferta','Offer validity')+'</td><td>'+L('mínimo 90 días','minimum 90 days')+'</td></tr><tr><td>'+L('Plazo de obra previsto','Expected construction period')+'</td><td>'+L('24 meses (el constructor propondrá programa)','24 months (contractor to propose programme)')+'</td></tr></table><div class="w">'+L('Preguntas sobre los planos: envíenlas por escrito al arquitecto. Las respuestas se compartirán con todos los ofertantes.','Questions about the drawings: send them in writing to the architect. Answers will be shared with all bidders.')+'</div></div></div>'))
# project data
H.append(pg('<h2>'+L('Datos del proyecto','Project data')+'</h2><div class="two"><div><table>'+''.join(f'<tr><td>{a}</td><td class="n">{b}</td></tr>' for a,b in (
(L('Uso','Use'),L('Retiro de yoga / alojamiento turístico','Yoga retreat / tourist accommodation')),
(L('Suites','Suites'),L('24 (12 por planta), 35,00 m² cada una incl. balcón','24 (12 per floor), 35.00 m² each incl. balcony')),
(L('Plantas','Storeys'),L('Alas: 2 plantas · Lobby: 1 planta','Wings: 2 storeys · Lobby: 1 storey')),
(L('Altura entre forjados','Floor-to-floor height'),'3,00 m' if LANG=='es' else '3.00 m'),
(L('Altura total alas / lobby','Total height wings / lobby'),'+6,30 m / +3,80 m' if LANG=='es' else '+6.30 m / +3.80 m'),
(L('Superficie construida total','Total built area'),'≈ 1.084,6 m²' if LANG=='es' else '≈ 1,084.6 m²'),
(L('  Suites (24 × 35)','  Suites (24 × 35)'),'840,0 m²' if LANG=='es' else '840.0 m²'),
(L('  Lobby (restaurante, recepción, spa/yoga)','  Lobby (restaurant, reception, spa/yoga)'),'190,0 m²' if LANG=='es' else '190.0 m²'),
(L('  6 escaleras exteriores + rellanos','  6 external stairs + landings'),'54,6 m²' if LANG=='es' else '54.6 m²'),
(L('Huella edificada','Building footprint'),'688,75 m²' if LANG=='es' else '688.75 m²'),
(L('Parcela','Plot'),'48,50 × 45,25 m = 2.194,6 m²' if LANG=='es' else '48.50 × 45.25 m = 2,194.6 m²'),
(L('Piscina','Swimming pool'),'12,00 × 6,00 m, prof. 1,40 m' if LANG=='es' else '12.00 × 6.00 m, depth 1.40 m'),
(L('Aparcamiento','Parking'),L('18 motos + 6 coches','18 motorbikes + 6 cars')),
(L('Título del terreno','Land title'),'HGB (80 '+L('años','years')+')'))) +'</table></div><div><h3>'+L('Concepto de diseño','Design concept')+'</h3><ul>'+''.join(f'<li>{x}</li>' for x in (
L('<b>Tres edificios idénticos</b> de dos plantas en «U» alrededor de la piscina; el lobby cierra el frente.','<b>Three identical</b> two-storey buildings in a “U” around the pool; the lobby closes the front.'),
L('<b>Sin pasillos:</b> pareja de suites con una escalera exterior recta de 1,20 m (19 contrahuellas de 15,8 cm, huella 31 cm).','<b>No corridors:</b> each pair of suites shares a straight external stair of 1.20 m (19 risers of 15.8 cm, tread 31 cm).'),
L('<b>Una sola pared interior</b> por suite: el baño ocupa todo el ancho al fondo, con ducha sin plato y puerta corredera.','<b>One internal partition</b> per suite: the bathroom spans the full width at the back, walk-in shower and sliding door.'),
L('<b>Baños espalda con espalda</b> en el muro medianero y en vertical entre plantas para compartir bajantes.','<b>Bathrooms back to back</b> on the party wall and stacked vertically to share soil stacks.'),
L('Estética: cuerpo crema enlucido, losas de cubierta y balcón con borde ondulado, lamas de teca, carpintería de madera, travertino.','Aesthetic: cream rendered volumes, roof and balcony slabs with wavy edges, teak slats, timber joinery, travertine.'),
L('Jardines posteriores de bajo coste: tatami de madera con gong y jardín de descanso con columpio.','Low-cost back gardens: timber tatami with gong and a rest garden with a swing.')))+'</ul></div></div>'))
# drawing list
H.append(pg('<h2>'+L('Documentos incluidos y estado','Documents included and status')+'</h2><table><tr><th>'+L('Hoja','Sheet')+'</th><th>'+L('Contenido','Content')+'</th><th>'+L('Estado','Status')+'</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in (
('A-01',L('Planta baja (±0,00): alas, lobby, patio, aparcamientos y jardines','Ground floor (±0.00): wings, lobby, courtyard, parking and gardens'),L('Incluida · anteproyecto','Included · preliminary')),
('A-02',L('Planta alta (+3,00): suites 13–24, cubierta del lobby','First floor (+3.00): suites 13–24, lobby roof'),L('Incluida · anteproyecto','Included · preliminary')),
('A-03',L('Suite tipo 1:20: planta baja y alta, mobiliario, bajantes','Typical suite 1:20: ground and first floor, furniture, soil stacks'),L('Incluida · anteproyecto','Included · preliminary')),
('A-05',L('Saneamiento y fontanería: esquema de principio','Drainage and plumbing: schematic'),L('Incluida · esquema, sin dimensionar','Included · schematic, not sized')),
(L('Renders','Renders'),L('6 imágenes de referencia (aérea, patio, llegada, ala, jardines)','6 reference images (aerial, courtyard, arrival, wing, gardens)'),L('Incluidos · solo orientativos, mandan los planos','Included · indicative only, drawings prevail')),
(L('Alzados y secciones','Elevations and sections'),L('Alzados exteriores, secciones por escalera y por suite','Exterior elevations, stair and suite sections'),'<b>'+L('Pendiente de actualizar al diseño final','To be updated to the final design')+'</b>'),
(L('Estructura y cimentación','Structure and foundations'),L('Proyecto estructural, estudio geotécnico','Structural design, geotechnical report'),'<b>'+L('NO disponible · lo propondrá el constructor/ingeniero','NOT available · to be proposed by contractor/engineer')+'</b>'),
(L('Instalaciones (MEP)','MEP'),L('Electricidad, iluminación, climatización, incendios','Electrical, lighting, HVAC, fire protection'),'<b>'+L('NO disponible · criterios en las especificaciones','NOT available · criteria in the specifications')+'</b>'),
(L('Cuadro de acabados y carpinterías','Finishes and joinery schedule'),L('Detalle por estancia','Per-room detail'),L('Resumen en las especificaciones; detalle pendiente','Summary in specifications; detail pending'))))+'</table><div class="w">'+L('Los planos son de <b>anteproyecto</b>, no de ejecución. Las medidas están a ejes y en metros. Si hay discrepancias entre documentos, prevalecen los planos sobre los renders.','The drawings are <b>preliminary design</b>, not construction drawings. Dimensions are axis-to-axis, in metres. In case of discrepancy, drawings prevail over renders.')+'</div>'))
# renders
cap={'01_vista_aerea':(L('Vista aérea','Aerial view'),L('Tres edificios idénticos en «U», lobby delante, motos a la izquierda y coches a la derecha, jardines atrás.','Three identical buildings in a “U”, lobby in front, motorbikes on the left and cars on the right, gardens at the back.')),
'02_patio_piscina':(L('Patio y piscina','Courtyard and pool'),L('Ala del fondo con dos escaleras; piscina de 12 × 6 m y plataforma de yoga.','Back wing with two stairs; 12 × 6 m pool and yoga platform.')),
'03_llegada_lobby':(L('Llegada y lobby','Arrival and lobby'),L('Lobby de una planta con marquesina sobre dos postes de teca y lamas de madera.','Single-storey lobby with canopy on two teak posts and timber slats.')),
'04_ala_escaleras':(L('Ala lateral','Side wing'),L('Dos escaleras rectas por edificio con pantallas de lamas de teca.','Two straight stairs per building with teak slat screens.')),
'05_jardin_meditacion_gong':(L('Zona de meditación','Meditation area'),L('Tatami de madera de 5,5 × 5,5 m y gong.','5.5 × 5.5 m timber tatami and gong.')),
'06_jardin_columpio':(L('Jardín de descanso','Rest garden'),L('Árbol de sombra con columpio, bancos y palmeras.','Shade tree with swing, benches and palms.'))}
keys=list(cap)
for i in (0,2,4):
    body='<h2>'+L('Imágenes de referencia','Reference images')+'</h2>'+''.join(f'<div class="row"><img src="{D}{k}.jpg"><div class="tx"><h3>{cap[k][0]}</h3><p>{cap[k][1]}</p></div></div>' for k in keys[i:i+2])
    if i==4: body+='<p style="font-size:9pt;color:#777">'+L('Renders generados por IA a partir de la maqueta 3D: sirven para entender el aspecto y los materiales, no como detalle constructivo.','AI-generated renders based on the 3D model: they show look and materials, not construction detail.')+'</p>'
    H.append(pg(body))
for k in ('A-01','A-02','A-03','A-05'):
    H.append(pg(f'<img class="plan" src="{R}{k}_{LANG}.jpg">'))
# scope by zone
def tr(*c): return '<tr>'+''.join(f'<td>{x}</td>' for x in c)+'</tr>'
H.append(pg('<h2>'+L('Descripción de las obras y especificaciones de partida','Description of works and baseline specifications')+'</h2><table><tr><th style="width:23%">'+L('Elemento','Element')+'</th><th style="width:47%">'+L('Especificación de partida (anteproyecto)','Baseline specification (preliminary)')+'</th><th>'+L('El constructor debe confirmar / proponer','Contractor to confirm / propose')+'</th></tr>'+''.join(tr(*r) for r in (
(L('Cimentación','Foundations'),L('Sin estudio geotécnico todavía. Edificios de 2 plantas, cargas ligeras.','No geotechnical study yet. 2-storey buildings, light loads.'),L('Tipo (zapatas/losa), profundidad y hipótesis de terreno','Type (footings/raft), depth and ground assumptions')),
(L('Estructura','Structure'),L('Hormigón armado: pilares, vigas y forjados de planta alta y cubierta plana con borde ondulado. Voladizos de balcón 1,50 m y de cubierta ≈ 0,25–0,60 m.','Reinforced concrete: columns, beams, first-floor slab and flat roof slab with wavy edge. Balcony cantilever 1.50 m, roof overhang ≈ 0.25–0.60 m.'),L('Sistema estructural, resistencia sísmica (Lombok), grosor de losas','Structural system, seismic design (Lombok), slab thickness')),
(L('Muros','Walls'),L('Muros exteriores y medianeros de 20 cm; único tabique interior de suite de 10 cm (baño). Enlucido liso color crema.','20 cm external and party walls; single 10 cm internal suite partition (bathroom). Smooth cream render.'),L('Material (ladrillo, hormigón, bloque) y aislamiento','Material (brick, concrete, block) and insulation')),
(L('Cubiertas','Roofs'),L('Losa plana con ligera pendiente, borde ondulado crema, impermeabilización y voladizo; lobby a +3,80 m.','Flat slab with slight slope, cream wavy edge, waterproofing and overhang; lobby at +3.80 m.'),L('Sistema de impermeabilización y drenaje, garantía','Waterproofing and drainage system, warranty')),
(L('Escaleras exteriores','External stairs'),L('6 escaleras rectas de 1,20 m: 19 contrahuellas de 15,8 cm, huella 31 cm, rellano 1,50 × 1,60 m. Travertino o piedra antideslizante, drenaje, pasamanos a 0,90 m a ambos lados, pantallas de lamas de teca.','6 straight stairs of 1.20 m: 19 risers of 15.8 cm, tread 31 cm, landing 1.50 × 1.60 m. Non-slip travertine or stone, drainage, handrails at 0.90 m both sides, teak slat screens.'),L('Material y sistema de ejecución','Material and construction method')),
(L('Carpintería','Joinery'),L('Por suite: corredera de vidrio 3,20 × 2,55 m al balcón; puerta corredera de baño 0,90 × 2,10; ventana alta de baño 1,50 × 0,60 (antepecho +1,80); puerta de entrada 0,90 × 2,10 (planta alta). Madera de teca o aluminio imitación madera.','Per suite: sliding glass 3.20 × 2.55 m to balcony; bathroom sliding door 0.90 × 2.10; high bathroom window 1.50 × 0.60 (sill +1.80); entrance door 0.90 × 2.10 (first floor). Teak or wood-effect aluminium.'),L('Marca, perfil, vidrio (simple/doble), cerraduras','Make, profile, glazing (single/double), locks')),
(L('Barandillas y lamas','Railings and slats'),L('Barandilla de cristal con jardinera corrida en balcones; lamas verticales de teca en testeros y entre balcones.','Glass railing with continuous planter on balconies; vertical teak slats at ends and between balconies.'),L('Tipo de cristal, anclajes, tratamiento de la madera','Glass type, fixings, timber treatment')),
(L('Suelos','Floors'),L('Interior: terrazo claro o microcemento (a definir). Balcones/terrazas, escaleras y patio: travertino o piedra antideslizante. Terraza de piscina y plataforma de yoga: madera de teca.','Interior: light terrazzo or microcement (tbc). Balconies/terraces, stairs and courtyard: non-slip travertine or stone. Pool deck and yoga platform: teak.'),L('Material, formato y precio por m²','Material, format and rate per m²')),
(L('Baño (24 uds.)','Bathroom (24 no.)'),L('Ducha sin plato 1,35 × 1,80 m con mampara fija de cristal, inodoro suspendido con cisterna empotrada, lavabo sobre encimera de 1,40 m, grifería, extractor, ventana alta. Revestimiento de piedra/porcelánico.','Walk-in shower 1.35 × 1.80 m with fixed glass screen, wall-hung WC with concealed cistern, 1.40 m vanity, taps, extractor, high window. Stone/porcelain cladding.'),L('Marcas y modelo, agua caliente (calentador individual / central)','Makes and models, hot water (individual / central heater)')),
(L('Instalaciones','MEP'),L('Fontanería y saneamiento según A-05 (9 bajantes Ø110 en las alas + 3 en el lobby; colector Ø160; anillo de agua Ø32). Electricidad, iluminación, tomas, climatización por split o similar, extracción, ventilación cruzada.','Plumbing and drainage per A-05 (9 Ø110 stacks in wings + 3 in lobby; Ø160 collector; Ø32 water ring). Electrical, lighting, sockets, split-type A/C or similar, extraction, cross ventilation.'),L('Diseño y dimensionado, depuradora (STP), depósito y bombeo, cuadro eléctrico, generador','Design and sizing, STP, tank and pumping, switchboard, generator')),
(L('Lobby','Lobby'),L('19 × 10 m: restaurante con cocina, recepción, WC, almacén, vestuario, 2 salas de tratamiento y sala de yoga. Fachada de lamas de teca y vidrio corredero al patio (2 × 6,00 m + puerta doble 2,20 m).','19 × 10 m: restaurant with kitchen, reception, WC, store, changing room, 2 treatment rooms and yoga room. Teak slat façade and sliding glass to the courtyard (2 × 6.00 m + 2.20 m double door).'),L('Equipamiento de cocina y spa: incluido o no','Kitchen and spa equipment: included or not')),
(L('Piscina','Pool'),L('12 × 6 m, prof. 1,40 m, revestimiento, filtración, escalón de acceso, terraza de madera.','12 × 6 m, depth 1.40 m, finish, filtration, entry steps, timber deck.'),L('Tipo (hormigón/prefabricada), equipos','Type (concrete/prefab), equipment')),
(L('Exteriores','External works'),L('Pavimento de patio y accesos, viales y aparcamientos (18 motos, 6 coches), jardines, arbolado, tatami de madera con gong, columpio y bancos, iluminación exterior.','Courtyard and access paving, roads and parking (18 motorbikes, 6 cars), gardens, trees, timber tatami with gong, swing and benches, external lighting.'),L('Alcance del paisajismo incluido','Scope of landscaping included'))))+'</table>'))
# quantities BOQ
def num(x): return f'{x:,.0f}'.replace(',','.') if LANG=='es' else f'{x:,.0f}'
def q(a,b=0):
    s=f'{a:,.{b}f}'
    return s.replace(',','X').replace('.',',').replace('X','.') if LANG=='es' else s
chap=[
('1',L('Preliminares y obras provisionales','Preliminaries and temporary works'),[
 (L('Instalación de obra, vallado, casetas, seguridad, agua y luz provisional','Site set-up, fencing, site offices, security, temporary water and power'),'ls','1'),
 (L('Dirección de obra, gestión y seguros del contratista (24 meses)','Contractor site management, supervision and insurances (24 months)'),'ls','1'),
 (L('Replanteo, topografía y control de calidad','Setting-out, survey and quality control'),'ls','1')]),
('2',L('Movimiento de tierras y cimentación','Earthworks and foundations'),[
 (L('Desbroce y nivelación de la parcela','Site clearing and levelling'),'m²',q(2194.6,1)),
 (L('Excavación y relleno para cimentación (huella 688,75 m²)','Excavation and backfill for foundations (footprint 688.75 m²)'),'m²',q(688.75,2)),
 (L('Cimentación de hormigón armado','Reinforced-concrete foundations'),'ls','1'),
 (L('Solera de planta baja','Ground slab'),'m²',q(688.75,2))]),
('3',L('Estructura de hormigón armado','Reinforced-concrete structure'),[
 (L('Pilares y vigas, planta baja y alta','Columns and beams, ground and first floor'),'ls','1'),
 (L('Forjado de planta alta (12 suites × 35 m² incl. balcón + rellanos)','First-floor slab (12 suites × 35 m² incl. balcony + landings)'),'m²',q(434.4,1)),
 (L('Losa de cubierta de las alas, con voladizo y borde ondulado (3 alas)','Wing roof slab with overhang and wavy edge (3 wings)'),'m²',q(555.8,1)),
 (L('Losa de cubierta del lobby','Lobby roof slab'),'m²',q(207.8,1)),
 (L('Escaleras exteriores de hormigón (6 × 19 contrahuellas, 1,20 m ancho)','External concrete stairs (6 × 19 risers, 1.20 m wide)'),'ud','6')]),
('4',L('Albañilería y revestimientos','Masonry and renders'),[
 (L('Muros exteriores y medianeros de 20 cm (medir sobre planos)','20 cm external and party walls (measure from drawings)'),'m²','—'),
 (L('Tabique interior de baño de 10 cm (24 × 4,00 m de longitud)','10 cm bathroom partition (24 × 4.00 m long)'),'m',q(96,0)),
 (L('Enlucido exterior e interior, color crema','External and internal render, cream colour'),'m²','—'),
 (L('Impermeabilización de cubiertas y balcones','Waterproofing of roofs and balconies'),'m²',q(555.8+207.8+144,1))]),
('5',L('Carpintería y cerrajería','Joinery and metalwork'),[
 (L('Corredera de vidrio 3,20 × 2,55 m al balcón','Sliding glass door 3.20 × 2.55 m to balcony'),'ud','24'),
 (L('Puerta corredera de baño 0,90 × 2,10 m','Bathroom sliding door 0.90 × 2.10 m'),'ud','24'),
 (L('Ventana alta de baño 1,50 × 0,60 m','High bathroom window 1.50 × 0.60 m'),'ud','24'),
 (L('Puerta de entrada de suite 0,90 × 2,10 m (planta alta)','Suite entrance door 0.90 × 2.10 m (first floor)'),'ud','12'),
 (L('Compuerta de 1,00 m en antepecho de terraza (planta baja)','1.00 m gate in terrace parapet (ground floor)'),'ud','12'),
 (L('Barandilla de cristal con jardinera (4,00 m por suite de planta alta)','Glass railing with planter (4.00 m per first-floor suite)'),'m',q(48,0)),
 (L('Pantallas de lamas de teca (testeros y entre balcones)','Teak slat screens (ends and between balconies)'),'ud','ls'),
 (L('Pasamanos de escalera, ambos lados (6 × 2 × 5,58 m)','Stair handrails, both sides (6 × 2 × 5.58 m)'),'m',q(67,0)),
 (L('Lobby: corredera 6,00 × 2,60 m (2 uds.) y puerta doble 2,20 m','Lobby: sliding glass 6.00 × 2.60 m (2 no.) and 2.20 m double door'),'ud','2 + 1')]),
('6',L('Acabados','Finishes'),[
 (L('Suelo interior de suites (baño 8 + habitación 21 m²) × 24','Suite interior floor (bath 8 + room 21 m²) × 24'),'m²',q(696,0)),
 (L('Suelo de balcones y terrazas de suite (24 × 6 m²)','Suite balcony and terrace floors (24 × 6 m²)'),'m²',q(144,0)),
 (L('Revestimiento de baños (24)','Bathroom cladding (24)'),'ud','24'),
 (L('Suelo y acabados del lobby','Lobby floor and finishes'),'m²',q(190,0)),
 (L('Travertino/piedra en escaleras, rellanos y patio','Travertine/stone on stairs, landings and courtyard'),'m²',q(361+54.6,1)),
 (L('Falsos techos y pintura','Ceilings and paint'),'m²','—')]),
('7',L('Instalaciones','MEP'),[
 (L('Baños completos: ducha sin plato, inodoro, lavabo, grifería y accesorios','Complete bathrooms: walk-in shower, WC, vanity, taps and accessories'),'ud','24'),
 (L('Bajantes Ø110 (9 en alas + 3 en lobby)','Ø110 soil stacks (9 in wings + 3 in lobby)'),'ud','12'),
 (L('Colector perimetral Ø160 PVC (aprox., medido en A-05)','Perimeter collector Ø160 PVC (approx., scaled from A-05)'),'m',q(166,0)),
 (L('Anillo de agua fría Ø32 PEAD (aprox.) y derivaciones Ø20','Cold-water ring Ø32 HDPE (approx.) and Ø20 branches'),'m',q(166,0)),
 (L('Planta de tratamiento de aguas (STP), depósito y grupo de presión','Sewage treatment plant (STP), water tank and pressure set'),'ls','1'),
 (L('Producción de agua caliente','Hot-water production'),'ud','24'),
 (L('Instalación eléctrica, cuadros, iluminación y tomas (suites + lobby + exteriores)','Electrical installation, boards, lighting and sockets (suites + lobby + external)'),'ls','1'),
 (L('Climatización (24 suites + lobby)','Air conditioning (24 suites + lobby)'),'ud','25'),
 (L('Protección contra incendios y alarmas','Fire protection and alarms'),'ls','1'),
 (L('Datos, telefonía y CCTV','Data, telephony and CCTV'),'ls','1'),
 (L('Acometidas: agua, electricidad, telecomunicaciones','Utility connections: water, electricity, telecoms'),'ls','1')]),
('8',L('Piscina y exteriores','Pool and external works'),[
 (L('Piscina 12 × 6 m, prof. 1,40 m (72 m² de lámina; 100,8 m³) con equipos','Pool 12 × 6 m, depth 1.40 m (72 m² water; 100.8 m³) with equipment'),'ud','1'),
 (L('Terraza de madera de la piscina (aprox. 144 m²) y plataforma de yoga (aprox. 96 m²)','Timber pool deck (approx. 144 m²) and yoga platform (approx. 96 m²)'),'m²',q(240,0)),
 (L('Pasos ajardinados laterales (2 × 3,00 × 27,75 m)','Landscaped side walkways (2 × 3.00 × 27.75 m)'),'m²',q(166.5,1)),
 (L('Aparcamiento de motos (87,5 m²) y de coches (87,5 m²) y acceso (85,5 m²)','Motorbike parking (87.5 m²), car parking (87.5 m²) and access (85.5 m²)'),'m²',q(260.5,1)),
 (L('Jardines posteriores: tatami de madera 5,5 × 5,5 m con gong; columpio, bancos y plantación','Back gardens: 5.5 × 5.5 m timber tatami with gong; swing, benches and planting'),'ls','1'),
 (L('Arbolado, plantación y riego','Trees, planting and irrigation'),'ls','1'),
 (L('Iluminación exterior y señalización','External lighting and signage'),'ls','1')]),
('9',L('Lobby: equipamiento (opcional, cotizar aparte)','Lobby: equipment (optional, quote separately)'),[
 (L('Cocina profesional, campana y mobiliario de restaurante','Professional kitchen, hood and restaurant furniture'),'ls','1'),
 (L('Equipamiento de spa (2 salas) y sala de yoga','Spa equipment (2 rooms) and yoga room'),'ls','1'),
 (L('Mobiliario y equipamiento de las 24 suites (FF&E)','Furniture and equipment for the 24 suites (FF&E)'),'ud','24')])]
rows=''
for c,t,items in chap:
    rows+=f'<tr class="c"><td>{c}</td><td colspan="5">{t}</td></tr>'
    for i,(d,u,qt) in enumerate(items,1):
        rows+=f'<tr><td>{c}.{i}</td><td>{d}</td><td>{u}</td><td class="n">{qt}</td><td class="blank"></td><td class="blank"></td></tr>'
    rows+=f'<tr class="t"><td></td><td>{L("Subtotal capítulo","Chapter subtotal")} {c}</td><td></td><td></td><td></td><td class="blank"></td></tr>'
rows+='<tr class="t"><td></td><td>'+L('TOTAL PRESUPUESTO (sin PPN)','TOTAL QUOTATION (excl. VAT/PPN)')+'</td><td></td><td></td><td></td><td class="blank"></td></tr>'
head='<tr><th>#</th><th>'+L('Concepto','Item')+'</th><th>'+L('Ud.','Unit')+'</th><th class="n">'+L('Medición aprox.','Approx. qty')+'</th><th class="n">'+L('Precio unitario (IDR)','Unit rate (IDR)')+'</th><th class="n">'+L('Total (IDR)','Total (IDR)')+'</th></tr>'
# split rows across two pages
parts=rows.split('<tr class="c">')
groups=[parts[1:4],parts[4:7],parts[7:]]
for gi,g in enumerate(groups,1):
    body='<tr class="c">'+'<tr class="c">'.join(g)
    if gi==3: body=body.rstrip()
    intro=('<p style="font-size:9pt;color:#555">'+L('Las mediciones son aproximadas, tomadas de los planos de anteproyecto. El constructor debe <b>medir por su cuenta</b> y rellenar las celdas amarillas. «ls» = partida global; «—» = a medir por el constructor.','Quantities are approximate, taken from the preliminary drawings. The contractor must <b>take off its own quantities</b> and fill in the yellow cells. “ls” = lump sum; “—” = to be measured by the contractor.')+'</p>') if gi==1 else ''
    H.append(pg('<h2>'+L('Mediciones y plantilla de presupuesto','Bill of quantities and quotation template')+f' ({gi}/3)</h2>'+intro+'<table>'+head+body+'</table>'))
# inclusions/exclusions + commercial
H.append(pg('<h2>'+L('Alcance del precio y condiciones comerciales','Price scope and commercial terms')+'</h2><div class="two"><div><h3>'+L('El precio debe incluir','The price must include')+'</h3><ul>'+''.join(f'<li>{x}</li>' for x in (
L('Mano de obra, materiales, equipos, transporte y almacenaje.','Labour, materials, equipment, transport and storage.'),
L('Gestión de obra, supervisión, seguridad y salud, limpieza y retirada de escombros.','Site management, supervision, health and safety, cleaning and waste removal.'),
L('Obras provisionales, andamios y servicios temporales.','Temporary works, scaffolding and temporary services.'),
L('Pruebas, puesta en marcha, planos «as-built» y manuales.','Testing, commissioning, as-built drawings and manuals.'),
L('Garantías y periodo de subsanación de defectos.','Warranties and defects liability period.')))+'</ul><h3>'+L('Indicar si están incluidos o excluidos (precio aparte)','State whether included or excluded (separate price)')+'</h3><ul>'+''.join(f'<li>{x}</li>' for x in (
L('Proyecto estructural y de instalaciones; estudio geotécnico.','Structural and MEP design; geotechnical report.'),
L('Licencias y permisos (PBG/SLF, KKPR, ambiental, TDUP).','Licences and permits (PBG/SLF, KKPR, environmental, TDUP).'),
L('Acometidas de la compañía y tasas de conexión.','Utility company connections and fees.'),
L('Mobiliario, equipamiento de cocina y spa, decoración.','Furniture, kitchen and spa equipment, decoration.'),
L('Paisajismo, arbolado y elementos decorativos.','Landscaping, trees and decorative elements.'),
L('Generador, paneles solares, depuradora y depósito.','Generator, solar panels, STP and tank.')))+'</ul></div><div><h3>'+L('Condiciones comerciales a indicar','Commercial terms to state')+'</h3><table>'+''.join(f'<tr><td>{a}</td><td class="blank"></td></tr>' for a in (
L('Precio total (IDR) y tipo: cerrado / medido','Total price (IDR) and type: lump sum / measured'),
L('PPN (IVA) y retenciones PPh: tratamiento','VAT (PPN) and PPh withholding: treatment'),
L('Calendario de pagos propuesto','Proposed payment schedule'),
L('Anticipo y retención de garantía (%)','Advance payment and retention (%)'),
L('Plazo de ejecución y programa','Construction period and programme'),
L('Penalización por retraso (propuesta)','Delay penalty (proposal)'),
L('Garantía estructural / acabados / instalaciones (años)','Structural / finishes / MEP warranty (years)'),
L('Seguros (obra, responsabilidad civil, personal)','Insurance (works, liability, workers)'),
L('Validez de la oferta (días)','Offer validity (days)'),
L('Cláusula de variación de precios (indexación)','Price variation clause (indexation)'),
L('Precios unitarios para variaciones','Unit rates for variations')))+'</table><div class="w">'+L('Se valora una oferta <b>a precio cerrado</b> con tope de desviación. Indique qué circunstancias darían lugar a modificaciones de precio.','A <b>fixed-price</b> offer with a variation cap is preferred. State which circumstances would lead to price changes.')+'</div></div></div>'))
# questions & missing info
H.append(pg('<h2>'+L('Información pendiente y preguntas para el constructor','Missing information and questions for the contractor')+'</h2><div class="two"><div><h3>'+L('Todavía no disponible (se facilitará o lo propondrá el constructor)','Not yet available (to be provided or proposed by the contractor)')+'</h3><ul>'+''.join(f'<li>{x}</li>' for x in (
L('Estudio geotécnico y topografía de la parcela (nivel del terreno, pendientes, acceso).','Geotechnical study and plot survey (ground levels, slopes, access).'),
L('Proyecto estructural, cálculo sísmico y detalle de cimentación.','Structural design, seismic calculation and foundation details.'),
L('Proyecto de instalaciones (MEP) y dimensionado de la depuradora y del depósito.','MEP design and sizing of the STP and tank.'),
L('Cuadro de acabados, carpinterías y sanitarios por estancia.','Finishes, joinery and sanitaryware schedule per room.'),
L('Alzados y secciones actualizados y detalles constructivos (escalera, borde ondulado, lamas).','Updated elevations and sections and construction details (stair, wavy edge, slats).'),
L('Mobiliario y equipamiento (FF&E).','Furniture and equipment (FF&E).')))+'</ul><div class="w">'+L('Se ruega indicar en la oferta las hipótesis adoptadas en cada punto y su efecto en el precio.','Please state in the offer the assumptions adopted for each point and their effect on the price.')+'</div></div><div><h3>'+L('Preguntas','Questions')+'</h3><ul>'+''.join(f'<li>{x}</li>' for x in (
L('¿Qué sistema estructural y de cimentación propone, y cuánto cambia el precio si el terreno es peor de lo esperado?','Which structural and foundation system do you propose, and how much does the price change if the ground is worse than expected?'),
L('¿Cómo ejecutaría la losa de borde ondulado y los voladizos? ¿Hay alternativa más económica con el mismo aspecto?','How would you build the wavy-edge slab and the overhangs? Is there a cheaper alternative with the same look?'),
L('¿Qué acabado de suelo interior recomienda (terrazo, microcemento, porcelánico) y a qué precio por m²?','Which interior floor finish do you recommend (terrazzo, microcement, porcelain) and at what rate per m²?'),
L('¿Qué ahorro supone usar bambú/alang-alang o aluminio en lamas y pérgolas?','What saving would bamboo/alang-alang or aluminium slats and pergolas bring?'),
L('¿Cuánto tiempo y qué fases propone? ¿Se puede entregar por edificios?','What duration and phasing do you propose? Can it be delivered building by building?'),
L('¿Qué cualificación (SBU/SKA), referencias de obras similares y equipo asignaría?','What qualifications (SBU/SKA), references of similar works and assigned team?'),
L('¿Qué trámites de licencia y conexión gestionaría usted?','Which permit and utility-connection procedures would you handle?')))+'</ul></div></div>'))
H.append(pg('<h2>'+L('Lista de verificación de la oferta y firma','Quotation checklist and signature')+'</h2><div class="two"><div><table><tr><th>'+L('Documento a entregar','Deliverable')+'</th><th>✔</th></tr>'+''.join(f'<tr><td>{x}</td><td class="blank"></td></tr>' for x in (
L('Plantilla de mediciones rellenada (capítulos 1–9)','Completed bill of quantities (chapters 1–9)'),
L('Listado de hipótesis y exclusiones','List of assumptions and exclusions'),
L('Programa de obra (diagrama de Gantt)','Construction programme (Gantt chart)'),
L('Calendario de pagos propuesto','Proposed payment schedule'),
L('Marcas y modelos de materiales y equipos principales','Makes and models of main materials and equipment'),
L('Precios unitarios para variaciones','Unit rates for variations'),
L('Referencias de obras similares y datos de la empresa','References of similar works and company details'),
L('Certificados de cualificación, seguros y garantías','Qualification certificates, insurances and warranties'),
L('Opciones y alternativas de ahorro (con precio)','Options and cost-saving alternatives (priced)')))+'</table></div><div><h3>'+L('Declaración del oferente','Bidder declaration')+'</h3><p>'+L('El oferente declara haber examinado los documentos y la parcela, y que su oferta es válida durante el plazo indicado.','The bidder declares to have examined the documents and the site, and that its offer is valid for the stated period.')+'</p><table>'+''.join(f'<tr><td>{a}</td><td class="blank" style="height:11mm"></td></tr>' for a in (L('Empresa','Company'),L('Nombre y cargo','Name and position'),L('Fecha','Date'),L('Firma y sello','Signature and stamp')))+'</table><div class="w">'+L('Documento de anteproyecto con fines de presupuesto. No es un documento contractual. Los planos deben ser revisados y firmados por un arquitecto con licencia en Indonesia.','Preliminary design document for pricing purposes only. It is not a contract document. Drawings must be reviewed and signed by a licensed architect in Indonesia.')+'</div></div></div>'))
H.append('</body></html>')
open(f'/tmp/claude-0/-home-user-hello-world/85593f7b-942f-53b5-a36b-e93208719dac/scratchpad/rf/rfq_{LANG}.html','w').write('\n'.join(H))
