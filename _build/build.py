"""Builds the Ken Younger prototype into ../site. Run: python3 build.py"""
import json, os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

AMZ_PB = "https://www.amazon.com/dp/B0HRP6V81Q"
AMZ_K = "https://www.amazon.com/dp/B0HRLRP585"
AUDIBLE = "https://www.audible.com/pd/B0HRMBGGXY"
ER_FT = "https://enroutebooksandmedia.com/books/thefinalturn/"
ER_GF = "https://enroutebooksandmedia.com/books/elgirofinal/"
ER_INST = "https://enroutebooksandmedia.com/institutions/"

PRAISE_EN = [
    ("In <em>The Final Turn</em>, Ken Younger offers a compelling and deeply personal invitation to take an honest look at our lives, encounter the transforming mercy of God, and prepare our hearts for eternity. With candor, hope, and powerful spiritual insight, he reminds us that every stumble can become an opportunity for grace, and every day is another chance to turn more fully toward Jesus.",
     "Fr. Tom Ponzini", "Pastor, Prince of Peace Catholic Community, Houston, Texas"),
    ("As a fellow marathoner and military veteran, I appreciate how Ken brings together natural and supernatural battle experiences for encouraging us to keep our eyes fixed on the Heavenly race set before us, All In Christ!",
     "Dr. Pat Castle", "LIFE Runners founder, Air Force retired"),
    ("Ken Younger brings a marathon runner’s endurance and a penitent’s honesty to <em>The Final Turn</em>. Through his own story, he invites us to find Christ’s mercy in confession and draw strength from the Eucharist when the miles of the Christian life grow long.",
     "Fr. Ebin Christopher Harris, MSFS", "Ed.D. in Educational Leadership, University of St. Thomas"),
    ("Ken Younger’s book about transformation in the Journey synch’s well with the Catholic Church’s teaching. We are all on a pilgrimage rife with meaning. Ken brings this out in practical terms and relates our everyday journey to running a race. God is in the race and at work molding us and shaping us through our life experiences. Thank you Ken for reminding us that we are Victors in life through God’s grace!",
     "Fr. Cedric Pisegna, C.P.", "Passionist Priest and Media Evangelizer"),
    ("After coming home from the Holy Mass, take some time to accept Ken Younger’s invitation in <em>The Final Turn</em> to take a rare quiet look in the mirror of self-examination which makes Ken’s book the fairest of them all. Ken’s insights have assisted me in my spiritual life as a priest. After reading our brother in Christ’s book, you will never pray the Stations of the Cross in the same way but rather see it as a spiritual opportunity to carry your own cross with joy on the sweet sorrowful marathon road to Heaven, our True and Final Home.",
     "Fr. Nicholas Divine", "Director of Ministry, Holy Name Passionist Retreat Center, Houston, Texas"),
    ("With remarkable honesty and humility, Ken Younger transforms life’s marathon into a moving journey of repentance, reconciliation, and grace. <em>The Final Turn</em> reminds us that Christ’s mercy awaits every soul willing to finish faithfully.",
     "Dr. Sebastian Mahfood, OP", "Author of <em>The Narrative Spirituality of Dante’s Divine Comedy</em>"),
]

