/*
 * Sticky riba igal lehel: tagasi, lehe pealkiri, viited. Õppetunnil lisandub valik, eelmine ja järgmine
 * ning edenemine. Juurtee tuleb selle skripti src-ist (nt "../assets/nav.js" annab "../").
 * Õppetundide loend on siin, sest file:// ei luba indeksit lugeda.
 */
(function () {
  var TUNNID = [
    ["0001-luba-on-frontmatter.html", "Luba elab frontmatter'is, mitte tekstis"],
    ["0002-juhendite-kihid.html", "Juhendite kihid: kes loeb mida"],
    ["0003-konteksti-eelarve.html", "Konteksti eelarve: mis kuulub juhendisse"],
    ["0004-plaan-enne-koodi.html", "Plaan enne koodi"],
    ["0005-kontrolltsukkel.html", "Kontrolltsükkel"],
    ["0006-rollid-ja-load.html", "Rollid ja load"],
    ["0007-mudeli-valik.html", "Mudeli valik"],
    ["0008-sessiooni-hugieen.html", "Sessiooni hügieen"],
    ["0009-load-ja-saladused.html", "Load ja saladused"],
    ["0010-sisend-ja-oigused.html", "Ebausaldusväärne sisend ja minimaalsed õigused"],
    ["0011-uhtlus-projektides.html", "Ühtlus projektides"],
    ["0012-mootmine.html", "Mõõtmine: kas AI aitab"],
    ["0013-juhend-on-hupotees.html", "Juhend on hüpotees: mõõda ühe tööga"],
    ["0014-pikad-ulesanded.html", "Pikad ülesanded: harness, progressifail ja üks samm korraga"],
    ["0015-arendusvoog-ja-sisseviimine.html", "Arendusvoog ja sisseviimine"],
    ["0016-lead-ja-failid.html", "Lead ja failid"],
    ["0017-kontekst-tuhi-projekt.html", "Tühi projekt kontekstipõhiselt: stack ja alus"],
    ["0018-kontekst-suur-migratsioon.html", "Suur migratsioon kontekstipõhiselt: faasid ja agendid"],
    ["0019-spec-enne-koodi.html", "Spec enne koodi: mõisted ja tasemed"],
    ["0020-spec-kirjutamine.html", "Spec kirjutamine"],
    ["0021-spec-kit-labor.html", "Spec-kit praktikas"],
    ["0022-tuhi-projekt-stack-ja-alus.html", "Tühi projekt spec-kit'iga: stack ja alus"],
    ["0023-spec-kit-olemasoleval-koodil.html", "Spec-kit olemasoleval koodil"],
    ["0024-spec-kit-versioonid-ja-hooldus.html", "Spec-kit versioonid, muutmine ja hooldus"],
    ["0025-spec-kit-workflow.html", "Spec-kit workflow: automaatne voog ja inimkinnitus"],
    ["0026-suur-migratsioon.html", "Suur migratsioon spec-kit'iga: faasid, characterization testid, moodulid"],
    ["0027-pilet-plaaniks.html", "Pilet plaaniks: ticket-plan praktikas"],
    ["0028-voordlus-ja-otsus.html", "Võrdlus, eelised ja otsus"]
  ];

  var POHILISED = [
    ["reference/arendusvoog.html", "Arendusvoog algusest jätkuni"],
    ["reference/sisseviimine.html", "Sisseviimine olemasolevasse projekti"],
    ["reference/projekti-struktuur.html", "Projekti struktuur"],
    ["reference/lead-ja-juhtimine.html", "Lead ja juhtimine"],
    ["reference/agendi-ja-skilli-formaat.html", "Agendid ja skillid: formaadid"],
    ["reference/spec-driven.html", "Spec-driven arendus"],
    ["reference/katsetused.html", "Katsete register: spec-kit, tulemused ja krediidid"]
  ];

  var skript = document.currentScript;
  var juur = skript ? skript.getAttribute("src").replace(/assets\/nav\.js$/, "") : "";
  var page = location.pathname.split("/").pop();
  var i = -1;
  TUNNID.forEach(function (t, j) { if (t[0] === page) { i = j; } });
  var onTunnis = i >= 0;

  function el(tag, attrs, tekst) {
    var e = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    if (tekst) { e.textContent = tekst; }
    return e;
  }

  function loend(lingid) {
    var ul = el("ul");
    lingid.forEach(function (l) {
      var li = el("li");
      li.appendChild(el("a", { href: juur + l[0] }, l[1]));
      ul.appendChild(li);
    });
    return ul;
  }

  var riba = el("nav", { "class": "ribanav", "aria-label": "Lehe navigatsioon" });
  var sisu = el("div", { "class": "ribanav-sisu" });
  riba.appendChild(sisu);

  var tagasi = el("button", { type: "button", "class": "ribanav-tagasi", title: "Mine eelmisele lehele" }, "← Tagasi");
  tagasi.addEventListener("click", function () {
    if (history.length > 1) { history.back(); } else { location.href = juur + "index.html"; }
  });
  sisu.appendChild(tagasi);

  if (!(page === "index.html" && juur === "")) {
    sisu.appendChild(el("a", { href: juur + "index.html" }, "Kursus"));
  }

  var state = onTunnis && window.Edenemine ? window.Edenemine.load() : {};

  if (onTunnis) {
    if (i > 0) {
      sisu.appendChild(el("a", { href: TUNNID[i - 1][0] }, "← " + TUNNID[i - 1][0].slice(0, 4)));
    }
    var valik = el("select", { "aria-label": "Vali õppetund" });
    TUNNID.forEach(function (t, j) {
      var key = t[0].replace(/\.html$/, "");
      var l = state[key] || {};
      var valmis = l.total > 0 && Object.keys(l.quizzes || {}).length >= l.total;
      var o = el("option", { value: t[0] }, t[0].slice(0, 4) + ". " + t[1] + (valmis ? " ✓" : ""));
      if (j === i) { o.selected = true; }
      valik.appendChild(o);
    });
    valik.addEventListener("change", function () { location.href = valik.value; });
    sisu.appendChild(valik);
    if (i < TUNNID.length - 1) {
      sisu.appendChild(el("a", { href: TUNNID[i + 1][0] }, TUNNID[i + 1][0].slice(0, 4) + " →"));
    }
  } else {
    var h1 = document.querySelector("h1");
    sisu.appendChild(el("span", { "class": "ribanav-pealkiri" }, h1 ? h1.textContent.trim() : document.title));
  }

  sisu.appendChild(el("a", { href: juur + "vaade/index.html" }, "Failid"));

  if (onTunnis) {
    var edenemine = el("span", { "class": "ribanav-edenemine" });
    var edenemineRiba = el("span", { "class": "ribanav-edenemine-riba" });
    var edenemineTaitmine = el("span", {});
    edenemineRiba.appendChild(edenemineTaitmine);
    var edenemineTekst = el("span", {});
    edenemine.appendChild(edenemineRiba);
    edenemine.appendChild(edenemineTekst);
    var kviise = document.querySelectorAll(".quiz").length || 3;

    var uuendaEdenemine = function () {
      var s = (window.Edenemine.load()[page.replace(/\.html$/, "")] || {}).quizzes || {};
      var vastatud = Object.keys(s).length;
      var oiged = Object.keys(s).filter(function (k) { return s[k] && s[k].ok; }).length;
      edenemineTaitmine.style.width = Math.round((vastatud / kviise) * 100) + "%";
      edenemineTekst.textContent = "Kviisid " + vastatud + " / " + kviise + ", õigesti " + oiged;
    };
    uuendaEdenemine();
    document.querySelectorAll(".quiz").forEach(function (q) {
      q.addEventListener("quiz:answered", function () { setTimeout(uuendaEdenemine, 0); });
    });
    sisu.appendChild(edenemine);
  }

  var menu = el("details", { "class": "ribanav-viited" });
  menu.appendChild(el("summary", {}, "Viited"));
  var paneel = el("div", { "class": "ribanav-paneel" });
  if (onTunnis) {
    var viited = document.getElementById("viited");
    var ul = viited ? viited.nextElementSibling : null;
    while (ul && ul.tagName !== "UL" && ul.tagName !== "H2") { ul = ul.nextElementSibling; }
    if (ul && ul.tagName === "UL") {
      paneel.appendChild(el("h3", {}, "Edasi lugemiseks"));
      paneel.appendChild(ul.cloneNode(true));
    }
  }
  paneel.appendChild(el("h3", {}, "Põhilised referentsid"));
  paneel.appendChild(loend(POHILISED));
  menu.appendChild(paneel);
  sisu.appendChild(menu);

  // Viited sulgub, kui vajutad mujale või Escape'i.
  document.addEventListener("click", function (e) {
    if (menu.open && !menu.contains(e.target)) { menu.open = false; }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { menu.open = false; }
  });

  document.body.insertBefore(riba, document.body.firstChild);
})();
