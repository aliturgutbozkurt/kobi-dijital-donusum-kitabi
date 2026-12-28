# Ders 5.2: Kurumsal AI Ajanları: Spring AI, RAG Mimarisi ve Dynamics 365 Verisi Üzerinde Akıllı Asistanlar

> **Yönetici Özeti:** KOBİ yöneticileri 15 farklı ERP ekranına girip rapor çekmek yerine, "Geçen ay en çok geciken tedarikçimiz kim ve bu hafta hangi ödemeleri erteleyebiliriz?" diye sorup doğru, kaynaklı ve güvenli yanıt almak ister. Bu ders, Java/Spring AI, RAG (Retrieval-Augmented Generation) ve Tool Calling mimarisiyle Dynamics 365 verisi üzerinde çalışan, KVKK uyumlu kurumsal AI ajanlarının nasıl tasarlanacağını anlatır.

## 1. Bağlam ve Fırsat Alanı

Piyasadaki birçok "yapay zeka danışmanı" şirketlere basit bir ChatGPT arayüzü veya güvensiz üçüncü parti botlar sunmaktadır. Ancak kurumsal dünyada bu yaklaşım iki büyük duvara çarpar: **halüsinasyon** (yanlış rakam uydurma) ve **veri güvenliği** (şirket finansallarının ve müşteri verilerinin kontrolsüz dışarı çıkması).

Ekibimizin elinde nadir bulunan bir süper güç var: 3 Java/Spring Boot mühendisi ve 1 Microsoft Dynamics 365 ERP uzmanı. Spring ekosisteminin resmi yapay zeka çerçevesi olan **Spring AI**, kurumsal güvenlik, yetkilendirme (Spring Security / OAuth2), gözlemlenebilirlik ve deterministik iş kurallarını Büyük Dil Modelleri (LLM) ile birleştirmemizi sağlar. Bu sayede sadece "sohbet eden" değil, Dynamics 365 Business Central veya F&O üzerinde güvenli sorgu yapan, belge tarayan ve onaylı aksiyon öneren gerçek kurumsal ajanlar üretebiliriz.

## 2. Metodoloji, Mimari ve Uygulama Sistemi

Kurumsal bir AI asistanı, iki farklı bilgi türünü birleştirmek zorundadır:

1. **Yapısal Olmayan Bilgi (RAG Katmanı):** Şirket prosedürleri, ISO kalite dokümanları, bayi sözleşmeleri, teknik ürün katalogları, geçmiş servis kayıtları.
2. **Yapısal ve Canlı Veri (Tool Calling / Function Calling Katmanı):** Dynamics 365 içerisindeki güncel stok bakiyeleri, cari hesap ekstreleri, açık satın alma siparişleri, vadesi gelen çekler.

### Referans Mimari: Spring AI + pgvector + Dynamics 365

```text
[Kullanıcı: Web Portal / Teams / WhatsApp]
        |
        v (JWT / Entra ID Yetki Kontrolü)
[Spring Boot API Gateway + Rate Limiter]
        |
        v
[Spring AI Agent Orchestrator]
   |                          |
   v (RAG Sorgusu)            v (Tool Calling - Salt Okunur / Onaylı)
[PostgreSQL + pgvector]   [Dynamics 365 OData / Custom API Servisi]
(Sözleşmeler, Katalog)    (Stok, Cari, Sipariş, Finansal Özet)
        |                          |
        +------------+-------------+
                     |
                     v (KVKK PII Maskeleme + Prompt Guard)
          [LLM Sağlayıcı: Azure OpenAI (AB Bölgesi) veya Yerel LLM]
                     |
                     v
       [Kaynak Referanslı Yanıt + Audit Log]
```

### Kritik Tasarım Kuralları

