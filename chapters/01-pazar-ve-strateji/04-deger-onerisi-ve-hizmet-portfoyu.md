# Ders 1.4: Değer Önerisi Tasarımı: "Yazılım Yapan Ekip"ten "Kârlılık ve Verimlilik Ortağı"na Geçiş

> **Yönetici Özeti:** B2B teknoloji satışında "adam/gün" veya "ekran sayısı" üzerinden konumlanan ekipler her zaman maliyet kalemi olarak görülür ve pazarlık baskısı altında kalır. Bu ders, 8 kişilik ekibimizin sunduğu hizmetleri nasıl paketleyeceğini, değer önerisini finansal sonuçlara nasıl bağlayacağını ve ilk girişten uzun vadeli sürekli gelire (MRR) uzanan 4 katmanlı bir hizmet portföyünü nasıl kurgulayacağını detaylandırır.

## 1. Bağlam ve Türkiye Pazarı Gerçeği

Türkiye'de KOBİ sahipleri yazılımı bir "yatırım" olarak değil, çoğunlukla "zorunlu masraf" olarak algılar. Bunun temel nedeni, teknoloji tedarikçilerinin yıllardır müşteriye iş çıktısı değil, teknik girdi satmasıdır. Bir patrona "Size Spring Boot tabanlı 12 mikroservis ve React arayüzü yazacağız" dediğinizde duyduğu tek şey belirsiz bir maliyettir. Buna karşılık "Bayi siparişlerinizin sisteme giriş süresini 2 günden 5 dakikaya indirecek, yanlış sevkiyat oranınızı yüzde 4'ten yüzde 0,5'e düşürecek ve yıllık 2,4 milyon TL operasyonel tasarruf sağlayacak entegre sipariş platformu kuruyoruz" dediğinizde masadaki rolünüz "tedarikçi"den "iş ortağı"na dönüşür.

Ekibimizin en büyük gizli silahı, teknik mühendisliğin yanında 1 MBA mezunu, 1 Product Owner ve 2 İş Analistine sahip olmasıdır. Türkiye'deki küçük yazılım ekiplerinin yüzde 90'ında bu iş/strateji katmanı yoktur. Bu avantajı hizmet portföyünün merkezine yerleştirerek müşterinin kapısından küçük, risksiz ve yüksek değerli bir analiz ürünüyle girip büyük dönüşüm projelerine ve sürekli bakım/geliştirme anlaşmalarına geçebiliriz.

## 2. Stratejik Çerçeve ve Uygulanabilir Model

### 4 Katmanlı Değer Merdiveni (Value Ladder) ve Hizmet Portföyü

Müşteriye ilk gün 80.000 USD'lik proje satmaya çalışmak yerine, güveni adım adım inşa eden 4 katmanlı bir portföy yapısı kurgulanır:

| Katman | Hizmet Paketi Adı | Süre | Fiyat Bandı (USD) | Amaç ve Stratejik Rol |
| :--- | :--- | :--- | :--- | :--- |
| Katman 1 | Dijital Röntgen & Süreç Analizi | 2-3 Hafta | 3.500 - 6.500 | Düşük riskli giriş, güven inşası, kapsam netleştirme |
| Katman 2 | Çekirdek Dönüşüm (D365 veya Özel) | 12-20 Hafta | 35.000 - 95.000 | Ana ciro motoru, ERP + Java entegrasyon kurulumu |
| Katman 3 | Dikey Hızlandırıcı Modüller | 4-8 Hafta | 15.000 - 35.000 | B2B Portal, WMS, Finans Hub gibi yüksek marjlı ekler |
| Katman 4 | Yönetilen Hizmet & SLA (Retainer) | Aylık (12 Ay) | 2.500 - 6.000 / ay | Öngörülebilir nakit akışı (MRR), sürekli iyileştirme |

**Katman 1'in Kritik Önemi (Ücretli Keşif):** Türkiye'de yazılım firmaları ücretsiz analiz yapıp 40 sayfalık teklif verir; müşteri o analizi alıp daha ucuz bir firmaya yaptırır. Biz **Katman 1 (Dijital Röntgen)** hizmetini ücretli bir danışmanlık ürünü olarak satarız. Müşteriye şu garantiyi veririz: "Eğer 3 hafta sonunda sunduğumuz yol haritasını bizimle hayata geçirmeye karar verirseniz, ödediğiniz analiz bedelinin yüzde 50'sini ana proje bedelinden düşüyoruz." Bu mekanizma hem ciddi müşteriyi ciddiyetsizden ayırır hem de 2 İş Analisti + PO'nun emeğini ilk günden faturalandırır.

### Değer Önerisi Formülü (Finansal Çıktı Odaklı)

Her hizmet paketi için değer önerisi şu 4 bileşenli formülle yazılır:

`[Hedef Müşteri Segmenti] için, [Mevcut Pahalı Sorun]'u çözen, [Teknoloji/Süreç Çözümümüz] sayesinde [Ölçülebilir Finansal/Operasyonel Çıktı] sağlayan [Süre] içinde teslim edilen dönüşüm paketi.`

**Somut Örnek (Toptan Dağıtım Dikeyinde B2B + D365 Paketi):**
> "Yıllık 150 milyon TL üzeri ciroya sahip toptan dağıtım şirketleri için, telefon ve Excel üzerinden yürüyen hatalı sipariş ve mutabakat süreçlerini ortadan kaldıran; Dynamics 365 Business Central ve Java tabanlı B2B Bayi Portalı entegrasyonu sayesinde sipariş işleme maliyetini yüzde 60 azaltan ve tahsilat hızını 12 gün öne çeken 14 haftalık anahtar teslim dönüşüm paketi."

