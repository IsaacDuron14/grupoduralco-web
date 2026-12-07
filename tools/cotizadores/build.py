#!/usr/bin/env python3
"""Genera public/mecatechn.html, public/alidpart.html y public/guacamaya.html.
Uso: python3 tools/cotizadores/build.py   (desde la raíz del repositorio)
Para cambiar productos o textos de un cotizador, edite su configuración abajo y vuelva a correr el script.
El funcionamiento (carrito, datos del cliente, envío) está en public/assets/cotizador/cotizador.js."""
import json, html, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public')
VOLT = ['110 V', '220 V', '440–480 V', 'No sé']
INST = {'id': 'inst', 'type': 'seg', 'label': 'Instalación', 'req': True, 'options': ['Con instalación', 'Solo suministro'], 'd': ''}

# ---------- MECATECHN ----------
def mt_fields(kind):
    mats = ['Acero 1018', 'Acero 1045', 'Acero 4140', 'Acero inoxidable 304', 'Acero inoxidable 316', 'Aluminio 6061',
            'Bronce', 'Hierro fundido', 'Nylon o grilon', 'UHMW (polietileno)']
    mats += {'plano': ['Según plano'], 'muestra': ['Igual a la muestra'], 'medidas': []}[kind] + ['Recomiéndenme', 'Otro material']
    tol = ['Estándar de taller', 'Ajuste de precisión'] + (['Según plano'] if kind == 'plano' else []) + ['No sé']
    f = [{'id': 'pieza', 'type': 'select', 'label': 'Tipo de pieza', 'req': True, 'nodesc': True,
          'options': ['Eje', 'Buje', 'Polea', 'Engrane o piñón', 'Catarina (sprocket)', 'Brida', 'Acople', 'Pin o pasador',
                      'Rodillo', 'Impulsor', 'Placa mecanizada', 'Tornillo o espárrago especial', 'Otra pieza'],
          'other': 'Otra pieza', 'otherPh': '¿Qué pieza es?'},
         {'id': 'mat', 'type': 'select', 'label': 'Material', 'req': True, 'options': mats, 'other': 'Otro material', 'otherPh': 'Escriba el material'}]
    if kind != 'plano':
        f += [{'id': 'u', 'type': 'seg', 'label': 'Unidad de medida', 'options': ['mm', 'pulg'], 'def': 'mm', 'nodesc': True},
              {'id': 'dia', 'type': 'num', 'label': 'Diámetro mayor', 'opt': True, 'ph': 'Ej.: 50', 'unitFrom': 'u', 'd': 'Ø mayor'},
              {'id': 'lar', 'type': 'num', 'label': 'Largo total', 'opt': True, 'ph': 'Ej.: 300', 'unitFrom': 'u', 'd': 'Largo'}]
    if kind == 'muestra':
        f += [{'id': 'est', 'type': 'seg', 'label': 'Estado de la muestra', 'options': ['En buen estado', 'Desgastada', 'Rota o incompleta'], 'd': 'Muestra'}]
    f += [{'id': 'tol', 'type': 'seg', 'label': 'Precisión requerida', 'options': tol, 'd': 'Precisión',
           'hint': 'Ajuste de precisión: piezas que van con rodamientos, cuñeros o ajustes a presión.'},
          {'id': 'acab', 'type': 'multi', 'label': 'Tratamiento o acabado', 'options': ['Temple', 'Cementado', 'Cromado duro', 'Pavonado', 'Galvanizado', 'Pintura'], 'd': 'Acabado'},
          {'id': 'eq', 'type': 'text', 'label': 'Equipo o máquina donde se usa', 'opt': True, 'full': True, 'ph': 'Ej.: trituradora de quijada, bomba, transportador', 'd': 'Equipo'}]
    return f