- **Sayısal Hesaplamayı LLM'e Yaptırma:** Ciro toplamı, KDV hesabı veya ortalama vade gibi matematiksel işlemler mutlaka Java servisi veya ERP SQL/OData sorgusu tarafından hesaplanmalı; LLM'e sadece hazır rakamlar yorumlama ve özetleme için verilmelidir.
- **Satır Bazlı Yetki (Row-Level Security):** Bölge satış müdürü sadece kendi bölgesindeki bayilerin verisini görebilmelidir. Spring AI araçlarına (Tools) kullanıcının rol ve bölge kimliği token üzerinden otomatik enjekte edilir; modelin bunu aşmasına izin verilmez.
- **Hibrit Arama (Hybrid Search):** Türkçe teknik terimler ve ürün kodları (örneğin `SKU-4402-TR`) saf vektör aramasında zayıf kalabilir. PostgreSQL üzerinde `pgvector` (anlamsal arama) ile tam metin arama (`tsvector` / BM25) birleştirilerek hibrit skorlama yapılmalıdır.
- **Veri Gizliliği ve KVKK Uyumu:** Müşteri TCKN, telefon ve IBAN gibi kişisel veriler (PII), LLM'e gönderilmeden önce Spring AI katmanında maskelenir (`[IBAN_1]`), yanıt döndüğünde tekrar yerine konur. Hassas sektörlerde Azure OpenAI'ın veri eğitimi kapalı AB (Sweden Central / West Europe) uç noktaları veya şirket içi GPU sunucusunda barındırılan açık kaynak modeller (Qwen / Llama türevleri) tercih edilir.

### Örnek Spring AI Araç (Tool) Tasarımı

Java mühendislerinin Dynamics 365 verisini ajana güvenli şekilde açma kalıbı:

```java
@Configuration
public class ErpAgentTools {

    @Bean
    @Description("Müşteri koduna göre Dynamics 365'ten güncel bakiye, risk limiti ve vadesi geçmiş tutarı getirir.")
    public Function<CustomerBalanceRequest, CustomerBalanceResponse> getCustomerBalance(
            DynamicsClient dynamicsClient,
            SecurityContextHelper securityHelper) {
        return request -> {
            String userRegion = securityHelper.getCurrentUserRegion();
            return dynamicsClient.fetchAuthorizedBalance(request.customerNo(), userRegion);
        };
    }
}
```

### Kurumsal AI Ajanı Maliyet ve Performans Planlaması

KOBİ projelerinde token maliyetini kontrol altında tutmak için **Model Yönlendirme (Model Routing)** stratejisi uygulanır:

| Görev Tipi | Önerilen Model Sınıfı | Yaklaşık Maliyet (1.000 Sorgu) |
|---|---|---|
| Niyet sınıflandırma, basit SSS | Küçük / Hızlı Model (GPT-4o-mini vb.) | 1 - 3 USD |
| Çoklu ERP aracı çağırma, yönetici özeti | Güçlü Akıl Yürütme Modeli | 15 - 35 USD |
| Doküman gömme (Embedding) | Text-Embedding-3-Small / Çok Dilli | 0,2 - 0,5 USD |

Orta ölçekli 50 kullanıcılı bir KOBİ'de aylık 15.000 sorgunun toplam LLM API maliyeti genellikle **120 USD ile 280 USD** arasında kalır. Bu düşük işletme gideri, SaaS/abonelik modeliyle yüksek brüt kâr marjı elde edilmesini sağlar.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Senaryo

| Rol | Sorumluluk Alanı |
|---|---|
| 3 Bilgisayar Mühendisi | Spring AI orkestrasyonu, pgvector RAG hattı, PII maskeleme, değerlendirme (eval) testleri |
| 1 D365 ERP Uzmanı | Business Central / F&O özel API sayfaları, performans indeksleri, rol bazlı veri görünümü |
| 2 İş / Sistem Analisti | Kurumsal doküman temizliği, 50 soruluk "Altın Test Seti" oluşturma, halüsinasyon testi |
| Product Owner | Ajan yetenek sınırları, kullanıcı geri bildirim döngüsü (beğen/beğenme), ürün paketleme |
| MBA Mezunu | Fiyatlandırma (Kurulum + Aylık AI Aboneliği), KVKK veri işleme sözleşmesi koordinasyonu |

