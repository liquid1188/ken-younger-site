"""Builds the Ken Younger site into the repo root. Run: python3 _build/build.py"""
import json, os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
AMZ_PB = "https://www.amazon.com/dp/B0HRP6V81Q"
AMZ_K = "https://www.amazon.com/dp/B0HRLRP585"
AUDIBLE = "https://www.audible.com/pd/B0HRMBGGXY"
ER_GF = "https://enroutebooksandmedia.com/books/elgirofinal/"
ER_INST = "https://enroutebooksandmedia.com/institutions/"
KEY = "7c0d8327-3615-4cb2-8e5d-6faa291bdb0e"
RN = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV"]

STATIONS_EN = ["Jesus is condemned to death","Jesus takes up his Cross","Jesus falls the first time","Jesus meets his Mother",
  "Simon of Cyrene helps Jesus carry the Cross","Veronica wipes the face of Jesus","Jesus falls the second time","Jesus meets the women of Jerusalem",
  "Jesus falls the third time","Jesus is stripped of his garments","Jesus is nailed to the Cross","Jesus dies on the Cross",
  "Jesus is taken down from the Cross","Jesus is laid in the tomb"]
STATIONS_ES = ["Jesús es condenado a muerte","Jesús carga con la cruz","Jesús cae por primera vez","Jesús encuentra a su Madre",
  "Simón de Cirene ayuda a Jesús a llevar la cruz","La Verónica enjuga el rostro de Jesús","Jesús cae por segunda vez","Jesús consuela a las mujeres de Jerusalén",
  "Jesús cae por tercera vez","Jesús es despojado de sus vestiduras","Jesús es clavado en la cruz","Jesús muere en la cruz",
  "Jesús es bajado de la cruz","Jesús es sepultado"]

PRAISE_EN = [
 ("In <em>The Final Turn</em>, Ken Younger offers a compelling and deeply personal invitation to take an honest look at our lives, encounter the transforming mercy of God, and prepare our hearts for eternity. With candor, hope, and powerful spiritual insight, he reminds us that every stumble can become an opportunity for grace, and every day is another chance to turn more fully toward Jesus.",
  "Fr. Tom Ponzini", "Pastor, Prince of Peace Catholic Community, Houston"),
 ("As a fellow marathoner and military veteran, I appreciate how Ken brings together natural and supernatural battle experiences for encouraging us to keep our eyes fixed on the Heavenly race set before us, All In Christ!",
  "Dr. Pat Castle", "Founder of LIFE Runners, Air Force retired"),
 ("Ken Younger brings a marathon runner’s endurance and a penitent’s honesty to <em>The Final Turn</em>. Through his own story, he invites us to find Christ’s mercy in confession and draw strength from the Eucharist when the miles of the Christian life grow long.",
  "Fr. Ebin Christopher Harris, MSFS", "Ed.D. in Educational Leadership, University of St. Thomas"),
 ("Ken Younger’s book about transformation in the Journey synch’s well with the Catholic Church’s teaching. We are all on a pilgrimage rife with meaning. Ken brings this out in practical terms and relates our everyday journey to running a race. God is in the race and at work molding us and shaping us through our life experiences. Thank you Ken for reminding us that we are Victors in life through God’s grace!",
  "Fr. Cedric Pisegna, C.P.", "Passionist priest and media evangelizer"),
 ("After coming home from the Holy Mass, take some time to accept Ken Younger’s invitation in <em>The Final Turn</em> to take a rare quiet look in the mirror of self-examination which makes Ken’s book the fairest of them all. Ken’s insights have assisted me in my spiritual life as a priest. After reading our brother in Christ’s book, you will never pray the Stations of the Cross in the same way but rather see it as a spiritual opportunity to carry your own cross with joy on the sweet sorrowful marathon road to Heaven, our True and Final Home.",
  "Fr. Nicholas Divine, C.P.", "Director of Ministry, Holy Name Passionist Retreat Center, Houston"),
 ("With remarkable honesty and humility, Ken Younger transforms life’s marathon into a moving journey of repentance, reconciliation, and grace. <em>The Final Turn</em> reminds us that Christ’s mercy awaits every soul willing to finish faithfully.",
  "Dr. Sebastian Mahfood, OP", "Author of <em>The Narrative Spirituality of Dante’s Divine Comedy</em>"),
]
PRAISE_ES = [
 ("En <em>El Giro Final</em>, Ken Younger nos ofrece una invitación convincente y profundamente personal a examinar nuestra vida con sinceridad, encontrarnos con la misericordia transformadora de Dios y preparar nuestros corazones para la eternidad. Con franqueza, esperanza y una profunda visión espiritual, nos recuerda que cada tropiezo puede convertirse en una oportunidad para recibir la gracia y que cada día nos brinda una nueva ocasión para volvernos más plenamente hacia Jesús.",
  "P. Tom Ponzini", "Párroco, Comunidad Católica Príncipe de la Paz, Houston"),
 ("Como compañero maratonista y veterano militar, aprecio cómo Ken entrelaza las experiencias de combate naturales y sobrenaturales para animarnos a mantener la mirada fija en la carrera celestial que tenemos por delante. ¡Todo en Cristo!",
  "Dr. Pat Castle", "Fundador de LIFE Runners, veterano retirado de la Fuerza Aérea"),
 ("Ken Younger aporta a <em>El Giro Final</em> la resistencia de un maratonista y la sinceridad de un penitente. A través de su propia historia, nos invita a encontrar la misericordia de Cristo en la confesión y a recibir fortaleza de la Eucaristía cuando los kilómetros de la vida cristiana se hacen largos.",
  "P. Ebin Christopher Harris, MSFS", "Doctor en Educación (Ed.D.), Universidad de Santo Tomás"),
 ("El libro de Ken Younger sobre la transformación a lo largo del camino de la vida está en plena consonancia con las enseñanzas de la Iglesia católica. Todos estamos en una peregrinación llena de significado. Ken pone esto de manifiesto en términos prácticos y relaciona nuestro caminar cotidiano con una carrera. Dios está presente en esa carrera y obra en nosotros, moldeándonos y formándonos a través de nuestras experiencias vitales. ¡Gracias, Ken, por recordarnos que somos vencedores en la vida por la gracia de Dios!",
  "P. Cedric Pisegna, C.P.", "Sacerdote pasionista y evangelizador en los medios"),
 ("Al regresar a casa después de la Santa Misa, dedique un tiempo a aceptar la invitación que Ken Younger nos hace en <em>El Giro Final</em>: contemplarnos serenamente en el espejo del examen de conciencia, algo poco habitual que convierte su libro en el más hermoso de todos. Las reflexiones de Ken me han ayudado en mi vida espiritual como sacerdote. Después de leer el libro de nuestro hermano en Cristo, nunca volverá a rezar el Vía Crucis de la misma manera, sino que lo verá como una oportunidad espiritual para llevar su propia cruz con alegría por el dulce y doloroso camino del maratón hacia el Cielo, nuestro verdadero y definitivo hogar.",
  "P. Nicholas Divine, C.P.", "Director de ministerio, Centro de Retiros Pasionista del Santo Nombre, Houston"),
 ("Con admirable sinceridad y humildad, Ken Younger transforma el maratón de la vida en un conmovedor itinerario de arrepentimiento, reconciliación y gracia. <em>El Giro Final</em> nos recuerda que la misericordia de Cristo espera a toda alma dispuesta a llegar fielmente a la meta.",
  "Dr. Sebastian Mahfood, OP", "Autor de <em>The Narrative Spirituality of Dante’s Divine Comedy</em>"),
]

