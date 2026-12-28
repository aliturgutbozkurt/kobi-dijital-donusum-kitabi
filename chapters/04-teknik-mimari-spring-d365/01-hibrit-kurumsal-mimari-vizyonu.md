# Ders 4.1: Hibrit Kurumsal Mimari: Dynamics 365 ERP Çekirdeği + Java Spring Boot Özelleştirme ve Entegrasyon Katmanı

> **Yönetici Özeti:** Modern kurumsal dönüşümün en güçlü mimari yaklaşımı "Temiz Çekirdek" (Clean Core) prensibidir. Microsoft Dynamics 365, muhasebe, finans, stok değerleme ve temel ERP kayıt sistemi (System of Record) olarak temiz tutulurken; yüksek hacimli B2B/B2C portallar, karmaşık fiyatlama motorları, Türkiye'ye özgü GİB/banka/kargo/pazaryeri entegrasyonları ve özel iş akışları Java / Spring Boot katmanında geliştirilir.

## 1. Bağlam ve Kurumsal İhtiyaç

Türkiye'deki orta ölçekli şirketlerde ERP projelerinin 3-5 yıl içinde hantallaşmasının ve yükseltilemez (upgrade edilemez) hale gelmesinin ana sebebi, her türlü özel isteğin doğrudan ERP çekirdeğinin içine gömülmesidir. Pazaryeri API'si değiştiğinde, kargo firması yeni barkod formatına geçtiğinde veya şirketin bayileri için özel bir kampanya ekranı gerektiğinde ERP içinde ağır kod değişiklikleri yapmak hem lisans maliyetini patlatır (her bayi veya saha personeli için pahalı ERP kullanıcısı almak gerekir) hem de Microsoft'un yıllık güncellemelerinde sistemi kırar.

8 kişilik ekibinizin (3 Java/Spring Mühendisi + 1 Dynamics 365 Uzmanı) benzersiz gücü, **iki dünyanın en iyisini birleştiren Hibrit Kurumsal Mimariyi** uygulayabilmesidir:
- **Microsoft Dynamics 365 (Business Central / F&O):** Tek doğruluk kaynağı (Single Source of Truth) olarak finans, genel muhasebe, stok değerleme, satın alma ve yasal defterleri yönetir.
- **Java / Spring Boot Platform Katmanı:** Hızlı değişen, yüksek trafikli, dış dünyaya açık ve çoklu entegrasyon gerektiren katmanı (System of Differentiation & Engagement) üstlenir.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. Referans Hibrit Mimari Topolojisi

```text
  [B2B Bayi Portal]   [Saha Satış Mobil]   [Pazaryeri / E-Tic]   [Fabrika MES/IoT]
          |                    |                     |                    |
          +--------------------+----------+----------+--------------------+
                                          | HTTPS / OAuth2 / JWT
                                          v
                     +----------------------------------------+
                     |   API Gateway & WAF (Rate Limit/Auth)  |
                     +--------------------+-------------------+
                                          |
          +-------------------------------+-------------------------------+
          |        JAVA / SPRING BOOT KURUMSAL KATMANI (CLEAN CORE)       |
          |                                                               |
          |  [İş Servisleri]          [Mesaj Kuyruğu]     [Entegrasyon]   |
          |  - B2B Sipariş & Sepet    (RabbitMQ/Kafka)    - GİB e-Fatura  |
          |  - Fiyat/İskonto Motoru   <==============>    - Banka/POS     |
          |  - Onay Akışları (BPMN)   (Outbox Deseni)     - Kargo & WMS   |
          |  - Merkezi Veri Ambarı                        - Pazaryerleri  |
          +-------------------------------+-------------------------------+
                                          |
                    OData v4 / Custom API | Async Event / Batch Sync
                    (Anti-Corruption Layer|  + Circuit Breaker)
                                          v
                     +----------------------------------------+
                     |     MICROSOFT DYNAMICS 365 ERP CORE    |
                     |  (Business Central veya F&O)           |
                     |  - Genel Muhasebe, Cari, Çek/Senet     |
                     |  - Stok Değerleme, Maliyet, Üretim     |
                     |  - e-Defter & TR Mevzuat Çekirdeği     |
                     +----------------------------------------+
```

