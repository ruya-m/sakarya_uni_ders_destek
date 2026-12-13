#!/usr/bin/env python3
"""Fizik 111 sitesi derleyicisi.

Yeni ünite eklemek:
  1. HTML dosyasını uniteler/ klasörüne koy (ör. 07-donme.html).
  2. Aşağıdaki UNITELER listesine bir satır ekle (dosya, id, harita etiketi, kısa ad,
     Serway bölümü, özet) ve varsa YAKINDA listesinden o konuyu sil.
  3. `python3 araclar/build.py` çalıştır.
Betik her ünitenin başlığını, alt başlıklarını, alıştırma/zor problem sayılarını
kendisi çıkarır, assets/uniteler.js manifestini yazar ve her ünite sayfasına
üst bar + önceki/sonraki gezintisini (işaretçi yorumların arasına) yeniden yerleştirir.
Tekrar tekrar çalıştırmak güvenlidir.
"""
import html, json, re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
UDIR = KOK / "uniteler"

UNITELER = [
    dict(dosya="01-vektorler-tek-boyut.html", id="vektorler", harita="Vektörler", kisa="Vektörler ve tek boyutta hareket",
         serway="Serway Bölüm 2–3",
         ozet="Yönü olan niceliklerin dili: bileşenler, nokta ve çapraz çarpım; ardından bir doğru boyunca konum, hız, ivme ve serbest düşme."),
    dict(dosya="02-iki-boyutta-hareket.html", id="iki-boyut", harita="2B hareket", kisa="İki boyutta hareket",
         serway="Serway Bölüm 4",
         ozet="Hareketi bileşenlerine ayır, her birini tek boyutlu çöz: atışlar, düzgün dairesel hareket, teğetsel/radyal ivme ve bağıl hız."),
    dict(dosya="03-hareket-yasalari.html", id="newton", harita="Newton", kisa="Hareket yasaları ve uygulamaları",
         serway="Serway Bölüm 5–6",
         ozet="İvmeyi ne belirler? Newton'un üç yasası, serbest cisim diyagramı, sürtünme, dairesel harekette kuvvetler, ivmeli çerçeveler ve direnç."),
    dict(dosya="04-is-kinetik-enerji.html", id="is-enerji", harita="İş–enerji", kisa="İş ve kinetik enerji",
         serway="Serway Bölüm 7 (ve 8.5)",
         ozet="Kuvveti zaman yerine yol boyunca toplamak: sabit ve değişken kuvvetin işi, yay, iş–kinetik enerji teoremi ve güç."),
    dict(dosya="05-enerjinin-korunumu.html", id="korunum", harita="Korunum", kisa="Enerjinin korunumu",
         serway="Serway Bölüm 7.6–7.9 ve 8",
         ozet="Enerji muhasebesi: potansiyel enerji, mekanik enerjinin korunumu, sürtünme kayıpları, potansiyel enerji diyagramları ve güç."),
    dict(dosya="06-momentum-carpismalar.html", id="momentum", harita="Momentum", kisa="Doğrusal momentum ve çarpışmalar",
         serway="Serway Bölüm 9",
         ozet="Çarpışmada korunan nicelik: momentum, itme, bir ve iki boyutlu çarpışmalar, kütle merkezi ve roket itkisi."),
    dict(dosya="07-donme.html", id="donme", harita="Dönme", kisa="Katı cismin sabit eksen etrafında dönmesi",
         serway="Serway Bölüm 10",
         ozet="Dönmeyi açıyla yazmak: açısal kinematik, v = rω, eylemsizlik momenti ve paralel eksen, tork, τ = Iα, dönmede iş–güç ve yuvarlanma."),
    dict(dosya="08-acisal-momentum.html", id="acisal-momentum", harita="Açısal mom.", kisa="Açısal momentum",
         serway="Serway Bölüm 11",
         ozet="Torkun değiştirdiği nicelik: L = r × p, τ = dL/dt, açısal momentumun korunumu, dönen cisimlerle çarpışma, topaç ve jiroskop."),
    dict(dosya="09-statik-denge.html", id="statik-denge", harita="Statik denge", kisa="Statik denge ve esneklik",
         serway="Serway Bölüm 12",
         ozet="Hiç kıpırdamamanın koşulları: ΣF = 0 ve Στ = 0, ağırlık merkezi, kiriş–menteşe–merdiven, esneklik modülleri ve güvenlik katsayısı."),
]

# Henüz hazırlanmamış, sırada olan konular (ana sayfada soluk kart olarak görünür).
YAKINDA = []

def metin(x):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x))).strip()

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

BAR_A, BAR_B = "<!-- f111:bar -->", "<!-- /f111:bar -->"
PN_A, PN_B = "<!-- f111:pn -->", "<!-- /f111:pn -->"
HEAD_A, HEAD_B = "<!-- f111:head -->", "<!-- /f111:head -->"

def yerlestir(s, a, b, icerik, once=None, sonra=None):
    blok = f"{a}\n{icerik}\n{b}"
    if a in s:
        return re.sub(re.escape(a) + r".*?" + re.escape(b), lambda _: blok, s, flags=re.S)
    if sonra:
        i = s.index(sonra) + len(sonra)
        return s[:i] + "\n" + blok + s[i:]
    i = s.rindex(once)
    return s[:i] + blok + "\n" + s[i:]

def main():
    man = []
    for i, u in enumerate(UNITELER):
        s = (UDIR / u["dosya"]).read_text(encoding="utf-8")
        man.append(dict(no=i + 1, **u, **cikar(s)))
    (KOK / "assets" / "uniteler.js").write_text(
        "/* araclar/build.py tarafından üretilir; elle düzenleme. */\nwindow.F111="
        + json.dumps(dict(uniteler=man, yakinda=YAKINDA), ensure_ascii=False, indent=1) + ";\n",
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
        bar = (f'<div class="f111-bar"><div class="f111-in">'
               f'<a class="f111-home" href="../index.html"><span aria-hidden="true">←</span> Fizik 111</a>'
               f'<span class="f111-pos">Ünite {u["no"]}/{n}</span>'
               f'<span class="f111-prog" aria-live="polite"></span>'
               f'</div></div>')
        s = yerlestir(s, BAR_A, BAR_B, bar, sonra=f'<body data-unite="{u["id"]}">')
        def kart(x, yon):
            if not x:
                return '<span class="f111-pn-bos"></span>'
            return (f'<a class="f111-pn-{yon}" href="{x["dosya"]}"><small>{"Önceki" if yon=="l" else "Sonraki"} ünite</small>'
                    f'<b>{html.escape(x["kisa"])}</b></a>')
        pn = (f'<nav class="f111-pn" aria-label="Üniteler arası gezinti"><div class="f111-in">'
              f'<div class="f111-done"><button type="button" class="f111-donebtn" aria-pressed="false">Bu üniteyi bitirdim</button>'
              f'<a href="../index.html">Tüm üniteler</a></div>'
              f'<div class="f111-pn-row">{kart(once_u, "l")}{kart(sonra_u, "r")}</div></div></nav>')
        s = yerlestir(s, PN_A, PN_B, pn, once="</body>")
        p.write_text(s, encoding="utf-8")
        print(f'{u["no"]}. {u["baslik"]}: {len(u["bolumler"])} alt başlık, {u["alistirma"]} alıştırma, {u["zor"]} zor problem')

if __name__ == "__main__":
    main()