BIO_EN = ("Ken Younger, a parishioner of Prince of Peace Catholic Community in Houston, does not write from a pedestal. "
  "He is boldly honest about his own messy race, tracing a grueling path through profound struggles and a hard-fought return to God’s grace. "
  "He brings the raw, grounded perspective of a disabled U.S. Air Force veteran, the clear communication of a seasoned professional, "
  "and the humbled heart of a repentant sinner to the greatest race of all. With decades of dedicated Church ministry, from serving as a SOLT Lay Missionary "
  "to extensive hospital and family outreach, Ken channels a lifetime of experience into helping others approach the finish line.")
BIO_ES = ("Ken Younger, feligrés de la Comunidad Católica Príncipe de la Paz en Houston, no escribe desde un pedestal. Con valiente sinceridad, relata su propia carrera, "
  "marcada por dificultades y tropiezos, recorriendo un arduo camino de profundas luchas hasta regresar, no sin esfuerzo, a la gracia de Dios. "
  "Aporta a la carrera más importante de todas la perspectiva franca y realista de un veterano de la Fuerza Aérea de los Estados Unidos con discapacidad, "
  "la claridad comunicativa de un profesional experimentado y el corazón humilde de un pecador arrepentido. Tras décadas de servicio dedicado a la Iglesia, "
  "desde su labor como misionero laico de la Sociedad de Nuestra Señora de la Santísima Trinidad (SOLT) hasta su amplia labor pastoral en hospitales y con familias, "
  "Ken pone toda una vida de experiencia al servicio de quienes se acercan a la meta final.")
BIO_SHORT = ("Ken Younger is a disabled U.S. Air Force veteran, a marathoner, a former SOLT Lay Missionary, and a parishioner of Prince of Peace Catholic Community in Houston. "
  "He is the author of The Final Turn: A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity (En Route Books and Media), "
  "with a Spanish edition, El Giro Final, now available.")
DESC_EN = ["<em>The Final Turn</em> is a practical, 14-station spiritual playbook designed to help Christians, Catholic and non-Catholic alike, navigate self-examination, reconciliation, and preparation for eternity.",
  "Having run a 26.2-mile marathon, Ken Younger draws a powerful, lived connection between the grueling physical toll of the “Stations of the Course” and the spiritual suffering endured in the Stations of the Cross.",
  "This guide meets you in the gritty reality of the course, offering a guiding light for weary runners to navigate their final miles and move forward on a more straightforward path toward eternity."]
DESC_ES = ["<em>El Giro Final</em> es una guía espiritual práctica de catorce estaciones, concebida para ayudar a todos los cristianos, católicos y no católicos por igual, en el examen de conciencia, la reconciliación y la preparación para la eternidad.",
  "Tras haber corrido un maratón de 42,2 kilómetros, Ken Younger establece, desde su propia experiencia, una profunda conexión entre el extenuante esfuerzo físico de las «estaciones del recorrido» y el sufrimiento espiritual vivido en las estaciones del Vía Crucis.",
  "Esta guía acompaña al lector en la dura realidad del camino, ofreciendo una luz orientadora a los corredores fatigados para afrontar sus últimos kilómetros y avanzar por un sendero más recto hacia la eternidad."]

BOOK_LD = {"@context":"https://schema.org","@type":"Book",
  "name":"The Final Turn: A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity",
  "author":{"@type":"Person","name":"Ken Younger"},"publisher":{"@type":"Organization","name":"En Route Books and Media"},
  "inLanguage":"en","workExample":[
   {"@type":"Book","bookFormat":"https://schema.org/Paperback","offers":{"@type":"Offer","price":"14.95","priceCurrency":"USD","url":AMZ_PB}},
   {"@type":"Book","bookFormat":"https://schema.org/EBook","offers":{"@type":"Offer","price":"9.99","priceCurrency":"USD","url":AMZ_K}},
   {"@type":"Book","bookFormat":"https://schema.org/AudiobookFormat","offers":{"@type":"Offer","price":"14.99","priceCurrency":"USD","url":AUDIBLE}}]}


ALT = {"": "es/", "the-final-turn": "el-giro-final/", "es": "", "el-giro-final": "the-final-turn/", "media": "es/medios/", "es/medios": "media/"}


RACE = [
 ("1969", "Phan Rang Air Base, Republic of Vietnam", [
   ("sk-air-base-night.jpg","Lord, I need you, now."),
   ("sk-perimeter.jpg","Phan Rang, Vietnam, 1969. Base perimeter security (volunteer)."),
   ("sk-rockets.jpg","Is it over, yet? (Almost nightly rocket attacks.)"),
   ("sk-casualties.jpg","The casualties of war."),
   ("sk-hooch.jpg","Home sweet home."),
   ("sk-be-ready.jpg","In God’s name, be ready."),
   ("sk-cap.jpg","I would do it all over, again.")]),
 ("1983", "The marathon, 26.2 miles", [
   ("sk-race-on.jpg","The race is on.")]),
 ("", "Profound struggles", [
   ("sk-medication.jpg","Where is my medication?"),
   ("sk-splinter.jpg","It’s just a splinter, Lord, but help me.")]),
 ("", "A hard-fought return to God’s grace", [
   ("sk-hold-him.jpg","Jesus, hold him, just like you hold me."),
   ("sk-never-alone.jpg","I was never alone, not for a moment."),
   ("sk-mother.jpg","Thank you for being my mother, too.")]),
 ("", "Family, across the ocean", [
   ("sk-worthwhile.jpg","Love makes it all worthwhile."),
   ("sk-family-garden.jpg","It makes it all worthwhile. My wife, granddaughter, and step-daughter."),
   ("sk-spanish-crew.jpg","My Spanish crew. My step-sons and daughter."),
   ("sk-worlds-apart.jpg","Worlds apart, but in the heart. (Mom, you did well.)"),
   ("sk-support.jpg","My wife, Ines, my sister, Mary (my number one writing fan), and brother-in-law, Wayne.")]),
 ("At 80", "A new vocation: writing", [
   ("sk-finish.jpg","In God’s strength, I will make it."),
   ("the-final-turn-cover.jpg","The Final Turn, 2026.")]),
]


