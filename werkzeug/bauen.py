"""Baut die Cosima-Website aus v3.html als mehrseitige Seite:
index, anlage, mitgliedschaft, training, vereinsleben, partner, kontakt, impressum, datenschutz.
Gemeinsam: css/cosima.css, js/cosima.js, fonts/archivo.woff2.

Aufruf im Hauptordner des Repositorys:  python3 werkzeug/bauen.py
Kopfzeile, Menü, Fußzeile, Texte und CSS stehen in werkzeug/vorlage.html,
die Rechtstexte in werkzeug/rechtstext-impressum.html und rechtstext-datenschutz.html."""
import re, os, shutil
S = os.path.dirname(os.path.abspath(__file__))
Z = os.path.join(S, '..', 'cosima-website')

G = [('4/5','Ein Platz wird am Morgen abgezogen','Spieler beim Aufschlag'),('3/2','Doppel im Ballwechsel','Schuhe, Schläger und Ball auf einem Sandplatz'),
     ('4/5','Ball auf der Grundlinie','Spielerin auf dem Platz, von oben fotografiert'),('3/2','Die Terrasse am Mittag','Tennisball im Schatten'),
     ('4/5','Jugendtraining am Netz','Spielerin mit Schläger und Bällen'),('3/2','Der Eingang an der Cosimastraße','Spielerin sitzt auf dem Platz zwischen Bällen'),
     ('4/5','Schläger an der Bank am Platzrand','Schläger und Ball auf der Linie'),('3/2','Die Plätze im Abendlicht','Schläger und Ball auf blauem Untergrund')]
gal = '\n      '.join(f'<figure class="bild" style="--ar:{a}"><div class="bild__flaeche"><img src="img/fotos/galerie-{i}.jpg" alt="{alt}" loading="lazy" draggable="false"></div><figcaption class="bild__hinweis" aria-hidden="true">Beispielfoto (Unsplash) · später: {t}</figcaption></figure>' for i, (a, t, alt) in enumerate(G, 1))
src = open(S + '/vorlage.html', encoding='utf-8').read().replace('{{GALERIE}}', gal)

def zwischen(a, b, s=src, mit_b=True):
    i = s.index(a); j = s.index(b, i) + (len(b) if mit_b else 0); return s[i:j]

