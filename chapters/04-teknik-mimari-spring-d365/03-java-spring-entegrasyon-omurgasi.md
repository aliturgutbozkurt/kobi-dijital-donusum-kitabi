# Ders 4.3: Java / Spring Boot ile Kurumsal Entegrasyon Omurgası: E-Fatura, Banka, Kargo, Pazaryeri ve MES/IoT

> **Yönetici Özeti:** Türkiye'de bir KOBİ'nin gerçek dijital dönüşümü, ERP'yi tek başına çalıştırmakla değil; onu GİB e-Belge ekosistemi, bankalar, kargo şirketleri, pazaryerleri ve fabrika sahasıyla (MES/IoT) hatasız konuşturmakla gerçekleşir. Java / Spring Boot tabanlı, adaptör desenli ve olay güdümlü (Event-Driven) bir Entegrasyon Omurgası (Integration Hub), her müşteri için sıfırdan kod yazma maliyetini ortadan kaldırarak ekibinize ölçeklenebilir bir yazılım ürünü kazandırır.

## 1. Bağlam ve Kurumsal İhtiyaç

Türkiye, dünyada kamu ve finans dijitalleşmesinin en yoğun olduğu ülkelerden biridir. Orta ölçekli bir ticaret veya üretim işletmesi günlük operasyonunda ortalama 8 ila 15 farklı dış sistemle konuşmak zorundadır: GİB e-Fatura/e-Arşiv/e-İrsaliye özel entegratörleri, 3-5 farklı banka (ekstre ve sanal POS), 2-4 kargo firması, Trendyol/Hepsiburada/N11/Amazon pazaryerleri, e-ticaret sitesi ve üretim varsa barkod/PLC/terazi (MES) sistemleri.

Bu entegrasyonları her müşteri için nokta-nokta (Point-to-Point) spagetti kodla bağlamak bakımı imkânsız bir yapı doğurur. Bunun yerine 3 Java mühendisiniz, **Kanonik Veri Modeli (Canonical Data Model)** ve **Adaptör (Port & Adapter / Hexagonal)** mimarisine sahip merkezi bir **Spring Boot Kurumsal Entegrasyon Omurgası** inşa etmelidir.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. Kurumsal Entegrasyon Omurgası (Integration Hub) Mimarisi

```text
+-------------------------------------------------------------------------+
|                    DYNAMICS 365 ERP (System of Record)                  |
+------------------------------------+------------------------------------+
                                     | OData / Business Events / Webhooks
                                     v
+-------------------------------------------------------------------------+
|              SPRING BOOT ENTEGRASYON OMURGASI (MODÜLER HUB)             |
|                                                                         |
|  [Kanonik Modeller]  [Dayanıklılık & Kuyruk]     [Gözlemlenebilirlik]   |
|  - CanonicalInvoice  - RabbitMQ / Kafka          - Correlation ID       |
|  - CanonicalOrder    - Dead Letter Queue (DLQ)   - Audit & Payload Log  |
|  - CanonicalPayment  - Resilience4j (CB/Retry)   - Ops Yeniden Dene UI  |
+----+--------------+--------------+--------------+--------------+--------+
     |              |              |              |              |
     v              v              v              v              v
[e-Belge Port] [Banka Port]   [Kargo Port]  [Pazaryeri Port] [MES/IoT Port]
 - Uyumsoft     - Açık Bank.   - Yurtiçi     - Trendyol       - MQTT Broker
 - Logo/Foriba  - MT940/API    - Aras/MNG    - Hepsiburada    - OPC-UA / PLC
 - QNB eFinans  - Sanal POS    - KolayGelsin - N11 / Amazon   - Barkod/El T.
```

### 2.2. Türkiye'ye Özgü 5 Kritik Entegrasyon Alanı ve Teknik Detaylar