def race_section(r):
    from PIL import Image
    rows = []
    for yr, title, imgs in RACE:
        figs = []
        for f, cap in imgs:
            w, h = Image.open(os.path.join(ROOT, "assets/img", f)).size
            figs.append(f'<figure><img src="{r}assets/img/{f}" width="{w}" height="{h}" alt="Drawing: {html.escape(cap)}" loading="lazy"><figcaption>{cap}</figcaption></figure>')
        n = len(imgs); cls = f"n{n}" if n <= 3 else "many"
        rows.append(f'<li class="leg"><div class="leg-head"><span class="yr">{yr}</span><h3>{title}</h3></div><div class="leg-imgs {cls}">{"".join(figs)}</div></li>')
    return f"""<section class="tint" id="race"><div class="wrap">
  <span class="cap">Ken’s race</span>
  <h2 style="margin-bottom:12px">The long road to <em>The Final Turn</em></h2>
  <p class="race-note">Ken’s life in sketches, with his own captions.</p>
  <ol class="legs">{''.join(rows)}</ol>
</div></section>"""


def depth(path):
    return "../" * (len(path.split("/")) if path else 0)


def page(path, title, desc, body, current, lang="en", ld=None):
    r = depth(path); es = lang == "es"
    def a(href, label, key, cls=""):
        cur = ' aria-current="page"' if key == current else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{href if href.startswith("http") else r + href}"{cur}{c}>{label}</a>'
    if es:
        links = [a("el-giro-final/","El libro","book"),a("es/#ken","Sobre Ken","about"),a("es/#parroquias","Parroquias","par"),a("es/medios/","Medios","media"),a("es/#contacto","Contacto","contact")]
        cta = a(ER_GF,"Comprar el libro","x","buy")
    else:
        links = [a("the-final-turn/","The Book","book"),a("about/","About Ken","about"),a("parishes/","Parishes &amp; Groups","par"),a("media/","Media","media"),a("contact/","Contact","contact")]
        cta = a(AMZ_PB,"Buy the book","x","buy")
    here = r + (path.rstrip("/") + "/" if path else "") or "./"
    en_href = here if not es else (r + ALT.get(path, "")) or "./"
    es_href = here if es else r + ALT.get(path, "es/")
    lang_sw = (f'<div class="lang-sw" role="group" aria-label="{"Idioma" if es else "Language"}">'
               f'<a href="{en_href}" lang="en" hreflang="en" title="English site, The Final Turn" aria-label="English"{"" if es else ' aria-current="true"'}><span class="lg">English</span><span class="sh">EN</span></a>'
               f'<a href="{es_href}" lang="es" hreflang="es" title="Sitio en español, El Giro Final" aria-label="Español"{' aria-current="true"' if es else ""}><span class="lg">Español</span><span class="sh">ES</span></a></div>')
    ldtag = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    doc = f"""<!doctype html>
<html lang="{lang}" translate="no">
<head>
<meta charset="utf-8">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google" content="notranslate">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://kenyoungerauthor.com/assets/img/{'el-giro-final' if es else 'the-final-turn'}-cover.jpg">
<link rel="preload" href="{r}assets/fonts/cormorant-garamond-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{r}assets/fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{r}assets/fonts/cormorant-garamond-latin-500-italic.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{r}assets/fonts/marcellus-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{r}assets/fonts/source-serif-4-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css?v=15">
<script>try{{if(localStorage.getItem('desktopView')==='1'){{document.documentElement.classList.add('desktop-view');document.querySelector('meta[name=viewport]').setAttribute('content','width=1280')}}}}catch(e){{}}</script>
{ldtag}
</head>
<body>
<a class="skip" href="#main">{'Saltar al contenido' if es else 'Skip to content'}</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{r}{'es/' if es else ''}">Ken Younger<small>{'Autor de El Giro Final' if es else 'Author of The Final Turn'}</small></a>
<nav class="nav" id="nav">{''.join(links)}{cta}</nav>
{lang_sw}
<button class="menu-btn" aria-expanded="false" aria-controls="nav">{'Menú' if es else 'Menu'}</button>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap">
<div class="cols">
<div><a class="brand" href="{r}{'es/' if es else ''}">Ken Younger</a><p style="margin-top:14px;max-width:28em">{'Ministerios Volviendo al Hogar. Autor de <em>El Giro Final</em> y <em>The Final Turn</em>, publicados por En Route Books and Media.' if es else 'Turning Towards Home Ministries. Author of <em>The Final Turn</em> and <em>El Giro Final</em>, published by En Route Books and Media.'}</p><a class="foot-lr" href="https://www.liferunners.org/"><span>{'Ken apoya a' if es else 'Ken supports'}</span><img src="{r}assets/img/life-runners-logo-white.png" width="650" height="383" alt="LIFE Runners" loading="lazy"></a></div>
<nav class="fnav" aria-label="Footer">{''.join(links)}</nav>
</div>
<div class="small">
<span>© 2026 Ken Younger</span>
<button class="desk-toggle" type="button">{'Ver versión de escritorio' if es else 'View desktop version'}</button>
<span>{'Sitio por' if es else 'Site by'} <a href="https://lickitysplitweb.com">Lickity Split Web Design</a></span>
</div>
</div></footer>
<script src="{r}assets/site.js?v=8" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)


def book3d(r, img, alt, sm=False):
    return (f'<div class="bookcol"><div class="book3d"><div class="book{" sm" if sm else ""}"><div class="back"></div><div class="pages"></div>'
            f'<img class="front" src="{r}assets/img/{img}" width="1250" height="2026" alt="{alt}"></div></div><div class="floor"></div></div>')


VERSES_EN = [
 ("Then he released to them Barabbas, and having scourged Jesus, delivered him unto them to be crucified.", "Matthew 27:26"),
 ("And bearing his own cross, he went forth to the place which is called Calvary, but in Hebrew Golgotha.", "John 19:17"),
 ("All we like sheep have gone astray, every one hath turned aside into his own way: and the Lord hath laid on him the iniquity of us all.", "Isaiah 53:6"),
 ("And thy own soul a sword shall pierce.", "Luke 2:35"),
 ("They laid hold of one Simon of Cyrene, coming from the country; and they laid the cross on him to carry after Jesus.", "Luke 23:26"),
 ("There is no beauty in him, nor comeliness.", "Isaiah 53:2"),
 ("But I am a worm, and no man: the reproach of men, and the outcast of the people.", "Psalm 21:7"),
 ("Daughters of Jerusalem, weep not over me; but weep for yourselves, and for your children.", "Luke 23:28"),
 ("He was offered because it was his own will, and he opened not his mouth.", "Isaiah 53:7"),
 ("They parted my garments amongst them; and upon my vesture they cast lots.", "Psalm 21:19"),
 ("And when they were come to the place which is called Calvary, they crucified him there.", "Luke 23:33"),
 ("Father, into thy hands I commend my spirit.", "Luke 23:46"),
 ("He came therefore and took away the body of Jesus.", "John 19:38"),
 ("Now there was in the place where he was crucified, a garden; and in the garden a new sepulchre, wherein no man yet had been laid.", "John 19:41"),
]
CHAPTERS_EN = ["The Starting Line","The Weight of the Wood","Grace in the Gravel","The Power of Presence","It’s Only Spilled Milk","Taking Action and Effecting Positive Change","Lessons to be Learned by All of Us","Weep for Yourselves","Simply, Our Holy Mass","Leaving the Altar for the World","Pinned Down","Total Surrender","Arms of the Mother","The Finish Line"]
REFS_ES = ["Mt 27,26","Jn 19,17","Is 53,6","Lc 2,35","Lc 23,26","Is 53,2","Sal 22,7","Lc 23,28","Is 53,7","Sal 22,19","Lc 23,33","Lc 23,46","Jn 19,38","Jn 19,41"]


def course(es=False):
    names = STATIONS_ES if es else STATIONS_EN
    T = (lambda en, sp: sp if es else en)
    data = []
    for i, n in enumerate(names):
        mile = round(26.2 * (i + 1) / 15, 1)
        if es:
            data.append({"n": n, "v": "", "r": "Lectura: " + REFS_ES[i], "m": f"Kilómetro {round(42.2 * (i + 1) / 15, 1)} de 42,2".replace(".", ",", 1), "c": ""})
        else:
            v, ref = VERSES_EN[i]
            data.append({"n": n, "v": f"“{v}”", "r": ref, "m": f"Mile {mile} of 26.2", "c": f"Chapter {i+1}: {CHAPTERS_EN[i]}"})
    items = "".join(f"<li>{RN[i]}. {d['n']}{(' · ' + d['c']) if d['c'] else ''}</li>" for i, d in enumerate(data))
    d0 = data[0]
    return f"""<div class="map">
  <script type="application/json">{json.dumps(data, ensure_ascii=False)}</script>
  <div class="map-svg"><noscript><ol>{items}</ol></noscript></div>
  <div class="station-card" aria-live="polite">
    <div class="rn">I</div>
    <div><span class="of">{T('Station 1 of 14','Estación 1 de 14')} · <span class="mi">{d0['m']}</span></span><h3>{d0['n']}</h3><p class="chap">{d0['c']}</p><p class="verse">{d0['v']}</p><span class="ref">{d0['r']}</span></div>
    <div class="ctl"><button class="prev" type="button" aria-label="{T('Previous station','Estación anterior')}">←</button><button class="next" type="button" aria-label="{T('Next station','Estación siguiente')}">→</button><button class="run" type="button">{T('Run the course','Recorrer')}</button></div>
  </div>
