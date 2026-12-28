# Ders 9.3: "Land and Expand" Stratejisi: Mevcut Müşteride 2. ve 3. Faz Satışı (ERP, Otomasyon, AI, BI)

> **Yönetici Özeti:** Yeni bir kurumsal müşteri kazanmanın maliyeti, mevcut ve memnun bir müşteriye ikinci fazı satmanın 5 ila 7 katıdır. 8 kişilik ekibimizin şahıs şirketinden yüksek kârlı bir teknoloji şirketine dönüşmesinin ana motoru "Land and Expand" (Yerleş ve Genişle) stratejisidir. Bu ders, ilk projeyi (Faz 1) nasıl düşük riskli ve yüksek görünürlüklü bir giriş kapısı olarak kurgulayacağımızı, ardından 6 ila 18 ay içinde aynı müşteride ERP genişletme, Java tabanlı özel otomasyon, İş Zekâsı (BI) ve Yapay Zekâ (AI) fazlarını nasıl sistematik olarak satacağımızı detaylandırır.

## 1. Bağlam ve Stratejik Önem

Türkiye'de KOBİ sahipleri ilk görüşmede 100.000 USD'lik kapsamlı bir "uçtan uca dijital dönüşüm" paketini satın almaktan çekinir. Güven henüz oluşmamıştır ve büyük projeler yönetici gözünde yüksek batma riski taşır. Buna karşılık, en acil kanayan yarayı çözen 15.000 - 25.000 USD bandında, 8-12 haftalık net bir Faz 1 projesine onay almak çok daha kolaydır.

Asıl kârlılık ise Faz 1'den sonra başlar. Faz 1 sırasında müşterinin veritabanını, iş akışlarını, karar vericilerini ve gizli darboğazlarını herkesten iyi tanımış oluruz. Rakip bir firma o kapıdan içeri girmek için aylarca satış eforu harcarken, biz zaten masanın içindeyiz. İyi kurgulanmış bir hesap genişletme (Account Expansion) disiplini ile ilk yıl 20.000 USD ciro üreten bir müşteriyi 24 ay içinde toplam 70.000 - 120.000 USD yaşam boyu değere (LTV) taşımak mümkündür.

## 2. Çerçeve, Playbook ve Uygulama Adımları

### A. 3 Aşamalı "Land and Expand" Değer Merdiveni

Müşteriyle kurduğumuz ilişkiyi tek seferlik bir proje değil, 3 yıllık bir Dijital Olgunluk Yol Haritası olarak konumlandırırız:

| Faz | Odak Alanı | Tipik Teknoloji Yığını | Ortalama Bütçe | Satış Zamanlaması |
| :--- | :--- | :--- | :--- | :--- |
| Faz 1 (Land) | Acil darboğazı çözme | D365 çekirdek veya B2B sipariş portalı | 15.000 - 30.000 USD | 0. Ay |
| Faz 2 (Expand) | Süreç otomasyonu ve BI | Java/Spring Boot entegrasyon + Power BI | 20.000 - 45.000 USD | 4. - 9. Ay |
| Faz 3 (Transform) | Öngörücü AI ve ölçekleme | Talep tahmini AI, otonom tedarik, OCR | 25.000 - 60.000 USD | 12. - 24. Ay |

### B. Fırsat Avcılığı Değil, "Keşif Sırasında Tohum Ekme" (Seeding)

Faz 2 satışı, Faz 1 bittikten sonra yapılmaz; Faz 1'in analiz ve uygulama haftalarında tohumları ekilir.
1. **Park Alanı (Parking Lot) Tekniği:** Faz 1 sırasında müşteri departmanlarından gelen her kapsam dışı talep ("Keşke tedarikçiler de fiyatlarını portaldan girse", "Keşke patronun önüne otomatik nakit akışı düşse") reddedilmez; Product Owner tarafından resmi **"Faz 2 Değer Listesi"**ne işlenir ve yanına tahmini zaman/para tasarrufu yazılır.
2. **Veri Temizliğinin Meyvesini Göstermek:** Faz 1 ile veri düzenli akmaya başladığında, analistlerimiz 60. günde mevcut veriden örnek bir mini analiz çıkarır (örneğin: "Son 2 ayda en çok stok dışı kalan 10 ürün nedeniyle yaklaşık 180.000 TL satış kaçmış"). Bu gerçek veri, Faz 2'deki Stok Optimizasyonu ve BI modülünün satışını kendiliğinden açar.

### C. Çapraz Satış (Cross-Sell) ve Üst Satış (Up-Sell) Tetikleyicileri

Ekibimiz müşteri operasyonunda şu 5 tetikleyiciden birini gördüğünde 48 saat içinde "Tek Sayfalık İş Vakası" (1-Page Business Case) hazırlar:
- **Tetikleyici 1: Manuel Tekrarın Artması.** Bir departman günde 2 saatten fazla veri kopyalıyorsa -> *Java/Spring Boot entegrasyon veya RPA otomasyon teklifi.*
- **Tetikleyici 2: Yönetici Rapor Beklemesi.** Patron pazartesi sabahı kârlılık raporu için muhasebeyi bekliyorsa -> *Canlı Yönetici Kokpiti (BI) teklifi.*
- **Tetikleyici 3: Yeni Şube, Depo veya İhracat Kanalı.** Müşteri büyüme kararı aldıysa -> *D365 çoklu depo/çoklu para birimi genişletme teklifi.*
- **Tetikleyici 4: Yüksek Belge İşleme Yükü.** Aylık 500'den fazla tedarikçi irsaliyesi veya PDF sipariş elle giriliyorsa -> *AI destekli akıllı belge okuma (OCR + LLM) modülü.*
- **Tetikleyici 5: Müşteri Hizmetleri Yoğunluğu.** Satış ekibi sürekli "Kargom nerede?", "Cari bakiyem ne?" telefonlarına cevap veriyorsa -> *Self-servis B2B Müşteri Portalı.*

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

