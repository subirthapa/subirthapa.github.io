"""Builds index.html for Subir Thapa's portfolio. Run: python3 build.py"""
from PIL import Image

COVER = 'images/cover.jpg'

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
            ['pf-15', 'pf-16', 'pf-03', 'pf-08', 'pf-09'], ['pf-10', 'pf-11', 'pf-12', 'pf-13', 'pf-14']]

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Subir Thapa — Photographer, Kathmandu, Nepal</title>
<meta name="description" content="Subir Thapa is a photographer based in Kathmandu, Nepal: documentary, street and cultural work, and portrait and fashion photography.">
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
<style>
:root{{--bg:#0d0d0d;--text:#ece8e1;--muted:#8d877d;--line:#262421;--accent:#c9a56a}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
section{{scroll-margin-top:64px}}
body{{background:var(--bg);color:var(--text);font:16px/1.65 "Helvetica Neue",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}
img{{display:block;width:100%;height:auto;-webkit-user-drag:none;user-select:none;-webkit-touch-callout:none}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 28px}}
header{{position:sticky;top:0;z-index:10;background:rgba(13,13,13,.88);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}}
header .wrap{{display:flex;justify-content:space-between;align-items:center;height:64px}}
.name{{font-size:15px;letter-spacing:.32em;text-transform:uppercase;text-decoration:none}}
nav a{{font-size:13px;letter-spacing:.08em;color:var(--muted);text-decoration:none;margin-left:26px;padding-bottom:4px}}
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
.head{{display:flex;justify-content:space-between;align-items:baseline;gap:20px;margin-bottom:30px;flex-wrap:wrap}}
h2{{font-weight:400;font-size:13px;letter-spacing:.28em;text-transform:uppercase}}
.head p{{color:var(--muted);font-size:14px;max-width:56ch}}
.intro{{color:var(--muted);max-width:62ch;margin-bottom:30px;font-size:15px}}
/* justified rows */
.rows{{display:flex;flex-direction:column;gap:12px}}
.row{{display:flex;gap:12px}}
.row figure{{flex:var(--r) 1 0;min-width:0;cursor:zoom-in;overflow:hidden;background:#151515}}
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
  .name{{font-size:12px;letter-spacing:.14em}}nav a{{margin-left:12px;font-size:12px}}nav a .l,nav a.hide-m{{display:none}}
  .rows{{gap:6px}}.row{{flex-wrap:wrap;gap:6px}}.row figure{{flex:var(--r) 1 calc(var(--r) * 150px)}}
  .rows.pgrid{{display:grid;grid-template-columns:1fr 1fr;gap:6px}}.rows.pgrid .row{{display:contents}}.rows.pgrid figure{{aspect-ratio:2/3}}.rows.pgrid .row:last-child figure:last-child{{grid-column:span 2;aspect-ratio:4/5}}
  .rows.stack .row{{flex-direction:column}}.rows.stack .row figure{{flex:none}}
  .series{{grid-template-columns:1fr;gap:10px}}.series figure.tall{{grid-row:auto}}.series figure:last-child{{grid-column:auto}}
  .about{{grid-template-columns:1fr;gap:30px}}
  .grid{{columns:2 150px;column-gap:8px}}.grid figure{{margin-bottom:8px}}
  section{{padding:50px 0}}#lb .p,#lb .n{{display:none}}
}}
</style>
</head>
<body>
<header><div class="wrap">
  <a class="name" href="#work">Subir Thapa</a>
  <nav><a href="#documentary">Documentary</a><a href="#portrait">Portrait<span class="l"> &amp; Fashion</span></a><a href="#realestate">Real Estate</a><a href="#about" class="hide-m">About</a><a href="#contact" class="hide-m">Contact</a></nav>
</div></header>

<main>
  <div class="cover">
    <img src="{COVER}" alt="Cover photograph by Subir Thapa">
    <div class="t"><h1>Photographer based in<br>Kathmandu, Nepal.</h1><p>Documentary · Culture · Portrait</p></div>
    <a class="down" href="#work">SELECTED WORK ↓</a>
  </div>

  <section id="work"><div class="wrap">
    <div class="head"><h2>Street &amp; Culture</h2><p>Single images, mostly in and around Kathmandu.</p></div>
    {rows(STREET, 'rows stack')}
  </div></section>

  <section id="documentary"><div class="wrap">
    <div class="head"><h2>Documentary · Kuse Aunsi</h2><p>One day of the ritual, in sequence.</p></div>
    <p class="intro">Kuse Aunsi is the day sons honour their late fathers. At the riverbank: bathing, thread, offerings and the crowd that gathers around them.</p>
    <div class="series">
{ka}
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
      <p class="lead">I picked up a camera in 2011 and taught myself. Since 2016 I have run my own practice in Kathmandu, photographing people, ceremonies and the city.</p>
    </div>
    <ul>
      <li><b>2025</b> Contributor, <em>A Day on the Streets of Kathmandu</em> (DOTSO), led by Kevin Unger</li>
      <li><b>2020</b> First Prize, Culture and Tourism category, IME–Global IME Bank Nepal Photo Contest, Photo Journalist Club Nepal</li>
      <li><b>2020</b> Group exhibition, Nepal Art Council, Kathmandu, touring Pokhara, Bhairahawa, Nepalgunj, Dhangadhi and Biratnagar</li>
      <li><b>2018</b> Featured in National Geographic online, “25 Captivating Pictures of Street Scenes Around the World”</li>
      <li><b>2017</b> Bisket Jatra photo exhibition, Madhyapur Thimi</li>
      <li><b>2016</b> Panauti photo exhibition, School of Creative Communications, Kupondole</li>
      <li><b>2016–</b> Founder, Subha Sait Multimedia, Kathmandu</li>
    </ul>
  </div></section>

  <section id="contact" class="contact"><div class="wrap">
    <h2 style="margin-bottom:26px">Contact</h2>
    <a class="big" href="https://www.instagram.com/subir_thapa/" target="_blank" rel="noopener">@subir_thapa</a>
    <div class="links">
      <a href="https://www.instagram.com/subir_thapa/" target="_blank" rel="noopener">Instagram — personal</a>
      <a href="https://www.instagram.com/portrait.st/" target="_blank" rel="noopener">Instagram — portraits</a>
      <span>Kathmandu, Nepal · available for assignments in Nepal and abroad</span>
    </div>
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
  var links=[].slice.call(document.querySelectorAll('nav a'));
  function spy(){{var cur='';links.forEach(function(a){{var t=document.querySelector(a.getAttribute('href'));if(t&&t.getBoundingClientRect().top<120)cur=a.getAttribute('href')}});links.forEach(function(a){{a.classList.toggle('on',a.getAttribute('href')===cur)}})}}
  window.addEventListener('scroll',spy,{{passive:true}});spy();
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
</body>
</html>
'''
open('index.html', 'w').write(html)
print('ok')