PRAISE_ES = [
    ("En <em>El Giro Final</em>, Ken Younger nos ofrece una invitación convincente y profundamente personal a examinar nuestra vida con sinceridad, encontrarnos con la misericordia transformadora de Dios y preparar nuestros corazones para la eternidad. Con franqueza, esperanza y una profunda visión espiritual, nos recuerda que cada tropiezo puede convertirse en una oportunidad para recibir la gracia y que cada día nos brinda una nueva ocasión para volvernos más plenamente hacia Jesús.",
     "P. Tom Ponzini", "Párroco de la Comunidad Católica Príncipe de la Paz, Houston, Texas"),
    ("Como compañero maratonista y veterano militar, aprecio cómo Ken entrelaza las experiencias de combate naturales y sobrenaturales para animarnos a mantener la mirada fija en la carrera celestial que tenemos por delante. ¡Todo en Cristo!",
     "Dr. Pat Castle", "Fundador de LIFE Runners, veterano retirado de la Fuerza Aérea"),
    ("Ken Younger aporta a <em>El Giro Final</em> la resistencia de un maratonista y la sinceridad de un penitente. A través de su propia historia, nos invita a encontrar la misericordia de Cristo en la confesión y a recibir fortaleza de la Eucaristía cuando los kilómetros de la vida cristiana se hacen largos.",
     "P. Ebin Christopher Harris, MSFS", "Doctor en Educación (Ed.D.), Universidad de Santo Tomás"),
    ("El libro de Ken Younger sobre la transformación a lo largo del camino de la vida está en plena consonancia con las enseñanzas de la Iglesia católica. Todos estamos en una peregrinación llena de significado. Ken pone esto de manifiesto en términos prácticos y relaciona nuestro caminar cotidiano con una carrera. Dios está presente en esa carrera y obra en nosotros, moldeándonos y formándonos a través de nuestras experiencias vitales. ¡Gracias, Ken, por recordarnos que somos vencedores en la vida por la gracia de Dios!",
     "P. Cedric Pisegna, C.P.", "Sacerdote pasionista y evangelizador en los medios de comunicación"),
    ("Al regresar a casa después de la Santa Misa, dedique un tiempo a aceptar la invitación que Ken Younger nos hace en <em>El Giro Final</em>: contemplarnos serenamente en el espejo del examen de conciencia, algo poco habitual que convierte su libro en el más hermoso de todos. Las reflexiones de Ken me han ayudado en mi vida espiritual como sacerdote. Después de leer el libro de nuestro hermano en Cristo, nunca volverá a rezar el Vía Crucis de la misma manera, sino que lo verá como una oportunidad espiritual para llevar su propia cruz con alegría por el dulce y doloroso camino del maratón hacia el Cielo, nuestro verdadero y definitivo hogar.",
     "P. Nicholas Divine", "Director de ministerio, Centro de Retiros Pasionista del Santo Nombre, Houston, Texas"),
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


def page(path, title, desc, body, current="", lang="en", rail=False, jsonld=None):
    depth = len(path.split("/")) if path else 0
    r = "../" * depth  # relative root
    def nav(href, label, key, cls=""):
        cur = ' aria-current="page"' if key == current else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{r}{href}"{cur}{c}>{label}</a>'
    es = lang == "es"
    links = "".join([
        nav("", "Inicio" if es else "Home", "home"),
        nav("books/", "Libros" if es else "Books", "books"),
        nav("about/", "Sobre Ken" if es else "About", "about"),
        nav("contact/", "Contacto" if es else "Contact", "contact"),
        nav("books/the-final-turn/", "English", "en", "lang") if es else nav("libros/el-giro-final/", "Español", "es", "lang"),
    ])
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    rail_html = ('<nav class="rail" aria-hidden="true"><span class="fill"></span></nav>' if rail else "")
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
<meta property="og:image" content="{r}assets/img/the-final-turn-cover.jpg">
<link rel="preload" href="{r}assets/fonts/fraunces-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css">
<script>try{{if(localStorage.getItem('desktopView')==='1'){{document.documentElement.classList.add('desktop-view');document.querySelector('meta[name=viewport]').setAttribute('content','width=1280')}}}}catch(e){{}}</script>
{ld}
</head>
<body>
<a class="skip" href="#main">{'Saltar al contenido' if es else 'Skip to content'}</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{r}">Ken Younger<span>{'Autor' if es else 'Author'}</span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">{'Menú' if es else 'Menu'}</button>
<nav class="nav" id="nav">{links}</nav>
</div></header>
{rail_html}
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap">
<div class="cols">
<div><div class="brand" style="color:#fff">Ken Younger</div><p style="margin-top:10px;max-width:26em">{'Autor de <em>El Giro Final</em>. Publicado por En Route Books and Media.' if es else 'Author of <em>The Final Turn</em>. Published by En Route Books and Media.'}</p></div>
<nav class="fnav">{links}</nav>
</div>
<div class="small">
<span>© 2026 Ken Younger</span>
<button class="desk-toggle" type="button">{'Ver versión de escritorio' if es else 'View desktop version'}</button>
<span>{'Sitio por' if es else 'Site by'} <a href="https://lickitysplitweb.com">Lickity Split Web Design</a></span>
</div>
</div></footer>
<script src="{r}assets/site.js" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)


def r_of(path):
    return "../" * (len(path.split("/")) if path else 0)


def quotes_block(items, cls):
    out = []
    for q, n, role in items:
        out.append(f'<blockquote><p>“{q}”</p><cite>{n} · {role}</cite></blockquote>')
    return f'<div class="{cls}">' + "".join(out) + "</div>"


