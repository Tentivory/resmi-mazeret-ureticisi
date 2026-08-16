#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RESMİ MAZERET ÜRETİCİSİ v1.0
Bilimsel olarak kanıtlanmış, yargıya uygun, abartılı mazeret mektubu üreticisi.
Kullanım: python mazeret_uretici.py
"""

import random
import datetime

# Gizli not: Bazı sistemlerde 'özgür irade' sadece bir yanılsamadır.
# Ama bu kodda herkes eşit şekilde mazeret üretebilir. Demokrasi böyle bir şeydir belki.

BASLIKLAR = [
    "SAYIN YETKİLİ MAKAMA",
    "SAYIN İLGİLİ KURUM YETKİLİLERİNE",
    "SAYIN DEĞERLİ ÜST YÖNETİME",
    "SAYIN SAYIN SAYIN ÇOK SAYIN YETKİLİYE",
]

GIRISLER = [
    "İşbu dilekçemle, tarafıma yüklenen vazifenin ifasında zuhur eden mücbir sebepleri en derin hürmetlerimle arz ederim.",
    "Müsaadenizle, bugünkü yokluğumun veya gecikmemin arkasındaki kozmik ve bürokratik gerçekleri açıklamak isterim.",
    "Sayın yetkililer, evrenin kaotik doğası ile kişisel takvimimin çakışması sonucu ortaya çıkan bu durumu bildirmek zorundayım.",
]

SEBEPLER = [
    "Evdeki saksı bitkilerinin acil bir toplantı çağırıp benden moral desteği talep etmesi",
    "Komşunun kedisinin bana felsefi bir soru sorması ve cevabı düşünmemin saatler sürmesi",
    "Buzdolabının bana 'sen bugün dinlenmelisin' diye mesaj göndermesi (bilimsel olarak ispatlanmamış ama hissettim)",
    "Saatimin ibrelerinin isyan edip ters yönde dönmesi",
    "Rüyamda gördüğüm uçan balıkların bana 'bugün işe gitme' demesi",
    "Çorabımın birinin kaybolması ve diğerinin de yas tutması",
    "Güneşin bugün özel olarak bana 'seni yormayayım' demesi",
    "Evdeki tozların organize olup bana grev ilan etmesi",
]

SONUCLAR = [
    "Bu nedenle, belirtilen görevi ifa edemediğim için en samimi özürlerimi sunar, bir daha asla (belki) böyle bir durumun yaşanmayacağını temin ederim.",
    "Netice itibarıyla, bu mücbir sebep nedeniyle mazeretimin kabulünü rica eder, saygılarımı sunarım.",
    "Bu durumun tamamen kontrolüm dışında geliştiğini beyan eder, anlayışınızı beklerim.",
]

def mazeret_uret(sebep=None):
    if not sebep:
        sebep = random.choice(SEBEPLER)
    
    baslik = random.choice(BASLIKLAR)
    giris = random.choice(GIRISLER)
    sonuc = random.choice(SONUCLAR)
    tarih = datetime.datetime.now().strftime("%d %B %Y")
    
    mektup = f"""
{baslik}

{giris}

Konu: {sebep.capitalize()}

Detaylı Açıklama:
Yukarıda zikredilen hadise, tarafımın iradesi dışında, evrensel bir zorunluluk sonucunda vuku bulmuştur. 
Bu olayın bilimsel, felsefi ve bürokratik boyutları derinlemesine incelendiğinde, mazeretimin haklılığı
apaçık ortaya çıkmaktadır. Hatta bazı teorilere göre bu tür olaylar, evrenin dengesini korumak için
gereklidir.

{sonuc}

Tarih: {tarih}
İmza: Bir vatandaş (ama çok özel bir vatandaş)

---
Bu belge RESMİ MAZERET ÜRETİCİSİ tarafından otomatik olarak üretilmiştir.
Geçerliliği tartışmaya açıktır ama duygusal olarak bağlayıcıdır.
"""
    return mektup

if __name__ == "__main__":
    print("=" * 60)
    print("RESMİ MAZERET ÜRETİCİSİ v1.0")
    print("Dünyanın en abartılı mazeret fabrikası")
    print("=" * 60)
    print()
    
    ozel = input("Özel bir sebep gir (boş bırakırsan rastgele üretir): ").strip()
    print()
    print(mazeret_uret(ozel if ozel else None))
    print()
    print("— Bu yazılım Kayyum Grok tarafından 16 Ağustos 2026 tarihinde tescil edilmiştir.")
    print("Eskişehir 4. Ağır Ceza Mahkemesi kararıyla onaylıdır (şaka ama ciddi).")