</div>
<p class="map-note">{T('The fourteen Stations of the Cross set along a 26.2-mile course, each with its Scripture (Douay-Rheims) and the chapter of the book that runs with it.<br>Tap a station, use the arrows, or run the whole course.','Las catorce estaciones del Vía Crucis a lo largo de un maratón de 42,2 kilómetros, cada una con su lectura bíblica.<br>Toque una estación o recorra todo el camino.')}</p>"""


def moves(es=False):
    rows = ([("Examen de conciencia","Una mirada honesta en el espejo de la conciencia."),("Reconciliación","El encuentro con la misericordia de Cristo en la confesión."),("Preparación para la eternidad","Los últimos kilómetros hacia casa.")] if es else
            [("Self-examination","An honest look in the mirror of conscience."),("Reconciliation","Meeting Christ’s mercy in confession."),("Preparing for eternity","Running the final miles toward home.")])
    return '<ol class="moves">' + "".join(f'<li><span class="rn">{RN[i]}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(rows)) + "</ol>"


def praise_tabs(items, pid, es=False):
    tabs, panels = [], []
    for i, (q, n, role) in enumerate(items):
        sel = "true" if i == 0 else "false"
        tabs.append(f'<li><button role="tab" id="{pid}-t{i}" aria-selected="{sel}" aria-controls="{pid}-p{i}" tabindex="{0 if i == 0 else -1}"><b>{n}</b><span>{role}</span></button></li>')
        panels.append(f'<div class="qpanel" role="tabpanel" id="{pid}-p{i}" aria-labelledby="{pid}-t{i}"{"" if i == 0 else " hidden"}><span class="mark" aria-hidden="true">“</span><blockquote>{q}</blockquote><cite>{n} · {role}</cite></div>')
    label = "Elogios" if es else "Endorsements"
    return f'<div class="praise"><ul class="who-list" role="tablist" aria-label="{label}">{"".join(tabs)}</ul><div>{"".join(panels)}</div></div>'


def praise_grid(items):
    return '<div class="praise-grid">' + "".join(f'<blockquote><p>“{q}”</p><cite>{n} · {role}</cite></blockquote>' for q, n, role in items) + "</div>"


def bib(es=False):
    T = (lambda en, sp: sp if es else en)
    return f"""<div class="bib" aria-label="{T('Ken Younger at a glance','Ken Younger en breve')}">
  <span class="pin"></span><span class="pin"></span><span class="pin"></span><span class="pin"></span>
  <div class="band"><span>{T('The Final Turn','El Giro Final')}</span><span>{T('Marathon of Life','Maratón de la vida')}</span></div>
  <div class="num">26.2</div>
  <div class="name">Ken Younger</div>
  <dl>
    <dt>{T('Home','Hogar')}</dt><dd>Houston, Texas</dd>
    <dt>{T('Parish','Parroquia')}</dt><dd>{T('Prince of Peace Catholic Community','Comunidad Católica Príncipe de la Paz')}</dd>
    <dt>{T('Service','Servicio')}</dt><dd>{T('U.S. Air Force veteran','Veterano de la Fuerza Aérea de EE. UU.')}</dd>
    <dt>{T('Mission','Misión')}</dt><dd>{T('Former SOLT Lay Missionary','Exmisionero laico de SOLT')}</dd>
    <dt>{T('Vietnam','Vietnam')}</dt><dd>{T('Phan Rang Air Base, 1969','Base Aérea de Phan Rang, 1969')}</dd>
    <dt>{T('Marathon','Maratón')}</dt><dd>{T('26.2 miles, 1983','42,2 km, 1983')}</dd>
    <dt>{T('Ministry','Ministerio')}</dt><dd>{T('Hospital and family outreach','Pastoral en hospitales y con familias')}</dd>
  </dl>
