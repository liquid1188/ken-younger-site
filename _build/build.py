"""Builds the Ken Younger site into the repo root. Run: python3 _build/build.py"""
import json, os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
AMZ_PB = "https://www.amazon.com/dp/B0HRP6V81Q"
AMZ_K = "https://www.amazon.com/dp/B0HRLRP585"
AUDIBLE = "https://www.audible.com/pd/B0HRMBGGXY"
ER_GF = "https://enroutebooksandmedia.com/books/elgirofinal/"
ER_INST = "https://enroutebooksandmedia.com/institutions/"
KEY = "KEN_WEB3FORMS_KEY"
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
  "Fr. Nicholas Divine", "Director of Ministry, Holy Name Passionist Retreat Center, Houston"),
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
  "P. Nicholas Divine", "Director de ministerio, Centro de Retiros Pasionista del Santo Nombre, Houston"),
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
  "with a Spanish edition, El Giro Final, coming soon.")
DESC_EN = ["<em>The Final Turn</em> is a practical, 14-station spiritual playbook designed to help lay Catholics navigate self-examination, reconciliation, and preparation for eternity.",
  "Having run a 26.2-mile marathon, Ken Younger draws a powerful, lived connection between the grueling physical toll of the “Stations of the Course” and the spiritual suffering endured in the Stations of the Cross.",
  "This guide meets you in the gritty reality of the course, offering a guiding light for weary runners to navigate their final miles and move forward on a more straightforward path toward eternity."]
DESC_ES = ["<em>El Giro Final</em> es una guía espiritual práctica de catorce estaciones, concebida para ayudar a los católicos laicos en el examen de conciencia, la reconciliación y la preparación para la eternidad.",
  "Tras haber corrido un maratón de 42,2 kilómetros, Ken Younger establece, desde su propia experiencia, una profunda conexión entre el extenuante esfuerzo físico de las «estaciones del recorrido» y el sufrimiento espiritual vivido en las estaciones del Vía Crucis.",
  "Esta guía acompaña al lector en la dura realidad del camino, ofreciendo una luz orientadora a los corredores fatigados para afrontar sus últimos kilómetros y avanzar por un sendero más recto hacia la eternidad."]

BOOK_LD = {"@context":"https://schema.org","@type":"Book",
  "name":"The Final Turn: A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity",
  "author":{"@type":"Person","name":"Ken Younger"},"publisher":{"@type":"Organization","name":"En Route Books and Media"},
  "inLanguage":"en","workExample":[
   {"@type":"Book","bookFormat":"https://schema.org/Paperback","offers":{"@type":"Offer","price":"14.95","priceCurrency":"USD","url":AMZ_PB}},
   {"@type":"Book","bookFormat":"https://schema.org/EBook","offers":{"@type":"Offer","price":"9.99","priceCurrency":"USD","url":AMZ_K}},
   {"@type":"Book","bookFormat":"https://schema.org/AudiobookFormat","offers":{"@type":"Offer","price":"14.99","priceCurrency":"USD","url":AUDIBLE}}]}


def depth(path):
    return "../" * (len(path.split("/")) if path else 0)


def page(path, title, desc, body, current, lang="en", ld=None):
    r = depth(path); es = lang == "es"
    def a(href, label, key, cls=""):
        cur = ' aria-current="page"' if key == current else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{href if href.startswith("http") else r + href}"{cur}{c}>{label}</a>'
    if es:
        links = [a("el-giro-final/","El libro","book"),a("es/#ken","Sobre Ken","about"),a("es/#parroquias","Parroquias","par"),a("es/#contacto","Contacto","contact"),a("","English","en","lang")]
        cta = a("es/#avisame","Avísenme","x","buy")
    else:
        links = [a("the-final-turn/","The Book","book"),a("about/","About Ken","about"),a("parishes/","Parishes &amp; Groups","par"),a("media/","Media","media"),a("contact/","Contact","contact"),a("es/","Español","es","lang")]
        cta = a(AMZ_PB,"Buy the book","x","buy")
    ldtag = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    doc = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{r}assets/img/{'el-giro-final' if es else 'the-final-turn'}-cover.jpg">