### 2.2. Karar Matrisi: Nerede Dynamics 365, Nerede Java / Spring Boot?

Blueprint aşamasında her gereksinim aşağıdaki net mimari sınır matrisine göre yerleştirilir:

| Kriter / Senaryo | Dynamics 365 (ERP İçi) | Java / Spring Boot Katmanı | Gerekçe |
| :--- | :--- | :--- | :--- |
| Muhasebe, Mizan, KDV, e-Defter | Kesinlikle ERP | Hayır | Yasal standart, hazır denetim izi |
| Stok Değerleme (FIFO/Ağırlıklı Ort.) | Kesinlikle ERP | Hayır | Finansal tutarlılık tek kaynakta kalmalı |
| Bayi B2B Portalı (500+ Bayi) | Hayır | Kesinlikle Java | ERP kullanıcı lisans maliyeti sıfırlanır |
| Pazaryeri / Kargo / Banka Entegrasyonu | Hayır | Kesinlikle Java | Yüksek trafik, sık API değişimi, kuyruk ihtiyacı |
| Karmaşık İskonto & Kampanya Motoru | Temel Kurallar | Karmaşık Kurallar | Milisaniye yanıt süresi ve esnek kural motoru |
| Fabrika IoT / PLC / Terazi Okuma | Hayır | Kesinlikle Java | Saniyede yüzlerce olay ERP'yi kilitler |

### 2.3. Kritik Entegrasyon Desenleri

1. **Anti-Corruption Layer (ACL):** Dynamics 365'in OData veri modelleri (örneğin `SalesOrderHeaderV2` veya `CustInvoiceJour`) doğrudan Java iş servislerinin içine sızdırılmaz. Java tarafında özel bir `D365Adapter` paketi, ERP modellerini temiz iç domain nesnelerine dönüştürür. Böylece yarın D365 sürümü değiştiğinde veya müşteri BC'den F&O'ya geçtiğinde yalnızca adaptör katmanı güncellenir.
2. **Transactional Outbox ve Asenkron Senkronizasyon:** B2B portaldan gelen her sipariş doğrudan senkron olarak D365'e yazılırsa, D365 bakım penceresindeyken veya hız sınırına (throttling) takıldığında sipariş kaybedilir. Bunun yerine sipariş önce Java PostgreSQL veritabanına ve aynı veritabanı işleminde (transaction) `outbox_events` tablosuna yazılır; arka plan çalışanı (worker) mesajı RabbitMQ/Kafka üzerinden D365'e garanti teslimatla (at-least-once + idempotency) iletir.
3. **CQRS / Okuma Önbelleği (Read-Through Cache):** 500 bayinin anlık stok ve fiyat sorgulaması doğrudan D365 API'sine vurursa ERP yavaşlar ve Microsoft API kota limitlerine takılır. D365'teki stok ve fiyat değişiklikleri belirli aralıklarla (veya webhook/business event ile) Java tarafındaki PostgreSQL/Redis okuma modeline yansıtılır; sorgular milisaniyede Java katmanından yanıtlanır.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

| Mimari Katman | Sorumlu Roller | Teslimat Çıktısı |
| :--- | :--- | :--- |
| Mimari Sınır (Clean Core) Kararı | J1 (Lead) + D365 Uzmanı | Mimari Karar Kaydı (ADR) |
| D365 Custom API / OData / Business Events | D365 Uzmanı | AL/X++ API Paketleri ve Şemalar |
| Anti-Corruption Layer, Outbox, Auth | J1 + J2 | Spring Boot Core & Connector Modülleri |
| B2B Portal API, Read-Cache, Raporlama | J3 | REST API, Redis/PostgreSQL Okuma Katmanı |
| Süreç Sınırları ve Veri Sahipliği (Master) | A1, A2, PO | Veri Sahipliği Matrisi (System of Record) |
| Lisans Optimizasyonu (TCO Tasarrufu) | MBA + D365 Uzmanı | Müşteri ROI ve Lisans Maliyet Karşılaştırması |

