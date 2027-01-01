#!/usr/bin/env python3
"""Genera /mapei y las fichas /mapei/<producto> desde products.json.
Uso: python3 -I tools/mapei/build.py <carpeta public>
Fotos opcionales: assets/mapei/productos/<slug>.jpg, assets/mapei/publicidad/<slug>.jpg,
fichas: assets/mapei/fichas/<slug>.pdf, logo: assets/mapei/logo-mapei.png"""
import json, os, re, sys, urllib.parse as up
from html import escape as E

PUB = sys.argv[1]
DRAFT = os.environ.get('MAPEI_DRAFT', '1') == '1'   # 1 = noindex mientras se revisa
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'products.json'), encoding='utf-8'))
CATS = {c['id']: c for c in D['categorias']}
PROD = {p['slug']: p for p in D['productos']}
SYS = {s['id']: s for s in D['sistemas']}
BASE = 'https://www.grupoduralco.com'
WA = '50494405644'
BLUE = '#0B4F9C'  # azul MAPEI provisional: confirmar con el logo original

src = open(os.path.join(PUB, 'montaje-trituracion.html'), encoding='utf-8').read()
BASECSS = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
BASECSS = BASECSS[:BASECSS.index('.hero2')] if '.hero2' in BASECSS else BASECSS
TAIL = src[src.index('<!-- Botón flotante'):]
NAV = ('<a href="/pernos-de-anclaje">Pernos de anclaje</a><a href="/estructuras-metalicas">Estructuras metálicas</a>'
       '<a href="/mecanizado-cnc">Mecanizado CNC</a><a href="/repuestos-industriales">Repuestos industriales</a>'
       '<a href="/mapei">MAPEI</a><a href="/nosotros">Historia</a>')
HEADER = ('<header><div class="bar"><a href="/"><img src="/assets/logo-grupo-duralco-completo.png" '
          'alt="Grupo Duralco, soluciones de ingeniería"></a><nav>' + NAV + '</nav></div></header>')
FOOT = ('<footer><div class="wrap"><span>Grupo Duralco desde 2018 · San Pedro Sula, Honduras</span>'
        '<span><a href="mailto:ventas@grupoduralco.com">ventas@grupoduralco.com</a> · '
        '<a href="https://wa.me/50494405644" target="_blank" rel="noopener">WhatsApp +504 9440-5644</a></span></div></footer>')