<link rel="preload" href="{r}assets/fonts/cormorant-garamond-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css?v=5">
<script>try{{if(localStorage.getItem('desktopView')==='1'){{document.documentElement.classList.add('desktop-view');document.querySelector('meta[name=viewport]').setAttribute('content','width=1280')}}}}catch(e){{}}</script>
{ldtag}
</head>
<body>
<a class="skip" href="#main">{'Saltar al contenido' if es else 'Skip to content'}</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{r}{'es/' if es else ''}">Ken Younger<small>{'Autor de El Giro Final' if es else 'Author of The Final Turn'}</small></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">{'Menú' if es else 'Menu'}</button>
<nav class="nav" id="nav">{''.join(links)}{cta}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap">
<div class="cols">
<div><a class="brand" href="{r}{'es/' if es else ''}">Ken Younger</a><p style="margin-top:14px;max-width:28em">{'Autor de <em>El Giro Final</em> y <em>The Final Turn</em>, publicados por En Route Books and Media.' if es else 'Author of <em>The Final Turn</em> and <em>El Giro Final</em>, published by En Route Books and Media.'}</p></div>
<nav class="fnav" aria-label="Footer">{''.join(links)}</nav>
</div>
<div class="small">
<span>© 2026 Ken Younger</span>
<button class="desk-toggle" type="button">{'Ver versión de escritorio' if es else 'View desktop version'}</button>
<span>{'Sitio por' if es else 'Site by'} <a href="https://lickitysplitweb.com">Lickity Split Web Design</a></span>
</div>
</div></footer>
<script src="{r}assets/site.js?v=3" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)


def book3d(r, img, alt, sm=False):
    return (f'<div class="bookcol"><div class="book3d"><div class="book{" sm" if sm else ""}"><div class="back"></div><div class="pages"></div>'
            f'<img class="front" src="{r}assets/img/{img}" width="625" height="1000" alt="{alt}"></div></div><div class="floor"></div></div>')


def course(es=False):
    names = STATIONS_ES if es else STATIONS_EN
    T = (lambda en, sp: sp if es else en)
    items = "".join(f"<li>{RN[i]}. {n}</li>" for i, n in enumerate(names))
    return f"""<div class="map">
  <script type="application/json">{json.dumps(names, ensure_ascii=False)}</script>
  <div class="map-svg"><noscript><ol>{items}</ol></noscript></div>
  <div class="station-card" aria-live="polite">
    <div class="rn">I</div>
    <div><span class="of">{T('Station 1 of 14','Estación 1 de 14')}</span><h3>{names[0]}</h3></div>
    <div class="ctl"><button class="prev" type="button" aria-label="{T('Previous station','Estación anterior')}">←</button><button class="next" type="button" aria-label="{T('Next station','Estación siguiente')}">→</button><button class="run" type="button">{T('Run the course','Recorrer')}</button></div>
  </div>
</div>
<p class="map-note">{T('The fourteen Stations of the Cross, the prayer at the heart of Ken’s guide, set along a marathon course. Tap a station, or run the whole course.','Las catorce estaciones del Vía Crucis, la oración en el centro de la guía de Ken, a lo largo de un recorrido de maratón. Toque una estación o recorra todo el camino.')}</p>"""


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
    <dt>{T('Ministry','Ministerio')}</dt><dd>{T('Hospital and family outreach','Pastoral en hospitales y con familias')}</dd>
  </dl>
</div>"""


def visual(r, es=False):
    cap = "Ken con su nieto, Christopher Younger." if es else "Ken with his grandson, Christopher Younger."
    return (f'<div class="ken-visual"><figure class="portrait"><img src="{r}assets/img/ken-younger.jpg" width="1367" height="1068" alt="{cap[:-1]}" loading="lazy">'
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


def praised(r, items, es=False):
    names = " ".join(f'<a href="#praise">{n}</a>' for _, n, _ in items)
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


def home():
    p = ""; r = depth(p)
    body = f"""
<section class="hero" style="padding-bottom:0"><div class="wrap">
  <div class="hero-grid">
    <div>
      <span class="cap">The new book from Ken Younger</span>
      <h1>The ultimate race cannot be run on human grit alone.</h1>
      <p class="lede"><em>The Final Turn</em> is a fourteen-station spiritual guide for lay Catholics on self-examination, reconciliation, and preparing for eternity, from a marathoner who has run all 26.2 miles.</p>
      <div class="btns"><a class="btn" href="{AMZ_PB}">Buy the paperback</a><a class="btn line" href="#course">Walk the course</a></div>
      <div class="meta"><span>Paperback $14.95</span><span>Kindle $9.99</span><span>Audible $14.99</span></div>
    </div>
    {book3d(r, "the-final-turn-cover.jpg", "The Final Turn by Ken Younger, foreword by Dr. Ronda Chervin")}
  </div>
  {praised(r, PRAISE_EN)}