MT = dict(
    slug='mecatechn', division='Mecatechn', brand='Mecatechn', prefix='MT',
    title='Cotizador Mecatechn · Mecanizado CNC, piezas a medida e ingeniería inversa | Grupo Duralco',
    desc='Cotice piezas mecanizadas con Mecatechn: con plano, a partir de una muestra o con sus medidas. Mecanizado CNC y convencional en San Pedro Sula, Honduras.',
    ogt='Cotizador Mecatechn · Piezas mecanizadas a medida', ogd='Con plano, con la pieza de muestra o solo con medidas. Envíe su solicitud en línea.',
    theme='#0B2A40', css=':root{--acc:#2F6FB0;--acc2:#6E9FD2;--glow:rgba(110,159,210,.32);--ring:rgba(110,159,210,.25);--accd:#255C93}',
    logo='<img class="logo" src="/assets/logos/mecatechn-dark-bg.png" alt="Mecatechn" width="753" height="604" style="width:150px">',
    k='COTIZADOR EN LÍNEA · MECANIZADO INDUSTRIAL',
    h1='Cuéntenos qué pieza necesita.<br><em>Nosotros la fabricamos.</em>',
    lead='Con plano, con la pieza de muestra o solo con medidas. Agregue una o varias piezas, adjunte fotos o planos y envíe su solicitud.',
    tags=['MECANIZADO CNC', 'CONVENCIONAL', 'INGENIERÍA INVERSA'],
    photo=('/assets/fotos/mecatechn/operador-haas.jpg', 'Operador de Mecatechn programando un centro de mecanizado CNC HAAS', 1400, 1050),
    galTitle='Trabajos de Mecatechn', galSub='Piezas fabricadas en nuestro taller de San Pedro Sula.',
    gallery=[
        ('torno-cnc', 'Pieza de aluminio en el torno CNC'),
        ('piezas-aluminio-acero', 'Lote de piezas mecanizadas en aluminio, acero inoxidable y bronce'),
        ('polea-duralco', 'Polea de 6 canales con buje cónico fabricada por Mecatechn'),
        ('catarinas', 'Catarinas (sprockets) fabricadas a medida'),
        ('polea-nueva-vs-original', 'Polea nueva fabricada junto a la original desgastada (ingeniería inversa)'),
        ('fresado-refrigerante', 'Fresado CNC con refrigerante'),
        ('piezas-inoxidable', 'Piezas de acero inoxidable recién mecanizadas'),
        ('pines-acero', 'Pines de acero mecanizados'),
        ('roscado', 'Pieza roscada en el torno CNC'),
    ],
    tabTitle='Piezas', tabSub='¿Con qué información cuenta? Elija una opción y describa la pieza.',
    itemWord='pieza', listTitle='Piezas', placeWord='Entrega', plazoLabel='¿Para cuándo necesita las piezas?',
    plazos=[7, 15, 30, 45, 60, 90], urgent='Es urgente: tengo un equipo detenido', urgentText='equipo detenido',
    filesLabel='Planos, fotos o croquis', ext='pdf|dwg|dxf|step|stp|igs|iges|jpe?g|png|heic|xlsx?', accept='.pdf,.dwg,.dxf,.step,.stp,.igs,.iges,.jpg,.jpeg,.png,.heic,.xls,.xlsx',
    fileFormats='PDF, DWG, DXF, STEP, JPG, PNG o Excel', filesNote='(Tengo planos o fotos para enviar por este medio)',
    obsPh='Ej.: medidas de cuñero, tipo de rosca, ajustes con otra pieza',
    types=[
        dict(k='plano', n='Tengo plano', sub='Plano, dibujo técnico o modelo 3D', descPre='Según plano',
             ic='<path d="M12 6h18l8 8v28H12z"/><path d="M30 6v8h8"/><path d="M18 24h14M18 30h14M18 36h8"/>',
             tip='Adjunte el plano al final (PDF, DWG, DXF o STEP). Si el plano tiene varias piezas, agréguelas una por una.',
             prodFrom='pieza', fields=mt_fields('plano'), qty=dict(label='Cantidad de piezas', unit='pzas', ph='Ej.: 4')),
        dict(k='muestra', n='Tengo la pieza', sub='Copiamos su pieza original o desgastada', descPre='Por muestra (ingeniería inversa)',
             ic='<path d="M21 5h6l1 5 4 2 4-3 4 4-3 4 2 4 5 1v6l-5 1-2 4 3 4-4 4-4-3-4 2-1 5h-6l-1-5-4-2-4 3-4-4 3-4-2-4-5-1v-6l5-1 2-4-3-4 4-4 4 3 4-2z"/><circle cx="24" cy="24" r="6"/>',
             tip='Adjunte al final fotos de la pieza junto a una regla o cinta métrica. Después coordinamos con usted cómo recibir la muestra.',
             prodFrom='pieza', fields=mt_fields('muestra'), qty=dict(label='Cantidad de piezas', unit='pzas', ph='Ej.: 2')),
        dict(k='medidas', n='Tengo medidas', sub='Una idea, croquis o medidas a mano', descPre='Según medidas del cliente', obsReq=True,
             ic='<path d="M6 30h36v9H6z"/><path d="M12 30v-4M18 30v-6M24 30v-4M30 30v-6M36 30v-4"/><path d="M10 13h28M10 9v8M38 9v8"/>',
             tip='Describa la pieza con sus medidas principales. Un croquis a mano o una foto ayudan mucho: adjúntelos al final.',
             obsPh='Ej.: eje de 50 mm de diámetro y 300 mm de largo, con cuñero de 14 mm en un extremo',
             prodFrom='pieza', fields=mt_fields('medidas'), qty=dict(label='Cantidad de piezas', unit='pzas', ph='Ej.: 10')),
    ])