def formats_en(r):
    return f"""<ul class="formats">
<li><span class="fmt">Paperback</span><span class="price">$14.95</span><a href="{AMZ_PB}">Amazon →</a></li>
<li><span class="fmt">Kindle</span><span class="price">$9.99</span><a href="{AMZ_K}">Amazon →</a></li>
<li><span class="fmt">Audiobook</span><span class="price">$14.99</span><a href="{AUDIBLE}">Audible →</a></li>
</ul>"""


BOOK_LD = {
    "@context": "https://schema.org", "@type": "Book",
    "name": "The Final Turn: A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity",
    "author": {"@type": "Person", "name": "Ken Younger"},
    "publisher": {"@type": "Organization", "name": "En Route Books and Media"},
    "inLanguage": "en", "bookFormat": ["Paperback", "EBook", "AudiobookFormat"],
    "workExample": [{"@type": "Book", "bookFormat": "https://schema.org/Paperback", "offers": {"@type": "Offer", "price": "14.95", "priceCurrency": "USD", "url": AMZ_PB}}],
}


def home():
    p = ""; r = r_of(p)
    tom = PRAISE_EN[0]
    body = f"""
<section class="hero" id="start" data-mile="0"><div class="wrap">
  <div>
    <div class="marker"><b>Mile 0</b> The start</div>
    <h1>The ultimate race cannot be run on human grit alone.</h1>
    <p class="lede"><em>The Final Turn</em> is a 14-station spiritual guide for lay Catholics on self-examination, reconciliation, and preparing for eternity.</p>
    <p class="who">By Ken Younger, marathoner, disabled U.S. Air Force veteran, and parishioner of Prince of Peace Catholic Community in Houston.</p>
    <div class="btns"><a class="btn" href="{AMZ_PB}">Get the paperback</a><a class="btn ghost" href="{r}books/the-final-turn/">About the book</a></div>
  </div>
  <div class="cover-col">
    <img class="cover" src="{r}assets/img/the-final-turn-cover.jpg" width="625" height="1000" alt="Cover of The Final Turn by Ken Younger: Mary holds an exhausted runner at the finish line of the Marathon of Life while Christ waits beyond it.">
    <p class="foreword">Foreword by Dr. Ronda Chervin</p>
  </div>
</div></section>

<section class="band" id="book" data-mile="10"><div class="wrap">
  <div class="split">
    <div>
      <div class="marker"><b>Mile 10</b> The course</div>
      <h2>Two sets of stations, one road home.</h2>
    </div>
    <div class="prose">
      <p>Having run a 26.2-mile marathon, Ken draws a lived connection between the grueling physical toll of the Stations of the Course and the spiritual suffering endured in the Stations of the Cross.</p>
      <p>The book meets readers in the gritty reality of the course and offers a guiding light for weary runners to navigate their final miles and move forward on a straighter path toward eternity.</p>
    </div>
  </div>
  <div class="stations">
    <div><h3>The Stations of the Course</h3><p>The miles every marathoner knows: the toll on the body, the wall, the long stretch before the finish.</p></div>
    <div class="x" aria-hidden="true">+</div>
    <div><h3>The Stations of the Cross</h3><p>The fourteen stations of Christ’s Passion, prayed by Catholics for centuries.</p></div>
  </div>
  <ol class="course">
    <li><span class="split-t">Checkpoint one</span><h3>Self-examination</h3><p>An honest look in the mirror of conscience.</p></li>
    <li><span class="split-t">Checkpoint two</span><h3>Reconciliation</h3><p>Meeting Christ’s mercy in confession.</p></li>
    <li><span class="split-t">The finish</span><h3>Preparing for eternity</h3><p>Running the final miles toward home.</p></li>
  </ol>
</div></section>

<section class="dark" id="praise" data-mile="13.1"><div class="wrap">
  <div class="marker"><b>13.1</b> Halfway</div>
  <p class="pull">“{tom[0]}”</p>
  <div class="pull-by">{tom[1]} · {tom[2]}</div>
  {quotes_block(PRAISE_EN[1:3], "quotes")}
  <p style="margin-top:40px"><a href="{r}books/the-final-turn/#praise">Read all six endorsements →</a></p>
</div></section>

<section id="ken" data-mile="20"><div class="wrap">
  <div class="about-grid">
    <div><img class="portrait" src="{r}assets/img/ken-younger.jpg" width="358" height="280" alt="Ken Younger with his grandson, Christopher Younger"><p class="caption">Ken with his grandson, Christopher Younger.</p></div>
    <div class="prose">
      <div class="marker"><b>Mile 20</b> The wall</div>
      <h2>Not written from a pedestal.</h2>
      <p>{BIO_EN}</p>
      <p><a href="{r}about/">More about Ken →</a></p>
    </div>
  </div>
</div></section>

<section class="dark" id="es" data-mile="24" lang="es"><div class="wrap es">
  <img src="{r}assets/img/el-giro-final-cover.jpg" width="625" height="1000" alt="Portada de El Giro Final de Ken Younger">
  <div>
    <div class="marker"><b>Km 38</b> En español</div>
    <h2>El Giro Final</h2>
    <p>Guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad. La edición en español llegará pronto de En Route Books and Media.</p>
    <div class="btns"><a class="btn" href="{r}libros/el-giro-final/">Conozca el libro</a></div>
  </div>
</div></section>

<section class="band" id="parishes" data-mile="26"><div class="wrap split">
  <div>
    <div class="marker"><b>Mile 26</b> For parishes</div>
    <h2>Ordering for a parish, retreat, or study group?</h2>
  </div>
  <div class="prose">
    <p>Bookstores, parishes, and schools can order <em>The Final Turn</em> at a discount directly from the publisher, En Route Books and Media.</p>
    <div class="btns"><a class="btn ghost" href="{ER_INST}">Bulk and parish orders</a></div>
  </div>
</div></section>

<section class="finish" id="finish" data-mile="26.2"><div class="wrap">
  <div class="finish-sign"><strong>FINISH</strong><em>3:34:42</em></div>
  <div class="split">
    <div><h2>Write to Ken.</h2><p class="prose">Questions about the book, or a note after reading it.</p></div>
    {contact_form(r)}
  </div>
</div></section>
"""
    page(p, "Ken Younger · The Final Turn", "Ken Younger is the author of The Final Turn, a 14-station spiritual guide for lay Catholics on self-examination, reconciliation, and preparing for eternity.", body, "home", rail=True, jsonld=BOOK_LD)