</div></section>

<section id="course"><div class="wrap">
  <div class="split" style="align-items:end;margin-bottom:clamp(32px,4vw,52px)">
    <div><span class="cap">Inside the book</span><h2>Fourteen stations. Twenty-six point two miles.</h2></div>
    <div class="prose"><p>{DESC_EN[1]}</p><p style="margin:0">With a foreword by Dr. Ronda Chervin.</p></div>
  </div>
  {course()}
  {moves()}
</div></section>

<section class="dark" id="praise"><div class="wrap">
  <span class="cap">Praise for The Final Turn</span>
  <h2>Pastors, priests, and a fellow marathoner.</h2>
  {praise_tabs(PRAISE_EN, "pr")}
</div></section>

<section id="ken"><div class="wrap ken">
  {visual(r)}
  <div class="prose">
    <span class="cap">About the author</span>
    <h2>Not written from a pedestal.</h2>
    <p>{BIO_EN}</p>
    <div class="btns"><a class="btn line" href="{r}about/">More about Ken</a></div>
  </div>
</div></section>

<section class="tint" id="lent"><div class="wrap">{lent_block(r)}</div></section>

<section class="lapis" lang="es"><div class="wrap es-band">
  {book3d(r, "el-giro-final-cover.jpg", "El Giro Final de Ken Younger", sm=True)}
  <div class="prose">
    <span class="cap">En español · Próximamente</span>
    <h2>El Giro Final</h2>
    <p>Guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad. La edición en español llegará pronto de En Route Books and Media.</p>
    {form("notify", True)}
    <p style="margin-top:18px"><a href="{r}es/">Visite el sitio en español →</a></p>
  </div>
</div></section>

<section class="dark finish"><div class="wrap">
  <div class="finish-sign"><strong>FINISH</strong><em>3:34:42</em></div>
  <h2>Get your copy of <em>The Final Turn</em>.</h2>
  <div class="btns"><a class="btn" href="{AMZ_PB}">Paperback · $14.95</a><a class="btn line" href="{AMZ_K}">Kindle · $9.99</a><a class="btn line" href="{AUDIBLE}">Audible · $14.99</a></div>
</div></section>"""
    page(p, "Ken Younger · The Final Turn", "The Final Turn by Ken Younger: a fourteen-station spiritual guide for lay Catholics on self-examination, reconciliation, and preparing for eternity.", body, "home", ld=BOOK_LD)


def book_page():
    p = "the-final-turn"; r = depth(p)
    faq = [("What formats is the book available in?", f'Paperback ($14.95) and Kindle ($9.99) on <a href="{AMZ_PB}">Amazon</a>, and an audiobook ($14.99) on <a href="{AUDIBLE}">Audible</a>.'),
           ("Who wrote the foreword?", "Dr. Ronda Chervin."),
           ("Can my parish or group order copies?", f'Yes. Bookstores, parishes, and schools can <a href="{ER_INST}">order at a discount from En Route Books and Media</a>. See <a href="{r}parishes/">Parishes &amp; Groups</a> to get in touch with Ken.'),
           ("Is there a Spanish edition?", f'Yes. <a href="{r}el-giro-final/"><em>El Giro Final</em></a> is coming soon from En Route Books and Media.'),
           ("Who publishes the book?", "En Route Books and Media.")]
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    body = f"""
<section class="hero"><div class="wrap"><div class="hero-grid">
  <div>
    <span class="cap">Available now · En Route Books and Media</span>
    <h1>The Final Turn</h1>
    <p class="lede">A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity</p>
    <p>By Ken Younger · Foreword by Dr. Ronda Chervin</p>
    <ul class="buybox">
      <li><span class="fmt">Paperback</span><span class="price">$14.95</span><a href="{AMZ_PB}">Amazon</a></li>
      <li><span class="fmt">Kindle</span><span class="price">$9.99</span><a href="{AMZ_K}">Amazon</a></li>
      <li><span class="fmt">Audiobook</span><span class="price">$14.99</span><a href="{AUDIBLE}">Audible</a></li>
    </ul>
    <p style="margin-top:18px;font-size:1rem">Ordering for a parish or group? <a href="{r}parishes/">See group orders →</a></p>
  </div>
  {book3d(r, "the-final-turn-cover.jpg", "The Final Turn by Ken Younger")}