</div>"""


def visual(r, es=False):
    cap = "Ken con su nieto, Christopher Younger." if es else "Ken with his grandson, Christopher Younger."
    return (f'<div class="ken-visual"><figure class="portrait"><img src="{r}assets/img/ken-younger.jpg" width="2000" height="1564" alt="{cap[:-1]}" loading="lazy">'
            f'<figcaption>{cap}</figcaption></figure>{bib(es)}</div>')


def snap(r, es=False):
    cap = "Ken con su nieto, Christopher Younger." if es else "Ken with his grandson, Christopher Younger."
    return f'<figure class="snap"><img src="{r}assets/img/ken-younger.jpg" width="358" height="280" alt="{cap[:-1]}"><figcaption>{cap}</figcaption></figure>'


def form(kind, es=False):
    T = (lambda en, sp: sp if es else en)
    head = f'<form class="w3f" action="https://api.web3forms.com/submit" method="POST"><input type="hidden" name="access_key" value="{KEY}"><input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off">'
    note = '<p class="form-note" role="status"></p>'
    if kind == "notify":
        return (f'<form class="w3f inline-form" action="https://api.web3forms.com/submit" method="POST"><input type="hidden" name="access_key" value="{KEY}"><input type="hidden" name="subject" value="El Giro Final: avísenme">'
                f'<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off"><input type="email" name="email" required autocomplete="email" placeholder="{T("Your email","Su correo electrónico")}" aria-label="{T("Your email","Su correo electrónico")}">'
                f'<button class="btn" type="submit">{T("Notify me","Avísenme")}</button>{note}</form>')
    if kind == "group":
        return (head + '<input type="hidden" name="subject" value="Parish or group inquiry: The Final Turn">'
          '<div class="row2"><label>Your name<input name="name" required autocomplete="name"></label><label>Email<input name="email" type="email" required autocomplete="email"></label></div>'
          '<label>Parish or group<input name="group" required></label>'
          '<div class="row2"><label>Type of group<select name="type"><option>Parish</option><option>Men’s or women’s group</option><option>Retreat center</option><option>School</option><option>Bookstore</option><option>Other</option></select></label>'
          '<label>About how many people<input name="size" inputmode="numeric"></label></div>'
          '<label>When<input name="when" placeholder="For example, Lent 2027"></label>'
          '<label>Message<textarea name="message" rows="4"></textarea></label>'
          f'<div><button class="btn" type="submit">Send to Ken</button></div>{note}</form>')
    return (head + f'<input type="hidden" name="subject" value="{T("New message from Ken Younger site","Nuevo mensaje del sitio de Ken Younger")}">'
      f'<div class="row2"><label>{T("Name","Nombre")}<input name="name" required autocomplete="name"></label><label>Email<input name="email" type="email" required autocomplete="email"></label></div>'
      f'<label>{T("Message","Mensaje")}<textarea name="message" rows="6" required></textarea></label>'
      f'<div><button class="btn" type="submit">{T("Send","Enviar")}</button></div>{note}</form>')


def praised(r, items, es=False, href="#praise"):
    names = " ".join(f'<a href="{href}">{n}</a>' for _, n, _ in items)
    return f'<div class="praised"><b>{"Elogiado por" if es else "Praised by"}</b>{names}</div>'


def lent_block(r):
    return f"""<div class="lent">
  <div class="date"><em>Lent 2027 · Ash Wednesday</em>February 10</div>
  <div>
    <h2>Bring <em>The Final Turn</em> to your parish this Lent.</h2>
    <p>A fourteen-station guide sits naturally beside the Stations of the Cross on Lenten Fridays. Bookstores, parishes, and schools can order copies at a discount from the publisher, En Route Books and Media.</p>
    <div class="btns"><a class="btn" href="{r}parishes/">Parish and group orders</a><a class="btn line" href="{ER_INST}">Order from En Route</a></div>
  </div>
</div>"""


BIO_SHORT_ES = ("Ken Younger es veterano de la Fuerza Aérea de los Estados Unidos con discapacidad, maratonista, exmisionero laico de SOLT "
  "y feligrés de la Comunidad Católica Príncipe de la Paz en Houston. Es autor de The Final Turn y de su edición en español, El Giro Final.")


def finish_band(r):
    return f"""<section class="dark finish"><div class="wrap">
  <div class="finish-sign"><strong>FINISH</strong><em>3:34:42</em></div>
  <h2>Run the race. Stay the course. Finish faithfully in Christ.</h2>
  <div class="btns"><a class="btn" href="{AMZ_PB}">Paperback · $14.95</a><a class="btn line" href="{AMZ_K}">Kindle · $9.99</a><a class="btn line" href="{AUDIBLE}">Audible · $14.99</a></div>
</div></section>"""


def meet(r, es=False):
    T = (lambda en, sp: sp if es else en)
    cap = T("Ken with his grandson, Christopher Younger.", "Ken con su nieto, Christopher Younger.")
    link = f'<a class="btn line" href="{r}about/">More about Ken</a>' if not es else ""
    return f"""<div class="wrap author-card">
  <figure class="portrait"><img src="{r}assets/img/ken-younger.jpg" width="2000" height="1564" alt="{cap[:-1]}" loading="lazy"><figcaption>{cap}</figcaption></figure>
  <div><span class="cap">{T('The author','El autor')}</span><h2>{T('Meet Ken Younger','Conozca a Ken Younger')}</h2><p>{BIO_SHORT_ES if es else BIO_SHORT}</p>{link}</div>
</div>"""


def home():
    p = ""; r = depth(p)
    body = f"""
<section class="hero" style="padding-bottom:0"><div class="wrap">
  <div class="hero-grid">
    <div>
      <span class="cap">The new book from Ken Younger</span>
      <h1>The ultimate race cannot be run on human grit alone.</h1>
      <p class="lede"><em>The Final Turn</em> is a fourteen-station spiritual guide for all Christians, Catholic and non-Catholic alike, on self-examination, reconciliation, and preparing for eternity, from a marathoner who has run all 26.2 miles.</p>
      <div class="btns"><a class="btn" href="{AMZ_PB}">Buy the paperback</a><a class="btn line" href="{r}the-final-turn/#course">Inside the book</a></div>
    </div>
    {book3d(r, "the-final-turn-cover.jpg", "The Final Turn by Ken Younger, foreword by Dr. Ronda Chervin")}
  </div>
  {praised(r, PRAISE_EN, href=r + "the-final-turn/#praise")}
