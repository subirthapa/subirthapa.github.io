"""Builds index.html for Subir Thapa's portfolio. Run: python3 build.py"""
from PIL import Image

COVER = 'images/cover.jpg'
WEB3FORMS_KEY = '482b752d-27d0-4407-832c-67ac30fac5c7'

def size(k):
    return Image.open(f'images/{k}.jpg').size

ALT = {'re': 'Hotel, resort and real estate photograph, Nepal', 'st': 'Street and culture photograph, Nepal', 'ka': 'Kuse Aunsi ritual, Nepal',
       'pf': 'Portrait and fashion photograph'}

def fig(k, cap=None, extra=''):
    w, h = size(k)
    alt = (f'{ALT[k[:2]]}: {cap}' if cap else ALT[k[:2]]) + ' by Subir Thapa'
    fc = f'<figcaption>{cap}</figcaption>' if cap else ''
    return (f'<figure{extra} style="--r:{w/h:.3f}"><img src="images/{k}.jpg" width="{w}" height="{h}" '
            f'alt="{alt}" loading="lazy">{fc}</figure>')

def rows(rs, cls='rows'):
    out = f'<div class="{cls}">\n'
    for r in rs:
        out += '        <div class="row">' + ''.join(fig(k) for k in r) + '</div>\n'
    return out + '      </div>'

# Home: a mix of singles, Kuse Aunsi and portraits
HOME = [['st-10', 'ka-05', 'pf-02'],
        ['pf-07', 'ka-02', 'st-11', 'st-02'],
        ['st-09', 'ka-06', 'pf-01', 'st-01'],
        ['ka-01', 'st-03', 'pf-05', 'st-05', 'ka-08']]

STREET = [['st-10', 'st-03'], ['st-01', 'st-02', 'st-09'], ['st-11', 'st-04', 'st-05', 'st-06', 'st-12']]

REALESTATE = [['re-01', 're-10'], ['re-02', 're-03', 're-04'], ['re-06', 're-07', 're-08'],
              ['re-11', 're-12', 're-05'], ['re-14', 're-15']]

KA_CAPS = ['Readying the small vessel for Tarpan, the offering to the ancestors.',
           'A holy bath before the rites begin.',
           'Winding the sacred thread by hand, mantras murmured mid-ritual.',
           'An overhead view of the ritual’s scattered elements.',
           'Remembering father, and the souls who came before.',
           'The gathered crowd, the temple rising behind.',
           'Waiting quietly while the ritual continues around him.',
           'She steps forward to pray.']

ka = '\n'.join('        ' + fig(f'ka-{n:02d}', c, ' class="tall"' if n == 1 else '') for n, c in enumerate(KA_CAPS, 1))
PORTRAIT = [['pf-01', 'pf-19', 'pf-02', 'pf-18'], ['pf-07', 'pf-04', 'pf-17', 'pf-06', 'pf-05'],
            ['pf-15', 'pf-20', 'pf-16', 'pf-03'], ['pf-08', 'pf-09', 'pf-10', 'pf-11'],
            ['pf-12', 'pf-13', 'pf-14', 'pf-21']]

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="obeQsugCdn7KfUKB9S2g4Y86vikbRXl9ewpsi3p-HZA">
<title>Subir Thapa — Documentary &amp; Portrait Photographer in Kathmandu, Nepal</title>
<meta name="description" content="Subir Thapa is a self-taught photographer based in Kathmandu, Nepal: documentary, street and cultural photography, plus portrait, fashion, hotel and real estate work. Available for assignments in Nepal and abroad.">
<meta property="og:title" content="Subir Thapa — Photographer, Kathmandu">
<meta property="og:description" content="Documentary, street, culture, portrait and fashion photography from Kathmandu, Nepal.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://subirthapa.github.io/">
<meta property="og:site_name" content="Subir Thapa">
<meta property="og:image" content="https://subirthapa.github.io/images/share.jpg">
<meta property="og:image:secure_url" content="https://subirthapa.github.io/images/share.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://subirthapa.github.io/images/share.jpg">
<link rel="canonical" href="https://subirthapa.github.io/">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Person","name":"Subir Thapa","jobTitle":"Photographer","url":"https://subirthapa.github.io/","image":"https://subirthapa.github.io/images/share.jpg",
"description":"Documentary, street, cultural, portrait and commercial photographer based in Kathmandu, Nepal.",
"address":{{"@type":"PostalAddress","addressLocality":"Kathmandu","addressCountry":"NP"}},
"knowsAbout":["Documentary photography","Street photography","Cultural photography","Portrait photography","Fashion photography","Real estate photography","Hotel photography"],
"award":["First Prize, Culture and Tourism category, IME–Global IME Bank Nepal Photo Contest 2076 (Photo Journalist Club Nepal)"],
"sameAs":["https://www.instagram.com/subir_thapa/","https://www.instagram.com/portrait.st/"]}}
</script>