</div></div></section>

<section><div class="wrap split">
  <div><span class="cap">About the book</span><h2>The ultimate race cannot be run on human grit alone.</h2></div>
  <div class="prose">{''.join(f'<p>{d}</p>' for d in DESC_EN)}</div>
</div></section>

<section class="tint" id="course"><div class="wrap">
  <span class="cap">The course</span><h2 style="margin-bottom:clamp(28px,4vw,44px)">Fourteen stations, start to finish.</h2>
  {course()}
  {moves()}
</div></section>

<section id="praise"><div class="wrap">
  <span class="cap">Praise</span><h2>What pastors and readers are saying</h2>
  {praise_grid(PRAISE_EN)}
</div></section>

<section class="tint"><div class="wrap split">
  <div><span class="cap">Questions</span><h2>About the book</h2></div>
  <div class="faq">{faq_html}</div>
</div></section>

<section class="lapis"><div class="wrap split" style="align-items:center">
  <div><span class="cap">About the author</span><h2>Ken Younger</h2><p>{BIO_SHORT}</p><div class="btns"><a class="btn line" href="{r}about/">Read Ken’s story</a></div></div>
  {book3d(r, "el-giro-final-cover.jpg", "El Giro Final de Ken Younger", sm=True)}
</div></section>"""
    page(p, "The Final Turn · Ken Younger", "The Final Turn by Ken Younger: a 14-station spiritual guide to self-examination, reconciliation, and preparing for eternity. Paperback, Kindle, and Audible.", body, "book", ld=BOOK_LD)


def giro_page():
    p = "el-giro-final"; r = depth(p)
    ld = {"@context":"https://schema.org","@type":"Book","name":"El Giro Final","author":{"@type":"Person","name":"Ken Younger"},"inLanguage":"es","publisher":{"@type":"Organization","name":"En Route Books and Media"}}
    body = f"""
<section class="hero es-hero"><div class="wrap"><div class="hero-grid">
  <div>
    <span class="cap">Próximamente · En Route Books and Media</span>
    <h1>El Giro Final</h1>
    <p class="lede">Guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad</p>
    <p>Por Ken Younger · Prólogo de Ronda Chervin</p>
    <ul class="buybox">
      <li><span class="fmt">Tapa blanda</span><span class="price">$14.95</span><span class="soon">Próximamente</span></li>
      <li><span class="fmt">Kindle</span><span class="price">$9.99</span><span class="soon">Próximamente</span></li>
      <li><span class="fmt">Audiolibro</span><span class="price">$14.99</span><span class="soon">Próximamente</span></li>
    </ul>
    <p style="margin:22px 0 0">Déjenos su correo y le avisaremos cuando salga.</p>
    {form("notify", True)}
  </div>
  {book3d(r, "el-giro-final-cover.jpg", "El Giro Final de Ken Younger")}
</div></div></section>

<section><div class="wrap split">
  <div><span class="cap">Sobre el libro</span><h2>La carrera definitiva no puede correrse solo con la fuerza de voluntad humana.</h2></div>
  <div class="prose">{''.join(f'<p>{d}</p>' for d in DESC_ES)}</div>
</div></section>

<section class="tint"><div class="wrap">
  <span class="cap">El recorrido</span><h2 style="margin-bottom:clamp(28px,4vw,44px)">Catorce estaciones, de la salida a la meta.</h2>
  {course(True)}
  {moves(True)}
</div></section>

<section id="praise"><div class="wrap">
  <span class="cap">Elogios</span><h2>Lo que dicen sacerdotes y lectores</h2>
  {praise_grid(PRAISE_ES)}
</div></section>

