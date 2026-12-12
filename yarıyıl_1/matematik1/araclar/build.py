#!/usr/bin/env python3
"""Matematik 1 (MAT 111) sitesi derleyicisi.

Yeni ünite eklemek:
  1. HTML dosyasını uniteler/ klasörüne koy: NN-kisa-ad.html (NN = dersteki sıra, ör. 05-turev.html).
     Başlangıç için araclar/sablon.html'i kopyala.
  2. Aşağıdaki UNITELER listesine bir satır ekle (dosya, id, harita etiketi, kısa ad,
     Thomas bölümü, özet) ve YAKINDA listesinden aynı sıra numaralı konuyu sil.
  3. `python3 araclar/build.py` çalıştır.
Ünitenin sıra numarası dosya adının başındaki NN'den okunur; ana sayfa hazır ve
yakında olan üniteleri bu numaraya göre tek sırada gösterir.
Betik her ünitenin başlığını, alt başlıklarını, alıştırma/zor problem sayılarını
kendisi çıkarır, assets/uniteler.js manifestini yazar ve her ünite sayfasına
üst bar + önceki/sonraki gezintisini (işaretçi yorumların arasına) yeniden yerleştirir.
Tekrar tekrar çalıştırmak güvenlidir.
"""
import html, json, re, sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
UDIR = KOK / "uniteler"

UNITELER = [
    dict(dosya="01-kumeler-sayilar.html", id="kumeler", harita="Sayılar", kisa="Kümeler, sayı kümeleri, denklem ve eşitsizlikler",
         bolum="Thomas §1.1",
         ozet="Küme işlemleri ve De Morgan, sayı kümelerinin neden genişlediği ve √2'nin irrasyonelliği, aralıklar ve mutlak değer, özdeşlik–denklem farkı, işaret tablosuyla eşitsizlik çözümü."),
    dict(dosya="04-limit-sureklilik.html", id="limit", harita="Limit", kisa="Limit ve süreklilik",
         bolum="Thomas §2.1–2.6",
         ozet="Bir fonksiyon bir noktaya varmadan nereye gidiyor? Limit kuralları, ε–δ tanımı, tek taraflı ve sonsuz limitler, 0/0 ve diğer belirsizlikler, süreklilik, ara değer teoremi."),
    dict(dosya="02-fonksiyonlar.html", id="fonksiyon", harita="Fonksiyon", kisa="Fonksiyonlar ve özellikleri",
         bolum="Thomas §1.3–1.5, §7.1",
         ozet="Tanım ve değer kümesi, fonksiyon aileleri ve modeller, kaydırma–ölçekleme, tek/çift/periyodik, bileşke, bire bir fonksiyon ve ters fonksiyon."),
    dict(dosya="03-trigonometrik-ozel.html", id="trig", harita="Özel fonk.", kisa="Trigonometrik, ters trigonometrik, hiperbolik ve özel fonksiyonlar",
         bolum="Thomas §1.6, §7.7–7.8",
         ozet="Radyan ve sinüzoit, toplam ve çarpım–toplam özdeşlikleri, arcsin/arccos/arctan ve atan2, cosh–sinh–tanh ve katener, mutlak değer, tam değer, işaret fonksiyonu."),
    dict(dosya="05-turev-kurallar.html", id="turev", harita="Türev", kisa="Türev kavramı ve türev alma kuralları",
         bolum="Thomas §2.7, §3.1–3.5, §7.2–7.3",
         ozet="Teğet ve anlık hız, türevin limit tanımı ve türevlenebilirlik, kuralların tanımdan ispatı, değişim oranı (hız, ivme, akım), trigonometrik türevler, zincir kuralı, eˣ ve ln x."),
    dict(dosya="06-kapali-turev.html", id="kapali", harita="Kapalı türev", kisa="Yüksek mertebe ve kapalı türev; teğet ve normal",
         bolum="Thomas §3.2, §3.5–3.6, §7.1, §7.7–7.8",
         ozet="f″ ile bükülme, kapalı türev, ters ve hiperbolik fonksiyon türevleri, teğet–normal; LC devresi, diyot, termistör, çanak anten."),
    dict(dosya="07-parametrik-diferansiyel.html", id="parametrik", harita="Parametrik türev ve diferansiyel", kisa="Parametrik türev, diferansiyel ve yaklaşık hesap",
         bolum="Thomas §3.5, §3.8",
         ozet="Parametrik eğrinin eğimi, doğrusallaştırma, diferansiyelle hata tahmini, desibel; osiloskop, gerinim ölçer, LC toleransı, dBm."),
    dict(dosya="08-lhopital.html", id="lhopital", harita="L'Hôpital", kisa="Belirsiz şekiller ve L'Hôpital kuralı",
         bolum="Thomas §4.6",
         ozet="0/0, ∞/∞, 0·∞, ∞−∞ ve üstel belirsizlikler; rezonans, algoritma yarışı, entropi, paket hata oranı."),
    dict(dosya="09-ekstremum-odt.html", id="ekstremum", harita="Ekstremum", kisa="Ekstremum problemleri ve ortalama değer teoremi",
         bolum="Thomas §4.1–4.3, §4.5",
         ozet="Mutlak ve yerel ekstremum, Rolle ve ortalama değer teoremi, monotonluk, optimizasyon; güç aktarımı, hız koridoru, termal kamera, sac kutu."),
    dict(dosya="10-konkavlik-grafik.html", id="grafik", harita="Grafik", kisa="Konkavlık, asimptotlar ve eğri çizimi",
         bolum="Thomas §4.4, §2.4–2.5",
         ozet="Konkavlık, büküm noktası, ikinci türev testi, yatay/düşey/eğik asimptotlar; solucan yayılımı, güç eğrisi, op-amp geri beslemesi, kamera odağı."),
]