# ---------- CSS ----------
css_teile = re.findall(r'<style>\n?(.*?)</style>', src, flags=re.S)
font = css_teile[0].replace('{{ARCHIVO}}', '')
font = re.sub(r'url\(data:font/woff2;base64,\)', 'url("../fonts/archivo.woff2")', font)
assert '../fonts/archivo.woff2' in font, font[:200]
css = font.strip() + '\n' + css_teile[1]
css = css.replace('.bild.geladen .bild__hinweis{display:block}', '.bild.geladen .bild__hinweis{display:block}')
css += '''
/* ---------------- Unterseiten ---------------- */
.unterseite .kopf__in{animation:none!important}
.seitenkopf{padding:calc(var(--kopf) + clamp(56px,8vw,128px)) 0 clamp(48px,6vw,96px)}
.pfad ol{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0 0 28px;padding:0;font-size:.875rem;color:var(--grau)}
.pfad li+li::before{content:"/";margin-right:8px}
.pfad a{text-decoration:none}.pfad a:hover{text-decoration:underline}
.seitenkopf h1{font-size:clamp(2.75rem,7vw,6rem);line-height:.98;letter-spacing:-.035em;font-weight:500;max-width:14em}
.seitenkopf p{margin:28px 0 0;max-width:34em;font-size:clamp(1.125rem,1.5vw,1.375rem);line-height:1.45;color:var(--grau)}
@media (prefers-reduced-motion:no-preference){.seitenkopf h1{animation:auf 1s cubic-bezier(.2,.7,.15,1) both}.seitenkopf p{animation:auf 1s cubic-bezier(.2,.7,.15,1) .12s both}}
.mappe__haupt a[aria-current]{color:var(--grau)}
.kopf__mitglied[aria-current]{font-weight:600}

/* Weiter zur nächsten Seite */
.weiter{border-top:1px solid var(--linie)}
.weiter a{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px 24px;padding-block:clamp(40px,5vw,80px);text-decoration:none}
.weiter small{display:block;width:100%;font-size:.9375rem;color:var(--grau)}
.weiter b{font-weight:500;font-size:clamp(1.75rem,3.4vw,3rem);letter-spacing:-.025em;line-height:1.1}
.weiter span{font-size:clamp(1.5rem,3vw,2.5rem);width:1em;height:1em;transition:transform .35s cubic-bezier(.7,0,.2,1)}
.weiter a:hover b{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.15em}
.weiter a:hover span{transform:translateX(8px)}

/* Überblick auf der Startseite */
.ueberblick ul{list-style:none;margin:40px 0 0;padding:0}
.ueberblick li{border-top:1px solid var(--linie)}
.ueberblick li:last-child{border-bottom:1px solid var(--linie)}
.ueberblick a{display:grid;grid-template-columns:1fr auto;gap:6px 24px;align-items:baseline;padding:24px 0;text-decoration:none}
.ueberblick b{font-weight:500;font-size:clamp(1.375rem,2.4vw,2rem);letter-spacing:-.02em;line-height:1.15}
.ueberblick small{grid-column:1;color:var(--grau);font-size:.9375rem}
.ueberblick i{font-style:normal;grid-row:1/3;grid-column:2;align-self:center;font-size:1.5rem;width:1em;height:1em;transition:transform .35s cubic-bezier(.7,0,.2,1)}
.ueberblick a:hover b{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.15em}
.ueberblick a:hover i{transform:translateX(6px)}
@media (min-width:900px){.ueberblick a{grid-template-columns:minmax(0,5fr) minmax(0,6fr) auto}.ueberblick small{grid-column:2}.ueberblick i{grid-column:3}}

/* Rechtstexte */
.rechtstext{padding-bottom:var(--abschnitt)}
.rechtstext .w>*{max-width:44rem}
.rechtstext h2{font-size:1.375rem;letter-spacing:-.01em;margin:48px 0 12px}
.rechtstext h3{font-size:1.125rem;margin:28px 0 8px}
.rechtstext address{font-style:normal;margin-bottom:1em}
.rechtstext ul{padding-left:1.2em}
.platzhalter{background:#fff1a8;padding:0 .2em}
.hinweis-box{border-left:3px solid var(--schwarz);background:var(--papier);padding:16px 20px;margin-bottom:40px}
.hinweis-box p{margin:0}
'''
os.makedirs(Z + '/css', exist_ok=True); os.makedirs(Z + '/fonts', exist_ok=True); os.makedirs(Z + '/js', exist_ok=True)
open(Z + '/css/cosima.css', 'w', encoding='utf-8').write(css)

# ---------- JS ----------
js = re.findall(r'<script>\n(/\* TERMINE PFLEGEN.*?)</script>', src, flags=re.S)[0]
def jr(a, b):
    global js; assert js.count(a) == 1, a[:60]; js = js.replace(a, b)
jr('  function k() { kopf.classList.toggle("hell", scrollY > held.offsetHeight - 80); }\n  k(); addEventListener("scroll", k, { passive: true }); addEventListener("resize", k);',
   '  if (held) {\n    var k = function () { kopf.classList.toggle("hell", scrollY > held.offsetHeight - 80); };\n    k(); addEventListener("scroll", k, { passive: true }); addEventListener("resize", k);\n  }')
jr('    var ziel = document.getElementById("brett");', '    var ziel = document.getElementById("brett");\n    if (!ziel) return;')
open(Z + '/js/cosima.js', 'w', encoding='utf-8').write(js)

# ---------- Rahmen ----------
kopf_html = src[:src.index('<!-- Schrift')]
oben = src[src.index('<body>') + len('<body>'):src.index('<main id="inhalt">')]
fuss = zwischen('<footer class="fuss">', '</footer>')

LINKS = {'#mitgliedschaft': 'mitgliedschaft.html', '#anlage': 'anlage.html', '#training': 'training.html',
         '#vereinsleben': 'vereinsleben.html', '#partner': 'partner.html', '#kontakt': 'kontakt.html',
         '#aktuelles': 'index.html#aktuelles', '#direkt': 'index.html#direkt', '#online': 'kontakt.html#online'}
def links(h):
    for a, b in LINKS.items(): h = h.replace(f'href="{a}"', f'href="{b}"')
    return h.replace('<a class="logo" href="#inhalt">', '<a class="logo" href="index.html">')

