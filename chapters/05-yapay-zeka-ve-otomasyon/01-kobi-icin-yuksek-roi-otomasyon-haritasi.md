# Ders 5.1: KOBİ'lerde En Hızlı ROI Getiren 15 Otomasyon Senaryosu (Finans, Satın Alma, Üretim, Satış, İK)

> **Yönetici Özeti:** Türkiye'deki KOBİ'ler yapay zeka veya otomasyon satın almaz; nakit akışı hızı, hata azalması ve personel kapasitesi kazanımı satın alır. Bu ders, 8 kişilik teknik ve iş ekibinin ilk 30 ila 60 gün içinde ölçülebilir yatırım getirisi (ROI) üretebileceği 15 yüksek etkili otomasyon senaryosunu, önceliklendirme matrisini ve müşteri sunum çerçevesini ortaya koyar.

## 1. Bağlam ve Fırsat Alanı

Türkiye'de yıllık cirosu 100 milyon TL ile 1,5 milyar TL arasında değişen üretim, dağıtım ve dış ticaret KOBİ'lerinin temel darboğazı teknoloji eksikliği değil, parçalı sistemler arasındaki manuel köprülerdir. Bir şirkette ERP (Microsoft Dynamics 365 Business Central, Logo, Mikro veya SAP B1) bulunsa dahi; bankalar, e-Fatura entegratörleri, Excel maliyet tabloları, WhatsApp sipariş hatları ve kargo portalları arasında her gün yüzlerce saatlik kopyala-yapıştır işçiliği döner.

Bu tablo, 8 kişilik ekibimiz için son derece net bir ticari fırsat yaratır. Patronlar ve CFO'lar "18 aylık büyük dijital dönüşüm" projelerine bütçe ayırmakta zorlanırken, 4 haftada devreye giren ve 3 ayda kendini amorti eden nokta atışı otomasyonlara hızla onay verir. Otomasyon projeleri aynı zamanda bir "Truva Atı" işlevi görür: Küçük bir finans veya satın alma otomasyonu ile kazanılan güven, şirketin çekirdek ERP dönüşümü ve özel Java/Spring Boot geliştirme projelerinin kapısını açar.

## 2. Metodoloji, Mimari ve Uygulama Sistemi

Bir KOBİ'de otomasyon seçimi yaparken teknik cazibeye değil, **ROI Hız Skoru** formülüne göre hareket edilmelidir. Her aday süreç şu dört parametre ile 1-5 arasında puanlanır:

- **Frekans (F):** İşlem günde veya haftada kaç kez tekrarlanıyor?
- **Hata Maliyeti (H):** Manuel hata olduğunda vergi cezası, stok kaybı veya müşteri kaybı riski nedir?
- **Standartlaşma (S):** Süreç kuralları net mi, yoksa yüksek insan inisiyatifi mi gerektiriyor?
- **Entegrasyon Kolaylığı (E):** Veri kaynakları API, veritabanı veya yapısal belge sunuyor mu?

`ROI Hız Skoru = (F + H + S + E) / 4`. Skoru 3,75 ve üzeri olan süreçler "Faz 1 - Hızlı Kazanım" kapsamına alınır.

### KOBİ'lerde En Hızlı ROI Getiren 15 Otomasyon Senaryosu

Aşağıdaki tablo, beş ana departmanda en yüksek geri dönüşü sağlayan 15 senaryoyu, ortalama kurulum süresini ve beklenen aylık tasarrufu özetler.