def contact_form(r, es=False):
    t = (lambda en, sp: sp if es else en)
    return f"""<form action="https://api.web3forms.com/submit" method="POST" class="contact-form">
  <input type="hidden" name="access_key" value="KEN_WEB3FORMS_KEY">
  <input type="hidden" name="subject" value="{t('New message from kenyounger site','Nuevo mensaje del sitio de Ken Younger')}">
  <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off">
  <label>{t('Name','Nombre')}<input name="name" required autocomplete="name"></label>
  <label>Email<input name="email" type="email" required autocomplete="email"></label>
  <label>{t('Message','Mensaje')}<textarea name="message" rows="5" required></textarea></label>
  <div><button class="btn" type="submit">{t('Send','Enviar')}</button></div>
  <p class="form-note" role="status"></p>
</form>"""


def books():
    p = "books"; r = r_of(p)
    body = f"""
<section style="padding-bottom:20px"><div class="wrap"><div class="marker">Books</div><h1>Books by Ken Younger</h1></div></section>
<section style="padding-top:0"><div class="wrap">
  <div class="book-row">
    <a href="{r}books/the-final-turn/"><img src="{r}assets/img/the-final-turn-cover.jpg" width="625" height="1000" alt="Cover of The Final Turn"></a>
    <div class="prose">
      <div class="status">Available now · English</div>
      <h2><a href="{r}books/the-final-turn/" style="color:inherit;text-decoration:none">The Final Turn</a></h2>
      <p><em>A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity.</em> Foreword by Dr. Ronda Chervin.</p>
      <p>A 14-station spiritual guide that runs the Stations of the Course alongside the Stations of the Cross.</p>
      <div class="btns"><a class="btn" href="{AMZ_PB}">Paperback $14.95</a><a class="btn ghost" href="{r}books/the-final-turn/">Details</a></div>
    </div>
  </div>
  <div class="book-row" lang="es">
    <a href="{r}libros/el-giro-final/"><img src="{r}assets/img/el-giro-final-cover.jpg" width="625" height="1000" alt="Portada de El Giro Final"></a>
    <div class="prose">
      <div class="status">Próximamente · Español</div>
      <h2><a href="{r}libros/el-giro-final/" style="color:inherit;text-decoration:none">El Giro Final</a></h2>
      <p><em>Guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad.</em> Prólogo de Ronda Chervin.</p>
      <p>The Spanish edition of <em>The Final Turn</em>, coming soon from En Route Books and Media.</p>
      <div class="btns"><a class="btn ghost" href="{r}libros/el-giro-final/">Más información</a></div>
    </div>
  </div>
</div></section>"""
    page(p, "Books · Ken Younger", "Books by Ken Younger: The Final Turn and the Spanish edition, El Giro Final.", body, "books")