| Ekip Rolü | Hesap Genişletmedeki Sorumluluğu | Somut Çıktı |
| :--- | :--- | :--- |
| Product Owner | Faz 1 boyunca Faz 2 backlog'unu iş değeriyle biriktirir | Önceliklendirilmiş Faz 2/3 Yol Haritası |
| 2 İş / Sistem Analisti | Saha gözlemlerinden yeni darboğaz ve ROI verisi toplar | Departman Bazlı Verimlilik Fırsat Raporu |
| D365 ERP Uzmanı | Kullanılmayan lisans yetkinliklerini ve yeni modülleri belirler | D365 Genişletme Mimari Özeti |
| 3 Java Mühendisi | AI, entegrasyon ve portal için hızlı PoC (kavram kanıtı) kurar | 3 günlük tıklanabilir mini demo |
| MBA Mezunu | İş vakasını finansal ROI ve geri ödeme süresine dönüştürür | 1 Sayfalık Yönetim Kurulu Yatırım Teklifi |

### Pratik Şablon: 1 Sayfalık Faz 2 Yatırım İş Vakası (Business Case)

Mevcut müşteriye 40 sayfalık teknik şartname sunulmaz; patronun 3 dakikada onaylayacağı net bir iş vakası sunulur:

- **Proje Adı:** Faz 2 — Otomatik Tedarikçi Portalı ve Canlı Nakit Akışı Kokpiti
- **Tespit Edilen Mevcut Kayıp:** Satınalma ekibi haftada 14 saatini e-posta ile teklif toplamaya harcıyor; fiyat karşılaştırma hataları yıllık tahmini 420.000 TL fazla maliyete yol açıyor.
- **Önerilen Çözüm:** Mevcut D365 altyapısına entegre Java/Spring Boot Tedarikçi Portalı + Power BI Nakit Akışı Panosu.
- **Yatırım Tutarı ve Süre:** 22.000 USD + KDV | 8 Hafta teslimat.
- **Beklenen Geri Dönüş (ROI):** Yıllık tahmini 650.000 TL zaman ve satınalma tasarrufu.
- **Geri Ödeme Süresi (Payback Period):** 11 ay (1. yılın sonunda yatırım kendini tamamen amorti eder).
- **Risk Azaltma:** Mevcut veritabanı ve kimlik doğrulama altyapısı kullanılacağı için canlı operasyonda sıfır kesinti.

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Hata 1: Faz 1 stabil olmadan Faz 2 satmaya çalışmak.** Kullanıcının ekranı hâlâ hata verirken yeni fatura çıkarmaya çalışmak güveni sıfırlar. *Çözüm:* Hesap genişletme teklifini ancak Hypercare kapanış tutanağı imzalandıktan ve Müşteri Sağlık Skoru 80'in üzerine çıktıktan sonra masaya koyun.
- **Hata 2: Teknoloji satmak, iş sonucu satmamak.** "Size mikroservis mimarisiyle RAG tabanlı AI kuracağız" cümlesi KOBİ patronunda karşılık bulmaz. *Çözüm:* "Satış ekibinizin teklif hazırlama süresini 2 saatten 5 dakikaya indireceğiz" şeklinde ölçülebilir iş sonucu satın.
- **Hata 3: Bütçe dönemlerini kaçırmak.** Kurumsal ve orta ölçekli şirketler bir sonraki yılın bütçesini Ekim-Kasım aylarında bağlar. *Çözüm:* Büyük Faz 2/3 önerilerini mutlaka Eylül ayı QBR toplantısında sunun ki yeni yıl bütçesine girsin.
- **Hata 4: Yalnızca teknik ekiple konuşmak.** IT sorumlusu bütçe onaylayamaz. *Çözüm:* İş vakasını mutlaka CFO, Genel Müdür veya Şirket Sahibi ile yapılan çeyreklik toplantıda sunun.

## 5. Aksiyon Kontrol Listesi

- [ ] Her aktif müşteri için proje başlangıcından itibaren canlı tutulan bir "Faz 2/3 Değer Listesi" oluştur.
- [ ] Hypercare kapanışından sonraki 30 gün içinde müşteri verisinden en az 2 somut verimlilik/kayıp bulgusu çıkar.
- [ ] En yüksek ROI'li fırsat için 3 günlük hızlı bir PoC (demo ekranı) ve 1 Sayfalık İş Vakası hazırla.
- [ ] Müşterinin bütçe onay takvimini (genellikle Q3 sonu) CRM'e işleyerek teklif zamanlamasını buna göre planla.
- [ ] Aylık bakım sözleşmesi olan her müşteride yıllık en az %30 Net Gelir Büyümesi (NRR > %130) hedefini ekip KPI'ı olarak belirle.