<section class="lapis"><div class="wrap split" style="align-items:center">
  <div><span class="cap">Sobre el autor</span><h2>Ken Younger</h2><p>{BIO_ES}</p></div>
  {book3d(r, "the-final-turn-cover.jpg", "The Final Turn de Ken Younger", sm=True)}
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
      <p class="lede"><em>El Giro Final</em> es una guía espiritual de catorce estaciones para los católicos laicos sobre el examen de conciencia, la reconciliación y la preparación para la eternidad.</p>
      <div class="btns"><a class="btn" href="#avisame">Avísenme cuando salga</a><a class="btn line" href="#recorrido">Recorrer las estaciones</a></div>
      <div class="meta"><span>Próximamente</span><span>Tapa blanda, Kindle y audiolibro</span><span>Prólogo de Ronda Chervin</span></div>
    </div>
    {book3d(r, "el-giro-final-cover.jpg", "El Giro Final de Ken Younger")}
  </div>
  {praised(r, PRAISE_ES, True)}
</div></section>

<section id="recorrido"><div class="wrap">
  <div class="split" style="align-items:end;margin-bottom:clamp(32px,4vw,52px)">
    <div><span class="cap">Dentro del libro</span><h2>Catorce estaciones. 42,2 kilómetros.</h2></div>
    <div class="prose"><p>{DESC_ES[1]}</p></div>
  </div>
  {course(True)}
  {moves(True)}
</div></section>

<section class="dark" id="praise"><div class="wrap">
  <span class="cap">Elogios</span>
  <h2>Párrocos, sacerdotes y un compañero maratonista.</h2>
  {praise_tabs(PRAISE_ES, "pe", True)}
</div></section>

<section id="ken"><div class="wrap ken">
  {visual(r, True)}
  <div class="prose">
    <span class="cap">Sobre el autor</span>
    <h2>No escrito desde un pedestal.</h2>
    <p>{BIO_ES}</p>
  </div>
</div></section>

<section class="tint" id="parroquias"><div class="wrap lent">
  <div class="date"><em>Cuaresma 2027 · Miércoles de Ceniza</em>10 de febrero</div>
  <div>
    <h2>Para parroquias y grupos</h2>
    <p>Librerías, parroquias y escuelas pueden pedir el libro con descuento a través de la editorial, En Route Books and Media.</p>
    <div class="btns"><a class="btn" href="{ER_INST}">Pedidos para grupos</a></div>
  </div>
</div></section>

<section class="lapis" id="avisame"><div class="wrap es-band">
  {book3d(r, "the-final-turn-cover.jpg", "The Final Turn de Ken Younger", sm=True)}
  <div class="prose">
    <span class="cap">Próximamente</span>
    <h2>Le avisaremos cuando salga.</h2>
    <p>Déjenos su correo electrónico. Mientras tanto, la edición en inglés, <em>The Final Turn</em>, ya está disponible en tapa blanda, Kindle y Audible.</p>
    {form("notify", True)}
    <p style="margin-top:18px"><a href="{r}the-final-turn/">Ver la edición en inglés →</a></p>
  </div>
</div></section>

<section id="contacto"><div class="wrap split">
  <div><span class="cap">Contacto</span><h2>Escríbale a Ken.</h2><p class="prose">Preguntas sobre el libro, unas palabras después de leerlo, o una solicitud para su parroquia o grupo.</p></div>
  {form("contact", True)}
</div></section>"""
    page(p, "Ken Younger · El Giro Final", "El Giro Final de Ken Younger: una guía espiritual de catorce estaciones para los católicos laicos.", body, "home", lang="es")


def about():
    p = "about"; r = depth(p)
    ld = {"@context":"https://schema.org","@type":"Person","name":"Ken Younger","description":BIO_SHORT}
    body = f"""
<section><div class="wrap ken">
  {visual(r)}
  <div class="prose">
    <span class="cap">About Ken</span>
    <h1>Not written from a pedestal.</h1>
    <p class="lede" style="margin-bottom:1.2em">A marathoner, an Air Force veteran, and a Catholic layman who writes about the race toward home.</p>
    <p>{BIO_EN}</p>
  </div>
</div></section>