def final_turn():
    p = "books/the-final-turn"; r = r_of(p)
    body = f"""
<section class="book-hero"><div class="wrap">
  <img class="cover" src="{r}assets/img/the-final-turn-cover.jpg" width="625" height="1000" alt="Cover of The Final Turn by Ken Younger">
  <div>
    <div class="status">Available now · En Route Books and Media</div>
    <h1>The Final Turn</h1>
    <p class="sub">A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity</p>
    <p>By Ken Younger · Foreword by Dr. Ronda Chervin</p>
    {formats_en(r)}
    <p class="form-note">Ordering for a parish, school, or bookstore? <a href="{ER_INST}">Order at a discount from the publisher.</a></p>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <div><div class="marker">About the book</div><h2>The ultimate race cannot be run on human grit alone.</h2></div>
  <div class="prose">
    <p><em>The Final Turn</em> is a practical, 14-station spiritual playbook designed to help lay Catholics navigate self-examination, reconciliation, and preparation for eternity.</p>
    <p>Having run a 26.2-mile marathon, Ken Younger draws a powerful, lived connection between the grueling physical toll of the “Stations of the Course” and the spiritual suffering endured in the Stations of the Cross.</p>
    <p>This guide meets you in the gritty reality of the course, offering a guiding light for weary runners to navigate their final miles and move forward on a more straightforward path toward eternity.</p>
  </div>
</div></section>

<section id="praise"><div class="wrap">
  <div class="marker">Praise</div><h2 style="margin-bottom:44px">What readers are saying</h2>
  {quotes_block(PRAISE_EN, "praise-list")}
</div></section>

<section class="band"><div class="wrap about-grid">
  <div><img class="portrait" src="{r}assets/img/ken-younger.jpg" width="358" height="280" alt="Ken Younger with his grandson, Christopher Younger"><p class="caption">Ken with his grandson, Christopher Younger.</p></div>
  <div class="prose"><div class="marker">About the author</div><h2>Ken Younger</h2><p>{BIO_EN}</p></div>
</div></section>

<section class="dark" lang="es"><div class="wrap es">
  <img src="{r}assets/img/el-giro-final-cover.jpg" width="625" height="1000" alt="Portada de El Giro Final">
  <div><div class="marker">En español</div><h2>El Giro Final</h2><p>La edición en español, próximamente.</p><div class="btns"><a class="btn" href="{r}libros/el-giro-final/">Conozca el libro</a></div></div>
</div></section>"""
    page(p, "The Final Turn · Ken Younger", "The Final Turn by Ken Younger: a 14-station spiritual guide to self-examination, reconciliation, and preparing for eternity. Paperback, Kindle, and Audible.", body, "books", jsonld=BOOK_LD)