# ---------- ALIDPART ----------
AP = dict(
    slug='alidpart', division='Alidpart', brand='Alidpart', prefix='AP',
    title='Cotizador Alidpart · Repuestos, motorreductores, resistencias y equipos industriales | Grupo Duralco',
    desc='Cotice repuestos industriales, motorreductores, resistencias y equipos con Alidpart. Envíe la marca, el modelo o una foto de la placa de datos. Honduras y Centroamérica.',
    ogt='Cotizador Alidpart · Repuestos y equipos industriales', ogd='Repuestos, motorreductores, resistencias y equipos. Envíe su solicitud en línea.',
    theme='#0B2A40', css=':root{--acc:#C62828;--acc2:#E05252;--glow:rgba(224,82,82,.28);--ring:rgba(224,82,82,.22);--accd:#A32020}',
    logo='<img class="logo" src="/assets/logos/alidpart-dark-bg.png" alt="Alidpart · Advanced Mechanical Parts" width="876" height="292">',
    k='COTIZADOR EN LÍNEA · REPUESTOS Y EQUIPOS',
    h1='Díganos qué pieza o equipo busca.<br><em>Nosotros se lo conseguimos.</em>',
    lead='Repuestos, motorreductores, resistencias industriales y equipos. Con la marca, el modelo o una foto de la placa de datos es suficiente para empezar.',
    tags=['REPUESTOS', 'MOTORREDUCTORES', 'RESISTENCIAS', 'EQUIPOS'],
    photo=('/assets/fotos/f4-sin-logo.jpeg', 'Equipos para la industria alimenticia', 1536, 720),
    tabTitle='Productos', tabSub='Elija qué necesita y complete lo que sepa. Los campos opcionales nos ayudan a responderle más rápido.',
    itemWord='producto', listTitle='Productos', placeWord='Entrega', plazoLabel='¿Para cuándo lo necesita?',
    plazos=[7, 15, 30, 45, 60, 90], urgent='Es urgente: tengo un equipo detenido', urgentText='equipo detenido',
    filesLabel='Fotos de la pieza o de la placa de datos', ext='pdf|jpe?g|png|heic|xlsx?', accept='.pdf,.jpg,.jpeg,.png,.heic,.xls,.xlsx',
    fileFormats='JPG, PNG, PDF o Excel', filesNote='(Tengo fotos para enviar por este medio)',
    obsPh='Ej.: medidas, número de serie, detalles del uso',
    types=[
        dict(k='repuesto', n='Repuesto', sub='Rodamientos, sellos, bandas, piezas eléctricas y más',
             ic='<circle cx="24" cy="24" r="17"/><circle cx="24" cy="24" r="6"/><circle cx="24" cy="12" r="2.6"/><circle cx="24" cy="36" r="2.6"/><circle cx="12" cy="24" r="2.6"/><circle cx="36" cy="24" r="2.6"/>',
             tip='Con una foto de la pieza o de su placa de datos (marca, modelo, número de serie) la identificamos más rápido. Adjúntela al final.',
             prodFrom='pieza', qty=dict(label='Cantidad', unit='pzas', ph='Ej.: 6'),
             fields=[{'id': 'pieza', 'type': 'text', 'label': 'Nombre de la pieza', 'req': True, 'nodesc': True, 'ph': 'Ej.: rodamiento, sello mecánico, contactor'},
                     {'id': 'cat', 'type': 'select', 'label': 'Categoría', 'opt': True, 'd': 'Categoría',
                      'options': ['Rodamientos y chumaceras', 'Bandas, poleas y cadenas', 'Sellos, empaques y o-rings', 'Motores eléctricos',
                                  'Bombas y válvulas', 'Neumática', 'Hidráulica', 'Eléctrico y control', 'Mangueras y conexiones', 'Otra']},
                     {'id': 'marca', 'type': 'text', 'label': 'Marca', 'opt': True, 'ph': 'Ej.: SKF', 'd': 'Marca'},
                     {'id': 'np', 'type': 'text', 'label': 'Número de parte o modelo', 'opt': True, 'ph': 'Ej.: 6205-2RS', 'd': 'N.º de parte'},
                     {'id': 'eq', 'type': 'text', 'label': 'Equipo donde se usa', 'opt': True, 'full': True, 'ph': 'Marca y modelo del equipo', 'd': 'Equipo'},
                     {'id': 'orig', 'type': 'seg', 'label': '¿Original o equivalente?', 'options': ['Solo original', 'Acepto equivalente', 'Recomiéndenme'], 'd': 'Preferencia'}]),
        dict(k='motorreductor', n='Motorreductor', sub='Nuevo o para reemplazar uno existente',
             ic='<rect x="4" y="16" width="20" height="17" rx="2"/><path d="M9 16v17M14 16v17M19 16v17"/><rect x="24" y="12" width="15" height="25" rx="2"/><path d="M39 24.5h6"/><path d="M8 33v5h28v-5"/>',
             tip='Si va a reemplazar uno existente, adjunte al final fotos de la placa de datos del motor y del reductor.',
             qty=dict(label='Cantidad', unit='unid.', ph='Ej.: 1'),
             fields=[{'id': 'hp', 'type': 'text', 'label': 'Potencia', 'small': 'HP o kW', 'req': True, 'ph': 'Ej.: 2 HP', 'd': 'Potencia'},
                     {'id': 'rpm', 'type': 'num', 'label': 'Velocidad de salida', 'small': 'RPM', 'opt': True, 'ph': 'Ej.: 60', 'd': 'RPM de salida'},
                     {'id': 'rel', 'type': 'text', 'label': 'Relación de reducción', 'opt': True, 'ph': 'Ej.: 30:1', 'd': 'Relación'},
                     {'id': 'eje', 'type': 'text', 'label': 'Diámetro del eje de salida', 'opt': True, 'ph': 'Ej.: 1-1/4" o 35 mm', 'd': 'Eje de salida'},
                     {'id': 'v', 'type': 'seg', 'label': 'Voltaje', 'req': True, 'options': VOLT, 'd': 'Voltaje'},
                     {'id': 'fase', 'type': 'seg', 'label': 'Fases', 'options': ['Monofásico', 'Trifásico', 'No sé'], 'd': 'Fases'},
                     {'id': 'mont', 'type': 'seg', 'label': 'Montaje', 'options': ['Con patas', 'Con brida', 'Eje hueco', 'No sé'], 'd': 'Montaje'},
                     {'id': 'uso', 'type': 'text', 'label': 'Uso o equipo', 'opt': True, 'ph': 'Ej.: banda transportadora, mezcladora', 'd': 'Uso'},
                     {'id': 'act', 'type': 'text', 'label': 'Marca y modelo del que reemplaza', 'opt': True, 'ph': 'Si aplica', 'd': 'Reemplaza'}]),
        dict(k='resistencia', n='Resistencia industrial', sub='Tubulares, de cartucho, de banda y más',
             ic='<path d="M5 36h6V12h6v24h6V12h6v24h6V12h6v24h3"/>',
             tip='Si reemplaza una resistencia, adjunte al final una foto con sus medidas y los datos grabados en la terminal.',
             prodFrom='tipo', prodPre='Resistencia', qty=dict(label='Cantidad', unit='pzas', ph='Ej.: 8'),
             fields=[{'id': 'tipo', 'type': 'select', 'label': 'Tipo', 'req': True, 'nodesc': True,
                      'options': ['Tubular', 'De cartucho', 'De banda o abrazadera', 'De inmersión', 'Aletada', 'Cerámica o infrarroja', 'Otra'], 'other': 'Otra', 'otherPh': '¿Qué tipo?'},
                     {'id': 'w', 'type': 'num', 'label': 'Potencia', 'small': 'W', 'opt': True, 'ph': 'Ej.: 1500', 'd': 'Potencia (W)'},
                     {'id': 'v', 'type': 'seg', 'label': 'Voltaje', 'req': True, 'options': VOLT, 'd': 'Voltaje'},
                     {'id': 'med', 'type': 'text', 'label': 'Medidas', 'opt': True, 'ph': 'Ej.: largo 30 cm, Ø 3/8"', 'd': 'Medidas'},
                     {'id': 'uso', 'type': 'text', 'label': 'Equipo o uso', 'opt': True, 'ph': 'Ej.: horno, freidora, tanque, molde', 'd': 'Uso'}]),
        dict(k='equipo', n='Equipo', sub='Para la industria alimenticia y procesos industriales',
             ic='<path d="M14 10h20v25a10 4 0 0 1-20 0z"/><path d="M14 10a10 4 0 0 0 20 0"/><path d="M17 39l-3 6M31 39l3 6M34 18h6v9"/>',
             tip='Mientras más nos cuente del proceso, mejor le recomendamos el equipo.',
             prodFrom='eq', qty=dict(label='Cantidad', unit='unid.', ph='Ej.: 1'),
             obsPh='Cuéntenos el proceso donde se va a usar',
             fields=[{'id': 'eq', 'type': 'text', 'label': 'Equipo que necesita', 'req': True, 'nodesc': True, 'full': True, 'ph': 'Ej.: marmita, mezcladora, tanque inoxidable, banda transportadora'},
                     {'id': 'ind', 'type': 'seg', 'label': 'Industria', 'options': ['Alimentos y bebidas', 'Manufactura', 'Minería y agregados', 'Agroindustria', 'Otra'], 'd': 'Industria'},
                     {'id': 'cap', 'type': 'text', 'label': 'Capacidad o especificación', 'opt': True, 'ph': 'Ej.: 200 litros, 500 kg/h', 'd': 'Capacidad'},
                     {'id': 'marca', 'type': 'text', 'label': 'Marca preferida', 'opt': True, 'ph': 'Si tiene alguna', 'd': 'Marca preferida'},
                     {'id': 'mat', 'type': 'seg', 'label': 'Material', 'options': ['Acero inoxidable', 'Acero al carbón', 'No importa'], 'd': 'Material'},
                     {'id': 'v', 'type': 'seg', 'label': 'Voltaje', 'options': VOLT + ['No aplica'], 'd': 'Voltaje'}]),
    ])