| No | Departman | Otomasyon Senaryosu | Kurulum | Aylık Tasarruf |
|---|---|---|---|---|
| 1 | Finans | Çoklu banka ekstrelerinin ERP'ye otomatik mahsup kaydı | 2 Hafta | 60-90 saat |
| 2 | Finans | Vadesi geçen alacaklar için kademeli WhatsApp/E-posta hatırlatma | 1 Hafta | Nakit hızı +%18 |
| 3 | Finans | E-Fatura / E-Arşiv ile cari mutabakat (BA/BS ve bakiye) botu | 2 Hafta | 40-70 saat |
| 4 | Satın Alma | Tedarikçi fiyat tekliflerinin PDF'ten tabloya karşılaştırmalı aktarımı | 3 Hafta | %3-5 alım tasarrufu |
| 5 | Satın Alma | Kritik stok seviyesi altında otomatik satın alma talebi ve onay akışı | 2 Hafta | Stoksuz kalma -%40 |
| 6 | Satın Alma | İrsaliye, sipariş ve fatura üçlü eşleştirme (3-Way Matching) kontrolü | 3 Hafta | %95 hata önleme |
| 7 | Üretim | Üretim iş emri kapanışında hammadde sarfiyat ve fire sapma alarmı | 2 Hafta | Firede %1-2 düşüş |
| 8 | Üretim | Makine duruş ve bakım taleplerinin QR/Mobil form ile ERP'ye düşmesi | 2 Hafta | Duruş süresi -%15 |
| 9 | Üretim | Günlük vardiya üretim özetinin saat 08:00'de yöneticiye raporlanması | 1 Hafta | 25 saat/ay |
| 10 | Satış | E-posta ve WhatsApp siparişlerinin otomatik ERP satış siparişine dönüşümü | 3 Hafta | Sipariş hızı 5x |
| 11 | Satış | Pazaryeri (Trendyol, Hepsiburada) ve B2B portal stok-fiyat senkronizasyonu | 2 Hafta | Ceza ve iptal -%80 |
| 12 | Satış | Müşteri risk limiti ve çek-senet kontrolüne bağlı otomatik sevkiyat onayı | 2 Hafta | Batık riski -%30 |
| 13 | İK | Puantaj, fazla mesai ve izin verilerinin bordro sistemine otomatik aktarımı | 2 Hafta | 30-50 saat |
| 14 | İK | Yeni işe giren personel için ERP, e-posta, zimmet ve KVKK onay akışı | 1 Hafta | 15 saat/ay |
| 15 | İK | SGK teşvik ve raporlu personel bildirimlerinin otomatik kontrol listesi | 2 Hafta | Ceza riski sıfırlama |

### Teknik Mimari Prensibi

Bu 15 senaryonun tamamı tek bir dev yazılım olarak değil, **katmanlı ve modüler** bir yaklaşımla kurulur:

1. **Tetikleyici ve Orkestrasyon Katmanı:** Power Automate veya n8n ile e-posta, webhook, zamanlayıcı ve onay akışları yönetilir.
2. **İş Mantığı ve Güvenli Entegrasyon Katmanı:** Yüksek hacimli veri dönüşümü, banka API şifrelemesi, üçlü eşleştirme kuralları ve kuyruk yönetimi (RabbitMQ/Kafka) Java/Spring Boot mikroservisleri üzerinden çalıştırılır.
3. **ERP ve Veri Katmanı:** Dynamics 365 Business Central / F&O API'leri (OData v4 / REST) veya müşterinin mevcut ERP veritabanı entegrasyon katmanı ile çift yönlü haberleşme sağlanır.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Senaryo

Hızlı ROI projelerinde ekip içi net sınırlar, marjı korumanın tek yoludur.

| Rol | Sorumluluk Alanı | Çıktı |
|---|---|---|
| MBA Mezunu | Müşteri ROI hesabı, fiyatlandırma, patron sunumu | 1 sayfalık Finansal Etki Raporu |
| Product Owner | Faz 1 kapsam kilidi, ürünleştirilebilir şablon tasarımı | MVP Kapsam Belgesi ve Backlog |
| 2 İş / Sistem Analisti | Mevcut süreç haritalama (As-Is / To-Be), istisna senaryoları | BPMN Akış Diyagramı ve Test Matrisi |
| 1 D365 ERP Uzmanı | ERP API uç noktaları, onay mekanizması, Power Automate akışı | ERP Entegrasyon ve Yetki Paketi |
| 3 Bilgisayar Mühendisi | Spring Boot entegrasyon servisi, OCR/AI parser, hata kurtarma | Canlı Servis, Loglama ve İzleme Paneli |

### Gerçekçi KOBİ Senaryosu: 450 Milyon TL Cirolu Gıda Dağıtım Şirketi

Müşteri günde 140 adet bayi siparişini WhatsApp ve e-posta üzerinden alıyor; 3 satış destek personeli bu siparişleri manuel olarak ERP'ye giriyor. Hatalı ürün kodu nedeniyle ayda ortalama 18 yanlış sevkiyat yapılıyor ve her yanlış sevkiyatın lojistik/iade maliyeti 4.500 TL.

