# Ders 4.4: Eski (Legacy) Sistemlerin Modernizasyonu: Strangler Fig Deseni, Merkezi Veri Ambarı ve BI Raporlama

> **Yönetici Özeti:** KOBİ'lerin büyük çoğunluğu yıllarca birikmiş eski masaüstü ERP'ler, özel yazılmış kırılgan Windows/Delphi/PHP uygulamaları ve departmanlara dağılmış yüzlerce Excel dosyasıyla çalışır. "Büyük Patlama" (Big Bang) yöntemiyle her şeyi bir gecede değiştirmek yüksek iflas riski taşır; bunun yerine Strangler Fig (Boğucu İncir) deseniyle kademeli modernizasyon, ardından merkezi veri ambarı ve Power BI / yönetim kokpiti kurulumu en güvenli ve yüksek ROI'li dönüşüm yoludur.

## 1. Bağlam ve Kurumsal İhtiyaç

Türkiye'deki orta ölçekli üretim ve dağıtım şirketlerinde tipik manzara şudur: Muhasebe eski bir yerel ERP'dedir, üretim planlama 15 yıldır çalışan ve kaynak kodu kayıp bir masaüstü uygulamadadır, satış ekibi teklifleri Excel'de tutar, patron ise ay sonunda gerçek kârlılığı görebilmek için 3 farklı departmandan 10 gün boyunca rapor bekler.

Bu şirketlerde tüm sistemleri tek bir günde kapatıp yenisine geçmek (Big Bang Rewrite) operasyonel felç riski doğurur. Üstelik şirket yöneticisinin dönüşüme yatırım yapmasının ana sebebi çoğu zaman "yeni teknoloji" değil, **gerçek zamanlı nakit akışı, ürün/müşteri bazlı gerçek kârlılık ve stok devir hızı görünürlüğüdür**. Strangler Fig modernizasyonu ile operasyonel riski sıfırlarken, Merkezi Veri Ambarı ve BI katmanı ile daha ilk aylardan üst yönetime somut finansal değer (Quick Win) sunulur.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. Strangler Fig (Boğucu İncir) ile Risk-Sız Kademeli Modernizasyon

Strangler Fig deseni, eski sistemi (Legacy) bir gecede yıkmak yerine etrafını yeni servislerle (Java/Spring Boot + Dynamics 365) kademeli olarak sarıp, modül modül trafiği yeni sisteme aktarma stratejisidir:

```text
FAZ 1 (İlk 2 Ay)         FAZ 2 (3-5. Ay)              FAZ 3 (6. Ay+)
----------------         ---------------              --------------
[Kullanıcılar]           [Kullanıcılar]               [Kullanıcılar]
      |                        |                            |
      v                        v                            v
[API Gateway / Proxy]    [API Gateway / Proxy]        [API Gateway / Proxy]
  |          |             |            |                      |
  | %80      | %20         | %30        | %70                  | %100
  v          v             v            v                      v
[Legacy]  [Yeni Java     [Legacy]    [Yeni D365 +          [Yeni D365 +
 Sistem]   + BI]          (Sadece     Java Servis]          Java Platform]
                           Arşiv)                           (Legacy Kapatılır)
```

**Kademeli Geçiş Sırası (En Düşük Risk -> En Yüksek Etki):**
1. **Adım 1 — Okuma ve Raporlama Katmanını Ayır:** Eski sistemin veritabanından (read-replica veya gece CDC/ETL ile) veriler yeni Merkezi Veri Ambarına çekilir. Patron ve yöneticiler ilk 4 haftada Power BI / Web Kokpit üzerinden canlı rapor almaya başlar.
2. **Adım 2 — Dışa Açık ve En Sık Değişen Modülleri Taşı:** Bayi B2B sipariş portalı, saha satış veya pazaryeri entegrasyonu Java/Spring Boot üzerinde devreye alınır; geçici olarak eski sisteme köprü (bridge) ile yazar.
3. **Adım 3 — ERP Çekirdeğini (Dynamics 365) Değiştir:** Finans, stok ve satın alma ay başında Dynamics 365'e alınır; Java köprüsü artık eski sistem yerine D365'e yönlendirilir.
4. **Adım 4 — Eski Sistemi Emekli Et (Decommission):** Eski sistem yalnızca yasal saklama süresi (TTK/VUK 5-10 yıl) için salt okunur arşiv veri ambarında tutulur ve eski sunucular kapatılır.

### 2.2. Merkezi Veri Ambarı (DWH) ve Medallion (Bronz-Gümüş-Altın) Mimarisi

ERP sistemleri işlemsel (OLTP) veritabanlarıdır; ağır analitik sorgular (örneğin "Son 3 yılın bölge, bayi ve ürün grubu bazlı kur düzeltmeli brüt kâr analizi") doğrudan canlı ERP üzerinde çalıştırılırsa fatura kesen kullanıcıların ekranları kilitlenir. Bu nedenle ayrıştırılmış, hafif ve düşük maliyetli bir **PostgreSQL / Azure SQL Veri Ambarı** kurulur:

| Katman | İçerik ve Dönüşüm | Teknoloji / Sorumlu |
| :--- | :--- | :--- |
| Bronz (Ham Veri) | D365, eski ERP arşivi, pazaryeri ve banka ham tabloları (değiştirilmeden) | Spring Batch / CDC (Debezium) - J3 |
| Gümüş (Temiz & Birleşik) | Tekilleştirilmiş cari/ürün, kur dönüşümlü TL/EUR tutarlar, VKN eşleşmesi | SQL / dbt veya Flyway View - J3 + A1 |
| Altın (İş & KPI Martları) | Yıldız Şema (Star Schema): `fact_sales`, `fact_inventory`, `dim_customer` | Materialized View - J3 + A1/A2 |
| Sunum (BI & Kokpit) | Yönetici KPI panoları, nakit akışı tahmini, yaşlandırma ve kârlılık | Power BI (D365 lisansıyla uyumlu) |