# ---------- GUACAMAYA ----------
GD = dict(
    slug='guacamaya', division='Guacamaya', brand='Guacamaya Design', prefix='GD',
    title='Cotizador Guacamaya Design · Playgrounds, mobiliario urbano y grama sintética | Grupo Duralco',
    desc='Cotice playgrounds, mobiliario urbano, grama sintética y espacios recreativos con Guacamaya Design. Para municipalidades, escuelas, residenciales y empresas en Honduras y Centroamérica.',
    ogt='Cotizador Guacamaya Design · Playgrounds y espacios recreativos', ogd='Playgrounds, mobiliario urbano y grama sintética. Envíe su solicitud en línea.',
    theme='#0B2A40', css=':root{--acc:#0E8FCB;--acc2:#F28C28;--glow:rgba(242,140,40,.26);--ring:rgba(14,143,203,.22);--accd:#0B76A8}'
        '.hero{border-bottom:0;box-shadow:inset 0 -5px 0 0 transparent;position:relative}'
        '.hero::after{content:"";position:absolute;left:0;right:0;bottom:0;height:5px;background:linear-gradient(90deg,#1A9BD7 0 33%,#F26B21 33% 66%,#F6B21B 66%)}',
    logo='<span class="badge"><img src="/assets/logos/guacamaya-design.png" alt="Guacamaya Design · Una vida llena de color y diversión" width="950" height="952"></span>',
    k='COTIZADOR EN LÍNEA · DISEÑO Y ESPACIOS',
    h1='Diseñemos su espacio.<br><em>Con color y seguridad.</em>',
    lead='Playgrounds, mobiliario urbano, grama sintética o un espacio recreativo completo. Cuéntenos qué necesita y adjunte fotos del lugar.',
    tags=['PLAYGROUNDS', 'MOBILIARIO URBANO', 'GRAMA SINTÉTICA'],
    photo=('/assets/fotos/gd-playground.jpeg', 'Playground con grama sintética de colores instalado por Guacamaya Design', 1024, 832),
    tabTitle='¿Qué necesita?', tabSub='Elija una opción. Puede agregar varias a la misma cotización.',
    itemWord='producto', listTitle='Solicitud', placeWord='Lugar del proyecto', plazoLabel='¿Para cuándo lo necesita?',
    plazos=[15, 30, 45, 60, 90, 120], urgent='', urgentText='',
    filesLabel='Fotos del lugar, planos o diseños', ext='pdf|dwg|dxf|jpe?g|png|heic|xlsx?', accept='.pdf,.dwg,.dxf,.jpg,.jpeg,.png,.heic,.xls,.xlsx',
    fileFormats='JPG, PNG, PDF, DWG o Excel', filesNote='(Tengo fotos del lugar para enviar por este medio)',
    obsPh='Ej.: colores, cantidad de niños, detalles del lugar',
    countryLabel='País del proyecto', cityLabel='Ciudad o municipio',
    types=[
        dict(k='playground', n='Playground', sub='Juegos infantiles y gimnasios al aire libre',
             ic='<path d="M7 42V15l8-8 8 8v27"/><path d="M7 23h16M7 31h16"/><path d="M23 19l15 21h5"/>',
             tip='Adjunte al final fotos del lugar y, si las tiene, las medidas del área.',
             prodFrom='juego', qty=dict(label='Cantidad', unit='unid.', ph='Ej.: 1'),
             fields=[{'id': 'juego', 'type': 'select', 'label': 'Tipo de juego', 'req': True, 'nodesc': True, 'full': True,
                      'options': ['Juego modular (torres, resbaladeros y escaladores)', 'Columpios', 'Resbaladero', 'Sube y baja', 'Carrusel', 'Juegos de resorte', 'Gimnasio al aire libre', 'Otro'],
                      'other': 'Otro', 'otherPh': '¿Qué juego?'},
                     {'id': 'edad', 'type': 'seg', 'label': 'Edades', 'options': ['2 a 5 años', '5 a 12 años', 'Todas las edades'], 'd': 'Edades'},
                     {'id': 'mat', 'type': 'seg', 'label': 'Material', 'options': ['Metal', 'Plástico', 'Metal y plástico', 'Recomiéndenme'], 'd': 'Material'},
                     {'id': 'piso', 'type': 'seg', 'label': 'Piso de seguridad', 'options': ['Grama sintética', 'Piso de caucho', 'Ya tengo piso', 'Recomiéndenme'], 'd': 'Piso'},
                     INST]),
        dict(k='mobiliario', n='Mobiliario urbano', sub='Bancas, basureros, pérgolas, bebederos y más',
             ic='<path d="M8 15h32v7H8z"/><path d="M5 22h38M8 28h32M10 28v13M38 28v13"/>',
             tip='Si quiere el mobiliario con el logo o los colores de su institución, indíquelo abajo.',
             prodFrom='prod', qty=dict(label='Cantidad', unit='unid.', ph='Ej.: 12'),
             fields=[{'id': 'prod', 'type': 'select', 'label': 'Producto', 'req': True, 'nodesc': True,
                      'options': ['Bancas', 'Mesas con bancas', 'Basureros', 'Bebederos', 'Bicicleteros', 'Pérgolas o glorietas', 'Jardineras o maceteros', 'Bolardos', 'Rótulos y señalización', 'Otro'],
                      'other': 'Otro', 'otherPh': '¿Qué producto?'},
                     {'id': 'lugar', 'type': 'select', 'label': 'Para', 'opt': True, 'options': ['Parque o plaza', 'Escuela o colegio', 'Residencial', 'Empresa o comercio', 'Otro'], 'd': 'Para'},
                     {'id': 'mat', 'type': 'seg', 'label': 'Material', 'options': ['Metal', 'Concreto', 'Madera plástica', 'Combinado', 'Recomiéndenme'], 'd': 'Material'},
                     {'id': 'pers', 'type': 'seg', 'label': '¿Personalizado?', 'options': ['Sí, con logo o colores', 'No'], 'd': 'Personalizado'},
                     INST]),
        dict(k='grama', n='Grama sintética', sub='Canchas, áreas de juego y jardines',
             ic='<path d="M4 41h40"/><path d="M8 41l-2-12M12 41l1-15M16 41l-2-10M20 41l2-15M24 41l-1-12M28 41l2-15M32 41l-2-10M36 41l1-15M40 41l2-12"/>',
             tip='¿No sabe el área? Multiplique el largo por el ancho en metros. Adjunte fotos del lugar al final.',
             prodFrom='uso', prodPre='Grama sintética ·', qty=dict(label='Área aproximada', small='m²', unit='m²', ph='Ej.: 600', inDesc='Área'),
             fields=[{'id': 'uso', 'type': 'select', 'label': 'Uso', 'req': True, 'nodesc': True,
                      'options': ['Cancha de fútbol', 'Cancha multiuso', 'Cancha de pádel', 'Área de juegos infantiles', 'Jardín o decoración', 'Otro'], 'other': 'Otro', 'otherPh': '¿Para qué uso?'},
                     {'id': 'base', 'type': 'seg', 'label': 'Superficie actual', 'options': ['Tierra', 'Concreto', 'Grama natural', 'Base ya preparada', 'No sé'], 'd': 'Superficie actual'},
                     {'id': 'dem', 'type': 'seg', 'label': '¿Con demarcación de cancha?', 'options': ['Sí', 'No'], 'd': 'Demarcación',
                      'show': {'f': 'uso', 'v': ['Cancha de fútbol', 'Cancha multiuso', 'Cancha de pádel']}},
                     INST]),
        dict(k='espacio', n='Espacio completo', sub='Parque, cancha o área recreativa llave en mano',
             ic='<circle cx="14" cy="15" r="8"/><path d="M14 23v19M4 42h40M27 42V29h13v13M27 29l6.5-6 6.5 6"/>',
             tip='Lo diseñamos con usted. Si el proyecto necesita obra civil o estructura metálica, trabajamos junto a Duralco Constructores.',
             prodFrom='tipo', qty=dict(label='Área aproximada', small='m²', unit='m²', ph='Ej.: 1200', inDesc='Área'),
             obsPh='Ej.: cuántas personas lo usarán, qué hay ahora en el terreno',
             fields=[{'id': 'tipo', 'type': 'select', 'label': 'Tipo de espacio', 'req': True, 'nodesc': True,
                      'options': ['Parque infantil', 'Cancha deportiva', 'Área recreativa comunitaria', 'Gimnasio al aire libre', 'Otro'], 'other': 'Otro', 'otherPh': '¿Qué espacio?'},
                     {'id': 'para', 'type': 'select', 'label': 'Para', 'opt': True, 'options': ['Municipalidad', 'Escuela o colegio', 'Residencial', 'Empresa', 'Iglesia o comunidad', 'Otro'], 'd': 'Para'},
                     {'id': 'inc', 'type': 'multi', 'label': '¿Qué debe incluir?', 'req': True, 'd': 'Incluye',
                      'options': ['Diseño', 'Juegos infantiles', 'Grama sintética', 'Mobiliario urbano', 'Techado o estructura metálica', 'Iluminación', 'Piso de concreto u obra civil', 'Cerco perimetral']},
                     {'id': 'etapa', 'type': 'seg', 'label': 'Etapa', 'options': ['Es una idea', 'Tengo diseño o planos', 'Tengo presupuesto aprobado'], 'd': 'Etapa'}]),
    ])

