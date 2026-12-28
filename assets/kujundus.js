/*
 * Paigutuse valik: lai (1200 px, 4 kaarti reas) või kitsas (960 px, 3 kaarti reas).
 * Valik jääb selle brauseri localStorage'isse ja kehtib kõigil lehtedel.
 * Laadi head-is: valik rakendub enne lehe joonistamist. Nupp on indeksis (id="kujundus").
 */
(function () {
  var KEY = 'ai-kontekst:kujundus:v1';

  function valik() {
    try { return localStorage.getItem(KEY) === 'kitsas' ? 'kitsas' : 'lai'; } catch (e) { return 'lai'; }
  }

  function rakenda(v) {
    if (v === 'kitsas') { document.documentElement.setAttribute('data-kujundus', 'kitsas'); }
    else { document.documentElement.removeAttribute('data-kujundus'); }
  }

  rakenda(valik());

  document.addEventListener('DOMContentLoaded', function () {
    var nupp = document.getElementById('kujundus');
    if (!nupp) { return; }

    function silt() {
      nupp.textContent = valik() === 'kitsas' ? 'Lai paigutus (4 kaarti reas)' : 'Kitsam paigutus (3 kaarti reas)';
    }

    nupp.addEventListener('click', function () {
      var uus = valik() === 'kitsas' ? 'lai' : 'kitsas';
      try { localStorage.setItem(KEY, uus); } catch (e) { /* privaatrežiim */ }
      rakenda(uus);
      silt();
    });
    silt();
  });
})();
