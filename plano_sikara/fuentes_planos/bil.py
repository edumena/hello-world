import sys
LANG='es'
def tr(es,en): return en if LANG=='en' else es
def num(x,d=2):
    s=f'{x:,.{d}f}'
    if LANG=='en': return s
    return s.replace(',','X').replace('.',',').replace('X','.')
def titleblock2(add,W,H,hoja,titulo,sub,escala):
    x0=40; y0=H-130; w=W-80
    add(f'<rect x="{x0}" y="{y0}" width="{w}" height="100" fill="#fff" stroke="#111" stroke-width="1.5"/>')
    add(f'<line x1="{x0+w*0.55}" y1="{y0}" x2="{x0+w*0.55}" y2="{y0+100}" stroke="#111"/><line x1="{x0+w*0.78}" y1="{y0}" x2="{x0+w*0.78}" y2="{y0+100}" stroke="#111"/>')
    add(f'<text x="{x0+12}" y="{y0+22}" font-size="11" fill="#555">{tr("PROYECTO","PROJECT")}</text><text x="{x0+12}" y="{y0+44}" font-size="17" font-weight="bold">Q Lombok Living · Yoga Retreat 24 suites</text>')
    add(f'<text x="{x0+12}" y="{y0+64}" font-size="11" fill="#333">{tr("Promotor: PT Lombok Harmony Development (PT PMA) · Emplazamiento: Desa Sukadana, Kuta Mandalika, Lombok Tengah, NTB","Client: PT Lombok Harmony Development (PT PMA) · Site: Desa Sukadana, Kuta Mandalika, Central Lombok, NTB")}</text>')
    add(f'<text x="{x0+12}" y="{y0+84}" font-size="10.5" fill="#a33">{tr("ANTEPROYECTO · No es documento de ejecución: debe ser revisado y firmado por arquitecto con licencia en Indonesia","PRELIMINARY DESIGN · Not a construction document: to be reviewed and signed by a licensed architect in Indonesia")}</text>')
    add(f'<text x="{x0+w*0.55+12}" y="{y0+22}" font-size="11" fill="#555">{tr("PLANO","DRAWING")}</text><text x="{x0+w*0.55+12}" y="{y0+46}" font-size="16" font-weight="bold">{titulo}</text>')
    add(f'<text x="{x0+w*0.55+12}" y="{y0+72}" font-size="11" fill="#333">{sub}</text>')
    add(f'<text x="{x0+w*0.78+12}" y="{y0+22}" font-size="11" fill="#555">{tr("HOJA / ESCALA / FECHA","SHEET / SCALE / DATE")}</text><text x="{x0+w*0.78+12}" y="{y0+52}" font-size="26" font-weight="bold">{hoja}</text>')
    add(f'<text x="{x0+w*0.78+12}" y="{y0+74}" font-size="11">{escala}</text><text x="{x0+w*0.78+12}" y="{y0+90}" font-size="11">30/11/2026 · {tr("cotas en metros, a ejes","dimensions in metres, axis to axis")}</text>')