<section class="tint"><div class="wrap">
  <span class="cap">Books</span><h2 style="margin-bottom:clamp(28px,4vw,48px)">Ken’s books</h2>
  <div class="split">
    <div class="es-band light">{book3d(r, "the-final-turn-cover.jpg", "The Final Turn", sm=True)}<div><span class="cap">Available now</span><h3><a href="{r}the-final-turn/" style="color:inherit;text-decoration:none">The Final Turn</a></h3><p>A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity.</p><a class="btn" href="{r}the-final-turn/">See the book</a></div></div>
    <div class="es-band light" lang="es">{book3d(r, "el-giro-final-cover.jpg", "El Giro Final", sm=True)}<div><span class="cap">Próximamente</span><h3><a href="{r}el-giro-final/" style="color:inherit;text-decoration:none">El Giro Final</a></h3><p>La edición en español, con prólogo de Ronda Chervin.</p><a class="btn line" href="{r}el-giro-final/">Ver el libro</a></div></div>
  </div>
</div></section>

<section class="dark finish"><div class="wrap">
  <h2>Have a question for Ken, or a group that should read the book?</h2>
  <div class="btns"><a class="btn" href="{r}contact/">Write to Ken</a><a class="btn line" href="{r}parishes/">Parishes &amp; groups</a></div>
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
<section class="page-head"><div class="wrap">
  <span class="cap">Parishes &amp; groups</span>
  <h1>For parishes, retreats, and small groups.</h1>
  <p class="lede">A fourteen-station guide fits the rhythm of parish life, from Lenten Fridays to small groups and retreat weekends.</p>
</div></section>

<section class="tint"><div class="wrap">{lent_block(r).replace(f'<a class="btn" href="{r}parishes/">Parish and group orders</a>', '<a class="btn" href="#inquiry">Send Ken a note</a>')}</div></section>

<section><div class="wrap split">
  <div><span class="cap">Ideas for your group</span><h2>Four ways to use the book together</h2><p class="prose">Suggestions for parish staff and group leaders.</p></div>
  <ul class="uses">{uses_html}</ul>
</div></section>

<section class="tint" id="inquiry"><div class="wrap split">
  <div>
    <span class="cap">Order copies</span>
    <h2>Discounted copies come from the publisher.</h2>
    <p class="prose">Bookstores, parishes, and schools can order <em>The Final Turn</em> at a discount through En Route Books and Media. To tell Ken about your group, or ask him a question, use the form.</p>
    <div class="btns"><a class="btn line" href="{ER_INST}">Order from En Route</a></div>
  </div>
  {form("group")}
</div></section>"""
    page(p, "Parishes & Groups · The Final Turn", "Order The Final Turn for your parish, retreat, or small group, and get in touch with author Ken Younger.", body, "par")


def media():
    p = "media"; r = depth(p)
    facts = [("Title","The Final Turn: A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity"),("Author","Ken Younger"),
             ("Foreword","Dr. Ronda Chervin"),("Publisher","En Route Books and Media"),
             ("Formats","Paperback $14.95 · Kindle $9.99 · Audible audiobook $14.99"),
             ("Spanish edition","<em>El Giro Final</em>, coming soon"),("Where to buy",f'<a href="{AMZ_PB}">Amazon</a> · <a href="{AUDIBLE}">Audible</a> · <a href="{ER_INST}">En Route (group orders)</a>')]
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
    <a href="{r}assets/img/the-final-turn-cover.jpg" download><figure><img src="{r}assets/img/the-final-turn-cover.jpg" width="625" height="1000" alt="The Final Turn cover" loading="lazy"><figcaption>The Final Turn cover</figcaption></figure></a>
    <a href="{r}assets/img/el-giro-final-cover.jpg" download><figure><img src="{r}assets/img/el-giro-final-cover.jpg" width="625" height="1000" alt="El Giro Final cover" loading="lazy"><figcaption>El Giro Final cover</figcaption></figure></a>
    <a href="{r}assets/img/ken-younger.jpg" download><figure><img src="{r}assets/img/ken-younger.jpg" width="1367" height="1068" alt="Ken Younger with his grandson" loading="lazy"><figcaption>Author photo</figcaption></figure></a>
  </div>
</div></section>

<section class="dark finish"><div class="wrap">
  <h2>Interview or event request?</h2>
  <div class="btns"><a class="btn" href="{r}contact/">Contact Ken</a></div>
</div></section>"""
    page(p, "Media Kit · Ken Younger", "Media kit for Ken Younger, author of The Final Turn: bios, book facts, and cover images.", body, "media")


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
    home(); book_page(); giro_page(); es_home(); about(); parishes(); media(); contact()
    print("built")
