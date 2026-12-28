# Ders 7.3: Kazanan Teklif (Proposal) ve ROI İş Vakası (Business Case) Hazırlama Sanatı

> **Yönetici Özeti:** B2B teklif dokümanı, teknik özelliklerin listelendiği bir fiyat kataloğu değil, patronun yatırım kararını rasyonelleştiren bir finansal iş vakasıdır (Business Case). Bu ders, 3 seçenekli teklif mimarisini, Türkiye enflasyon ve nakit akışı dinamiklerine uygun ROI ve Geri Ödeme Süresi (Payback Period) formüllerini ve canlı sunumla teklif kapatma protokolünü ortaya koyar.

## 1. Bağlam ve Türkiye B2B Satış / Kârlılık Gerçeği

Yazılım ekiplerinin gönderdiği tekliflerin çoğu şu üç nedenden dolayı reddedilir veya cevapsız kalır:
1. **E-posta ile PDF Atıp Beklemek:** Teklifi patrona canlı sunmadan e-posta ekinde göndermek, müşterinin doğrudan son sayfadaki fiyata bakıp "Pahalıymış" diyerek dosyayı kapatmasına yol açar.
2. **Maliyet Odaklı Değil Özellik Odaklı Yazmak:** "Spring Boot REST API geliştirilmesi: 400.000 TL" satırı patron için hiçbir anlam ifade etmez. Patron API satın almaz; hatasız sevkiyat, hızlı kapanan ay sonu mizanı ve azalan personel hatası satın alır.
3. **Tek Fiyat Sunmak (Al ya da Bırak Tuzağı):** Müşteriye tek bir fiyat sunulduğunda zihnindeki soru "Bu ekiple çalışayım mı, çalışmayayım mı?" olur. 3 seçenek sunulduğunda ise soru "Bu ekiple hangi kapsamda çalışayım?" şekline dönüşür.

Türkiye'de finansman maliyetlerinin yüksek olduğu dönemlerde her yatırım alternatifi, paranın mevduatta veya işletme sermayesinde kalmasıyla yarışır. Bu nedenle güçlü bir teklif, projenin kendi maliyetini **6 ila 12 ay içinde** nasıl geri ödeyeceğini müşterinin kendi verileriyle ispatlamak zorundadır.

## 2. Sistem, Formüller ve Uygulama Çerçevesi

### ROI ve Geri Ödeme Süresi (Payback Period) Hesaplama Çerçevesi

ROI hesabında "daha verimli çalışacağız" gibi soyut ifadeler kullanılmaz. Sadece 4 ölçülebilir finansal kalemden en az ikisi seçilir:
1. **Doğrudan Maliyet Tasarrufu:** Fazla mesai, manuel veri girişi saatleri, hatalı sevkiyat iade lojistiği, stok taşıma maliyeti.
2. **Kayıp ve Fire Önleme:** Hammadde firesi, son kullanma tarihi geçen stok, hatalı fiyatlandırma veya kaçırılan iskonto.
3. **Nakit Akışı Hızlandırma:** Tahsilat süresinin (DSO) kısalması, faturalama gecikmesinin ortadan kalkması.
4. **Gelir Artışı Kapasitesi:** Aynı ekip ile daha fazla sipariş işleyebilme, teklif dönüş hızının artmasıyla kazanılan ek satış.

**Temel Formüller:**

```text
Yıllık Net Finansal Kazanç = (Yıllık Maliyet Tasarrufu + Yıllık Fire Azalışı + Ek Brüt Kâr) - Yıllık Bakım/Lisans Gideri

ROI (Yüzde) = ((Yıllık Net Finansal Kazanç - Toplam Yatırım) / Toplam Yatırım) x 100

Geri Ödeme Süresi (Ay) = Toplam Yatırım / (Yıllık Net Finansal Kazanç / 12)
```

### Somut Örnek: 180 Çalışanlı Üretim KOBİ'si İş Vakası (D365 + Özel Java Üretim Takip Portalı)

| Değer Kalemi | Mevcut Durum (Keşif Verisi) | Hedef İyileştirme | Yıllık Finansal Etki |
| :--- | :--- | :--- | :--- |
| Manuel Excel ve Raporlama | 6 personel x günde 2 saat | Yüzde 75 azalma | 540.000 TL |
| Hammadde ve Üretim Firesi | Aylık 800.000 TL fire | Yüzde 15 azalma | 1.440.000 TL |
| Fatura ve Tahsilat Gecikmesi | Ortalama 7 gün gecikme | 1 güne indirme | 620.000 TL (finansman kazancı) |
| **Toplam Yıllık Brüt Etki** | | | **2.600.000 TL** |

- **Önerilen Yatırım (Seçenek B):** 1.350.000 TL + Yıllık 240.000 TL bakım/destek.
- **1. Yıl Net Kazanç:** 2.600.000 - 240.000 = 2.360.000 TL.
- **Geri Ödeme Süresi:** 1.350.000 / (2.360.000 / 12) = **6,9 Ay**.
- **24 Aylık Kümülatif ROI:** ((4.720.000 - 1.350.000) / 1.350.000) x 100 = **Yüzde 250**.

Patronun önüne bu tablo konduğunda tartışma "1.350.000 TL çok mu?" olmaktan çıkar; "Her ay beklediğimizde 196.000 TL kaybediyoruz, ne zaman başlıyoruz?" noktasına gelir. Buna **Eylemsizliğin Maliyeti (Cost of Inaction)** denir ve teklifin kapağında mutlaka vurgulanır.

### Kazanan Teklifin 7 Bölümlük Mimarisi (Maksimum 10 Sayfa)