oben = links(oben)
# Leiste: „Club“ entfällt (Start = Logo), Mitgliedschaft steckt in „Mitglied werden“
oben = oben.replace('      <li><a href="#club">Club</a></li>\n', '')
oben = oben.replace('<li><a href="#club">Der Club</a></li>', '<li><a href="index.html">Startseite</a></li>')
oben = oben.replace('<li><a href="index.html#aktuelles">Schwarzes Brett</a></li>\n        <li><a href="index.html">Startseite</a></li>',
                    '<li><a href="index.html">Startseite</a></li>\n        <li><a href="index.html#aktuelles">Schwarzes Brett</a></li>')
assert 'href="#club"' not in oben
fuss = links(fuss).replace('<li><a href="mitgliedschaft.html">Mitglied werden</a></li>',
    '<li><a href="anlage.html">Die Anlage</a></li>\n        <li><a href="training.html">Training</a></li>\n        <li><a href="vereinsleben.html">Vereinsleben</a></li>\n        <li><a href="mitgliedschaft.html">Mitglied werden</a></li>')
fuss = fuss.replace('<li><a href="mailto:vorstand@cosima-tennis.de">E-Mail an den Vorstand</a></li>', '<li><a href="kontakt.html">Kontakt und Anfahrt</a></li>')

def seite(datei, titel, beschreibung, inhalt, start=False, aktiv=None):
    h = kopf_html
    h = re.sub(r'<title>.*?</title>', f'<title>{titel}</title>', h)
    h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + beschreibung, h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + beschreibung, h)
    url = 'https://cosima-tennis.de/' + ('' if start else datei)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + titel.split(' – ')[0] + (' – Cosima Tennis Club' if not start else ''), h)
    if not start:
        h = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', h, flags=re.S)
        h = re.sub(r'<script>\(function\(h\)\{h\.classList\.add\("js"\).*?</script>',
                   '<script>document.documentElement.classList.add("js","ohne-intro","unterseite");</script>', h)
    h += '<link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="css/cosima.css">\n</head>\n<body>'
    o = oben
    if not start:
        o = re.sub(r'<div class="vorhang".*?</div></div>\n', '', o, flags=re.S)
        o = o.replace('<header class="kopf">', '<header class="kopf hell">')
    if aktiv:
        for ziel in (aktiv,):
            o = o.replace(f'href="{ziel}">', f'href="{ziel}" aria-current="page">')
            o = o.replace(f'class="kopf__mitglied knopf" href="{ziel}"', f'class="kopf__mitglied knopf" href="{ziel}" aria-current="page"')
    html = h + o + '<main id="inhalt">\n' + inhalt + '\n</main>\n\n' + fuss + '\n\n<script src="js/cosima.js" defer></script>\n</body>\n</html>\n'
    assert '{{' not in html
    open(f'{Z}/{datei}', 'w', encoding='utf-8').write(html)
    return datei

def seitenkopf(titel, lead, tid, pfad=None):
    return (f'  <div class="seitenkopf"><div class="w">\n'
            f'    <nav class="pfad" aria-label="Sie sind hier"><ol><li><a href="index.html">Start</a></li><li aria-current="page">{pfad or titel}</li></ol></nav>\n'
            f'    <h1 id="{tid}">{titel}</h1>\n' + (f'    <p>{lead}</p>\n' if lead else '') + '  </div></div>\n')

def weiter(datei, name):
    return f'  <nav class="weiter" aria-label="Nächste Seite"><div class="w"><a href="{datei}"><small>Weiter</small><b>{name}</b><span class="pfeil" aria-hidden="true"></span></a></div></nav>\n'

def sec(anfang):
    i = src.index(anfang); j = src.index('\n  </section>', i) + len('\n  </section>'); return links(src[i:j]) + '\n'

held = links(zwischen('  <section class="held"', '\n  </section>')) + '\n'
direkt, brett, club = sec('  <section id="direkt"'), sec('  <section id="aktuelles"'), sec('  <section id="club"')
mitglieder = sec('  <section class="mitglieder')
anlage, mitglied = sec('  <section id="anlage"'), sec('  <section id="mitgliedschaft"')
training, verein = sec('  <section id="training"'), sec('  <section id="vereinsleben"')
galerie, partner, kontakt = sec('  <section id="einblicke"'), sec('  <section id="partner"'), sec('  <section id="kontakt"')
pause = zwischen('  <div class="pause">', '</figure></div>\n  </div>') + '\n'

def zwischentitel(block, text):
    i = block.index('<div class="w'); j = block.index('>', i) + 1
    return block[:j] + f'\n      <h2 class="vh">{text}</h2>' + block[j:]