CSS = BASECSS + """
.mh{background:#071626;color:#F5F7F8;padding:52px 20px 60px;border-bottom:4px solid #C99A2E}
.mh .lock{display:flex;align-items:center;gap:14px;margin:0 0 18px;font-family:Manrope,sans-serif;font-weight:700;font-size:13px;letter-spacing:.12em;color:#C9D1D8}
.mh .lock i{width:1px;height:22px;background:#C99A2E;display:block}
.mh .lock img{height:26px;width:auto;display:block}
.mh .mk{display:inline-block;background:#fff;color:#0B4F9C;font-weight:800;padding:5px 10px;letter-spacing:.06em}
.btn.gold{background:#C99A2E;color:#071626}.btn.gold:hover{background:#E0B447}
.sc{padding:44px 20px}.sc.alt{background:#fff}.sc.dk{background:#071626;color:#F5F7F8}
.sc h2{font-family:Manrope,sans-serif;font-weight:800;font-size:clamp(24px,3.4vw,34px);letter-spacing:-.02em;margin:0 0 10px}
.sc .sub{max-width:64ch;color:#4E5C68;margin:0 0 26px}.sc.dk .sub{color:#B9C6D0}
.kk{font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.14em;color:#4E5C68;margin:0 0 10px}.sc.dk .kk{color:#C99A2E}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
.door{background:#fff;border:1px solid #DDE3E8;border-top:4px solid #0B4F9C;padding:24px;display:flex;flex-direction:column;gap:10px}
.door h3{font-family:Manrope,sans-serif;font-size:20px;margin:0}.door p{margin:0;color:#4E5C68}
.door a{margin-top:auto;font-weight:700;color:#0B4F9C}
.catg{margin:0 0 34px}.catg h3{font-family:Manrope,sans-serif;font-size:20px;margin:0 0 4px}.catg>p{margin:0 0 14px;color:#4E5C68}
.pg{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}
@media(min-width:900px){.cats{display:grid;grid-template-columns:repeat(3,1fr);gap:0 16px}.cats .catg{grid-column:span var(--n);display:flex;flex-direction:column}.cats .pg{grid-template-columns:repeat(var(--n),1fr);flex:1}}
.pcard{background:#fff;border:1px solid #DDE3E8;display:flex;flex-direction:column}
.pcard .im{aspect-ratio:4/3;background:#E9EEF2;display:flex;align-items:center;justify-content:center;text-align:center;padding:14px;color:#4E5C68;font-family:Manrope,sans-serif;font-weight:700;font-size:15px}
.pcard .im img{width:100%;height:100%;object-fit:contain;display:block;background:#fff}
.pcard .bd{padding:16px;display:flex;flex-direction:column;gap:6px;flex:1}
.pcard h4{font-family:Manrope,sans-serif;font-size:18px;margin:0}
.pcard .pr{font-family:'JetBrains Mono',monospace;font-size:12px;color:#0B4F9C}
.pcard p{margin:0;color:#4E5C68;font-size:14px}
.pcard .ac{margin-top:auto;padding-top:10px;display:grid;grid-template-columns:1fr 1fr;gap:8px}
.sm{display:flex;align-items:center;justify-content:center;min-height:42px;font-family:Manrope,sans-serif;font-weight:700;font-size:13px;text-align:center;padding:0 8px}
.sm.a{border:1px solid #071626;color:#071626}.sm.a:hover{background:#071626;color:#fff}
.sm.w{background:#25D366;color:#071626}.sm.w:hover{background:#3BE07A}
.sys{background:#12304A;border:1px solid #2D5170;padding:22px;display:flex;flex-direction:column;gap:12px}
.sys h3{font-family:Manrope,sans-serif;font-size:19px;margin:0;color:#fff}.sys p{margin:0;color:#B9C6D0;font-size:14px}
.sys ul{margin:0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:6px}
.sys li a,.sys li span{display:block;background:#071626;border:1px solid #2D5170;color:#F5F7F8;font-size:13px;padding:6px 10px}
.sys li a:hover{border-color:#C99A2E}
.sys .btn{margin-top:auto;height:46px;font-size:14px;justify-content:center}
.fm{max-width:680px;background:#fff;border:1px solid #DDE3E8;padding:24px;display:grid;gap:14px}
.fm label{font-size:13px;font-weight:600;display:grid;gap:5px}
.fm input,.fm select,.fm textarea{height:46px;padding:0 12px;border:1px solid #B8C0C6;font:inherit;font-size:15px;background:#fff;color:#071626;width:100%}
.fm textarea{height:auto;padding:10px 12px}
.fr2{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.fm .btn{justify-content:center;border:0;cursor:pointer;width:100%}
.crumb{font-size:13px;color:#4E5C68;margin:0 0 18px}.crumb a{color:#0B4F9C}
.pd{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:28px;align-items:start}
.pd .im{aspect-ratio:1/1;background:#E9EEF2;display:flex;align-items:center;justify-content:center;text-align:center;padding:20px;font-family:Manrope,sans-serif;font-weight:800;font-size:22px;color:#4E5C68}
.pd .im img{width:100%;height:100%;object-fit:contain;background:#fff}
.pd h1{color:#071626;font-size:clamp(28px,4vw,42px);max-width:none;margin:0 0 6px}
.dl{width:100%;border-collapse:collapse;margin:16px 0;font-size:15px}.dl td{padding:9px 0;border-bottom:1px solid #DDE3E8;vertical-align:top}.dl td:first-child{color:#4E5C68;width:38%}
.note{background:#F1F5F9;border-left:3px solid #C99A2E;padding:12px 14px;font-size:14px;color:#26323C;margin:14px 0}
.chipc{display:inline-flex;gap:8px;align-items:center;border:1px solid #B8C0C6;padding:6px 10px;font-size:13px;margin:0 6px 6px 0;background:#fff}
.chipc b{width:14px;height:14px;display:inline-block;border:1px solid #6B7782}
.draft{background:#C99A2E;color:#071626;text-align:center;font-size:13px;font-weight:700;padding:6px 10px}
"""