| Alan | Protokol / Standart | Kritik Teknik Gereksinim ve Türkiye Gerçeği |
| :--- | :--- | :--- |
| 1. GİB e-Belge | SOAP/REST, UBL-TR 1.2 XML | Mükellef sorgulama (e-Fatura vs e-Arşiv ayrımı), UUID idempotency, zarf durum sorgulama (1200/1300 kodları), PDF/HTML önizleme |
| 2. Banka & POS | REST/OAuth2, MT940, ISO 20022 | Çoklu banka ekstre çekme (15 dk periyot), açıklama/VKN/IBAN ile otomatik cari eşleştirme, POS bloke/komisyon ayrıştırma |
| 3. Kargo | SOAP/REST, ZPL Barkod | Siparişten otomatik takip no alma, termal yazıcıya (Zebra/Argox) ZPL barkod üretimi, teslimat durumu webhook güncelleme |
| 4. Pazaryeri | REST, Webhook, Rate-Limit | Trendyol/HB sipariş çekme, 5 dk stok senkronizasyonu (overselling önleme), komisyon ve kargo kesinti faturası mutabakatı |
| 5. MES / IoT | MQTT, OPC-UA, TCP/Serial | Üretim bandı sayaç/terazi verisinin yerel Edge Gateway (Spring Boot) ile toplanıp toplu (batch) olarak D365 üretim emrine aktarımı |

### 2.3. Dayanıklılık (Resilience) ve Hata Yönetimi Desenleri