- **Mevcut Aylık Kayıp:** 3 personelin zamanının %60'ı (yaklaşık 95.000 TL işçilik) + 18 hatalı sevkiyat (81.000 TL) = **176.000 TL / ay**.
- **Çözüm:** E-posta ve WhatsApp Business API'den gelen mesaj ve PDF'lerin Spring AI + n8n hattı ile ayrıştırılıp Dynamics 365 Business Central'a "Taslak Satış Siparişi" olarak düşürülmesi. Güven skoru %95 altındaki satırların insan onayına (Human-in-the-Loop) yönlendirilmesi.
- **Proje Bedeli:** 240.000 TL kurulum + 18.000 TL/ay bakım ve AI tüketim paketi.
- **Geri Ödeme Süresi (Payback):** 1,5 ay.

### Müşteriye Sunulacak ROI Hesaplama Şablonu (Toplantı Özeti)

Aşağıdaki özet metni, keşif toplantısından 24 saat sonra karar vericiye (Patron/CFO) e-posta ile gönderin:

> **Konu:** [Şirket Adı] — 30 Günlük Hızlı Kazanç Otomasyon Analizi ve ROI Özeti
>
> Sayın [Ad Soyad],
>
> Dünkü süreç incelememizde [Departman Adı] ekibinizin haftada ortalama [X] saatini [Süreç Adı] için manuel veri aktarımına harcadığını ve bu noktada aylık yaklaşık [Y] TL operasyonel kayıp oluştuğunu tespit ettik.
>
> Mevcut ERP yapınızı bozmadan, 3 hafta içinde devreye alabileceğimiz otomasyon modülü ile bu süreyi %85 oranında azaltmayı ve manuel giriş hatalarını sıfıra yaklaştırmayı hedefliyoruz. Yatırımın kendini geri ödeme süresi hesaplamalarımıza göre [Z] aydır.
>
> Ekteki 1 sayfalık teknik akış ve maliyet tablosunu inceledikten sonra Perşembe günü 15 dakikalık bir değerlendirme yapabilir miyiz?

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Kötü süreci olduğu gibi otomatize etmek:** Karmaşık ve kuralsız bir süreci koda dökmek sadece hatayı hızlandırır. Analistler otomasyon öncesi gereksiz onay adımlarını mutlaka temizlemelidir.
- **İstisna yönetimini (Exception Handling) atlamak:** KOBİ verisi dağınıktır; faturada VKN eksik olabilir, cari kart açılmamış olabilir. Her otomasyonda "otomatik işlenemeyen kayıtlar" için bir bekleme kuyruğu ve sorumluya bildirim mekanizması kurulmalıdır.
- **Ölçümlemeden canlıya geçmek:** Proje başlamadan önceki işlem süresi ve hata oranı yazılı olarak mutabık kalınmazsa, müşteri 2 ay sonra değeri unutur. "Önce/Sonra" metrikleri sözleşme ekine yazılmalıdır.
- **Tek seferlik özel kod tuzağına düşmek:** Her müşteriye sıfırdan kod yazmak ekibi kilitler. 3 mühendis, banka ekstresi ve sipariş ayrıştırma gibi modülleri parametrik çekirdek kütüphane olarak geliştirmelidir.

## 5. Aksiyon Kontrol Listesi

- [ ] 15 senaryo arasından ekibin en hızlı ürünleştirebileceği 3 "Amiral Gemisi" paketi seçin (Öneri: Banka Ekstresi, 3-Way Matching, Sipariş Otomasyonu).
- [ ] İş analistleri ile her 3 paket için standart BPMN şablonu ve keşif soru seti hazırlayın.
- [ ] MBA mezunu liderliğinde interaktif bir "ROI Hesaplayıcı" Excel/web aracı oluşturun.
- [ ] D365 uzmanı ve Java ekibi ile örnek bir demo ortamı (sahte verilerle canlı çalışan uçtan uca akış) kurun.
- [ ] İlk 5 hedef müşteri görüşmesinde tüm ERP'yi değil, sadece 30 günlük Hızlı Kazanım paketini teklif edin.