def wa(text):
    return 'https://wa.me/%s?text=%s' % (WA, up.quote(text, safe=''))

def wa_prod(p, extra=''):
    t = 'Hola Grupo Duralco, quisiera cotizar un producto MAPEI:\nProducto: %s\nPresentación: %s%s\nCantidad: \nUbicación del proyecto: \nNecesito: suministro / suministro e instalación' % (p['nombre'], p['presentacion'], extra)
    return wa(t)

def exists(rel):
    return os.path.exists(os.path.join(PUB, rel))

def logo_mapei():
    if exists('assets/mapei/logo-mapei.png'):
        return '<img src="/assets/mapei/logo-mapei.png" alt="MAPEI">'
    return '<span class="mk">MAPEI</span>'

def img_block(p, cls=''):
    for d in ('productos',):
        rel = 'assets/mapei/%s/%s.jpg' % (d, p['slug'])
        if exists(rel):
            return '<img src="/%s" alt="%s, presentación %s" loading="lazy">' % (rel, E(p['nombre']), E(p['presentacion']))
    return E(p['nombre'])

def head(title, desc, path, ld, og='/assets/compartir.jpg?v=2'):
    robots = '<meta name="robots" content="noindex,nofollow">\n' if DRAFT else ''
    return ('<!DOCTYPE html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
      '<title>%s</title>\n<meta name="description" content="%s">\n%s<link rel="canonical" href="%s%s">\n'
      '<meta property="og:type" content="website">\n<meta property="og:site_name" content="Grupo Duralco">\n'
      '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:image" content="%s%s">\n'
      '<meta property="og:url" content="%s%s">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="theme-color" content="#071626">\n'
      '<link rel="icon" type="image/png" sizes="512x512" href="/assets/favicon.png">\n<link rel="preconnect" href="https://fonts.googleapis.com">\n'
      '<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">\n'
      '<script type="application/ld+json">%s</script>\n<style>%s</style>\n</head>\n<body>\n') % (
      E(title), E(desc), robots, BASE, path, E(title), E(desc), BASE, og, BASE, path, json.dumps(ld, ensure_ascii=False), CSS)

def draft_bar():
    return '<div class="draft">BORRADOR — vista previa, no publicada. Fotos, logo y fichas técnicas provisionales.</div>' if DRAFT else ''

def pcard(p):
    return ('<article class="pcard"><div class="im">%s</div><div class="bd"><h4>%s</h4><span class="pr">%s</span><p>%s</p>'
            '<div class="ac"><a class="sm a" href="/mapei/%s">Ver ficha</a><a class="sm w" href="%s" target="_blank" rel="noopener">WhatsApp</a></div></div></article>') % (
            img_block(p), E(p['nombre']), E(p['presentacion']), E(p['aplicacion']), p['slug'], wa_prod(p))

def sistema_card(s):
    items = ''.join('<li><a href="/mapei/%s">%s</a></li>' % (k, E(PROD[k]['nombre'])) for k in s['productos'])
    items += ''.join('<li><a href="%s">%s</a></li>' % (x['url'], E(x['nombre'])) for x in s['extra'])
    names = [PROD[k]['nombre'] for k in s['productos']] + [x['nombre'] for x in s['extra']]
    msg = 'Hola Grupo Duralco, quisiera cotizar el %s (%s).\nCantidad / área: \nUbicación del proyecto: \nNecesito: suministro / suministro e instalación' % (s['nombre'].lower(), ' + '.join(names))
    return ('<div class="sys"><h3>%s</h3><p>%s</p><ul>%s</ul><a class="btn gold" href="%s" target="_blank" rel="noopener">Cotizar el sistema</a></div>') % (
            E(s['nombre']), E(s['texto']), items, wa(msg))

