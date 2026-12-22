# Genera el sitio v2 (presentación de venta) a partir de datos.
import html, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
E = html.escape

def bi(es, en): return '<span class="es">%s</span><span class="en">%s</span>' % (es, en)
def ph(k, alt='', cls='', move=''):
    return '<figure class="ph %s%s" data-zoom><img src="fotos/%s.jpg" alt="%s" loading="lazy"></figure>' % (cls, (' move ' + move) if move else '', k, E(alt))
def bullets(items):
    out = '<ul class="bl">'
    for it in items:
        es, en = it[0], it[1]; more = len(it) > 2 and it[2]
        out += '<li class="rv%s">%s</li>' % (' more' if more else '', bi(es, en))
    return out + '</ul>'

S = []  # slides
def slide(html_, cls='', sid=''):
    S.append('<section class="slide %s"%s>%s</section>' % (cls, (' id="%s"' % sid) if sid else '', html_))

def eyebrow(es, en): return '<div class="eyebrow mono rv">%s</div>' % bi(es, en)
def h2(es, en, cls=''): return '<h2 class="h2 rv %s">%s</h2>' % (cls, bi(es, en))
def lead(es, en, more=False): return '<p class="lead rv%s">%s</p>' % (' more' if more else '', bi(es, en))
def chips(items): return '<div class="chips rv">' + ''.join(('<span><small>%s</small><b>%s</b></span>' % (bi(it[0], it[1]), bi(it[2], it[3]))) if len(it) == 4 else '<span><b>%s</b></span>' % bi(it[0], it[1]) for it in items) + '</div>'

# ---------- 1 Portada
slide('''<div class="hero-bg">
 <figure class="ph move slide-img s1"><img src="fotos/mh-front.jpg" alt="Music Hall"></figure></div>
 <div class="wrap hero-in">''' + eyebrow('DP Venues', 'DP Venues') +
 '<h1 class="rv">Music Hall</h1>' +
 '<div class="names rv"><a href="#palermo">Buenos Aires · Hipódromo de Palermo</a></div></div>', 'cover')

OBRA = {}
PLANOS = {
 'rosario': [['planos/ros-1','Planta 1 · Campo','Level 1 · Floor'],['planos/ros-2','Planta 2 · Explanada','Level 2 · Concourse'],['planos/ros-3','Planta 3 · Servicios','Level 3 · Services'],['planos/ros-4','Planta 4 · Palcos','Level 4 · Boxes'],['planos/ros-5','Planta 5 · Palcos y lounge','Level 5 · Boxes & lounge']],
 'cordoba': [['planos/cba-08','Subsuelo','Basement'],['planos/cba-01','Planta baja','Ground floor'],['planos/cba-02','Nivel 1 · Platea','Level 1 · Stands'],['planos/cba-03','Nivel 2 · Palcos','Level 2 · Boxes'],['planos/cba-04','Nivel 3 · Palcos y oficinas','Level 3 · Boxes & offices'],['planos/cba-05','Nivel 4','Level 4'],['planos/cba-06','Nivel 5','Level 5'],['planos/cba-07','Cubierta','Roof'],['planos/cba-09','Cortes','Sections'],['planos/cba-10','Vista 3D','3D view']],
 'palermo': [['planos/mh-1','2° subsuelo','Basement 2'],['planos/mh-2','1° subsuelo','Basement 1'],['planos/mh-3','Planta baja','Ground floor'],['planos/mh-4','1° piso','1st floor'],['planos/mh-5','2° piso','2nd floor'],['planos/mh-6','3° piso','3rd floor'],['planos/mh-7','Corte','Section']],
}