def giro():
    p = "libros/el-giro-final"; r = r_of(p)
    ld = {"@context": "https://schema.org", "@type": "Book", "name": "El Giro Final", "author": {"@type": "Person", "name": "Ken Younger"}, "inLanguage": "es", "publisher": {"@type": "Organization", "name": "En Route Books and Media"}}
    body = f"""
<section class="book-hero"><div class="wrap">
  <img class="cover" src="{r}assets/img/el-giro-final-cover.jpg" width="625" height="1000" alt="Portada de El Giro Final de Ken Younger">
  <div>
    <div class="status">Próximamente · En Route Books and Media</div>
    <h1>El Giro Final</h1>
    <p class="sub">Guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad</p>
    <p>Por Ken Younger · Prólogo de Ronda Chervin</p>
    <ul class="formats">
      <li><span class="fmt">Tapa blanda</span><span class="price">$14.95</span><span class="status">Próximamente</span></li>
      <li><span class="fmt">Kindle</span><span class="price">$9.99</span><span class="status">Próximamente</span></li>
      <li><span class="fmt">Audiolibro</span><span class="price">$14.99</span><span class="status">Próximamente</span></li>
    </ul>
    <p class="form-note">¿Quiere saber cuándo sale? <a href="{ER_GF}">Suscríbase en la página de En Route.</a> Librerías, parroquias y escuelas pueden <a href="{ER_INST}">pedirlo con descuento</a>.</p>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <div><div class="marker">Sobre el libro</div><h2>La carrera definitiva no puede correrse solo con la fuerza de voluntad humana.</h2></div>
  <div class="prose">
    <p><em>El Giro Final</em> es una guía espiritual práctica de catorce estaciones, concebida para ayudar a los católicos laicos en el examen de conciencia, la reconciliación y la preparación para la eternidad.</p>
    <p>Tras haber corrido un maratón de 42,2 kilómetros, Ken Younger establece, desde su propia experiencia, una profunda conexión entre el extenuante esfuerzo físico de las «estaciones del recorrido» y el sufrimiento espiritual vivido en las estaciones del Vía Crucis.</p>
    <p>Esta guía acompaña al lector en la dura realidad del camino, ofreciendo una luz orientadora a los corredores fatigados para afrontar sus últimos kilómetros y avanzar por un sendero más recto hacia la eternidad.</p>
  </div>
</div></section>

<section id="praise"><div class="wrap">
  <div class="marker">Elogios</div><h2 style="margin-bottom:44px">Lo que dicen los lectores</h2>
  {quotes_block(PRAISE_ES, "praise-list")}
</div></section>

<section class="band"><div class="wrap about-grid">
  <div><img class="portrait" src="{r}assets/img/ken-younger.jpg" width="358" height="280" alt="Ken Younger con su nieto, Christopher Younger"><p class="caption">Ken con su nieto, Christopher Younger.</p></div>
  <div class="prose"><div class="marker">Sobre el autor</div><h2>Ken Younger</h2><p>{BIO_ES}</p></div>
</div></section>

<section class="dark" lang="en"><div class="wrap es">
  <img src="{r}assets/img/the-final-turn-cover.jpg" width="625" height="1000" alt="Cover of The Final Turn">
  <div><div class="marker">In English</div><h2>The Final Turn</h2><p>The English edition is available now in paperback, Kindle, and Audible.</p><div class="btns"><a class="btn" href="{r}books/the-final-turn/">See the English edition</a></div></div>
</div></section>"""
    page(p, "El Giro Final · Ken Younger", "El Giro Final de Ken Younger: guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad.", body, "es", lang="es", jsonld=ld)


def about():
    p = "about"; r = r_of(p)
    body = f"""
<section><div class="wrap about-grid">
  <div><img class="portrait" src="{r}assets/img/ken-younger.jpg" width="358" height="280" alt="Ken Younger with his grandson, Christopher Younger"><p class="caption">Ken with his grandson, Christopher Younger.</p></div>
  <div class="prose">
    <div class="marker">About</div>
    <h1>Ken Younger</h1>
    <p>{BIO_EN}</p>
    <ul class="facts">
      <li><span>Parish</span>Prince of Peace Catholic Community, Houston, Texas</li>
      <li><span>Service</span>U.S. Air Force veteran</li>
      <li><span>Ministry</span>Former SOLT Lay Missionary; decades of hospital and family outreach</li>
      <li><span>Running</span>Marathoner, 26.2 miles</li>
      <li><span>Books</span><div><a href="{r}books/the-final-turn/"><em>The Final Turn</em></a> and <a href="{r}libros/el-giro-final/"><em>El Giro Final</em></a></div></li>
    </ul>
  </div>
</div></section>"""
    page(p, "About Ken Younger", "Ken Younger is a disabled U.S. Air Force veteran, marathoner, former SOLT Lay Missionary, and author of The Final Turn.", body, "about")


def contact():
    p = "contact"; r = r_of(p)
    body = f"""
<section><div class="wrap split">
  <div>
    <div class="marker">Contact</div>
    <h1>Write to Ken.</h1>
    <p class="prose">Questions about the book, or a note after reading it.</p>
    <p class="prose">Ordering copies for a parish, school, or bookstore? <a href="{ER_INST}">En Route Books and Media offers a discount</a>.</p>
  </div>
  {contact_form(r)}
</div></section>"""
    page(p, "Contact · Ken Younger", "Contact Ken Younger, author of The Final Turn.", body, "contact")


if __name__ == "__main__":
    home(); books(); final_turn(); giro(); about(); contact()
    print("built")
