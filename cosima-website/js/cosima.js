/* TERMINE PFLEGEN – nur kommende Termine eintragen, vergangene werden ausgeblendet.
   { titel, beginn: "JJJJ-MM-TT", ende (optional), text, anmeldung (optional) } */
const TERMINE = [
  // { titel: "Sommerfest", beginn: "2027-07-24", text: "Doppelturnier für Erwachsene, danach Abendbuffet.", anmeldung: "https://www.sportision.de/club/cosima-2" },
];

(function () {
  var ruhig = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Fotos erscheinen, sobald die Datei in img/fotos liegt */
  document.querySelectorAll(".bild img").forEach(function (img) {
    var fig = img.closest(".bild");
    function ok() { fig.classList.add("geladen"); }
    if (img.complete && img.naturalWidth) ok();
    else { img.addEventListener("load", ok); img.addEventListener("error", function () { img.remove(); }); }
  });

  /* Kopfzeile: über dem Foto hell auf dunkel, danach weiß */
  var kopf = document.querySelector(".kopf"), held = document.querySelector(".held");
  if (held) {
    var k = function () { kopf.classList.toggle("hell", scrollY > held.offsetHeight - 80); };
    k(); addEventListener("scroll", k, { passive: true }); addEventListener("resize", k);
  }

  /* Menü: klappt als Mappe auf */
  var knopf = document.querySelector(".menue-knopf"), mappe = document.getElementById("mappe"), wort = knopf.querySelector("span");
  function zu(fokus) { knopf.setAttribute("aria-expanded", "false"); wort.textContent = "Menü"; mappe.classList.remove("offen"); document.documentElement.classList.remove("menue-offen"); if (fokus) knopf.focus(); }
  function auf() { knopf.setAttribute("aria-expanded", "true"); wort.textContent = "Schließen"; mappe.classList.add("offen"); document.documentElement.classList.add("menue-offen"); setTimeout(function () { mappe.querySelector("a").focus({ preventScroll: true }); }, 80); }
  knopf.addEventListener("click", function () { knopf.getAttribute("aria-expanded") === "true" ? zu() : auf(); });
  mappe.addEventListener("click", function (e) { if (e.target.closest("a")) zu(); });
  document.querySelector(".schleier").addEventListener("click", function () { zu(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && mappe.classList.contains("offen")) zu(true); });

  /* Schwarzes Brett */
  (function () {
    var ziel = document.getElementById("brett");
    if (!ziel) return;
    function d(t) { var p = String(t || "").split("-"); return new Date(+p[0], (+p[1] || 1) - 1, +p[2] || 1); }
    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
    function mitLinks(p, text) {
      String(text || "").split(/(https?:\/\/[^\s]+)/).forEach(function (teil, i) {
        if (i % 2) { var a = el("a", "", teil.replace(/^https?:\/\//, "")); a.href = teil; a.target = "_blank"; a.rel = "noopener"; p.appendChild(a); }
        else p.appendChild(document.createTextNode(teil));
      });
    }
    function leer(t) { ziel.innerHTML = ""; ziel.appendChild(el("p", "brett__leer", t)); }
    fetch("daten/brett.json", { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (daten) {
      var heute = new Date(); heute.setHours(0, 0, 0, 0);
      var liste = (daten.aushaenge || []).filter(function (a) { return a.titel && (!a.bis || d(a.bis) >= heute); })
        .sort(function (a, b) { return (b.wichtig ? 1 : 0) - (a.wichtig ? 1 : 0) || d(b.datum) - d(a.datum); });
      if (!liste.length) return leer("Gerade hängt nichts aus.");
      var ul = el("ul", "aushaenge");
      liste.forEach(function (a) {
        var li = el("li"), t = el("time", "", d(a.datum).toLocaleDateString("de-DE", { day: "numeric", month: "long", year: "numeric" }));
        t.dateTime = a.datum; li.appendChild(t);
        var box = el("div"), h = el("h3");
        if (a.wichtig) h.appendChild(el("span", "wichtig", "Wichtig"));
        h.appendChild(document.createTextNode(a.titel)); box.appendChild(h);
        if (a.text) { var p = el("p"); mitLinks(p, a.text); box.appendChild(p); }
        li.appendChild(box); ul.appendChild(li);
      });
      ziel.innerHTML = ""; ziel.appendChild(ul);
    }).catch(function () { leer("Die Aushänge konnten gerade nicht geladen werden."); });
  })();

  /* Galerie */
  var spur = document.querySelector(".spur");
  if (spur) {
    var bilder = spur.querySelectorAll(".bild"), zahl = document.querySelector(".galerie__steuer output"),
        zur = document.querySelector('[data-richtung="-1"]'), vor = document.querySelector('[data-richtung="1"]');
    function index() { var l = spur.scrollLeft, best = 0; bilder.forEach(function (b, i) { if (b.offsetLeft - bilder[0].offsetLeft <= l + 10) best = i; }); return best; }
    function stand() { var i = index(), ende = spur.scrollLeft >= spur.scrollWidth - spur.clientWidth - 4; if (ende) i = bilder.length - 1; zahl.textContent = (i + 1) + " / " + bilder.length; zur.disabled = spur.scrollLeft < 4; vor.disabled = ende; }
    function geh(i) { i = Math.max(0, Math.min(bilder.length - 1, i)); spur.scrollTo({ left: bilder[i].offsetLeft - bilder[0].offsetLeft, behavior: ruhig ? "auto" : "smooth" }); }
    zur.addEventListener("click", function () { geh(index() - 1); });
    vor.addEventListener("click", function () { geh(index() + 1); });
    spur.addEventListener("scroll", stand, { passive: true }); addEventListener("resize", stand); stand();
    var x0 = null, s0, gezogen;
    spur.addEventListener("pointerdown", function (e) { if (e.pointerType !== "mouse") return; x0 = e.clientX; s0 = spur.scrollLeft; gezogen = false; spur.setPointerCapture(e.pointerId); spur.classList.add("zieht"); });
    spur.addEventListener("pointermove", function (e) { if (x0 === null) return; var d = e.clientX - x0; if (Math.abs(d) > 4) gezogen = true; spur.scrollLeft = s0 - d; });
    function los() { if (x0 === null) return; x0 = null; spur.classList.remove("zieht"); if (gezogen) geh(index() + (spur.scrollLeft - (bilder[index()].offsetLeft - bilder[0].offsetLeft) > spur.clientWidth * .15 ? 1 : 0)); }
    spur.addEventListener("pointerup", los); spur.addEventListener("pointercancel", los);
    spur.addEventListener("dragstart", function (e) { e.preventDefault(); });
  }

  /* Termine */
  var ziel = document.getElementById("termine");
  if (ziel) {
    var M = ["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"];
    var heute = new Date(); heute.setHours(0,0,0,0);
    var d = function (s) { var q = s.split("-").map(Number); return new Date(q[0], q[1]-1, q[2]); };
    var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); };
    var liste = TERMINE.filter(function (t) { return d(t.ende || t.beginn) >= heute; }).sort(function (a, b) { return d(a.beginn) - d(b.beginn); });
    if (!liste.length) {
      ziel.innerHTML = '<div class="kalender__leer"><p><strong>Der Kalender für 2027 steht noch nicht.</strong></p><p>Sobald die Termine feststehen, finden Sie sie hier. Anmeldungen laufen über <a href="https://www.sportision.de/club/cosima-2" target="_blank" rel="noopener">Sportision</a>.</p></div>';
    } else {
      ziel.innerHTML = '<ul class="termine">' + liste.map(function (t) {
        var a = d(t.beginn), e = t.ende ? d(t.ende) : null;
        var datum = a.getDate() + ". " + (e && e.getMonth() !== a.getMonth() ? M[a.getMonth()] + " " : "") + (e ? "bis " + e.getDate() + ". " + M[e.getMonth()] : M[a.getMonth()]);
        return '<li><time datetime="' + esc(t.beginn) + '">' + datum + '</time><span><b>' + esc(t.titel) + '</b><br>' + esc(t.text || "") + '</span>' +
          (t.anmeldung ? '<a href="' + esc(t.anmeldung) + '" target="_blank" rel="noopener">Anmelden<span class="vh"> zu ' + esc(t.titel) + '</span></a>' : '<span></span>') + '</li>';
      }).join("") + '</ul>';
    }
  }

  /* Google Maps erst nach Klick laden (DSGVO) */
  document.querySelectorAll("[data-karte]").forEach(function (box) {
    box.querySelector("button").addEventListener("click", function () {
      var f = document.createElement("iframe");
      f.src = box.dataset.karte; f.title = "Google-Maps-Karte: Cosima Tennis Club, Cosimastraße 284, München";
      f.loading = "lazy"; f.referrerPolicy = "no-referrer-when-downgrade"; f.allowFullscreen = true;
      box.querySelector(".karte__frage").remove(); box.appendChild(f); f.focus();
    });
  });

  document.querySelectorAll("[data-jahr]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