### Pratik Şablon: Mimari Karar Kaydı (ADR-001 Örneği)

```text
ADR-001: B2B Bayi Siparişlerinin Java Katmanında İşlenip D365'e Asenkron Aktarılması
- Durum   : Onaylandı (J1, D365, PO)
- Bağlam  : Müşterinin 420 bayisi var. D365 Team Member/Full lisansı ile bayi başına
            maliyet yıllık 40.000+ EUR'a çıkıyor. Ayrıca kampanya günlerinde anlık
            yoğunluk ERP API limitlerini zorluyor.
- Karar   : Bayi portalı, sepet ve anlık stok okuma Java/Spring + Redis üzerinden
            sunulacak. Onaylanan siparişler Outbox + RabbitMQ ile D365 SalesOrder
            API'sine asenkron ve idempotent (externalOrderId ile) aktarılacak.
- Sonuç   : Yıllık lisans maliyetinde %80 tasarruf; D365 bakımında bile 7/24 sipariş
            alımı; ERP çekirdeği %100 temiz (Clean Core) kalır.
```

## 4. Yaygın Hatalar ve Kritik Riskler

- **Çift Veri Sahipliği (Split-Brain Master Data):** Aynı ürün kartının hem D365'te hem Java portalında düzenlenmesine izin verilirse iki sistem arasında fiyat ve stok uyuşmazlığı doğar. Kural: Her ana verinin (Cari, Ürün, Muhasebe) **tek bir yazma sahibi (System of Record)** vardır; diğer sistem yalnızca salt okunur (read-only) kopyasını tutar.
- **D365 API Hız Sınırlarını (Throttling) Göz Ardı Etmek:** Business Central ve F&O bulut ortamlarında dakika başına istek ve eşzamanlı bağlantı limitleri vardır. Döngü içinde tek tek `GET /items(id)` çağırmak yerine `batch` (toplu OData isteği), delta sorguları (`lastModifiedDateTime`) ve Redis önbelleği kullanılmalıdır.
- **Erken Mikroservis Aşırılığı (Over-Engineering):** 3 Java mühendisiyle bir KOBİ için 15 ayrı mikroservis yazmak operasyonel intihardır. İlk aşamada **Modüler Monolit (Spring Modulith)** mimarisi kurulmalı; yalnızca yoğun yük veya farklı ölçekleme gerektiren parçalar (örneğin entegrasyon worker'ı veya IoT toplayıcısı) ayrı servis olarak ayrıştırılmalıdır.
- **Sıkı Bağlı (Tightly Coupled) Senkron Zincirler:** "Bayi sipariş verdi -> D365'e yaz -> GİB'e irsaliye kes -> Kargodan barkod al" adımlarının hepsini tek bir HTTP isteği içinde senkron yapmak en ufak ağ gecikmesinde tüm zinciri çökertir. Asenkron olay güdümlü (Event-Driven) mimari şarttır.

## 5. Aksiyon Kontrol Listesi

- [ ] Her projede "Clean Core" kuralını ve D365 vs Java sınır matrisini Blueprint belgesinin ilk bölümü olarak müşteriye onaylatın.
- [ ] Veri Sahipliği Matrisi (Cari, Stok, Fiyat, Sipariş, Fatura, Tahsilat için hangi sistem Master) tablosunu hazırlayın.
- [ ] Java tarafında standart `D365-OData-Connector` (OAuth2 token yenileme, Exponential Backoff retry, Circuit Breaker, toplu OData batch destekli) kütüphanesini ürünleştirin.
- [ ] İlk fazda Modüler Monolit (Spring Boot + PostgreSQL + RabbitMQ + Redis) mimarisiyle başlayıp dağıtım karmaşıklığını düşük tutun.
- [ ] MBA ile birlikte, Java katmanı sayesinde müşterinin kazandığı yıllık ERP lisans tasarrufunu satış teklifinde net EUR/TL ROI tablosu olarak sunun.
