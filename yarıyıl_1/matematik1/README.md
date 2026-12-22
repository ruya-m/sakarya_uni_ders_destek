# Matematik 1 (MAT 111) konu anlatımları

Canlı adres: https://sau-matematik1.vercel.app

Statik site: `index.html` (ana sayfa) + `uniteler/*.html` (her ünite) + `assets/` (ortak bar, ilerleme takibi, ünite listesi).
Derleme adımı yok; Vercel dosyaları olduğu gibi yayınlar. Mimari `yarıyıl_1/fizik1/` ile aynıdır.

## Yayın
Vercel projesi `sau-matematik1` (ekip RYA-CYBER), Root Directory `yarıyıl_1/matematik1`.
`main` dalına her push otomatik yayınlanır.

## Yeni ünite eklemek
1. `araclar/sablon.html`'i `uniteler/NN-kisa-ad.html` olarak kopyala (NN = dersteki sıra, ör. `05-turev.html`) ve doldur.
   - Her alt başlık `section[id]` + `<h2><span class="n">N</span> Başlık</h2>`
   - Alıştırmalar `details.ans`
   - Zor problem `.hard[data-ans][data-tol]` > `.try .chk .fb` + `details.sol.locked`
2. `araclar/build.py` içindeki `UNITELER` listesine bir satır ekle (dosya, id, harita, kisa, bolum, ozet),
   `YAKINDA` listesinden aynı sıra numaralı konuyu sil.
3. `python3 araclar/build.py` çalıştır: alt başlıklar ve sayılar otomatik çıkar, tüm ünitelerin
   üst barı ve önceki/sonraki bağlantıları güncellenir.
4. Commit + push.

## Çalışma soruları
`calisma/` içinde PDF test seti ve `grafik-sorulari.html` (etkileşimli grafik çizme alıştırması) var.
Grafik sayfası `assets/mathjs-12.4.1.js` kullanır (math.js, Apache 2.0); ünite listesine ve `build.py`'ye bağlı değildir.

## İlerleme
Çözülen zor problemler, "bitirdim" işaretleri ve kaldığın yer yalnızca ziyaretçinin tarayıcısında
(`localStorage`, `m1:` önekli anahtarlar) tutulur. Sunucuya veri gitmez.