</div></section>

<section id="book"><div class="wrap">
  <div class="split" style="align-items:end">
    <div><span class="cap">The book</span><h2>Fourteen stations. Twenty-six point two miles.</h2></div>
    <div class="prose"><p>{DESC_EN[1]}</p><p style="margin:0"><a href="{r}the-final-turn/#course">Run the course, station by station →</a></p></div>
  </div>
  {moves()}
</div></section>

<section class="tint words"><div class="wrap split" style="align-items:center">
  <blockquote class="kw"><p>“We all run our own individual and very personal life marathon.”</p><cite>Ken Younger</cite></blockquote>
  <div class="prose"><span class="cap">In Ken’s words</span><p>“I realized a long time ago that a 26.2-mile marathon, which I actually ran in 1983, had many parallels to my own life. In this guide, I make that comparison and then use Our Lord’s own suffering as a model for all of us. When we open ourselves to Our Lord’s plan for us, He will also provide the joy and peace that we are searching for. The key is to TRUST in Him.”</p><p style="margin:0">At 80, Ken began a new vocation: writing.</p></div>
</div></section>

<section class="tint" id="ken">{meet(r)}</section>

<section id="lent"><div class="wrap">{lent_block(r)}</div></section>

{es_strip(r)}

{finish_band(r)}"""
    page(p, "Ken Younger · The Final Turn", "The Final Turn by Ken Younger: a fourteen-station spiritual guide for all Christians, Catholic and non-Catholic alike, on self-examination, reconciliation, and preparing for eternity.", body, "home", ld=BOOK_LD)


def es_strip(r):
    return f"""<section class="es-strip" lang="es"><div class="wrap">
  <img src="{r}assets/img/el-giro-final-cover.jpg" width="1250" height="2026" alt="" loading="lazy">
  <p><span class="cap">También en español</span><em>El Giro Final</em>, la edición en español, ya está disponible de En Route Books and Media.</p>
  <a class="btn line" href="{r}es/">Sitio en español</a>
</div></section>"""


def book_page():
    p = "the-final-turn"; r = depth(p)
    body = f"""
<section class="book-hero-light"><div class="wrap"><div class="bh-grid">
  <div class="light">{book3d(r, "the-final-turn-cover.jpg", "The Final Turn by Ken Younger")}</div>
  <div>
    <span class="cap">Available now · En Route Books and Media</span>
    <h1>The Final Turn</h1>
    <p class="lede">A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity</p>
    <p>By <a href="{r}about/">Ken Younger</a> · Foreword by Dr. Ronda Chervin</p>
    <ul class="buybox light">
      <li><span class="fmt">Paperback</span><span class="price">$14.95</span><a href="{AMZ_PB}">Amazon</a></li>
      <li><span class="fmt">Kindle</span><span class="price">$9.99</span><a href="{AMZ_K}">Amazon</a></li>
      <li><span class="fmt">Audiobook</span><span class="price">$14.99</span><a href="{AUDIBLE}">Audible</a></li>
    </ul>
    <p style="margin-top:18px;font-size:1rem">Ordering for a parish or group? <a href="{r}parishes/">See group orders →</a></p>
  </div>
</div></div></section>

<section id="course"><div class="wrap">
  <div class="split" style="align-items:end;margin-bottom:clamp(32px,4vw,52px)">
    <div><span class="cap">Inside the book</span><h2>Run the course, station by station.</h2></div>
    <div class="prose"><p>{DESC_EN[0]}</p><p style="margin:0">{DESC_EN[2]}</p></div>
  </div>
  {course()}
</div></section>

<section class="dark" id="praise"><div class="wrap">
  <span class="cap">Praise for The Final Turn</span>
  <h2>Pastors, priests, and a fellow marathoner.</h2>
  {praise_tabs(PRAISE_EN, "pr")}
</div></section>"""
    page(p, "The Final Turn · Ken Younger", "The Final Turn by Ken Younger: a 14-station spiritual guide to self-examination, reconciliation, and preparing for eternity. Paperback, Kindle, and Audible.", body, "book", ld=BOOK_LD)


def giro_page():
    p = "el-giro-final"; r = depth(p)
    ld = {"@context":"https://schema.org","@type":"Book","name":"El Giro Final","author":{"@type":"Person","name":"Ken Younger"},"inLanguage":"es","publisher":{"@type":"Organization","name":"En Route Books and Media"}}
    body = f"""
<section class="book-hero-light"><div class="wrap"><div class="bh-grid">
  <div class="light">{book3d(r, "el-giro-final-cover.jpg", "El Giro Final de Ken Younger")}</div>
  <div>
    <span class="cap">Ya disponible · En Route Books and Media</span>
    <h1>El Giro Final</h1>
    <p class="lede">Guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad</p>
    <p>Por <a href="{r}es/#ken">Ken Younger</a> · Prólogo de Ronda Chervin</p>
    <ul class="buybox light">
      <li><span class="fmt">Tapa blanda</span><span class="price">$14.95</span><a href="{ER_GF}">En Route</a></li>
      <li><span class="fmt">Kindle</span><span class="price">$9.99</span><span class="soon">Próximamente</span></li>
      <li><span class="fmt">Audiolibro</span><span class="price">$14.99</span><span class="soon">Próximamente</span></li>
    </ul>
    <div class="btns" style="margin-top:22px"><a class="btn" href="{ER_GF}">Comprar el libro</a></div>
  </div>
</div></div></section>

<section id="course"><div class="wrap">
  <div class="split" style="align-items:end;margin-bottom:clamp(32px,4vw,52px)">
    <div><span class="cap">Dentro del libro</span><h2>Recorra las estaciones, una por una.</h2></div>
    <div class="prose"><p>{DESC_ES[0]}</p><p style="margin:0">{DESC_ES[2]}</p></div>
  </div>
  {course(True)}
</div></section>

<section class="dark" id="praise"><div class="wrap">
  <span class="cap">Elogios</span>
  <h2>Párrocos, sacerdotes y un compañero maratonista.</h2>
  {praise_tabs(PRAISE_ES, "pe", True)}
</div></section>"""
    page(p, "El Giro Final · Ken Younger", "El Giro Final de Ken Younger: guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad.", body, "book", lang="es", ld=ld)


def es_home():
    p = "es"; r = depth(p)
    body = f"""
