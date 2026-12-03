NEW_COURSE = r'''
VERSES_EN = [
 ("Then he released to them Barabbas, and having scourged Jesus, delivered him unto them to be crucified.", "Matthew 27:26"),
 ("And bearing his own cross, he went forth to that place which is called Calvary.", "John 19:17"),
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
 ("He came therefore, and took away the body of Jesus.", "John 19:38"),
 ("There was in the place where he was crucified, a garden; and in the garden a new sepulchre. There they laid Jesus.", "John 19:41-42"),
]
REFS_ES = ["Mt 27,26","Jn 19,17","Is 53,6","Lc 2,35","Lc 23,26","Is 53,2","Sal 22,7","Lc 23,28","Is 53,7","Sal 22,19","Lc 23,33","Lc 23,46","Jn 19,38","Jn 19,41-42"]


def course(es=False):
    names = STATIONS_ES if es else STATIONS_EN
    T = (lambda en, sp: sp if es else en)
    data = []
    for i, n in enumerate(names):
        mile = round(26.2 * (i + 1) / 15, 1)
        if es:
            data.append({"n": n, "v": "", "r": "Lectura: " + REFS_ES[i], "m": f"Kilómetro {round(42.2 * (i + 1) / 15, 1)} de 42,2".replace(".", ",", 1)})
        else:
            v, ref = VERSES_EN[i]
            data.append({"n": n, "v": f"“{v}”", "r": ref, "m": f"Mile {mile} of 26.2"})
    items = "".join(f"<li>{RN[i]}. {d['n']}</li>" for i, d in enumerate(data))
    d0 = data[0]
    return f"""<div class="map">
  <script type="application/json">{json.dumps(data, ensure_ascii=False)}</script>
  <div class="map-svg"><noscript><ol>{items}</ol></noscript></div>
  <div class="station-card" aria-live="polite">
    <div class="rn">I</div>
    <div><span class="of">{T('Station 1 of 14','Estación 1 de 14')} · <span class="mi">{d0['m']}</span></span><h3>{d0['n']}</h3><p class="verse">{d0['v']}</p><span class="ref">{d0['r']}</span></div>
    <div class="ctl"><button class="prev" type="button" aria-label="{T('Previous station','Estación anterior')}">←</button><button class="next" type="button" aria-label="{T('Next station','Estación siguiente')}">→</button><button class="run" type="button">{T('Run the course','Recorrer')}</button></div>
  </div>
</div>
<p class="map-note">{T('The fourteen Stations of the Cross set along a 26.2-mile course, each with its Scripture (Douay-Rheims). Tap a station, use the arrows, or run the whole course.','Las catorce estaciones del Vía Crucis a lo largo de un maratón de 42,2 kilómetros, cada una con su lectura bíblica. Toque una estación o recorra todo el camino.')}</p>"""


'''

