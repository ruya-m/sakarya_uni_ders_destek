# Fizik 111 konu anlatımları

Statik site: `index.html` (ana sayfa) + `uniteler/*.html` (her ünite) + `assets/` (ortak bar, ilerleme takibi, ünite listesi) + `calisma/` (basılabilir PDF'ler: formül el kitapçığı, final soru seti, final konu anlatımı ve çözümleri).
Derleme adımı yok; Vercel dosyaları olduğu gibi yayınlar.

## Vercel'e alma

**Yol A: GitHub üzerinden (önerilen, her güncellemede otomatik yayın)**
1. Bu klasörü GitHub'da yeni bir depoya yükle (`git push`).
2. vercel.com → Add New → Project → depoyu seç.
3. Framework Preset: **Other**, Build Command: boş, Output Directory: boş (kök). Deploy.
4. Sonraki her `git push` siteyi kendiliğinden günceller.

**Yol B: Vercel CLI**
```
npm i -g vercel
cd fizik111-site
vercel          # ilk seferde hesaba bağlanır, önizleme adresi verir
vercel --prod   # canlı adres
```

## Yeni ünite eklemek
1. Ünitenin HTML dosyasını `uniteler/` içine koy (ör. `07-donme.html`).
2. `araclar/build.py` içindeki `UNITELER` listesine bir satır ekle, `YAKINDA` listesinden o konuyu sil.
3. `python3 araclar/build.py` çalıştır: alt başlıklar ve sayılar otomatik çıkar, tüm ünitelerin
   üst barı ve önceki/sonraki bağlantıları güncellenir.
4. Commit + push.

## İlerleme
Çözülen zor problemler, "bitirdim" işaretleri ve kaldığın yer yalnızca ziyaretçinin tarayıcısında
(`localStorage`, `f111:` önekli anahtarlar) tutulur. Sunucuya veri gitmez.