# Henüz hazırlanmamış konular (ders öğrenme çıktılarındaki sırayla). Ana sayfada soluk kart olarak görünür.
YAKINDA = [
]

TEX = [(r"\\varepsilon(?![a-zA-Z])", "ε"), (r"\\epsilon(?![a-zA-Z])", "ε"), (r"\\delta(?![a-zA-Z])", "δ"), (r"\\theta(?![a-zA-Z])", "θ"), (r"\\pi(?![a-zA-Z])", "π"),
       (r"\\infty(?![a-zA-Z])", "∞"), (r"\\to(?![a-zA-Z])", "→"), (r"\\cdot(?![a-zA-Z])", "·"), (r"\\le(?![a-zA-Z])", "≤"), (r"\\ge(?![a-zA-Z])", "≥"),
       (r"\\(sin|cos|tan|ln|log|lim|sinh|cosh|tanh|arcsin|arccos|arctan)(?![a-zA-Z])", r"\1"),
       (r"\\[a-zA-Z]+", ""), (r"[{}]", ""), (r"\^", "^")]

def duz(t):
    """Başlıktaki \\( ... \\) TeX parçalarını ana sayfa için düz yazıya çevirir."""
    def tek(m):
        x = m.group(1)
        for a, b in TEX:
            x = re.sub(a, b, x)
        return x.replace(" ", "")
    return re.sub(r"\\\((.*?)\\\)", tek, t)

def metin(x):
    return duz(html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x))).strip())

def cikar(s):
    baslik = metin(re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))
    bolumler = []
    for m in re.finditer(r'<section[^>]*\bid="([^"]+)"[^>]*>(.*?)(?=<section|\Z)', s, re.S):
        h = re.search(r"<h2[^>]*>(.*?)</h2>", m.group(2), re.S)
        if not h:
            continue
        t = metin(h.group(1))
        if t.lower().startswith("kaynak"):
            continue
        bolumler.append(dict(id=m.group(1), t=t))
    return dict(baslik=baslik, bolumler=bolumler,
                zor=len(re.findall(r'class="hard[ "]', s)),
                alistirma=s.count('<details class="ans"'))

BAR_A, BAR_B = "<!-- m1:bar -->", "<!-- /m1:bar -->"
PN_A, PN_B = "<!-- m1:pn -->", "<!-- /m1:pn -->"
HEAD_A, HEAD_B = "<!-- m1:head -->", "<!-- /m1:head -->"