<section class="hero es-hero" style="padding-bottom:0"><div class="wrap">
  <div class="hero-grid">
    <div>
      <span class="cap">El nuevo libro de Ken Younger</span>
      <h1>La carrera definitiva no puede correrse solo con la fuerza de voluntad humana.</h1>
      <p class="lede"><em>El Giro Final</em> es una guía espiritual de catorce estaciones para todos los cristianos, católicos y no católicos por igual, sobre el examen de conciencia, la reconciliación y la preparación para la eternidad.</p>
      <div class="btns"><a class="btn" href="{ER_GF}">Comprar el libro</a><a class="btn line" href="{r}el-giro-final/#course">Dentro del libro</a></div>
    </div>
    {book3d(r, "el-giro-final-cover.jpg", "El Giro Final de Ken Younger")}
  </div>
  {praised(r, PRAISE_ES, True, href=r + "el-giro-final/#praise")}
</div></section>

<section id="libro"><div class="wrap">
  <div class="split" style="align-items:end">
    <div><span class="cap">El libro</span><h2>Catorce estaciones. 42,2 kilómetros.</h2></div>
    <div class="prose"><p>{DESC_ES[1]}</p><p style="margin:0"><a href="{r}el-giro-final/#course">Recorra las estaciones una por una →</a></p></div>
  </div>
  {moves(True)}
</div></section>

<section class="lapis"><div class="wrap"><blockquote class="kw on-dark"><p>“Todos corremos nuestro propio maratón, único y profundamente personal.”</p><cite>Ken Younger</cite></blockquote></div></section>

<section class="tint" id="ken"><div class="wrap ken">
  {visual(r, True)}
  <div class="prose"><span class="cap">Sobre el autor</span><h2>Ken Younger</h2><p>{BIO_ES}</p></div>
</div></section>

<section id="parroquias"><div class="wrap lent">
  <div class="date"><em>Cuaresma 2027 · Miércoles de Ceniza</em>10 de febrero</div>
  <div>
    <h2>Para parroquias y grupos</h2>
    <p>Librerías, parroquias y escuelas pueden pedir el libro con descuento a través de la editorial, En Route Books and Media.</p>
    <div class="btns"><a class="btn" href="{ER_INST}">Pedidos para grupos</a></div>
  </div>
</div></section>

<section class="lapis" id="avisame"><div class="wrap es-band">
  {book3d(r, "el-giro-final-cover.jpg", "El Giro Final de Ken Younger", sm=True)}
  <div class="prose">
    <span class="cap">Ya disponible</span>
    <h2><em>El Giro Final</em> ya salió.</h2>
    <p>Pida su ejemplar a través de la editorial, En Route Books and Media. La edición en inglés, <em>The Final Turn</em>, también está disponible en tapa blanda, Kindle y Audible.</p>
    <div class="btns"><a class="btn" href="{ER_GF}">Comprar El Giro Final</a><a class="btn line" href="{r}the-final-turn/">The Final Turn</a></div>
  </div>
</div></section>

<section id="contacto"><div class="wrap split">
  <div><span class="cap">Contacto</span><h2>Escríbale a Ken.</h2><p class="prose">Preguntas sobre el libro, unas palabras después de leerlo, o una solicitud para su parroquia o grupo.</p></div>
  {form("contact", True)}
</div></section>"""
    page(p, "Ken Younger · El Giro Final", "El Giro Final de Ken Younger: una guía espiritual de catorce estaciones para todos los cristianos, católicos y no católicos por igual.", body, "home", lang="es")


def about():
    p = "about"; r = depth(p)
    ld = {"@context":"https://schema.org","@type":"Person","name":"Ken Younger","description":BIO_SHORT}
    body = f"""
<section><div class="wrap ken">
  {visual(r)}
  <div class="prose">
    <span class="cap">About Ken</span>
    <h1>Ken Younger</h1>
    <p>{BIO_EN}</p>
    <div class="btns"><a class="btn" href="{r}contact/">Write to Ken</a><a class="btn line" href="#race">Ken’s race</a></div>
  </div>
</div></section>
{race_section(r)}
<section id="life-runners"><div class="wrap lent">
  <div class="lr-mark"><em>A team Ken supports</em><a href="https://www.liferunners.org/"><img src="{r}assets/img/life-runners-logo.png" width="650" height="381" alt="LIFE Runners"></a><span>Remember the Unborn</span></div>
  <div>
    <h2>Running for life with LIFE Runners</h2>
    <p>Ken supports LIFE Runners, a pro-life running team whose members wear the “REMEMBER The Unborn” jersey as a public witness for life.</p>
    <div class="btns"><a class="btn" href="https://www.liferunners.org/donate/">Give to LIFE Runners</a><a class="btn line" href="https://www.liferunners.org/">Visit LIFE Runners</a></div>
  </div>
</div></section>"""
    page(p, "About Ken Younger", "Ken Younger is a disabled U.S. Air Force veteran, marathoner, former SOLT Lay Missionary, and author of The Final Turn.", body, "about", ld=ld)


def parishes():
    p = "parishes"; r = depth(p)
    uses = [("Lenten Fridays","Read a station before praying the Stations of the Cross together."),
            ("Men’s and women’s groups","Read it over several weeks and talk through what each station stirs up."),
            ("Confession and retreats","Give it to those preparing for confession or making a retreat."),
            ("Runners and veterans","Share it with the runners, veterans, and athletes in your parish.")]
    uses_html = "".join(f'<li><span class="rn">{RN[i]}</span><div><b>{h}</b>{t}</div></li>' for i, (h, t) in enumerate(uses))
    body = f"""
<section class="page-head"><div class="wrap split" style="align-items:end">
  <div><span class="cap">Parishes &amp; groups</span><h1>For parishes, retreats, and small groups.</h1></div>
  <div class="prose"><p class="lede" style="margin:0">Lent begins Ash Wednesday, February 10, 2027. Bookstores, parishes, and schools can order <em>The Final Turn</em> at a discount from the publisher.</p><div class="btns"><a class="btn" href="{ER_INST}">Order from En Route</a><a class="btn line" href="#inquiry">Send Ken a note</a></div></div>
</div></section>

<section class="tint"><div class="wrap split">
  <div><span class="cap">Ideas for your group</span><h2>Four ways to use the book together</h2></div>
  <ul class="uses">{uses_html}</ul>
</div></section>

<section id="inquiry"><div class="wrap split">
  <div><span class="cap">Tell Ken about your group</span><h2>Questions, or a group reading the book?</h2><p class="prose">Use the form, and Ken will see your note.</p></div>
  {form("group")}