def ohne(block, muster):
    neu, n = re.subn(muster, '', block, count=1, flags=re.S); assert n == 1, muster; return neu

# ---------- Seiten ----------
ueberblick = '''  <section class="ueberblick abschnitt" style="padding-top:0" aria-labelledby="ueberblick-titel">
    <div class="w">
      <div class="g liste-kopf">
        <h2 id="ueberblick-titel">Alles über den Club</h2>
        <p class="leise">Anlage, Mitgliedschaft, Training und Vereinsleben, jeweils auf einer eigenen Seite.</p>
      </div>
      <ul>
        <li><a href="anlage.html"><b>Die Anlage</b><small>Sieben Sandplätze, die Clubterrasse und Fotos</small><i class="pfeil" aria-hidden="true"></i></a></li>
        <li><a href="mitgliedschaft.html"><b>Mitgliedschaft</b><small>In drei Schritten zur Mitgliedschaft, alle Jahresbeiträge</small><i class="pfeil" aria-hidden="true"></i></a></li>
        <li><a href="training.html"><b>Training</b><small>Tennisschule Mazany und Anmeldung über Sportision</small><i class="pfeil" aria-hidden="true"></i></a></li>
        <li><a href="vereinsleben.html"><b>Vereinsleben</b><small>Feste, Turnier, Kindercamps und Termine</small><i class="pfeil" aria-hidden="true"></i></a></li>
        <li><a href="partner.html"><b>Partner</b><small>Unternehmen, die den Verein unterstützen</small><i class="pfeil" aria-hidden="true"></i></a></li>
        <li><a href="kontakt.html"><b>Kontakt und Anfahrt</b><small>Adresse, Tram und Bus, Karte</small><i class="pfeil" aria-hidden="true"></i></a></li>
      </ul>
    </div>
  </section>
'''
club_start = club.replace('</div>\n      <figure', '<a class="textlink" href="anlage.html">Die Anlage ansehen</a>\n      </div>\n      <figure', 1)
seite('index.html', 'Cosima Tennis Club München – Sieben Sandplätze in Oberföhring',
      'Cosima Tennis Club e.V. in München-Oberföhring: sieben gepflegte Sandplätze in einer windstillen Senke, bewirtete Clubterrasse, Training und Mitgliedschaft. Im Sommer täglich 8 bis 22 Uhr.',
      held + '\n' + direkt + '\n' + brett + '\n' + club_start + '\n' + mitglieder + '\n' + ueberblick, start=True)

a = ohne(anlage, r'\n      <div class="g anlage__kopf">.*?</div>').replace('aria-labelledby="anlage-titel"', 'aria-label="Plätze und Terrasse"')
seite('anlage.html', 'Die Anlage – Cosima Tennis Club München',
      'Sieben Sandplätze in einer windstillen Senke in Oberföhring, bewirtete Clubterrasse, gut erreichbar mit Tram 16 und Bus.',
      seitenkopf('Die Anlage', 'Sieben Sandplätze, eingebettet in eine grüne Landschaft, dazu die Terrasse. Mit Tram, Bus und Auto gut erreichbar.', 'seite-titel')
      + a + '\n' + galerie + '\n' + weiter('mitgliedschaft.html', 'Mitglied werden'), aktiv='anlage.html')

m = mitglied.replace('<h2 id="mitglied-titel">Mitglied werden</h2>\n        <p>Im Eintrittsjahr zahlen Erwachsene einen Willkommensbeitrag von 190&nbsp;€. Das erste Kind oder Enkelkind eines Vollmitglieds spielt bis 18 Jahre beitragsfrei.</p>',
                     '<h2 id="mitglied-titel">In drei Schritten</h2>')
assert 'In drei Schritten' in m
m = m.replace('class="mitglied abschnitt"', 'class="mitglied abschnitt" style="padding-top:0"')
seite('mitgliedschaft.html', 'Mitglied werden – Cosima Tennis Club München',
      'Mitglied im Cosima Tennis Club werden: Kontakt zum Vorstand, Aufnahmeantrag und alle Jahresbeiträge. Im Eintrittsjahr 190 € für Erwachsene.',
      seitenkopf('Mitglied werden', 'Im Eintrittsjahr zahlen Erwachsene einen Willkommensbeitrag von 190&nbsp;€. Das erste Kind oder Enkelkind eines Vollmitglieds spielt bis 18 Jahre beitragsfrei.', 'seite-titel', 'Mitgliedschaft')
      + m + '\n' + weiter('training.html', 'Tennis und Training'), aktiv='mitgliedschaft.html')