E = html.escape

def gallery(c):
    if not c.get('gallery'):
        return ''
    items = ''.join(f'<a href="/assets/fotos/mecatechn/{f}.jpg" data-cap="{E(a)}"><img src="/assets/fotos/mecatechn/{f}.jpg" alt="{E(a)}" loading="lazy" decoding="async"></a>' for f, a in c['gallery'])
    return f'''<section class="gal" aria-label="{E(c['galTitle'])}"><div class="wrap">
<h2>{E(c['galTitle'])}</h2><p class="sub">{E(c['galSub'])}</p>
<div class="gal-grid">{items}</div>
</div></section>
<dialog class="lb" id="lb"><button type="button" aria-label="Cerrar">×</button><img alt=""><p></p></dialog>
<script>(function(){{var d=document.getElementById('lb');if(!d.showModal)return;var im=d.querySelector('img'),p=d.querySelector('p');
document.querySelectorAll('.gal-grid a').forEach(function(a){{a.addEventListener('click',function(e){{e.preventDefault();im.src=a.href;im.alt=p.textContent=a.getAttribute('data-cap');d.showModal();}});}});
d.addEventListener('click',function(e){{if(e.target!==im)d.close();}});}})();</script>
'''

def page(c):
    cfg = {k: c[k] for k in ['division', 'brand', 'prefix', 'itemWord', 'listTitle', 'placeWord', 'urgentText', 'ext', 'filesNote']}
    cfg['types'] = c['types']
    for t in cfg['types']:
        t.setdefault('obsPh', c['obsPh'])
    url = 'https://www.grupoduralco.com/' + c['slug']
    ph = c['photo']
    plazos = ''.join(f'<label><input type="radio" name="plazo" value="{d}"><span>{d} días</span></label>' for d in c['plazos'])
    urg = (f'<label class="urg"><input type="checkbox" id="urg"><span><b>{E(c["urgent"])}</b><br>Lo marcamos como prioridad en su solicitud.</span></label>' if c['urgent'] else '')
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(c['title'])}</title>
<meta name="description" content="{E(c['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Grupo Duralco">
<meta property="og:locale" content="es_HN">
<meta property="og:title" content="{E(c['ogt'])}">
<meta property="og:description" content="{E(c['ogd'])}">
<meta property="og:image" content="https://www.grupoduralco.com/assets/og-{c['slug']}.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{c['theme']}">
<link rel="icon" type="image/png" sizes="512x512" href="/assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/cotizador/cotizador.css?v=1">
<style>{c['css']}</style>
</head>
<body>
<!-- Página generada por tools/cotizadores/build.py: los cambios se hacen allí -->
<header><div class="bar">
<a href="/"><img src="/assets/logo-grupo-duralco.png" alt="Grupo Duralco"></a>
<nav><a href="/cotizar">Cotizar</a><a href="/mecanizado-cnc">Mecanizado CNC</a><a href="/repuestos-industriales">Repuestos industriales</a><a href="/mobiliario-urbano">Mobiliario urbano</a><a href="/nosotros">Historia</a><a href="/#contacto">Contacto</a></nav>
</div></header>