### Hizmet Portföyündeki 3 Amiral Gemisi Ürünleştirilmiş Çözüm

1. **Hızlı ERP Geçiş Paketi (D365 BC Fast-Track):** Yerel muhasebe yazılımından Dynamics 365 Business Central'a Türkiye lokalizasyonu (e-Fatura, e-İrsaliye, e-Defter, çek/senet) ile 12-16 haftada geçiş.
2. **Kurumsal Entegrasyon Köprüsü (Java Integration Hub):** Müşterinin mevcut ERP'si ile e-ticaret, pazaryerleri, kargo, banka API'leri ve tedarikçiler arasında yüksek performanslı, izlenebilir Spring Boot orta katmanı (middleware).
3. **B2B Bayi & Saha Satış Portalı:** Bayilerin anlık stok, müşteri bazlı fiyat listesi, cari ekstre ve kredi kartı/havale tahsilatı görebildiği, ERP ile çift yönlü konuşan modern web portalı.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

Hizmet portföyünün tasarlanması, paketlenmesi ve satışı sırasında 8 kişilik ekip şu şekilde çalışır:

| Rol | Kişi | Portföy ve Değer Önerisi Sorumluluğu |
| :--- | :--- | :--- |
| MBA Mezunu | 1 | Paket fiyatlaması, ROI senaryoları, satış broşürleri ve teklif dili |
| Product Owner | 1 | Her paketin "Kapsam İçi / Kapsam Dışı" sınırlarının netleştirilmesi |
| İş / Sistem Analisti | 2 | Katman 1 (Dijital Röntgen) teslimat şablonu ve BPMN standartları |
| Dynamics 365 Uzmanı | 1 | D365 Fast-Track kurulum şablonu ve sabit veri aktarım araçları |
| Java/Spring Boot Müh. | 3 | Yeniden kullanılabilir B2B Portal ve Integration Hub çekirdek kodu |

### Pratik Şablon: Katman 1 (Dijital Röntgen) Teslimat İçeriği

Müşteriye 2-3 haftalık ücretli analiz sonunda şu 5 somut belge klasör halinde sunulur (bu belgeler müşterinin kendi mülkiyetidir):
1. **AS-IS Süreç Haritası:** Kritik 5-8 iş sürecinin BPMN 2.0 diyagramları ve darboğaz listesi.
2. **TO-BE Hedef Mimari:** Dynamics 365 ve özel Java modüllerinin nasıl konuşacağını gösteren üst düzey mimari şema.
3. **Veri ve Entegrasyon Envanteri:** Taşınacak verilerin temizlik durumu ve dış sistem entegrasyon listesi.
4. **Finansal Etki ve ROI Raporu:** Beklenen işçilik tasarrufu, stok optimizasyonu ve geri dönüş süresi hesabı.
5. **Fazlandırılmış Yol Haritası ve Sabit Teklif:** Faz 1 (MVP), Faz 2 ve Faz 3 için net takvim ve bütçe.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Ücretsiz Danışmanlık Verip Kapsam Kaptırmak:** Detaylı mimari çizimleri ve iş analizi dokümanlarını sözleşmesiz ve ücretsiz paylaşmak, ekibin en değerli fikri emeğini bedavaya dağıtmak demektir.
- **Her Müşteriye Sıfırdan Özel Paket Uydurmak:** Standartlaştırılmamış hizmet portföyü, her projede yeni riskler ve öngörülemeyen eforlar doğurur. Yüzde 70 standart şablon + yüzde 30 müşteri uyarlaması dengesi korunmalıdır.
- **Katman 4'ü (Bakım/SLA) Sözleşmeye Başta Koymamak:** Proje bittikten sonra aylık bakım anlaşması satmak zordur. SLA ve sürekli destek paketi, daha Katman 2 sözleşmesi imzalanırken ek protokol olarak masaya konmalıdır.
- **Aşırı Vaat (Over-promising):** Ölçülemeyecek veya müşterinin iç disiplinine bağlı olan "satışlarınız yüzde 50 artacak" gibi vaatler yerine, kontrol edebildiğimiz "sipariş işleme süresi yüzde 60 azalacak" gibi operasyonel metrikler taahhüt edilmelidir.

## 5. Aksiyon Kontrol Listesi

- [ ] 4 Katmanlı Değer Merdiveninin her basamağı için 2 sayfalık, finansal çıktı odaklı Türkçe ve İngilizce hizmet tanıtım PDF'i hazırla.
- [ ] Katman 1 (Dijital Röntgen) için standart 3 haftalık çalışma takvimi ve 5'li teslimat şablonunu oluştur.
- [ ] Java ekibi ile birlikte yeniden kullanılabilir "Integration Hub" ve "B2B Portal" çekirdek modüllerinin teknik yol haritasını çıkar.
- [ ] Tüm satış tekliflerinde "Kapsam İçi / Kapsam Dışı" ve "Ölçülebilir Başarı Kriterleri (KPI)" bölümlerini zorunlu hale getir.
- [ ] Her Katman 2 teklifinin son sayfasına zorunlu olarak 3 kademeli (Bronze/Silver/Gold) Katman 4 SLA bakım seçeneği ekle.