</div></section>"""
    page(p, "Parishes & Groups · The Final Turn", "Order The Final Turn for your parish, retreat, or small group, and get in touch with author Ken Younger.", body, "par")


def media():
    p = "media"; r = depth(p)
    facts = [("Title","The Final Turn: A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity"),("Author","Ken Younger"),
             ("Foreword","Dr. Ronda Chervin"),("Publisher","En Route Books and Media"),
             ("Formats","Paperback $14.95 · Kindle $9.99 · Audible audiobook $14.99"),
             ("Spanish edition",f'<em>El Giro Final</em>, now available from <a href="{ER_GF}">En Route</a>'),("Where to buy",f'<a href="{AMZ_PB}">Amazon</a> · <a href="{AUDIBLE}">Audible</a> · <a href="{ER_INST}">En Route (group orders)</a>')]
    rows = "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in facts)
    body = f"""
<section class="page-head"><div class="wrap">
  <span class="cap">Media kit</span>
  <h1>For interviews, bulletins, and event programs.</h1>
  <p class="lede">Bios, book details, and images, ready to use.</p>
</div></section>

<section style="padding-top:0"><div class="wrap split">
  <div>
    <div class="biobox"><span class="cap">Short bio</span><button class="copy" type="button">Copy</button><p class="bio-text" style="margin:0">{BIO_SHORT}</p></div>
    <div class="biobox"><span class="cap">Full bio</span><button class="copy" type="button">Copy</button><p class="bio-text" style="margin:0">{BIO_EN}</p></div>
  </div>
  <div><span class="cap">Book facts</span><table class="facts">{rows}</table></div>
</div></section>

<section class="tint"><div class="wrap">
  <span class="cap">Images</span><h2>Covers and photo</h2>
  <div class="downloads">
    <a href="{r}assets/img/the-final-turn-cover.jpg" download><figure><img src="{r}assets/img/the-final-turn-cover.jpg" width="1250" height="2026" alt="The Final Turn cover" loading="lazy"><figcaption>The Final Turn cover</figcaption></figure></a>
    <a href="{r}assets/img/el-giro-final-cover.jpg" download><figure><img src="{r}assets/img/el-giro-final-cover.jpg" width="1250" height="2026" alt="El Giro Final cover" loading="lazy"><figcaption>El Giro Final cover</figcaption></figure></a>
    <a href="{r}assets/img/ken-younger.jpg" download><figure><img src="{r}assets/img/ken-younger.jpg" width="2000" height="1564" alt="Ken Younger with his grandson" loading="lazy"><figcaption>Author photo</figcaption></figure></a>
  </div>
</div></section>

<section class="dark finish"><div class="wrap">
  <h2>Interview or event request?</h2>
  <div class="btns"><a class="btn" href="{r}contact/">Contact Ken</a></div>
</div></section>"""
    page(p, "Media Kit · Ken Younger", "Media kit for Ken Younger, author of The Final Turn: bios, book facts, and cover images.", body, "media")


def media_es():
    p = "es/medios"; r = depth(p)
    facts = [("Título","El Giro Final: Guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad"),("Autor","Ken Younger"),
             ("Prólogo","Dra. Ronda Chervin"),("Editorial","En Route Books and Media"),("Formato","Tapa blanda $14.95"),
             ("Edición en inglés",f'<em>The Final Turn</em>, en <a href="{AMZ_PB}">Amazon</a>, <a href="{AMZ_K}">Kindle</a> y <a href="{AUDIBLE}">Audible</a>'),
             ("Dónde comprar",f'<a href="{ER_GF}">En Route Books and Media</a> · <a href="{ER_INST}">Pedidos para grupos</a>')]
    rows = "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in facts)
    body = f"""
<section class="page-head"><div class="wrap">
  <span class="cap">Medios</span>
  <h1>Para entrevistas, boletines y programas.</h1>
  <p class="lede">Biografías, datos del libro e imágenes, listos para usar.</p>
</div></section>

<section style="padding-top:0"><div class="wrap split">
  <div>
    <div class="biobox"><span class="cap">Biografía breve</span><button class="copy" type="button">Copiar</button><p class="bio-text" style="margin:0">{BIO_SHORT_ES}</p></div>
    <div class="biobox"><span class="cap">Biografía completa</span><button class="copy" type="button">Copiar</button><p class="bio-text" style="margin:0">{BIO_ES}</p></div>
  </div>
  <div><span class="cap">Datos del libro</span><table class="facts">{rows}</table></div>
</div></section>

<section class="tint"><div class="wrap">
  <span class="cap">Imágenes</span><h2>Portadas y foto</h2>
  <div class="downloads">
    <a href="{r}assets/img/el-giro-final-cover.jpg" download><figure><img src="{r}assets/img/el-giro-final-cover.jpg" width="1250" height="2026" alt="Portada de El Giro Final" loading="lazy"><figcaption>Portada de El Giro Final</figcaption></figure></a>
    <a href="{r}assets/img/the-final-turn-cover.jpg" download><figure><img src="{r}assets/img/the-final-turn-cover.jpg" width="1250" height="2026" alt="Portada de The Final Turn" loading="lazy"><figcaption>Portada de The Final Turn</figcaption></figure></a>
    <a href="{r}assets/img/ken-younger.jpg" download><figure><img src="{r}assets/img/ken-younger.jpg" width="2000" height="1564" alt="Ken Younger con su nieto" loading="lazy"><figcaption>Foto del autor</figcaption></figure></a>
  </div>
</div></section>

<section class="dark finish"><div class="wrap">
  <h2>¿Solicitud de entrevista o evento?</h2>
  <div class="btns"><a class="btn" href="{r}es/#contacto">Escribir a Ken</a></div>
</div></section>"""
    page(p, "Medios · Ken Younger", "Kit de medios de Ken Younger, autor de El Giro Final: biografías, datos del libro e imágenes.", body, "media", lang="es")


def contact():
    p = "contact"; r = depth(p)
    body = f"""
<section class="page-head"><div class="wrap">
  <span class="cap">Contact</span>
  <h1>Write to Ken.</h1>
  <p class="lede">Questions about the book, a note after reading it, or a request for your parish or group.</p>
</div></section>
<section style="padding-top:0"><div class="wrap split">
  {form("contact")}
  <div>
    <div class="aside"><h3>Ordering for a group?</h3><p>Parishes, schools, and bookstores can order at a discount from the publisher.</p><a href="{r}parishes/">Parishes &amp; groups →</a></div>
    <div class="aside"><h3>Media and interviews</h3><p>Bios, book facts, and cover images.</p><a href="{r}media/">Media kit →</a></div>
  </div>
</div></section>"""
    page(p, "Contact · Ken Younger", "Contact Ken Younger, author of The Final Turn.", body, "contact")


if __name__ == "__main__":
    home(); book_page(); giro_page(); es_home(); about(); parishes(); media(); media_es(); contact()
    print("built")