### 2.3. KOBİ Patron ve Yöneticilerinin En Çok Değer Verdiği 6 BI Kokpiti

1. **Günlük Nakit Akışı (Cash Flow) ve Çek/Senet Projeksiyonu:** Önümüzdeki 30-60-90 günde tahsil edilecek çekler, ödenecek tedarikçi borçları, kredi taksitleri ve banka bakiyeleri.
2. **Gerçek Ürün ve Müşteri Kârlılığı:** Brüt satıştan iadeler, pazaryeri komisyonları, kargo maliyeti, vade farkı ve kur etkisi düşüldükten sonra kalan net marj.
3. **Alacak Yaşlandırma (AR Aging) ve Risk Alarmı:** Vadesi 30/60/90 gün geçmiş cariler ve risk limiti %80'i aşan bayiler.
4. **Ölü Stok ve Devir Hızı Analizi:** 90-180 gündür hareket görmeyen, işletme sermayesini bağlayan stokların TL/EUR karşılığı.
5. **Üretim Verimliliği (OEE) ve Fire Analizi:** Planlanan vs gerçekleşen üretim süresi, makine duruş nedenleri ve hammadde fire oranları.
6. **Satış Temsilcisi / Kanal Performansı:** Hedef-gerçekleşme, teklif-sipariş dönüşüm oranı ve ortalama tahsilat süresi.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

| Sorumluluk Alanı | Birincil Sorumlu | Destek |
| :--- | :--- | :--- |
| Legacy Analizi ve Strangler Fig Geçiş Planı | J1 (Lead) + D365 | PO |
| Spring Batch / CDC Veri Ambarı (Bronz-Gümüş-Altın) | J3 (Veri/API) | J2 |
| KPI Formülleri, Mali Kârlılık & Stok Kuralları | A1 (Finans) + A2 (SCM) | Müşteri CFO |
| Power BI Rapor Tasarımı ve D365 Gömme (Embed) | A1/A2 + D365 Uzmanı | J3 |
| Yönetici Kokpiti ROI Sunumu ve Faz 2 Satışı | MBA | PO |

### Pratik Şablon: Legacy Emekliye Ayırma (Decommission) Kontrol Listesi

```text
LEGACY SİSTEM KAPATMA ONAY TUTANAĞI
-------------------------------------------------------------------------
1. Eski sistemin 10 yıllık tüm fatura, mizan ve stok hareketleri
   Veri Ambarı (Bronz/Gümüş) arşivine aktarıldı mı?             [ ] Evet
2. Aktarılan arşiv kayıtlarının yıllık toplam ciro ve mizan
   mutabakatı SMMM tarafından onaylandı mı?                     [ ] Evet
3. Eski sistem üzerinde çalışan tüm zamanlanmış işler (cron)
   ve harici entegrasyon bağlantıları kapatıldı mı?             [ ] Evet
4. Yasal denetim için eski DB'nin şifreli soğuk yedeği (cold
   backup) alındı ve geri yükleme testi yapıldı mı?             [ ] Evet
```

## 4. Yaygın Hatalar ve Kritik Riskler

- **Tarihçe Verisini Canlı ERP'ye Doldurmak:** Eski sistemdeki 10 yıllık tüm hareketleri D365'e taşımaya çalışmak projeyi aylarca geciktirir. Tarihçe verisi yalnızca Veri Ambarında (Bronz/Gümüş) yeni D365 verisiyle birleştirilerek (UNION) Power BI'da kesintisiz 10 yıllık trend olarak gösterilmelidir.
- **KPI Formüllerinde Departman Çatışması:** Satış müdürü ciroyu "sipariş tutarı" sayarken finans müdürü "iade düşülmüş net fatura" sayar. Analistler (A1/A2) her KPI için tek bir resmi sözlük (Metric Dictionary) oluşturup yönetime onaylatmalıdır.
- **Ağır Veri Ambarı Maliyeti Yaratmak:** 20 milyon satırlık bir KOBİ verisi için devasa bulut veri gölü (Snowflake/Databricks) kurmak gereksiz aylık 2.000-5.000 USD fatura çıkarır. İyi indekslenmiş ve bölümlendirilmiş (partitioned) bir PostgreSQL veya Azure SQL + Power BI Pro, KOBİ'lerin %95'inin ihtiyacını aylık 150-300 USD maliyetle karşılar.
- **Geçiş Köprülerini Kalıcı Hale Getirmek:** Strangler Fig sırasında eski sistemle yeni sistem arasına konan geçici senkronizasyon köprüleri zamanında kaldırılmazsa iki sistemli kalıcı bir teknik borç doğar. Her köprünün yazılı bir "gün batımı (sunset)" tarihi olmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] Keşif (Discovery) fazında müşterinin tüm eski uygulamalarını ve kritik Excel tablolarını "Strangler Fig Haritası"na dökün.
- [ ] İlk 4-6 haftada müşteriye görünür değer sunacak "Hızlı Kazanım (Quick Win) Yönetici BI Paketi"ni standart teslimat kapsamına alın.
- [ ] PostgreSQL üzerinde Bronz-Gümüş-Altın katmanlı standart KOBİ Veri Ambarı şemasını (SQL/Flyway şablonu olarak) ürünleştirin.
- [ ] Müşterinin KPI Sözlüğünü (Kârlılık, Nakit Akışı, Stok Devir Hızı formülleri) Blueprint fazında imzalatın.
- [ ] Eski sistemlerin kapatılması için şifreli soğuk yedekleme ve yasal saklama (5-10 yıl) prosedürünü standartlaştırın.