Dış kurum API'leri (GİB, banka, kargo) kaçınılmaz olarak zaman zaman yavaşlar veya hata verir. Entegrasyon omurgası şu 5 prensiple zırhlanır:
1. **İdempotency (Tekrarlanabilirlik):** Her entegrasyon mesajı benzersiz bir `idempotencyKey` (ör. `INV-2026-000145`) taşır. Ağ kopması nedeniyle aynı istek ikinci kez gelse bile ikinci fatura kesilmez veya çift banka fişi atılmaz.
2. **Circuit Breaker & Exponential Backoff (Resilience4j):** Bir kargo veya banka servisi 5 kez üst üste hata verirse devre kesici açılır, sistem kaynaklarını tüketmez; 1 dk, 5 dk, 15 dk aralıklarla kuyruktan yeniden dener.
3. **Dead Letter Queue (DLQ) ve Yeniden Deneme Paneli:** 5 denemeden sonra hâlâ başarısız olan mesajlar (ör. müşterinin VKN'si hatalı veya GİB şema hatası) DLQ'ya düşer. Analistlere (A1/A2) ve müşteri IT ekibine sunulan basit bir **Entegrasyon İzleme Paneli** üzerinden hata sebebi okunur, veri düzeltilir ve tek tıkla "Yeniden Gönder (Replay)" yapılır.
4. **Correlation ID (Uçtan Uca İzleme):** Trendyol'dan gelen bir siparişin, Java kuyruğundan geçip D365 satış siparişine, oradan e-İrsaliyeye ve Yurtiçi Kargo barkoduna kadar tüm yaşamı tek bir `X-Correlation-Id` ile izlenir.
5. **Strateji / Adaptör Deseni:** Müşteri bugün Uyumsoft, yarın QNB eFinans kullanmak istediğinde çekirdek kod değişmez; yalnızca `EInvoiceProvider` arayüzünü uygulayan yeni Spring Bean aktif edilir (`integration.einvoice.provider=qnb`).

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

| Bileşen | Sorumlu | Açıklama |
| :--- | :--- | :--- |
| Hub Çekirdeği, RabbitMQ/Kafka, Resilience4j | J1 (Lead) | Ortak kütüphane, güvenlik ve izlenebilirlik |
| GİB, Banka, Kargo, Pazaryeri Adaptörleri | J2 (Entegrasyon) | Sağlayıcı bazlı adaptör ve WireMock testleri |
| Entegrasyon İzleme/Replay UI ve MES Edge | J3 (Portal/Veri) | DLQ yönetim ekranı ve fabrika veri toplayıcı |
| D365 Webhook/OData Uç Noktaları | D365 Uzmanı | ERP tarafı tetikleyici ve kayıt kabul API'leri |
| Alan Eşleştirme (Mapping) ve Hata Kodları | A1 (GİB/Banka), A2 (Kargo/Pazar) | UBL-TR, komisyon ve stok kuralları |
| Sağlayıcı Sözleşmeleri & Ürün Paketleme | PO + MBA | Aylık abonelik (SaaS/Modül) olarak fiyatlama |

### Pratik Şablon: Java Port & Adapter Arayüz Tasarımı (Kavramsal)

```java
public interface EInvoiceGateway {
    String providerCode(); // "UYUMSOFT", "FORIBA", "QNB"
    TaxpayerStatus checkTaxpayer(String vknOrTckn);
    DispatchResult sendInvoice(CanonicalInvoice invoice, String idempotencyKey);
    EnvelopeStatus queryStatus(String envelopeUuid);
}
```

**Ticari Ürünleştirme Fırsatı:** Ekibinizin bu arayüzlerle geliştirdiği her adaptör (örneğin `trendyol-adapter`, `garanti-mt940-adapter`, `uyumsoft-ubl-adapter`), dahili Maven/Artifact deponuzda saklanır. İkinci müşteride aynı entegrasyonu sıfırdan 10 günde yazmak yerine 1 günde konfigüre edip yüksek kâr marjıyla teslim edersiniz.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Pazaryeri Stok Yarış Durumu (Overselling):** Trendyol, Hepsiburada ve B2B portal aynı anda son 1 adet ürünü satabilir. Çözüm: Java katmanında Redis tabanlı stok rezervasyonu ve güvenlik stoğu (ör. son 2 adet pazaryerine kapatılır) kuralı uygulanmalıdır.
- **Banka Ekstre Eşleştirmesinde Kör Otomasyon:** Açıklama alanına "Ahmet Bey borç" yazan bir havale yanlış cariye işlenirse muhasebe karışır. Otomatik eşleştirme yalnızca **%100 kesin kurallarda** (IBAN/VKN eşleşmesi veya tam fatura no) otomatik kayıt atmalı; düşük güven skorlu (%60-%90) hareketler finans personelinin tek tık onay ekranına düşmelidir.
- **UBL-TR Şema ve GİB Duyurularını Takip Etmemek:** GİB yıl içinde yeni istisna veya tevkifat kodları yayınlar. Sabit kodlanmış (hard-coded) vergi tabloları yerine veritabanından yönetilen (parametrik) GİB kod tabloları kullanılmalıdır.
- **Fabrika İnterneti Kesilince Üretimin Durması:** MES/IoT entegrasyonu doğrudan buluttaki D365'e bağlıysa, fabrikanın interneti 10 dakika kesildiğinde üretim etiketi basılamaz. Fabrika içinde yerel bir **Spring Boot Edge Agent** çalışmalı, veriyi yerel diskte kuyruklayıp internet gelince buluta senkronize etmelidir.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm dış sistemler için Kanonik Veri Modellerini (`CanonicalOrder`, `CanonicalInvoice`, `CanonicalPayment`, `CanonicalShipment`) ortak bir Java kütüphanesinde tanımlayın.
- [ ] RabbitMQ (veya Kafka) üzerinde standart yeniden deneme (retry) ve Dead Letter Queue (DLQ) topolojisini kurun.
- [ ] Analistlerin ve müşteri IT sorumlularının hatalı mesajları görüp yeniden tetikleyebileceği basit bir "Entegrasyon İzleme ve Replay" web arayüzü oluşturun.
- [ ] En az 2 GİB özel entegratörü, 2 büyük pazaryeri (Trendyol, Hepsiburada) ve 2 kargo firması için yeniden kullanılabilir adaptör modüllerini ürün kataloğunuza ekleyin.
- [ ] Tüm dış servis çağrılarında Resilience4j timeout, retry ve circuit breaker politikalarını zorunlu kod inceleme kriteri yapın.