<style>
:root{{--bg:#000;--text:#ece8e1;--muted:#aaa499;--line:#262421;--accent:#c9a56a}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
section{{scroll-margin-top:64px}}
body{{background:var(--bg);color:var(--text);font:16px/1.65 "Helvetica Neue",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}
img{{display:block;width:100%;height:auto;-webkit-user-drag:none;user-select:none;-webkit-touch-callout:none}}
.wrap{{max-width:1840px;margin:0 auto;padding:0 clamp(20px,4vw,64px)}}
header{{position:sticky;top:0;z-index:10;background:rgba(0,0,0,.88);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}}
header .wrap{{display:flex;justify-content:space-between;align-items:center;height:64px}}
.name{{font-size:15px;letter-spacing:.55em;text-transform:uppercase;text-decoration:none}}
nav a{{font-size:13px;letter-spacing:.1em;color:#d6d1c8;text-decoration:none;margin-left:44px;padding-bottom:4px}}
nav a:hover,nav a.on{{color:var(--text)}}nav a.on{{border-bottom:1px solid var(--accent)}}
/* cover */
.cover{{position:relative;height:calc(100svh - 64px);min-height:460px;display:flex;align-items:center;justify-content:center;text-align:center;overflow:hidden}}
.cover img{{position:absolute;inset:0;height:100%;object-fit:cover}}
.cover::after{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(0,0,0,.32) 0%,rgba(0,0,0,.08) 60%),linear-gradient(rgba(0,0,0,.05),rgba(0,0,0,.35))}}
.cover .t{{position:relative;z-index:1;padding:0 24px}}
.cover h1{{font-weight:300;font-size:clamp(32px,5.6vw,68px);line-height:1.12;letter-spacing:-.01em;text-shadow:0 2px 30px rgba(0,0,0,.45)}}
.cover p{{margin-top:18px;font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:#ddd6cb}}
.cover .down{{position:absolute;bottom:22px;left:50%;transform:translateX(-50%);z-index:1;color:#ddd6cb;font-size:12px;letter-spacing:.25em;text-decoration:none}}
section{{padding:70px 0;border-top:1px solid var(--line)}}
.scards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:28px}}
.scard{{display:block;color:inherit;text-decoration:none}}
.scard img{{width:100%;aspect-ratio:3/2;object-fit:cover;display:block;margin-bottom:14px}}
.scard .k{{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#c9a56a;margin:0 0 6px}}
.scard h3{{font-family:Georgia,serif;font-weight:400;font-size:22px;line-height:1.3;margin:0 0 6px;color:#f4f1ec}}
.scard p{{margin:0;color:var(--muted);font-size:14px;line-height:1.5}}
.scard:hover h3{{color:#c9a56a}}
.head{{display:flex;justify-content:space-between;align-items:baseline;gap:20px;margin-bottom:30px;flex-wrap:wrap}}
h2{{font-weight:600;font-size:14px;letter-spacing:.28em;text-transform:uppercase;color:#f4f1ec}}
.head p{{color:var(--muted);font-size:14px;max-width:56ch}}
.intro{{color:var(--muted);max-width:62ch;margin-bottom:30px;font-size:15px}}
/* justified rows */
.rows{{display:flex;flex-direction:column;gap:12px}}
.row{{display:flex;gap:12px}}
.row figure{{flex:var(--r) 1 0;min-width:0;aspect-ratio:var(--r);cursor:zoom-in;overflow:hidden;background:#151515}}
.row figure img{{width:100%;height:100%;object-fit:cover;transition:transform .6s}}
.row figure:hover img,.grid figure:hover img{{transform:scale(1.015)}}
/* series */
.series{{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}}
.series figure{{cursor:zoom-in}}
.series figure.tall{{grid-row:span 2;display:flex;flex-direction:column}}.series figure.tall img{{flex:1;min-height:0;object-fit:cover}}
.series figure:last-child{{grid-column:span 2}}
.series figcaption{{color:var(--muted);font-size:13px;padding:8px 0 4px}}
/* masonry */
.grid{{columns:3 300px;column-gap:14px}}
.grid figure{{break-inside:avoid;margin-bottom:14px;cursor:zoom-in;overflow:hidden;background:#151515}}
.grid figure img{{transition:transform .6s}}
.about{{display:grid;grid-template-columns:1fr 1.4fr;gap:60px}}
.about .lead{{font-size:21px;font-weight:300;line-height:1.5;margin-top:22px}}
.about ul{{list-style:none}}
.about li{{padding:12px 0;border-top:1px solid var(--line);color:var(--muted);font-size:14.5px}}
.about li b{{color:var(--text);font-weight:400;display:inline-block;min-width:56px}}
.contact a.big{{font-size:clamp(22px,3vw,32px);font-weight:300;text-decoration:none;border-bottom:1px solid var(--accent)}}
.contact .links{{margin-top:26px;display:flex;gap:26px;flex-wrap:wrap;color:var(--muted);font-size:14px}}
.contact .links a{{text-decoration:none}}.contact .links a:hover{{color:var(--text)}}
.cgrid{{display:grid;grid-template-columns:1fr 1.15fr;gap:60px;align-items:start}}
.lead2{{color:var(--muted);max-width:42ch;margin-bottom:6px}}
.inq{{display:grid;gap:16px}}
.inq label{{display:grid;gap:7px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.inq input,.inq select,.inq textarea{{font:15px/1.5 inherit;font-family:inherit;letter-spacing:0;text-transform:none;color:var(--text);background:#141414;border:1px solid var(--line);padding:12px 14px;border-radius:0;outline:none;-webkit-appearance:none;appearance:none}}
.inq select{{background-image:linear-gradient(45deg,transparent 50%,var(--muted) 50%),linear-gradient(135deg,var(--muted) 50%,transparent 50%);background-position:calc(100% - 18px) 52%,calc(100% - 13px) 52%;background-size:5px 5px;background-repeat:no-repeat}}
.inq input:focus,.inq select:focus,.inq textarea:focus{{border-color:var(--accent)}}
.inq textarea{{resize:vertical}}
.inq button{{justify-self:start;background:var(--accent);color:#111;border:0;padding:13px 26px;font:500 13px/1 inherit;font-family:inherit;letter-spacing:.14em;text-transform:uppercase;cursor:pointer}}
.inq button:disabled{{opacity:.5;cursor:default}}
.hp{{display:none}}
.fmsg{{font-size:14px;color:var(--muted);min-height:1.4em}}
.burger{{display:none;flex-direction:column;justify-content:center;gap:7px;width:40px;height:40px;background:none;border:0;cursor:pointer;padding:8px;margin-right:-8px}}
.burger span{{display:block;height:1px;background:var(--text);transition:transform .25s}}
.burger.open span:first-child{{transform:translateY(4px) rotate(45deg)}}.burger.open span:last-child{{transform:translateY(-4px) rotate(-45deg)}}
.bio p{{color:var(--muted);margin-top:16px;max-width:52ch}}
.rhead{{font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:var(--accent);margin-bottom:6px}}
.about li a{{color:inherit;text-decoration:none;border-bottom:1px solid rgba(201,165,106,.45)}}.about li a:hover{{color:var(--text);border-color:var(--accent)}}
footer{{padding:34px 0;color:var(--muted);font-size:12.5px;border-top:1px solid var(--line)}}
#lb{{position:fixed;inset:0;background:rgba(5,5,5,.96);display:none;align-items:center;justify-content:center;z-index:50}}
#lb.on{{display:flex}}
#lb img{{max-width:92vw;max-height:88vh;width:auto;object-fit:contain}}
#lb button{{position:absolute;background:none;border:0;color:var(--text);font-size:30px;cursor:pointer;padding:18px;opacity:.7}}
#lb button:hover{{opacity:1}}
#lb .x{{top:6px;right:10px}}#lb .p{{left:6px;top:50%;transform:translateY(-50%)}}#lb .n{{right:6px;top:50%;transform:translateY(-50%)}}
#lb .count{{position:absolute;bottom:18px;left:0;right:0;text-align:center;color:var(--muted);font-size:12px;letter-spacing:.15em}}
@media(max-width:760px){{
  .wrap{{padding:0 16px}}
  .name{{font-size:13px;letter-spacing:.24em}}
  .burger{{display:flex}}
  .cover img{{object-position:47% 50%}}
  nav{{position:fixed;top:64px;left:0;right:0;height:calc(100vh - 64px);background:#000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;opacity:0;visibility:hidden;transition:opacity .25s}}
  nav.open{{opacity:1;visibility:visible}}
  nav a{{margin:0;font-size:17px;letter-spacing:.18em;text-transform:uppercase;color:var(--text)}}
  nav a.on{{color:var(--accent);border:0}}
  .rows{{gap:6px}}.row{{flex-wrap:wrap;gap:6px}}.row figure{{flex:var(--r) 1 calc(var(--r) * 150px)}}
  .rows.pgrid{{display:grid;grid-template-columns:1fr 1fr;gap:6px}}.rows.pgrid .row{{display:contents}}.rows.pgrid figure{{aspect-ratio:2/3}}.rows.pgrid .row:last-child figure:last-child{{grid-column:span 2;aspect-ratio:4/5}}
  .rows.stack .row{{flex-direction:column;flex-wrap:nowrap}}.rows.stack .row figure{{flex:none;height:auto}}.rows.stack .row figure img{{height:auto;aspect-ratio:var(--r)}}
  .series{{grid-template-columns:1fr;gap:10px}}.series figure.tall{{grid-row:auto}}.series figure:last-child{{grid-column:auto}}
  .about,.cgrid{{grid-template-columns:1fr;gap:30px}}
  .grid{{columns:2 150px;column-gap:8px}}.grid figure{{margin-bottom:8px}}
  section{{padding:50px 0}}#lb .p,#lb .n{{display:none}}
}}
</style>
</head>
<body>
<header><div class="wrap">
  <a class="name" href="#work">Subir Thapa</a>
  <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
  <nav><a href="#documentary">Documentary</a><a href="#stories">Stories</a><a href="#portrait">Portrait &amp; Fashion</a><a href="#realestate">Real Estate</a><a href="#about">About</a><a href="#contact">Contact</a></nav>
</div></header>

<main>
  <div class="cover">
    <img src="{COVER}" alt="Cover photograph by Subir Thapa">
    <div class="t"><h1>Photographer based in<br>Kathmandu, Nepal.</h1><p>Documentary · Culture · Portrait</p></div>
    <a class="down" href="#work">SELECTED WORK ↓</a>
  </div>

  <section id="work"><div class="wrap">
    <div class="head"><h2>Selected work</h2><p>Single images, mostly in and around Kathmandu.</p></div>
    {rows(STREET, 'rows stack')}
  </div></section>

  <section id="documentary"><div class="wrap">
    <div class="head"><h2>Documentary · Kuse Aunsi</h2><p>One day of the ritual, in sequence. <a href="/stories/kuse-aunsi/">Read the story →</a></p></div>
    <p class="intro">Kuse Aunsi is the day sons honour their late fathers. At the riverbank: bathing, thread, offerings and the crowd that gathers around them.</p>
    <div class="series">
{ka}
    </div>
  </div></section>

  <section id="stories"><div class="wrap">
    <div class="head"><h2>Stories</h2><p>First-hand photo stories from Kathmandu. <a href="/stories/">All stories →</a></p></div>
    <div class="scards">
      <a class="scard" href="/stories/indra-jatra-2023-kilagal/"><img src="images/ij-08.jpg" alt="Pulukisi moving through the crowd under torchlight in Kilagal, Indra Jatra 2023" loading="lazy"><p class="k">Kilagal · 2023</p><h3>Kilagal, in the rain: the last night of Indra Jatra 2023</h3><p>Kumari’s chariot and Pulukisi on a rainy last night.</p></a>
      <a class="scard" href="/stories/uttar-bahini-returning/"><img src="images/ub-01w.jpg" alt="Uttar Bahini riverbank and pavilion on the Bagmati at Gokarneshwor under winter fog" loading="lazy"><p class="k">Uttar Bahini · Ongoing</p><h3>Uttar Bahini, Returning</h3><p>The same places in summer and in winter fog.</p></a>
      <a class="scard" href="/stories/santaneshwor-mahadev-lalitpur-black-and-white/"><img src="images/sm-08.jpg" alt="Plane descending towards Tribhuvan International Airport, Kathmandu, seen from Santaneshwor Mahadev, in black and white" loading="lazy"><p class="k">Santaneshwor Mahadev · 2026</p><h3>Around Santaneshwor Mahadev: the valley in black and white</h3><p>Clouds on the hills, seen from a Lalitpur hilltop.</p></a>
      <a class="scard" href="/stories/pashupatinath-135mm-winter-morning/"><img src="images/pw-04.jpg" alt="Man and monkey crossing a bridge over the Bagmati at Pashupatinath, Kathmandu, in black and white" style="object-position:50% 64%" loading="lazy"><p class="k">Pashupatinath · 2026</p><h3>One lens, one winter morning at Pashupatinath</h3><p>A photo walk with only a 135mm, in minimal frames.</p></a>
      <a class="scard" href="/stories/kuse-aunsi/"><img src="images/ka-05.jpg" alt="Man praying at Gokarneshwor, Kathmandu, on Kuse Aunsi" loading="lazy"><p class="k">Gokarneshwor · 2023</p><h3>Kuse Aunsi at Gokarneshwor: rain, river and remembering fathers</h3><p>A pre-dawn start on Nepal's Father's Day.</p></a>
    </div>
  </div></section>

  <section id="portrait"><div class="wrap">
    <div class="head"><h2>Portrait &amp; Fashion</h2><p>Creative lighting, outdoor portraits and catalogue work.</p></div>
    {rows(PORTRAIT, 'rows pgrid')}
  </div></section>

  <section id="realestate"><div class="wrap">
    <div class="head"><h2>Real Estate &amp; Hospitality</h2><p>Hotels, resorts, venues and private residences.</p></div>
    {rows(REALESTATE)}
  </div></section>

  <section id="about"><div class="wrap about">
    <div>
      <h2>About</h2>
      <p class="lead">I picked up a camera in 2011 and taught myself, with no one around me in the field to show the way.</p>
      <div class="bio">
        <p>Kathmandu is where I live and where most of my work is made: its streets, rituals and the people who keep them alive. I started with single frames, waiting for light and a moment to line up, and over time began working in series, following one ritual or one place until it tells a fuller story.</p>
        <p>Since 2016 I have also run my own studio, photographing weddings, portraits and commercial work, which taught me to work with people and light under pressure.</p>
        <p>Lately I have been looking at what sits quietly beside the thing a place is known for: the small, overlooked moments around the famous ones.</p>
      </div>
    </div>
    <div><p class="rhead">Selected recognition</p><ul>
      <li><b>2025</b> Contributor, <em>A Day on the Streets of Kathmandu</em> (DOTSO), led by Kevin Unger</li>
      <li><b>2020</b> <a href="https://myrepublica.nagariknetwork.com/news/chitrakar-bags-ime-global-ime-bank-photo-of-the-year-award" target="_blank" rel="noopener">First Prize, City Express Culture and Tourism category, IME–Global IME Bank Nepal Photo Contest 2076, Photo Journalist Club Nepal ↗</a></li>
      <li><b>2020</b> Group exhibition, Nepal Art Council, Kathmandu, touring Pokhara, Bhairahawa, Nepalgunj, Dhangadhi and Biratnagar</li>
      <li><b>2018</b> <a href="https://www.nationalgeographic.com/travel/article/street-scenes-around-the-world-your-shot" target="_blank" rel="noopener">Featured in National Geographic online, “25 Captivating Pictures of Street Scenes Around the World” ↗</a></li>
      <li><b>2017</b> Bisket Jatra photo exhibition, Madhyapur Thimi</li>
      <li><b>2016</b> Panauti photo exhibition, School of Creative Communications, Kupondole</li>
      <li><b>2016–</b> Founder, Subha Sait Multimedia, Kathmandu</li>
    </ul></div>
  </div></section>

  <section id="contact" class="contact"><div class="wrap cgrid">
    <div>
      <h2 style="margin-bottom:22px">Contact</h2>
      <p class="lead2">For assignments, commissions, collaborations or editing work, send a message and I'll reply within a day or two.</p>
      <div class="links">
        <a href="https://www.instagram.com/subir_thapa/" target="_blank" rel="noopener">Instagram — @subir_thapa</a>
        <a href="https://www.instagram.com/portrait.st/" target="_blank" rel="noopener">Instagram — @portrait.st</a>
        <span>Kathmandu, Nepal · available in Nepal and abroad</span>
      </div>
    </div>
    <form id="inq" class="inq" action="https://api.web3forms.com/submit" method="POST">
      <input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
      <input type="hidden" name="subject" value="New inquiry from subirthapa.github.io">
      <input type="hidden" name="from_name" value="Subir Thapa website">
      <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off">
      <label>Name<input type="text" name="name" required autocomplete="name"></label>
      <label>Email<input type="email" name="email" required autocomplete="email"></label>
      <label>Inquiry type
        <select name="inquiry_type" required>
          <option value="" disabled selected>Choose one</option>
          <option>Documentary / assignment</option>
          <option>Portrait &amp; fashion</option>
          <option>Real estate &amp; hospitality</option>
          <option>Photo editing &amp; retouching</option>
          <option>Collaboration / other</option>
        </select>
      </label>
      <label>Message<textarea name="message" rows="5" required></textarea></label>
      <button type="submit">Send inquiry</button>
      <p class="fmsg" role="status" aria-live="polite"></p>
    </form>
  </div></section>
</main>

<footer><div class="wrap">© Subir Thapa. All photographs are copyrighted and may not be used without permission.</div></footer>

<div id="lb" role="dialog" aria-label="Photo preview">
  <img alt="">
  <button class="x" aria-label="Close">✕</button><button class="p" aria-label="Previous">‹</button><button class="n" aria-label="Next">›</button>
  <div class="count"></div>
</div>

<script>
(function(){{
  var bg=document.querySelector('.burger'),nv=document.querySelector('nav');
  function tog(o){{bg.classList.toggle('open',o);nv.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''}}
  bg.addEventListener('click',function(){{tog(!nv.classList.contains('open'))}});
  nv.addEventListener('click',function(e){{if(e.target.tagName==='A')tog(false)}});
  var links=[].slice.call(document.querySelectorAll('nav a'));
  function spy(){{var cur='';links.forEach(function(a){{var h=a.getAttribute('href'),t=h.charAt(0)==='#'?document.querySelector(h):null;if(t&&t.getBoundingClientRect().top<120)cur=h}});links.forEach(function(a){{a.classList.toggle('on',a.getAttribute('href')===cur)}})}}
  window.addEventListener('scroll',spy,{{passive:true}});spy();
  var f=document.getElementById('inq');
  if(f){{f.addEventListener('submit',function(e){{
    e.preventDefault();var b=f.querySelector('button'),m=f.querySelector('.fmsg');
    b.disabled=true;m.textContent='Sending…';
    fetch(f.action,{{method:'POST',headers:{{'Accept':'application/json'}},body:new FormData(f)}})
      .then(function(r){{return r.json()}})
      .then(function(d){{if(d.success){{f.reset();m.textContent='Thank you, your message has been sent. I will reply soon.'}}else{{m.textContent='Sorry, that did not go through. Please try again or message me on Instagram.'}}}})
      .catch(function(){{m.textContent='Sorry, that did not go through. Please try again or message me on Instagram.'}})
      .finally(function(){{b.disabled=false}});
  }})}}
  var lb=document.getElementById('lb'),im=lb.querySelector('img'),ct=lb.querySelector('.count'),list=[],i=0;
  function show(){{im.src=list[i].src;ct.textContent=(i+1)+' / '+list.length}}
  document.querySelectorAll('.row figure,.series figure,.grid figure').forEach(function(f){{
    f.addEventListener('click',function(){{list=[].slice.call(f.closest('.rows,.grid,.series').querySelectorAll('figure img'));i=list.indexOf(f.querySelector('img'));show();lb.classList.add('on');document.body.style.overflow='hidden'}})
  }});
  function close(){{lb.classList.remove('on');document.body.style.overflow=''}}
  function step(d){{i=(i+d+list.length)%list.length;show()}}
  lb.querySelector('.x').onclick=close;lb.querySelector('.p').onclick=function(e){{e.stopPropagation();step(-1)}};lb.querySelector('.n').onclick=function(e){{e.stopPropagation();step(1)}};
  lb.addEventListener('click',function(e){{if(e.target===lb)close()}});
  document.addEventListener('keydown',function(e){{if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')step(-1);if(e.key==='ArrowRight')step(1)}});
  var sx=null;lb.addEventListener('touchstart',function(e){{sx=e.touches[0].clientX}},{{passive:true}});
  lb.addEventListener('touchend',function(e){{if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)step(dx<0?1:-1);else if(e.target===lb)close();sx=null}});
  document.addEventListener('contextmenu',function(e){{if(e.target.tagName==='IMG')e.preventDefault()}});
  document.querySelectorAll('img').forEach(function(x){{x.draggable=false}});
}})();
</script>
<script>(function(){{var h=location.hash;if(!h||h.length<2)return;var t=document.getElementById(h.slice(1));if(!t)return;var moved=false;['touchstart','wheel','keydown'].forEach(function(e){{addEventListener(e,function(){{moved=true}},{{once:true,passive:true}})}});var de=document.documentElement;de.style.scrollBehavior='auto';function go(){{if(!moved)t.scrollIntoView({{block:'start',behavior:'instant'}})}};go();addEventListener('DOMContentLoaded',go);addEventListener('load',function(){{go();setTimeout(function(){{go();de.style.scrollBehavior=''}},600)}});[300,1000,2500,4000].forEach(function(ms){{setTimeout(go,ms)}})}})();</script>
</body>
</html>
'''
open('index.html', 'w').write(html)
print('ok')