def build_index():
    cats = ''
    for c in D['categorias']:
        ps = [p for p in D['productos'] if p['cat'] == c['id']]
        cats += '<div class="catg" id="cat-%s" style="--n:%d"><h3>%s</h3><p>%s</p><div class="pg">%s</div></div>' % (c['id'], min(len(ps), 3), E(c['nombre']), E(c['resumen']), ''.join(pcard(p) for p in ps))
    opts = ''.join('<option>%s (%s)</option>' % (E(p['nombre']), E(p['presentacion'])) for p in D['productos'])
    opts += ''.join('<option>%s</option>' % E(s['nombre']) for s in D['sistemas'])
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "MAPEI en Honduras: productos y proyectos para obra e industria",
           "url": BASE + "/mapei", "isPartOf": {"@id": BASE + "/#org"},
           "about": {"@type": "Brand", "name": "MAPEI"},
           "mainEntity": {"@type": "ItemList", "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "url": "%s/mapei/%s" % (BASE, p['slug']), "name": p['nombre']} for i, p in enumerate(D['productos'])]}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Grupo Duralco", "item": BASE + "/"},
              {"@type": "ListItem", "position": 2, "name": "MAPEI", "item": BASE + "/mapei"}]}]
    h = head('MAPEI en Honduras: productos y proyectos para obra e industria | Grupo Duralco',
             'Pisos epóxicos industriales, grout de precisión, selladores de juntas y reparación de concreto. Suministro y soluciones profesionales MAPEI en Honduras, con asesoría técnica e instalación. San Pedro Sula.',
             '/mapei', ld)
    b = draft_bar() + HEADER + '''
<section class="mh"><div class="wrap">
<div class="lock"><span>GRUPO DURALCO</span><i></i>%s</div>
<p class="kicker">SOLUCIONES ESPECIALIZADAS</p>
<h1>MAPEI en Honduras: productos y proyectos para obra e industria</h1>
<p class="lead">Suministro y soluciones profesionales MAPEI en Honduras: pisos epóxicos industriales, grout de precisión, sellado de juntas y reparación de concreto, con asesoría técnica y aplicación profesional.</p>
<div class="cta"><a class="btn gold" href="#catalogo">Explorar productos</a><a class="btn ghost" href="#cotizar">Solicitar asesoría técnica</a></div>
</div></section>
<section class="sc"><div class="wrap"><p class="kk">¿CÓMO QUIERE COMPRAR?</p><h2>Un producto o un proyecto completo</h2>
<p class="sub">Si ya sabe qué necesita, elija su producto y cotice. Si tiene una obra o un problema, cuéntenos y le armamos el sistema completo.</p>
<div class="two"><div class="door"><h3>Quiero un producto</h3><p>Elija el producto y la presentación, y cotice por WhatsApp con el mensaje ya armado.</p><a href="#catalogo">Ver el catálogo →</a></div>
<div class="door"><h3>Tengo un proyecto</h3><p>Pisos, bases de maquinaria, juntas o reparaciones: le recomendamos el sistema y se lo suministramos, solo o con instalación.</p><a href="#sistemas">Ver los sistemas →</a></div></div></div></section>
<section class="sc alt" id="catalogo"><div class="wrap"><p class="kk">SOLUCIONES POR APLICACIÓN</p><h2>Catálogo de productos</h2>
<p class="sub">Línea inicial de nuestra importación directa desde México. Cada producto tiene su ficha con presentación, aplicaciones y cotización.</p><div class="cats">%s</div></div></section>
<section class="sc dk" id="sistemas"><div class="wrap"><p class="kk">SISTEMAS INTEGRADOS</p><h2>Varios productos, un solo suministro</h2>
<p class="sub">Combinamos los productos que trabajan juntos para que reciba todo en una sola cotización.</p><div class="two">%s</div></div></section>
<section class="sc"><div class="wrap"><p class="kk">ASESORÍA TÉCNICA</p><h2>Le ayudamos a elegir bien</h2>
<p class="sub">Antes de comprar, cuéntenos la superficie, el uso y las condiciones de la obra. Le orientamos sobre el producto y el sistema adecuados, basados en la documentación técnica oficial del fabricante.</p></div></section>
<section class="sc alt"><div class="wrap"><p class="kk">SUMINISTRO E INSTALACIÓN</p><h2>Solo el material, o el proyecto terminado</h2>
<p class="sub">Podemos suministrar el producto o entregarle el trabajo terminado con aplicación profesional. Para obra civil, estructuras y montajes industriales trabajamos con Duralco Constructores, y para anclajes y placas base con Corebolt.</p>
<div class="more" style="margin:0"><a href="/proyecto">Duralco Constructores</a><a href="/pernos-de-anclaje">Pernos de anclaje Corebolt</a></div></div></section>
<section class="sc" id="cotizar"><div class="wrap"><p class="kk">SOLICITUD DE COTIZACIÓN</p><h2>Cuéntenos qué necesita</h2>
<p class="sub">Complete los datos y abrimos WhatsApp con su solicitud lista. También puede escribir a <a href="mailto:ventas@grupoduralco.com" style="text-decoration:underline">ventas@grupoduralco.com</a>.</p>
<form class="fm" id="qf"><label>Producto o sistema<select id="q-prod">%s</select></label>
<div class="fr2"><label>Cantidad requerida<input id="q-cant" placeholder="Ej. 20 sacos"></label><label>Ubicación del proyecto<input id="q-ubi" placeholder="Ciudad o colonia"></label></div>
<label>Necesito<select id="q-serv"><option>Suministro</option><option>Suministro e instalación</option></select></label>
<button class="btn wa" type="submit">Enviar por WhatsApp</button></form></div></section>
''' % (logo_mapei(), cats, ''.join(sistema_card(s) for s in D['sistemas']), opts)
    b += FOOT + '''
<script>
(function(){var f=document.getElementById('qf');if(!f)return;f.addEventListener('submit',function(e){e.preventDefault();
var t='Hola Grupo Duralco, quisiera cotizar (línea MAPEI):\\nProducto: '+document.getElementById('q-prod').value+'\\nCantidad: '+document.getElementById('q-cant').value+'\\nUbicación del proyecto: '+document.getElementById('q-ubi').value+'\\nNecesito: '+document.getElementById('q-serv').value;
window.open('https://wa.me/%s?text='+encodeURIComponent(t),'_blank','noopener');});})();
</script>
''' % WA + TAIL
    open(os.path.join(PUB, 'mapei.html'), 'w', encoding='utf-8').write(h + b)

