PAGES = r'''
BIO_SHORT_ES = ("Ken Younger es veterano de la Fuerza Aérea de los Estados Unidos con discapacidad, maratonista, exmisionero laico de SOLT "
  "y feligrés de la Comunidad Católica Príncipe de la Paz en Houston. Es autor de The Final Turn, cuya edición en español, El Giro Final, llegará pronto.")


def finish_band(r):
    return f"""<section class="dark finish"><div class="wrap">
  <div class="finish-sign"><strong>FINISH</strong><em>3:34:42</em></div>
  <h2>Get your copy of <em>The Final Turn</em>.</h2>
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
      <p class="lede"><em>The Final Turn</em> is a fourteen-station spiritual guide for lay Catholics on self-examination, reconciliation, and preparing for eternity, from a marathoner who has run all 26.2 miles.</p>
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

<section class="tint" id="ken">{meet(r)}</section>

<section id="lent"><div class="wrap">{lent_block(r)}</div></section>

{es_strip(r)}

{finish_band(r)}"""
    page(p, "Ken Younger · The Final Turn", "The Final Turn by Ken Younger: a fourteen-station spiritual guide for lay Catholics on self-examination, reconciliation, and preparing for eternity.", body, "home", ld=BOOK_LD)


def es_strip(r):
    return f"""<section class="es-strip" lang="es"><div class="wrap">
  <img src="{r}assets/img/el-giro-final-cover.jpg" width="625" height="1000" alt="" loading="lazy">
  <p><span class="cap">También en español</span><em>El Giro Final</em>, la edición en español, llegará pronto de En Route Books and Media.</p>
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
    <span class="cap">Próximamente · En Route Books and Media</span>
    <h1>El Giro Final</h1>
    <p class="lede">Guía para el laico sobre el examen de conciencia, la reconciliación y la preparación para la eternidad</p>
    <p>Por <a href="{r}es/#ken">Ken Younger</a> · Prólogo de Ronda Chervin</p>
    <ul class="buybox light">
      <li><span class="fmt">Tapa blanda</span><span class="price">$14.95</span><span class="soon">Próximamente</span></li>
      <li><span class="fmt">Kindle</span><span class="price">$9.99</span><span class="soon">Próximamente</span></li>
      <li><span class="fmt">Audiolibro</span><span class="price">$14.99</span><span class="soon">Próximamente</span></li>
    </ul>
    <p style="margin:22px 0 0">Déjenos su correo y le avisaremos cuando salga.</p>
    {form("notify", True)}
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
      <p class="lede"><em>El Giro Final</em> es una guía espiritual de catorce estaciones para los católicos laicos sobre el examen de conciencia, la reconciliación y la preparación para la eternidad.</p>
      <div class="btns"><a class="btn" href="#avisame">Avísenme cuando salga</a><a class="btn line" href="{r}el-giro-final/#course">Dentro del libro</a></div>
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
  {book3d(r, "the-final-turn-cover.jpg", "The Final Turn de Ken Younger", sm=True)}
  <div class="prose">
    <span class="cap">Próximamente</span>
    <h2>Le avisaremos cuando salga.</h2>
    <p>Déjenos su correo electrónico. Mientras tanto, la edición en inglés, <em>The Final Turn</em>, ya está disponible en tapa blanda, Kindle y Audible.</p>
    {form("notify", True)}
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
    <h1>Ken Younger</h1>
    <p>{BIO_EN}</p>
    <div class="btns"><a class="btn" href="{r}contact/">Write to Ken</a><a class="btn line" href="{r}the-final-turn/">The Final Turn</a></div>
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


'''
