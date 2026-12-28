# Ders 5.4: Akıllı Belge İşleme (IDP/OCR): Fatura, İrsaliye, Sipariş ve Sözleşmelerin Otomatik ERP'ye Aktarımı

> **Yönetici Özeti:** Türkiye'de e-Fatura ve e-İrsaliye yaygınlaşmış olsa da KOBİ'lerin günlük operasyonunun büyük kısmı hâlâ PDF sipariş formları, yurt dışı ticari faturalar (Commercial Invoice), gümrük beyannameleri, kargo irsaliyeleri, banka dekontları ve taranmış sözleşmeler üzerinden akar. Bu ders, Akıllı Belge İşleme (IDP) mimarisini, %99 üzeri doğruluğa ulaşan doğrulama kurallarını ve ERP entegrasyon akışını detaylandırır.

## 1. Bağlam ve Fırsat Alanı

Birçok şirket "Bizde zaten e-Fatura var, OCR'a gerek yok" yanılgısına düşer. Oysa gerçek operasyon masasına bakıldığında tablo çok farklıdır:

- **İthalat ve İhracat Belgeleri:** Yurt dışı tedarikçilerden gelen her biri farklı şablonda PDF proformalar, çeki listeleri (Packing List), konşimentolar ve gümrük müşavirliği masraf faturaları.
- **B2B Müşteri Siparişleri:** Zincir marketlerden veya bayilerden gelen farklı formatlardaki PDF/Excel satın alma siparişleri.
- **Fiş, Dekont ve Masraf Belgeleri:** Saha satış ve lojistik ekiplerinin telefonla çektiği akaryakıt, yemek, konaklama ve otoyol fişleri.
- **Kağıt İrsaliye ve Teslim Tutanağı:** Depo girişinde imzalanıp kaşelenmiş sevk irsaliyelerinin kontrolü.
- **Sözleşmeler ve Teminat Mektupları:** Vade, ceza şartı, kur sabitleme ve bitiş tarihi takibi gerektiren hukuki metinler.

Geleneksel şablon tabanlı OCR yazılımları, tedarikçi fatura tasarımını bir santimetre kaydırdığında bozulur. Yeni nesil **IDP (Intelligent Document Processing)** yaklaşımı ise Görsel-Dil Modelleri (Multimodal LLM) ve doküman yapay zekasını (Azure AI Document Intelligence vb.) birleştirerek şablondan bağımsız, yüksek doğruluklu veri çıkarımı sağlar.

## 2. Metodoloji, Mimari ve Uygulama Sistemi

Kurumsal bir IDP hattı sadece "PDF'i metne çevirmek" değildir; beş aşamalı bir kalite güvence boru hattıdır.

### 5 Aşamalı IDP ve ERP Aktarım Hattı

```text
1. ALIM (Ingestion)
   E-posta eki / SharePoint klasörü / Mobil fotoğraf / Tarayıcı FTP
        |
        v
2. ÖN İŞLEME VE SINIFLANDIRMA (Pre-processing & Classification)
   PDF sayfa ayırma, eğrilik düzeltme, belge türü tespiti (Fatura / İrsaliye / Sipariş)
        |
        v
3. YAPISAL ÇIKARIM (Extraction Engine)
   Azure Document Intelligence (Tablo/Layout) + Spring AI (Yapısal JSON Çıktı)
        |
        v
4. DETERMINİSTİK DOĞRULAMA (Validation & Business Rules - Java)
   - Satır toplamları = Ara Toplam kontrolü
   - Ara Toplam + KDV = Genel Toplam kontrolü
   - VKN/TCKN doğrulama ve ERP Cari Kart eşleştirme
   - Ürün kodu / tedarikçi stok kodu (Cross-Reference) eşleştirme
   - Mükerrer belge (Duplicate) kontrolü
        |
        v
5. İNSAN ONAYI VE ERP KAYDI (Human-in-the-Loop & Posting)
   - Güven skoru >= %96 ve tüm matematik kontrolleri geçerse -> Otomatik ERP Taslak/Kayıt
   - Aksi halde -> Doğrulama Ekranına (Side-by-Side PDF + Form) düşür
```