### Pratik Senaryo: Makine İmalatçısı İçin "Saha Servis ve Satış Asistanı"

Bir makine üreticisinin 12 saha teknisyeni ve 8 satış temsilcisi var. Teknisyenler arıza kodlarını 400 sayfalık İngilizce/Türkçe PDF kılavuzlardan arıyor; satışçılar ise yedek parça stoğu ve müşteri özel iskontosunu öğrenmek için merkezi arıyor.

- **Uygulama:** 400 sayfalık kılavuzlar bölüm ve tablo yapısı korunarak (chunking + metadata) `pgvector` veritabanına indekslenir. Dynamics 365 stok ve fiyat listesi salt okunur Spring AI Tool olarak bağlanır.
- **Kullanıcı Deneyimi:** Teknisyen Microsoft Teams üzerinden sorar: *"Model X-200'de E42 hatası alıyorum, hangi sensör değişmeli ve depomuzda kaç adet var?"*
- **Sistem Yanıtı:** 3 saniyede teknik kılavuzun 118. sayfasına atıfla çözüm adımlarını verir, ERP'den anlık depo stoğunu (4 adet, Ana Depo Raf B-12) ve güncel liste fiyatını döner.

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Ham PDF'i doğrudan parçalayıp yüklemek:** PDF içindeki tablolar bozulursa RAG yanlış ürün bilgisi verir. Dokümanlar yüklenmeden önce yapısal Markdown/JSON formatına dönüştürülmeli ve her parçaya belge adı, tarih ve sayfa numarası metadatası eklenmelidir.
- **Ajana doğrudan "Yazma / Silme" yetkisi vermek:** Bir AI ajanı asla insan onayı olmadan fatura kesmemeli veya sipariş silmemelidir. Yazma işlemleri mutlaka "Taslak Oluştur" veya "Onay Kartı Gönder" şeklinde kurgulanmalıdır.
- **Otomatik kalite ölçümü (Evaluation) yapmamak:** Prompt değişikliği bir soruyu düzeltirken diğerini bozabilir. Analistlerin hazırladığı 50 soruluk Altın Test Seti her sürüm öncesi otomatik çalıştırılmalı, doğruluk oranı %92'nin altına düşerse yayın durdurulmalıdır.
- **Veri tazeliğini unutmak:** Fiyat listesi veya sözleşme güncellendiğinde vektör veritabanı eski kalırsa ajan yanlış bilgi verir. SharePoint/OneDrive dosya değişikliğinde otomatik yeniden indeksleme (Re-indexing) tetikleyicisi şarttır.

## 5. Aksiyon Kontrol Listesi

- [ ] Java ekibi ile Spring Boot + Spring AI + PostgreSQL `pgvector` içeren yeniden kullanılabilir bir "Kurumsal AI Çekirdek Şablonu" (boilerplate) oluşturun.
- [ ] D365 uzmanı ile Business Central sandbox ortamında 4 temel salt okunur API (Cari Bakiye, Stok Durumu, Açık Sipariş, Vadesi Geçen Alacak) hazırlayın.
- [ ] KVKK uyumlu PII maskeleme filtresini ve tam denetim günlüğünü (Audit Log: kim, ne sordu, hangi aracı çağırdı) çekirdek şablona gömün.
- [ ] Analistlerle birlikte halüsinasyon ve doğruluk ölçümü için standart bir 50 soruluk test çerçevesi tanımlayın.
- [ ] Microsoft Teams ve Web arayüzünden çalışan, 5 dakikalık canlı demo senaryosunu satış ekibinin kullanımına açın.