<section class="hero"><div class="wrap">
<div>
{c['logo']}
<p class="k" style="margin-top:22px">{E(c['k'])}</p>
<h1>{c['h1']}</h1>
<p class="lead">{E(c['lead'])}</p>
<div class="tags">{''.join(f'<span>{E(t)}</span>' for t in c['tags'])}</div>
<p class="tel">WhatsApp: <a href="https://wa.me/50494405644" target="_blank" rel="noopener">+504 9440-5644</a> · Llamadas: <a href="tel:+50487610994">+504 8761-0994</a></p>
</div>
<div class="ph"><img src="{ph[0]}" alt="{E(ph[1])}" width="{ph[2]}" height="{ph[3]}"></div>
</div></section>
{gallery(c)}
<main>
<div class="layout">
<div>
<div class="card" id="conf">
<section class="pane">
<div class="editing" id="ed"><span>Editando un {E(c['itemWord'])} de su cotización.</span><button type="button">Cancelar edición</button></div>
<h2>{E(c['tabTitle'])}</h2>
<p class="sub">{E(c['tabSub'])}</p>
<div id="tcards"></div>
<p class="tip" id="tip"></p>
<div class="flds" id="flds"></div>
<div style="margin-top:16px"><label class="f" for="obs" id="lab-obs">Observaciones</label><textarea id="obs" maxlength="600"></textarea></div>
<p class="err" id="a-err" role="alert"></p>
<button type="button" class="btn add" id="a-add">+ Agregar a mi cotización</button>
<p class="okmsg" id="a-ok" role="status"></p>
</section>
</div>
</div>