### Neden "Çift Motor" (OCR Layout + LLM) Kullanıyoruz?

Sadece klasik OCR kullanıldığında anlamsal eşleştirme (örneğin "Net Payable" ile "Ödenecek Tutar"ın aynı alan olduğunu anlama) zayıf kalır. Sadece LLM kullanıldığında ise 5 sayfalık yoğun ürün satırlı tablolarda satır kayması yaşanabilir. En yüksek doğruluk oranını veren mimari şudur:

1. **Layout Motoru** (Azure AI Document Intelligence veya benzeri) belgedeki tabloları, sütun koordinatlarını ve metni piksel hassasiyetiyle çıkarır.
2. **Spring AI Katmanı** bu temiz yapısal metni alır, şirketimizin tanımladığı kesin JSON şemasına (Structured Output) dönüştürür ve tedarikçinin ürün açıklamasını müşterinin ERP ürün kataloğundaki en yakın koda öneri olarak eşler.

### Belge Türüne Göre Beklenen Doğruluk ve Maliyet

| Belge Türü | Otomatik Onay Oranı | Sayfa Başı İşleme Maliyeti | Hedeflenen Hız Kazancı |
|---|---|---|---|
| Yurt Dışı Ticari Fatura / Proforma | %85 - %92 | 0,02 - 0,05 USD | %80 süre tasarrufu |
| B2B Müşteri Sipariş PDF'i | %88 - %95 | 0,02 - 0,04 USD | 5 kat hızlı sipariş girişi |
| Personel Masraf Fişi (Mobil Foto) | %80 - %90 | 0,01 - 0,03 USD | %75 süre tasarrufu |
| Sözleşme / Teminat Mektubu Özeti | %90+ (İnsan onaylı) | 0,05 - 0,10 USD | Risk takibinde %100 görünürlük |

### Akıllı Raporlama Katmanı

IDP ile ERP'ye akan veriler, yalnızca muhasebe kaydı için değil **yönetici karar desteği** için de değerlendirilmelidir. Dynamics 365 ve Power BI (veya özel Spring Boot raporlama servisi) üzerine bağlanan akıllı özetleyici, her Pazartesi sabahı saat 08:30'da patrona ve CFO'ya şu özetleri otomatik üretir:

- Son 7 günde tedarikçi birim fiyatlarında %5 üzeri artış tespit edilen kalemler (fatura verisinden otomatik yakalanır).
- Sözleşmesi 30 gün içinde dolacak müşteriler ve teminat mektubu vade uyarıları.
- İrsaliye ile fatura arasında miktar veya fiyat uyuşmazlığı çıkan tedarikçiler listesi.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Senaryo

| Rol | IDP Projesindeki Görevi |
|---|---|
| 2 İş / Sistem Analisti | Müşteriden 50-100 adet gerçek geçmiş belge örneği toplama, alan eşleştirme sözlüğü oluşturma |
| 3 Bilgisayar Mühendisi | Belge alım boru hattı, JSON şema doğrulama, matematiksel kontrol motoru, Yan-Yana Doğrulama UI |
| 1 D365 ERP Uzmanı | ERP Satın Alma / Satış Faturası taslak API'si, tedarikçi ürün çapraz referans (Item Cross Reference) kurulumu |
| Product Owner | Doğrulama arayüzü kullanıcı deneyimi (tek klavye kısayoluyla hızlı onay), ürün fiyatlandırması |
| MBA Mezunu | Belge başı maliyet analizi, "Hatalı fiyat artışını yakalayan sistem" değer önerisi ile satış |

### Pratik Senaryo: İthalat Yapan Otomotiv Yedek Parça Distribütörü