1. **Yönetici Özeti ve Eylemsizlik Maliyeti (1 Sayfa):** Müşterinin kendi sözleriyle mevcut problem ve harekete geçmemenin aylık TL maliyeti.
2. **Keşif Bulguları ve Hedef KPI'lar (1 Sayfa):** Mevcut durum vs. 90 gün sonraki ölçülebilir durum.
3. **Çözüm Mimarisi — İş Diliyle (2 Sayfa):** D365 ve Java/Spring Boot yapısının teknik boğuculuk olmadan iş akışı diyagramı.
4. **3 Seçenekli Yatırım Tablosu (1 Sayfa):** Temel (Çekirdek), Önerilen (Dönüşüm), Kapsamlı (Tam Otomasyon + 12 Ay SLA).
5. **ROI ve Geri Ödeme Hesabı (1 Sayfa):** Muhafazakar senaryo (yüzde 50 başarı varsayımıyla bile kârlı olduğunu göstererek güven artırma).
6. **Uygulama Takvimi ve Risk Garantisi (2 Sayfa):** 60 günlük Quick Win, faz teslimatları, ödeme planı ve kabul kriterleri.
7. **Neden Bu 8 Kişilik Ekip + Şahıs Şirketi Avantajı (1 Sayfa):** Kıdemli kadro profilleri, tek muhatap garantisi ve kurumsal teslimat standartları.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Script

| Ekip Rolü | Teklif Hazırlama Sorumluluğu | Kritik Kontrol Noktası |
| :--- | :--- | :--- |
| MBA Mezunu (Satış Lideri) | Yönetici özeti, ROI tablosu, fiyatlama ve sunum liderliği | Eylemsizlik maliyeti ve geri ödeme hesabı |
| 1 Product Owner | 3 seçenekli kapsam matrisi ve fazlı yol haritası | Kapsam dışı maddelerin (Out of Scope) netliği |
| 2 İş / Sistem Analisti | Keşif verilerinden KPI baz çizgisi (baseline) çıkarma | Rakamların müşteri verisiyle teyitli olması |
| 1 D365 ERP Uzmanı | ERP lisans, entegrasyon ve geçiş riskleri bölümü | Standart D365 vs. özelleştirme dengesi |
| 3 Java / Spring Boot Müh. | Teknik efor tahmini, güvenlik/KVKK ve SLA sınırları | Yüzde 20 risk tamponu (buffer) kontrolü |

### Teklifi Canlı Sunma Kuralı ve Açılış Scripti

Teklif asla önceden e-postayla atılmaz. "Teklifimizi hazır, size 30 dakikalık bir toplantıda rakamları ve 3 seçeneği birlikte yorumlayarak sunmak istiyoruz" diyerek randevu alınır.

> "Selim Bey, bu teklifteki hiçbir finansal varsayımı biz uydurmadık; tamamı sizin Mali İşler ve Üretim müdürlerinizin keşifte paylaştığı gerçek rakamlara dayanıyor. Hatta kendimizi zorlamak için en muhafazakar senaryoyu aldık: Beklenen iyileştirmenin sadece yarısını başarsak bile proje 11 ayda kendini amorti ediyor. Size tek bir rakam yerine, bütçenize ve hız hedefinize göre seçebileceğiniz 3 farklı paket hazırladım. Gelin önce hangisinin sizin bu yılki önceliğinize uyduğuna bakalım."

## 4. Yaygın Hatalar ve Kritik Riskler

- **Abartılı ve İnanılmaz ROI Rakamları Yazmak:** "Yüzde 1.200 ROI, 2 ayda geri dönüş" gibi gerçek dışı vaatler Türkiye'deki deneyimli patronlarda anında güvensizlik yaratır. Her zaman **muhafazakar senaryo** (örneğin fire düşüşünün yüzde 50'si) kullanın; patron kafasında daha iyisini hesaplasın.
- **"Kapsam Dışı (Out of Scope)" Bölümünü Unutmak:** Teklifte neyin yapılmayacağı yazılmamışsa, proje ortasında müşteri her isteğini "bu zaten dahildi" diyerek ücretsiz talep eder.
- **TL Sabit Fiyatla 9 Aylık Proje Bağlamak:** Yüksek enflasyon ortamında 4 ayı aşan projeleri tamamen TL sabit fiyatlamak kârlılığı eritir. Teklifler ya USD/EUR bazlı (fatura günü TCMB satış kuru) ya da TÜFE/ÜFE endeksli faz ödemeli kurgulanmalıdır.
- **Karar Tarihini Açık Bırakmak:** "İnceleyip dönün" demek teklifin 3 ay unutulması demektir. Her teklifin 15 iş günü geçerlilik süresi ve sunum sonunda belirlenmiş net bir "sonraki karar toplantısı" tarihi olmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] 7 bölümlük standart "Kazanan Teklif ve İş Vakası" şablonunu (PDF/Sunum formatında) hazırla.
- [ ] Excel/Google Sheets üzerinde dinamik bir ROI ve Eylemsizlik Maliyeti hesaplayıcı oluştur; muhafazakar/beklenen iki senaryo ekle.
- [ ] Her teklif şablonuna zorunlu "Kapsam Dışı Maddeler", "Ödeme Koşulları (40/30/30)" ve "15 Gün Geçerlilik" bloklarını yerleştir.
- [ ] Canlı sunum yapılmadan fiyat PDF'i göndermeme prensibini satış disiplini haline getir.
- [ ] 3 seçenekli paketlemede (Temel / Önerilen / Kapsamlı) orta paketi en yüksek değer/fiyat oranıyla "Önerilen" olarak işaretle.