<aside class="card cart" id="cart" aria-label="Mi cotización">
<div class="hd"><b>Mi cotización</b><span id="cart-n">0</span></div>
<ul id="cart-list"></ul>
<div class="empty" id="cart-empty">Todavía no ha agregado nada. Complete los datos y presione <b>+ Agregar a mi cotización</b>.</div>
<div class="ft"><a class="btn prim" href="#datos" style="text-decoration:none">Continuar con mis datos →</a></div>
</aside>
</div>

<section class="sec" id="datos">
<div class="card">
<h2>Resumen de su cotización</h2>
<p class="hint" style="margin:0">Sin precios: nuestro equipo le enviará la cotización.</p>
<table class="res" id="res"><thead><tr><th>Producto</th><th>Detalle</th><th class="q">Cantidad</th></tr></thead><tbody></tbody></table>
<p class="hint" id="res-empty">Aún no hay nada en su cotización.</p>

<h2 style="margin-top:30px">Sus datos</h2>
<div class="grid2" style="margin-top:12px">
<div class="full"><label class="f" for="c-nom">Nombre o empresa <span class="req">*</span></label><input type="text" id="c-nom" maxlength="120" autocomplete="organization"></div>
<div><label class="f" for="pais">{E(c.get('countryLabel', 'País de entrega'))} <span class="req">*</span></label><select id="pais"><option>Honduras</option><option>Guatemala</option><option>El Salvador</option><option>Nicaragua</option><option>Otro país</option></select>
<div id="pais_otro_w" hidden style="margin-top:8px"><input type="text" id="pais_otro" maxlength="60" placeholder="Escriba el país" aria-label="Otro país"></div></div>
<div><label class="f" for="depto"><span id="depto_lab">Departamento</span> <span class="req">*</span></label><select id="depto"><option value="">Seleccione</option></select><input type="text" id="depto_txt" maxlength="60" hidden aria-label="Estado, provincia o región"></div>
<div class="full"><label class="f" for="ciudad_sel">{E(c.get('cityLabel', 'Ciudad de entrega'))} <span class="req">*</span></label><select id="ciudad_sel"><option value="">Primero elija el departamento</option></select><input type="text" id="ciudad" maxlength="60" hidden style="margin-top:8px" placeholder="Escriba la ciudad, municipio o aldea" aria-label="Ciudad"></div>
<div><label class="f" for="c-tel">WhatsApp <span class="req">*</span></label><div class="telw"><span id="c-pre">+504</span><input type="text" id="c-tel" maxlength="20" inputmode="tel" autocomplete="tel" placeholder="9999-9999"></div></div>
<div><label class="f" for="c-mail">Correo electrónico <span class="req">*</span></label><input type="email" id="c-mail" maxlength="100" inputmode="email" autocomplete="email" placeholder="nombre@empresa.com"></div>
<div class="full"><label class="f">{E(c['plazoLabel'])} <span class="req">*</span></label>
<div class="seg" id="plazo" role="radiogroup" aria-label="Plazo">{plazos}</div><p class="hint" id="plazo-f"></p>{urg}</div>
<div class="full"><label class="f" for="c-obs">Observaciones generales <small>(opcional)</small></label><textarea id="c-obs" maxlength="800" placeholder="Ej.: horario de entrega, nombre del proyecto"></textarea></div>
<div class="full"><label class="f">{E(c['filesLabel'])} <small>(opcional · {E(c['fileFormats'])} · hasta 3 archivos de 10 MB)</small></label>
<label class="drop" id="drop"><input type="file" id="files" accept="{c['accept']}" multiple><b>＋ Adjuntar archivos</b><span>o tome una foto desde su celular</span></label>
<ul class="flist" id="flist"></ul><p class="err" id="ferr" role="alert"></p></div>
</div>
<label class="consent"><input type="checkbox" id="acepto"><span>Autorizo a Grupo Duralco a usar estos datos para atender mi solicitud y contactarme por teléfono, WhatsApp o correo. <span class="req">*</span></span></label>
<p class="err" id="c-err" role="alert"></p>
<div class="sendrow" id="sendrow">
<button type="button" class="btn wa" id="send-wa" data-n="50494405644">Cotizar por WhatsApp</button>
<button type="button" class="btn prim" id="send">Cotizar por correo →</button>
<p class="sendh">¿Prefiere llamar? <a href="tel:+50487610994">+504 8761-0994</a> · <a href="mailto:ventas@grupoduralco.com">ventas@grupoduralco.com</a></p>
</div>
<p class="err" id="send-err" role="alert"><b>No se pudo enviar.</b> Revise su conexión e intente de nuevo, o use el botón Cotizar por WhatsApp.</p>
<div class="done" id="done" role="status"><h3>¡Solicitud recibida!</h3><p><span id="done-via"></span>Su número de folio es <b id="folio"></b>. El equipo de {E(c['brand'])} le enviará su cotización pronto.</p></div>
</div>
</section>
</main>

<div class="mbar" id="mbar"><span><b id="mbar-n">0</b> en su cotización</span><a href="#datos">Ver cotización</a></div>

<footer><div class="wrap">
<span>Grupo Duralco desde 2018 · {E(c['brand'])} · San Pedro Sula, Honduras</span>
<span><a href="mailto:ventas@grupoduralco.com">ventas@grupoduralco.com</a> · <a href="https://wa.me/50494405644" target="_blank" rel="noopener">WhatsApp +504 9440-5644</a> · <a href="tel:+50487610994">+504 8761-0994</a></span>
</div></footer>

<script>window.COT={json.dumps(cfg, ensure_ascii=False, separators=(',', ':'))};</script>
<script src="/assets/cotizador/cotizador.js?v=1"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "d0ade7acc1494fb68388a378ce63b9bd"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''

for c in (MT, AP, GD):
    open(os.path.join(ROOT, c['slug'] + '.html'), 'w', encoding='utf-8').write(page(c))
    print('ok', c['slug'])