def build_product(p):
    cat = CATS[p['cat']]
    sist = [SYS[s] for s in p['sistema']]
    comp = []
    for s in sist:
        comp += [k for k in s['productos'] if k != p['slug']]
    if not comp:
        comp = [q['slug'] for q in D['productos'] if q['cat'] == p['cat'] and q['slug'] != p['slug']]
    comp = list(dict.fromkeys(comp))
    ficha = 'assets/mapei/fichas/%s.pdf' % p['slug']
    if exists(ficha):
        fbtn = '<a class="btn gold" href="/%s" target="_blank" rel="noopener" style="margin-bottom:10px">Descargar ficha técnica oficial</a>' % ficha
        fnote = ''
    else:
        fbtn = ''
        fnote = '<div class="note">La ficha técnica oficial de MAPEI para esta presentación estará disponible aquí. Mientras tanto, solicítela por WhatsApp.</div>'
    colores = ''
    extra = ''
    if p.get('colores'):
        colores = '<p style="margin:14px 0 6px;font-weight:600">Colores disponibles</p>' + ''.join('<span class="chipc"><b style="background:%s"></b>%s — %s</span>' % ('#D7D8D6' if '7035' in c['ral'] else '#F0B800', c['ral'], c['nombre']) for c in p['colores'])
        extra = '\nColor: '
    ld = [{"@context": "https://schema.org", "@type": "Product", "name": p['nombre'], "description": '%s. Presentación: %s.' % (p['aplicacion'], p['presentacion']),
           "brand": {"@type": "Brand", "name": "MAPEI"}, "category": cat['nombre'], "url": "%s/mapei/%s" % (BASE, p['slug'])},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Grupo Duralco", "item": BASE + "/"},
              {"@type": "ListItem", "position": 2, "name": "MAPEI", "item": BASE + "/mapei"},
              {"@type": "ListItem", "position": 3, "name": p['nombre'], "item": "%s/mapei/%s" % (BASE, p['slug'])}]}]
    h = head('%s %s en Honduras | MAPEI | Grupo Duralco' % (p['nombre'], p['presentacion']),
             '%s %s: %s. Suministro MAPEI en Honduras, cotización por WhatsApp. Grupo Duralco, San Pedro Sula.' % (p['nombre'], p['presentacion'], p['aplicacion']),
             '/mapei/' + p['slug'], ld)
    comps = ''.join(pcard(PROD[k]) for k in comp)
    sistxt = ''.join('<p class="note">Forma parte del <b>%s</b>. <a href="/mapei#sistemas" style="color:#0B4F9C;font-weight:700">Ver el sistema →</a></p>' % E(s['nombre']) for s in sist)
    opts = ''
    b = draft_bar() + HEADER + '''
<main style="padding:36px 20px"><div class="wrap">
<p class="crumb"><a href="/">Grupo Duralco</a> / <a href="/mapei">MAPEI</a> / %s</p>
<div class="pd"><div class="im">%s</div><div>
<p class="kk">%s · MAPEI</p><h1>%s</h1>
<table class="dl"><tr><td>Presentación</td><td>%s</td></tr><tr><td>Aplicación</td><td>%s</td></tr><tr><td>Categoría</td><td>%s</td></tr></table>
%s%s%s%s
<form class="fm" id="qf" style="margin-top:16px"><div class="fr2"><label>Cantidad requerida<input id="q-cant" placeholder="Ej. 20 unidades"></label><label>Ubicación del proyecto<input id="q-ubi" placeholder="Ciudad o colonia"></label></div>
<label>Necesito<select id="q-serv"><option>Suministro</option><option>Suministro e instalación</option></select></label>%s
<button class="btn wa" type="submit">Cotizar por WhatsApp</button><a class="sm a" href="/mapei#cotizar">Usar el formulario general</a></form>
</div></div>
<section class="sc" style="padding:40px 0 0"><h2>Productos complementarios</h2><div class="pg">%s</div></section>
</div></main>
''' % (E(p['nombre']), img_block(p), E(cat['nombre']).upper(), E(p['nombre']), E(p['presentacion']), E(p['aplicacion']), E(cat['nombre']),
       sistxt, colores, fbtn, fnote,
       ('<label>Color<select id="q-col">%s</select></label>' % ''.join('<option>%s — %s</option>' % (c['ral'], c['nombre']) for c in p['colores'])) if p.get('colores') else '',
       comps)
    colj = "+'\\nColor: '+document.getElementById('q-col').value" if p.get('colores') else ''
    b += FOOT + '''
<script>
(function(){var f=document.getElementById('qf');f.addEventListener('submit',function(e){e.preventDefault();
var t='Hola Grupo Duralco, quisiera cotizar un producto MAPEI:\\nProducto: %s\\nPresentación: %s\\nCantidad: '+document.getElementById('q-cant').value+'\\nUbicación del proyecto: '+document.getElementById('q-ubi').value+'\\nNecesito: '+document.getElementById('q-serv').value%s;
window.open('https://wa.me/%s?text='+encodeURIComponent(t),'_blank','noopener');});})();
</script>
''' % (p['nombre'], p['presentacion'], colj, WA) + TAIL
    os.makedirs(os.path.join(PUB, 'mapei'), exist_ok=True)
    open(os.path.join(PUB, 'mapei', p['slug'] + '.html'), 'w', encoding='utf-8').write(h + b)

build_index()
for p in D['productos']:
    build_product(p)
print('ok', len(D['productos']), 'fichas; draft=%s' % DRAFT)