# ---------- venues
def venue(vid, name, sub, hero, intro_less, intro_more, ch, region, gal, plans, cfgline):
    slide(ph(hero, name, 'bg', 'm2') + '<div class="wrap over">' + '<div class="vnum mono rv">%s</div>' % E(sub) +
          (('<h2 class="vname rv"><small class="pre">%s</small>%s</h2>' % (name.split(' ')[0], ' '.join(name.split(' ')[1:]))) if name.startswith('Arena ') else ('<h2 class="vname rv">%s<small>%s</small></h2>' % (name.split(' ')[0], ' '.join(name.split(' ')[1:])))) + chips(ch) +
          lead(intro_less[0], intro_less[1]) + bullets(intro_more) + '</div>', 'full vhero', vid)
    if region:
        slide('<div class="wrap reg"><div class="txt">' + eyebrow('Impacto regional', 'Regional impact') +
              '<div class="big rv">%s</div><div class="mono dim rv">%s</div>' % (bi(region[0], region[1]), bi('personas a menos de 200 km', 'people within 200 km')) +
              lead(region[2], region[3]) + '</div><div class="map rv" data-region="%s"></div></div>' % region[4])
    g = '<div class="car rv"><button type="button" class="cbtn prev" aria-label="Anterior">‹</button><button type="button" class="cbtn next" aria-label="Siguiente">›</button><div class="track">' + ''.join('<figure class="cf" data-zoom><img src="fotos/%s.jpg" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (k, E(a), bi(a, b)) for k, a, b in gal) + '</div></div>'
    slide('<div class="wrap">' + eyebrow('La experiencia', 'The experience') + h2(*cfgline[2]) + '</div>' + g, 'galslide carslide')
    pj = E(json.dumps([[k, a, b] for k, a, b in plans], ensure_ascii=False))
    slide('<div class="wrap">' + '<div class="cfg-head">' + '<div>' + eyebrow('Configuraciones de campo', 'Floor layouts') + h2('Las configuraciones', 'The layouts') + '</div>' +
          '<div class="tabs rv" role="tablist" data-v="%s"></div></div><div class="cfg-body rv" id="cfg-%s"></div>' % (vid, vid) +
          '<div class="xbtns"><button type="button" class="xplan rv" data-plans="%s" data-start="%d" data-name="%s">%s <span aria-hidden="true">↗</span></button>' % (E(json.dumps(PLANOS[vid], ensure_ascii=False)), {'rosario':0,'cordoba':1,'palermo':2}[vid], E(name), bi('Explorar planos', 'Explore floor plans')) +
          (('<button type="button" class="xplan rv" data-obra="%s">%s <span aria-hidden="true">↗</span></button>' % (E(json.dumps(OBRA[vid])), bi('Avance de obra', 'Construction progress'))) if vid in OBRA else '') + '</div></div>', 'cfgslide')

def tour(poster, name, url, lbl_es, lbl_en):
    slide(ph(poster, 'Recorrido virtual', 'bg', 'm3') + '<div class="wrap over">' + eyebrow(lbl_es, lbl_en) +
      h2('Recorré ' + name, 'Walk through ' + name) +
      lead('Un recorrido navegable por los espacios del venue.', 'A navigable walkthrough of the venue.') +
      '<a class="tour rv" href="%s" target="_blank" rel="noopener" data-tour data-name="%s">' % (E(url), E(name)) + bi('Abrir recorrido', 'Open tour') + ' <span aria-hidden="true">↗</span></a>' +
      '<p class="hint rv">' + bi('Arrastrá para mirar alrededor.', 'Drag to look around.') + '</p></div>', 'full')

venue('palermo', 'Music Hall', 'BUENOS AIRES · HIPÓDROMO DE PALERMO', 'mh-front-noche',
      ('Un ícono arquitectónico que se transforma en un ícono cultural de la Ciudad de Buenos Aires.', 'An architectural icon becoming a cultural icon of the City of Buenos Aires.'),
      [('Se emplaza en el tradicional Hipódromo de Palermo, <b>sobre la primera línea de Av. del Libertador, en el corazón del barrio de Palermo</b>, <b>integrado con el desarrollo del nuevo Tattersall</b>.', 'Set in the traditional Palermo racecourse, <b>right on Avenida del Libertador, in the heart of Palermo</b>, <b>part of the new Tattersall development</b>.'),
       ('Arquitectura única y sustentable: una propuesta moderna en un edificio histórico de la Ciudad.', 'Unique, sustainable architecture: a modern venue inside a historic city building.', 1),
       ('<b>30 palcos corporativos</b> y <b>3 lounges</b> alrededor de una sala íntima.', '<b>30 corporate boxes</b> and <b>3 lounges</b> around an intimate room.', 1),
       ('Bares, restaurantes, terrazas y <b>parking exclusivo</b>, que funcionan más allá de los shows.', 'Bars, restaurants, terraces and <b>exclusive parking</b>, working beyond show nights.', 1),
       ('<b>350.000 tickets</b> por año.', '<b>350,000 tickets</b> a year.', 1)],
      [('Inauguración', 'Opening', '4Q 2028', 'Q4 2028'), ('Capacidad', 'Capacity', '3.300', '3,300'), ('Palcos VIP', 'VIP boxes', '30', '30'), ('Lounges VIP', 'VIP lounges', '3', '3')],
      None,
      [('mh-lat', 'Fachada lateral', 'Side facade'), ('mh-det', 'Fachada verde', 'Green facade'), ('m-hall2', 'Áreas comerciales', 'Retail areas'), ('mh-lounge', 'Lounge', 'Lounge'), ('mh-barra', 'Bar', 'Bar'), ('m-sala1', 'La sala', 'The hall'), ('m-palco', 'Vista desde un palco', 'View from a box'), ('m-sala8', 'Acceso a la sala', 'Entrance to the hall')],
      [('pl-mh-planta', 'Planta baja', 'Ground floor'), ('pl-mh-corte', 'Corte', 'Section')],
      [('Una sala que se adapta a cada formato', 'A room that adapts to every format'),
       [('Show de pie o sentado, con el mismo nivel de experiencia.', 'Standing or seated shows, with the same level of experience.'),
        ('Espacios 100% configurables: conciertos, fiestas, cenas, foros y exposiciones.', '100% configurable spaces: concerts, parties, dinners, forums and exhibitions.', 1)],
       ('Music Hall', 'Music Hall'), 'mh-p-platea'])


tour('m-sala8', 'Music Hall', 'https://craftexplore.com/VENUE/VENUE/', 'Recorrido 3D', '3D tour')

# ---------- Cierre
slide(ph('mh-lat-noche', 'Music Hall de noche', 'bg', 'm3') + '<div class="wrap over end"><h2 class="thanks rv">' + bi('Gracias', 'Thank you') + '</h2></div>', 'full close')


body = '\n'.join(S)
tpl = open(os.path.join(HERE, 'shell.html'), encoding='utf-8').read()
out = tpl.replace('<!--SLIDES-->', body).replace('/*MAPJS*/', open(os.path.join(HERE, 'mapjs.js')).read()).replace('/*CMAPJS*/', open(os.path.join(HERE, 'cmap.js')).read()).replace('/*CFGJS*/', open(os.path.join(HERE, 'cfg.js')).read())
open(os.path.join(ROOT, 'docs', 'index.html'), 'w', encoding='utf-8').write(out)
print('slides', len(S))