def yerlestir(s, a, b, icerik, once=None, sonra=None):
    blok = f"{a}\n{icerik}\n{b}"
    if a in s:
        return re.sub(re.escape(a) + r".*?" + re.escape(b), lambda _: blok, s, flags=re.S)
    if sonra:
        i = s.index(sonra) + len(sonra)
        return s[:i] + "\n" + blok + s[i:]
    i = s.rindex(once)
    return s[:i] + blok + "\n" + s[i:]

def sira(dosya):
    m = re.match(r"(\d+)-", dosya)
    if not m:
        sys.exit(f"Dosya adı NN- ile başlamalı: {dosya}")
    return int(m.group(1))

def main():
    man = []
    for u in UNITELER:
        s = (UDIR / u["dosya"]).read_text(encoding="utf-8")
        man.append(dict(no=sira(u["dosya"]), **u, **cikar(s)))
    man.sort(key=lambda x: x["no"])
    nolar = [u["no"] for u in man] + [y["no"] for y in YAKINDA]
    if len(set(nolar)) != len(nolar):
        sys.exit("Aynı sıra numarası hem UNITELER'de hem YAKINDA'da var: YAKINDA'dan sil.")
    toplam = max(nolar)
    yak = sorted(YAKINDA, key=lambda y: y["no"])
    (KOK / "assets" / "uniteler.js").write_text(
        "/* araclar/build.py tarafından üretilir; elle düzenleme. */\nwindow.M1="
        + json.dumps(dict(uniteler=man, yakinda=yak, toplam=toplam), ensure_ascii=False, indent=1) + ";\n",
        encoding="utf-8")

    n = len(man)
    for i, u in enumerate(man):
        p = UDIR / u["dosya"]
        s = p.read_text(encoding="utf-8")
        s = re.sub(r"<body[^>]*>", f'<body data-unite="{u["id"]}">', s, count=1)
        head = ('<link rel="stylesheet" href="../assets/site.css">\n'
                '<script src="../assets/uniteler.js"></script>\n'
                '<script src="../assets/site.js" defer></script>')
        s = yerlestir(s, HEAD_A, HEAD_B, head, once="</head>")
        once_u = man[i - 1] if i > 0 else None
        sonra_u = man[i + 1] if i < n - 1 else None
        bar = (f'<div class="m1-bar"><div class="m1-in">'
               f'<a class="m1-home" href="../index.html"><span aria-hidden="true">←</span> Matematik 1</a>'
               f'<span class="m1-pos">Ünite {u["no"]}/{toplam}</span>'
               f'<span class="m1-prog" aria-live="polite"></span>'
               f'</div></div>')
        s = yerlestir(s, BAR_A, BAR_B, bar, sonra=f'<body data-unite="{u["id"]}">')
        def kart(x, yon):
            if not x:
                return '<span class="m1-pn-bos"></span>'
            return (f'<a class="m1-pn-{yon}" href="{x["dosya"]}"><small>{"Önceki" if yon=="l" else "Sonraki"} ünite</small>'
                    f'<b>{html.escape(x["kisa"])}</b></a>')
        pn = (f'<nav class="m1-pn" aria-label="Üniteler arası gezinti"><div class="m1-in">'
              f'<div class="m1-done"><button type="button" class="m1-donebtn" aria-pressed="false">Bu üniteyi bitirdim</button>'
              f'<a href="../index.html">Tüm üniteler</a></div>'
              f'<div class="m1-pn-row">{kart(once_u, "l")}{kart(sonra_u, "r")}</div></div></nav>')
        s = yerlestir(s, PN_A, PN_B, pn, once="</body>")
        p.write_text(s, encoding="utf-8")
        print(f'{u["no"]}. {u["baslik"]}: {len(u["bolumler"])} alt başlık, {u["alistirma"]} alıştırma, {u["zor"]} zor problem')
    print(f"Yakında: {len(yak)} konu · toplam {toplam} ünite")

if __name__ == "__main__":
    main()