Şirket her ay 25 farklı yurt dışı tedarikçiden 180 adet çok sayfalı ticari fatura ve çeki listesi alıyor. Her faturada ortalama 45 kalem parça var (ayda ~8.100 satır). İki ithalat operasyon uzmanı, bu satırları gümrük ve ERP girişi için tek tek Excel'e ve ardından Dynamics 365'e aktarıyor.

- **Uygulama:** Tedarikçilerden gelen faturalar `ithalat-fatura@sirket.com` adresine düştüğünde n8n ekleri çeker. Azure Document Intelligence + Spring AI hattı fatura başlığını, GTİP kodlarını, parça numaralarını, adet ve birim fiyatları çıkarır. Java servisi her satırda `Adet x Birim Fiyat = Satır Toplamı` ve `Fatura Toplamı` kontrolünü yapar; tedarikçi parça numarasını D365 stok kartıyla eşleştirir.
- **Sonuç:** 8.100 satırın %91'i sıfır dokunuşla doğrulanır; kalan %9'luk (yeni parça kodu veya okunaksız satır) kısım operatörün ekranında sarı renkle vurgulanır. 2 uzmanın ayda 240 saatini alan iş 35 saate iner; gümrük beyannamesi hatalarından doğan ardiye cezaları ortadan kalkar.

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **"%100 sıfır hata" vaadiyle satış yapmak:** Gerçek dünyada yırtık, bulanık veya kaşesi rakamın üstüne basılmış belgeler her zaman vardır. Satışta hedef "%100 insansız sistem" değil, "%85-90 otomatik + %10-15 saniyeler içinde insan doğrulamalı sistem" olarak konumlandırılmalıdır.
- **Yan-Yana Doğrulama (Side-by-Side Review) ekranı yapmamak:** Hatalı veya düşük güvenli belge düştüğünde kullanıcı PDF'i ayrı pencerede açıp ERP'de satır ararsa sistemden nefret eder. Sol tarafta orijinal PDF (ilgili alan vurgulu), sağ tarafta düzenlenebilir form sunan basit bir web ekranı mutlaka olmalıdır.
- **Matematiksel çapraz kontrol koymamak:** LLM bazen `1.250,00` yerine `125000` okuyabilir. Satır toplamları ile genel toplamı karşılaştıran deterministik Java kontrolü, bu tip hataların ERP'ye sızmasını %100 engeller.
- **Tedarikçi ürün kodu farkını unutmak:** Tedarikçinin faturasındaki ürün adı ile müşterinin ERP'sindeki stok adı nadiren birebir aynıdır. İlk kurulumda bir "Eşleştirme Hafızası Tablosu" kurulmalı; operatör bir kez eşleştirdiğinde sistem sonraki faturalarda bunu otomatik tanımalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] Türkiye'de en sık karşılaşılan 3 belge tipi (Yurt Dışı Fatura, B2B Sipariş PDF'i, Masraf Fişi) için standart JSON çıktı şemalarını tanımlayın.
- [ ] Java/Spring Boot üzerinde matematiksel doğrulama, VKN kontrolü ve mükerrer kayıt engelini içeren çekirdek IDP Doğrulama Servisini geliştirin.
- [ ] Sol tarafta PDF önizleme, sağ tarafta klavye ile hızlı düzenlenebilir satır tablosu sunan yeniden kullanılabilir bir "Doğrulama Ekranı" (Review UI) oluşturun.
- [ ] Müşterilerden keşif aşamasında en az 20 adet gerçek örnek belge alarak canlıya geçmeden önce gerçek doğruluk testi (PoC) yapmayı standart prosedür haline getirin.
- [ ] IDP çıktısını haftalık "Fiyat Artışı ve Uyuşmazlık Raporu" ile paketleyerek yüksek değerli ek modül (upsell) olarak fiyatlandırın.
