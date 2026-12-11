/* Fizik 111 · ünite sayfası ortak betiği.
   İlerleme yalnızca ziyaretçinin kendi tarayıcısında (localStorage) tutulur; sunucuya hiçbir şey gitmez. */
(function () {
  var uid = document.body.getAttribute('data-unite');
  if (!uid || !window.F111) return;
  var S = {
    get: function (k, d) { try { var v = localStorage.getItem('f111:' + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('f111:' + k, JSON.stringify(v)); } catch (e) {} }
  };
  var u = window.F111.uniteler.filter(function (x) { return x.id === uid; })[0];
  if (!u) return;

  var hards = [].slice.call(document.querySelectorAll('.hard'));
  var prog = document.querySelector('.f111-prog');
  function solved() { return S.get('u:' + uid + ':cozulen', []); }
  function paint() {
    var n = solved().length;
    if (prog) prog.innerHTML = 'Zor problem: <b>' + n + '</b>/' + hards.length + (S.get('u:' + uid + ':bitti', false) ? ' · ✓ bitti' : '');
  }

  // Zor problemler: sayfanın kendi "Kontrol et" düğmesinden sonra sonucu oku.
  hards.forEach(function (h, i) {
    var btn = h.querySelector('.chk'), fb = h.querySelector('.fb');
    if (!btn || !fb) return;
    btn.addEventListener('click', function () {
      setTimeout(function () {
        if (!fb.classList.contains('ok')) return;
        var s = solved();
        if (s.indexOf(i) < 0) { s.push(i); S.set('u:' + uid + ':cozulen', s); paint(); }
      }, 0);
    });
  });

  // Bitirdim düğmesi
  var db = document.querySelector('.f111-donebtn');
  if (db) {
    var setBtn = function () { db.setAttribute('aria-pressed', S.get('u:' + uid + ':bitti', false) ? 'true' : 'false'); };
    setBtn();
    db.addEventListener('click', function () { S.set('u:' + uid + ':bitti', !S.get('u:' + uid + ':bitti', false)); setBtn(); paint(); });
  }
  paint();

  // Kaldığın yer: görünür olan son bölüm
  var last = { u: uid, sec: null, t: Date.now() };
  S.set('son', last);
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting && e.target.id) { last.sec = e.target.id; last.t = Date.now(); S.set('son', last); }
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    [].forEach.call(document.querySelectorAll('section[id]'), function (s) { io.observe(s); });
  }
})();