t = ohne(training, r'\n      <div class="g liste-kopf">.*?</div>').replace('aria-labelledby="training-titel"', 'aria-labelledby="seite-titel"').replace(' style="padding-top:0"', '')
t = zwischentitel(t, 'Angebote')
seite('training.html', 'Tennis und Training – Cosima Tennis Club München',
      'Tennistraining im Cosima Tennis Club: Tennisschule Mazany direkt auf der Anlage, Anmeldung über Sportision.',
      seitenkopf('Tennis und Training', 'Für den Einstieg, den Wiedereinstieg oder den Feinschliff: Training gibt es direkt auf der Anlage.', 'seite-titel', 'Training')
      + pause + '\n' + t + '\n' + weiter('vereinsleben.html', 'Vereinsleben'), aktiv='training.html')

v = ohne(verein, r'\n      <div class="g liste-kopf">.*?</div>').replace('aria-labelledby="verein-titel"', 'aria-labelledby="seite-titel"')
v = zwischentitel(v, 'Was im Club passiert')
seite('vereinsleben.html', 'Vereinsleben – Cosima Tennis Club München',
      'Vereinsleben im Cosima Tennis Club: Grill & Chill Abend, Sommerfest mit Doppelturnier, Kinder-Sommercamp und die Termine des Jahres.',
      seitenkopf('Vereinsleben', 'Zum Clubjahr gehören Abende auf der Terrasse, ein Sommerfest mit Turnier und Camps für Kinder. So sah das Jahr 2026 aus:', 'seite-titel')
      + v + '\n' + weiter('partner.html', 'Partner'), aktiv='vereinsleben.html')

pa = ohne(partner, r'\n      <div class="g liste-kopf">.*?</div>').replace('aria-labelledby="partner-titel"', 'aria-labelledby="seite-titel"')
pa = zwischentitel(pa, 'Unsere Partner')
seite('partner.html', 'Partner – Cosima Tennis Club München',
      'Partner und Unterstützer des Cosima Tennis Clubs in München-Oberföhring, und wie Ihr Unternehmen Partner werden kann.',
      seitenkopf('Partner', 'Diese Unternehmen unterstützen den Cosima Tennis Club.', 'seite-titel')
      + pa + '\n' + weiter('kontakt.html', 'Kontakt und Anfahrt'), aktiv='partner.html')

k = kontakt.replace('      <h2 id="kontakt-titel">Kontakt und Anfahrt</h2>\n', '').replace('aria-labelledby="kontakt-titel"', 'aria-labelledby="seite-titel"').replace('class="kontakt abschnitt"', 'class="kontakt abschnitt" style="border-top:0;padding-top:0"')
k = zwischentitel(k, 'Adresse und Anreise')
seite('kontakt.html', 'Kontakt und Anfahrt – Cosima Tennis Club München',
      'Cosima Tennis Club e.V., Cosimastraße 284, 81927 München. Tram 16, Bus 50, 189 und 232 bis St. Emmeram. Vorstand: vorstand@cosima-tennis.de.',
      seitenkopf('Kontakt und Anfahrt', 'Cosimastraße 284 in Oberföhring, gut erreichbar mit Tram, Bus und Auto.', 'seite-titel', 'Kontakt')
      + k, aktiv='kontakt.html')

# ---------- Rechtstexte aus den bisherigen Seiten übernehmen ----------
for datei, titel in (('impressum.html', 'Impressum'), ('datenschutz.html', 'Datenschutz')):
    alt = open(f'{S}/rechtstext-{datei}', encoding='utf-8').read()
    inner = re.search(r'<section class="abschnitt rechtstext"[^>]*>\s*<div class="wrap">(.*?)</div>\s*</section>', alt, flags=re.S).group(1)
    h1 = re.search(r'<h1>(.*?)</h1>', alt).group(1)
    seite(datei, f'{h1} – Cosima Tennis Club München', f'{h1} des Cosima Tennis Club e.V., München-Oberföhring.',
          seitenkopf(h1, '', 'seite-titel') + f'  <section class="rechtstext" aria-labelledby="seite-titel"><div class="w">{inner}</div></section>\n')
print('fertig')