NEW_HOME = r'''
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
      <div class="meta"><span>Paperback $14.95</span><span>Kindle $9.99</span><span>Audible $14.99</span></div>
    </div>
    {book3d(r, "the-final-turn-cover.jpg", "The Final Turn by Ken Younger, foreword by Dr. Ronda Chervin")}
  </div>
  {praised(r, PRAISE_EN)}
</div></section>

<section id="book"><div class="wrap">
  <div class="split" style="align-items:end">
    <div><span class="cap">The book</span><h2>Fourteen stations. Twenty-six point two miles.</h2></div>
    <div class="prose"><p>{DESC_EN[1]}</p><p style="margin:0"><a href="{r}the-final-turn/#course">Run the course, station by station →</a></p></div>
  </div>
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

{es_strip(r)}

<section class="dark finish"><div class="wrap">
  <div class="finish-sign"><strong>FINISH</strong><em>3:34:42</em></div>
  <h2>Get your copy of <em>The Final Turn</em>.</h2>
  <div class="btns"><a class="btn" href="{AMZ_PB}">Paperback · $14.95</a><a class="btn line" href="{AMZ_K}">Kindle · $9.99</a><a class="btn line" href="{AUDIBLE}">Audible · $14.99</a></div>
</div></section>"""
    page(p, "Ken Younger · The Final Turn", "The Final Turn by Ken Younger: a fourteen-station spiritual guide for lay Catholics on self-examination, reconciliation, and preparing for eternity.", body, "home", ld=BOOK_LD)


def es_strip(r):
    return f"""<section class="es-strip" lang="es"><div class="wrap">
  <img src="{r}assets/img/el-giro-final-cover.jpg" width="625" height="1000" alt="" loading="lazy">
  <p><span class="cap">También en español</span><em>El Giro Final</em>, la edición en español, llegará pronto de En Route Books and Media.</p>
  <a class="btn line" href="{r}es/">Sitio en español</a>
</div></section>"""


def book_page():
    p = "the-final-turn"; r = depth(p)
    faq = [("What formats is the book available in?", f'Paperback ($14.95) and Kindle ($9.99) on <a href="{AMZ_PB}">Amazon</a>, and an audiobook ($14.99) on <a href="{AUDIBLE}">Audible</a>.'),
           ("Who wrote the foreword?", "Dr. Ronda Chervin."),
           ("Can my parish or group order copies?", f'Yes. Bookstores, parishes, and schools can <a href="{ER_INST}">order at a discount from En Route Books and Media</a>. See <a href="{r}parishes/">Parishes &amp; Groups</a> to get in touch with Ken.'),
           ("Is there a Spanish edition?", f'Yes. <a href="{r}el-giro-final/"><em>El Giro Final</em></a> is coming soon from En Route Books and Media.')]
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    facts = [("Title","The Final Turn"),("Subtitle","A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity"),("Author","Ken Younger"),
             ("Foreword","Dr. Ronda Chervin"),("Publisher","En Route Books and Media"),("Formats","Paperback, Kindle, Audible audiobook"),
             ("Spanish edition",f'<a href="{r}el-giro-final/"><em>El Giro Final</em></a>, coming soon')]
    rows = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in facts)
    body = f"""
<section class="book-hero-light"><div class="wrap"><div class="bh-grid">
  <div class="light">{book3d(r, "the-final-turn-cover.jpg", "The Final Turn by Ken Younger")}</div>
  <div>
    <span class="cap">Available now · En Route Books and Media</span>
    <h1>The Final Turn</h1>
    <p class="lede">A Layman’s Guide to Self-Examination, Reconciliation, and Preparing for Eternity</p>
    <p>By Ken Younger · Foreword by Dr. Ronda Chervin</p>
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
  {moves()}
</div></section>

<section class="dark" id="praise"><div class="wrap">
  <span class="cap">Praise</span><h2>All six endorsements</h2>
  <div class="praise-grid on-dark">{''.join(f'<blockquote><p>“{q}”</p><cite>{n} · {role}</cite></blockquote>' for q, n, role in PRAISE_EN)}</div>
</div></section>

<section><div class="wrap split">
  <div><span class="cap">Questions</span><h2 style="margin-bottom:24px">About the book</h2><div class="faq">{faq_html}</div></div>
  <div><span class="cap">Book details</span><table class="facts">{rows}</table></div>
</div></section>

<section class="tint"><div class="wrap author-card">
  <img src="{r}assets/img/ken-younger.jpg" width="1705" height="1333" alt="Ken Younger with his grandson, Christopher Younger" loading="lazy">
  <div><span class="cap">About the author</span><h2>Ken Younger</h2><p>{BIO_SHORT}</p><a class="btn line" href="{r}about/">Read Ken’s story</a></div>
</div></section>"""
    page(p, "The Final Turn · Ken Younger", "The Final Turn by Ken Younger: a 14-station spiritual guide to self-examination, reconciliation, and preparing for eternity. Paperback, Kindle, and Audible.", body, "book", ld=BOOK_LD)


'''

CSS_ADD = r'''
/* v3 */
.portrait{transform:none}
.station-card .verse{font:italic 500 1.2rem/1.45 var(--disp);color:var(--ink);margin:10px 0 4px}
.station-card .verse:empty{display:none}
.station-card .ref{font:400 .72rem/1.4 var(--cap);letter-spacing:.14em;text-transform:uppercase;color:var(--violet)}
.station-card{align-items:start}
.station-card .rn{padding-top:6px}
.es-strip{background:var(--lapis);color:#e9e4d8;padding:26px 0}
.es-strip .wrap{display:flex;align-items:center;gap:24px;flex-wrap:wrap}
.es-strip img{width:56px;box-shadow:0 8px 16px -6px rgba(0,0,0,.5)}
.es-strip p{flex:1 1 320px;margin:0;font-size:1.02rem}
.es-strip .cap{color:var(--gold-2);margin-bottom:4px}
.es-strip .btn.line{border-color:rgba(255,255,255,.5);color:#fff;background:transparent}
.es-strip .btn.line:hover{background:#fff;color:var(--tw)}
.book-hero-light{background:var(--parch-2);padding:clamp(48px,6vw,88px) 0}
.bh-grid{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(28px,5vw,72px);align-items:center}
@media (max-width:860px){.bh-grid{grid-template-columns:1fr}}
.buybox.light{background:#fff;border-color:var(--line)}
.buybox.light li{border-bottom-color:var(--line)}
.buybox.light .fmt{color:var(--ink)}
.buybox.light .price{color:var(--tw)}
.buybox.light a{background:var(--tw);color:#fff}
.buybox.light a:hover{background:var(--violet);color:#fff}
.praise-grid.on-dark p{color:#fbf6ea}
.praise-grid.on-dark cite{color:var(--gold)}
.author-card{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(28px,5vw,72px);align-items:center}
.author-card img{width:100%;max-width:560px;border:10px solid #fff;box-shadow:0 30px 60px -34px rgba(14,31,51,.5)}
@media (max-width:760px){.author-card{grid-template-columns:1fr}}
/* bigger footer controls */
.fnav{font-size:.92rem;gap:4px 32px}
.fnav a{display:block;padding:12px 0;min-height:44px}
.site-foot .small{font-size:1rem}
.site-foot .small a{display:inline-block;padding:10px 0}
.desk-toggle{font-size:.82rem;padding:14px 20px;min-height:48px}
'''
