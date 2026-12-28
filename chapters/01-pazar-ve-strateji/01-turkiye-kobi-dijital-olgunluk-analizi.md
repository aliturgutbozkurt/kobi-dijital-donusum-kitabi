# Ders 1.1: Türkiye'de KOBİ ve Orta Ölçekli İşletmelerin Dijital Olgunluk Haritası ve Fırsat Alanları

> **Yönetici Özeti:** Türkiye ekonomisinin omurgasını oluşturan KOBİ ve orta ölçekli işletmeler, yüksek enflasyon, artan işçilik maliyetleri ve sıkılaşan regülasyonlar nedeniyle verimlilik odaklı dijitalleşmeye mecbur kalmıştır. Bu ders, 8 kişilik çekirdek ekibimizin (Java/Spring Boot, Dynamics 365, İş Analizi, Product Owner ve MBA) pazardaki gerçek boşlukları nasıl okuyacağını, müşteri olgunluk seviyesini nasıl puanlayacağını ve en yüksek kârlılık getiren dönüşüm fırsatlarını nasıl tespit edeceğini sistematik olarak ortaya koyar.

## 1. Bağlam ve Türkiye Pazarı Gerçeği

TÜİK ve KOSGEB verilerine göre Türkiye'deki toplam girişimlerin yaklaşık yüzde 99,7'si KOBİ statüsündedir; bu işletmeler toplam istihdamın yaklaşık yüzde 70'ini ve toplam cironun yarısına yakınını üretmektedir. Ancak sayısal büyüklüğe rağmen operasyonel olgunluk son derece parçalıdır. 2023 sonunda güncellenen KOBİ tanımına göre yıllık net satış hasılatı veya mali bilançosu 500 milyon TL'yi aşmayan ve 250'den az çalışanı bulunan işletmeler KOBİ kapsamındadır. Bizim asıl hedef pazarımız olan "üst-orta KOBİ ve orta ölçekli işletmeler" (50-500 çalışan, 100 milyon TL - 2 milyar TL yıllık ciro bandı) Türkiye genelinde on binlerce sanayi, ticaret ve hizmet şirketini kapsar.

Bu segmentteki şirketlerin çoğu 2000'li ve 2010'lu yıllarda hızlı büyümüş, ancak süreçlerini ve BT altyapılarını aynı hızda kurumsallaştıramamıştır. Tipik bir Türk orta ölçekli üretim veya dağıtım şirketinde karşımıza çıkan tablo şudur:

- **Ön Muhasebe ve ERP Kopukluğu:** Logo, Mikro, Netsis veya Dia gibi yerel yazılımlar yalnızca fatura kesmek ve e-Defter/e-Fatura göndermek için kullanılır. Üretim planlama, gerçek birim maliyet hesaplama ve depo yönetimi Excel dosyalarında yürür.
- **Veri Siloları ve Manuel Aktarım:** E-ticaret, B2B bayi portalı, kargo entegrasyonları, banka hareketleri ve CRM verileri birbirine bağlı değildir. Personel günde 2-4 saatini sistemler arası veri kopyalamaya harcar.
- **Yönetim Körlüğü:** Şirket patronu veya genel müdürü, ay sonu mizanı kapanmadan hangi ürün grubunda kâr, hangisinde zarar ettiğini göremez. Yüksek enflasyon ortamında 30 günlük gecikmeli maliyet verisi doğrudan sermaye erimesi demektir.
- **Regülasyon Baskısı:** Gelir İdaresi Başkanlığı'nın (GİB) e-Fatura, e-İrsaliye, e-Defter, e-Müstahsil zorunlulukları, KVKK uyum gereklilikleri ve Avrupa Birliği'ne ihracat yapan firmalar için Sınırda Karbon Düzenleme Mekanizması (SKDM/CBAM) izlenebilirlik şartları, şirketleri kayıtlı ve izlenebilir dijital sistemlere geçmeye zorlamaktadır.

Bu yapısal tablo, klasik "web sitesi veya mobil uygulama yapan yazılım evi" modelinin ötesinde, iş süreçlerini uçtan uca dönüştüren disiplinlerarası bir ekip için devasa bir mavi okyanus yaratmaktadır.

## 2. Stratejik Çerçeve ve Uygulanabilir Model

Müşteri adaylarını objektif biçimde değerlendirmek ve satış döngüsünü kısaltmak için 5 seviyeli **Türkiye KOBİ Dijital Olgunluk Matrisi (KDOM)** kullanılır. İlk keşif toplantısında her işletme aşağıdaki 4 eksende 1'den 5'e kadar puanlanır: Süreç Standardizasyonu, ERP ve Veri Entegrasyonu, Karar Destek/Raporlama ve Güvenlik/Uyum.

| Olgunluk Seviyesi | İşletme Profili | Temel Sorun | Ekibimizin İlk Hamlesi |
| :--- | :--- | :--- | :--- |
| Seviye 1: Manuel | Kağıt, WhatsApp, dağınık Excel | Kontrol kaybı, yüksek hata | Bu segmentten uzak dur (bütçe yetersiz) |
| Seviye 2: Temel Dijital | Yerel ön muhasebe, kopuk Excel | Stok tutarsızlığı, maliyet körlüğü | Süreç analizi + Dynamics 365 BC geçişi |
| Seviye 3: Parçalı Sistem | ERP var ama entegre değil | Çift veri girişi, yavaş operasyon | Java/Spring Boot entegrasyon katmanı |
| Seviye 4: Entegre | Merkezi ERP + temel BI | Özel iş kuralları ERP'ye sığmıyor | Özel dikey modül + B2B portal geliştirme |
| Seviye 5: Veri Odaklı | Otomasyon, API ekosistemi | Ölçekleme, AI/tahminleme ihtiyacı | Kurumsal mimari optimizasyonu ve AI |

Ekibimizin en yüksek dönüşüm oranı ve en sağlıklı kâr marjı yakalayacağı alan **Seviye 2'nin üst bandı ile Seviye 3 ve Seviye 4** şirketleridir. Seviye 1 şirketlerde hem değişim direnci yüksektir hem de yazılım yatırım kültürü oluşmamıştır.

### Fırsat Önceliklendirme Formülü (FÖS)

Her potansiyel projeyi veya fırsat alanını değerlendirirken MBA ve Product Owner birlikte şu skoru hesaplar:

`FÖS = (Yıllık Ölçülebilir Finansal Etki Skoru x 0,40) + (Uygulama Hızı Skoru x 0,25) + (Tekrarlanabilirlik / Ürünleşme Potansiyeli x 0,20) + (Patron/Yönetim Sahiplenmesi x 0,15)`

Her kriter 1-10 arasında puanlanır. 7,0 ve üzeri skor alan fırsatlar doğrudan teklif aşamasına taşınır; 5,5 altındaki talepler nazikçe elenir.

### Türkiye Pazarındaki En Yüksek Getirili 5 Fırsat Alanı

1. **Gerçek Zamanlı Maliyet ve Kârlılık Takibi:** Hammadde fiyatlarının döviz ve enflasyonla haftalık değiştiği ortamda, reçete (BOM) bazlı anlık maliyet çıkaran ERP + BI kurulumları.
2. **B2B Bayi ve Toptan Sipariş Portalları:** Telefon ve WhatsApp üzerinden alınan siparişleri self-servis Java/Spring Boot portallarına taşıyıp Dynamics 365 ile çift yönlü entegre etmek.
3. **Depo, Barkod/RF ve Lojistik Otomasyonu:** Yanlış sevkiyatı yüzde 80 azaltan, FIFO/FEFO lot takibi yapan mobil el terminali ve ERP entegrasyonları.
4. **Finansal Otomasyon ve Nakit Akışı Merkezi:** Çoklu banka hesap entegrasyonları (Açık Bankacılık/API), çek/senet vade takibi, otomatik tahsilat mutabakatı.
5. **Uyum ve İzlenebilirlik Çözümleri:** GİB e-Dönüşüm süreçlerinin ERP içinde hatasız otomasyonu, KVKK loglama ve ihracatçı firmalar için lot/karbon izlenebilirliği.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

İlk müşteri teşhisinde (Dijital Olgunluk Check-Up) 8 kişilik ekibimizin her bir üyesinin net bir sorumluluğu vardır:

| Rol | Kişi | Check-Up ve Fırsat Analizindeki Görevi | Çıktı |
| :--- | :--- | :--- | :--- |
| MBA Mezunu | 1 | Finansal etki, ROI hesabı, teşvik uygunluğu | Yatırım Geri Dönüş Raporu |
| Product Owner | 1 | Fırsat önceliklendirme, fazlandırma, yol haritası | 3 Fazlı Dönüşüm Planı |
| İş / Sistem Analisti | 2 | Saha gözlemi, AS-IS BPMN akışları, darboğaz tespiti | Süreç Olgunluk Haritası |
| Dynamics 365 Uzmanı | 1 | Mevcut ERP/muhasebe gap analizi, lisanslama | ERP Mimari Önerisi |
| Java/Spring Boot Müh. | 3 | Entegrasyon noktaları, güvenlik, performans analizi | Teknik Entegrasyon Şeması |

### Pratik Şablon: 1 Sayfalık Dijital Olgunluk Teşhis Formu

Müşteri ile yapılan ilk 60 dakikalık keşif görüşmesinde İş Analisti ve MBA şu 8 soruyu skorlar (1: Yok/Çok Zayıf, 5: Tam Otomatik):

1. Satıştan tahsilata kadar olan süreç tek bir sistemde izlenebiliyor mu?
2. Stok doğruluğu (fiziki stok ile sistem stoğu uyumu) yüzde 95'in üzerinde mi?
3. Sipariş bazlı brüt kâr marjı ay sonu beklenmeden görülebiliyor mu?
4. Banka ekstreleri ve cari mutabakatlar otomatik işleniyor mu?
5. Müşteri/bayi siparişleri manuel veri girişi olmadan sisteme düşüyor mu?
6. Kritik operasyonlar tek bir çalışanın kişisel bilgisine (veya Excel'ine) mi bağlı?
7. Üst yönetim haftalık KPI'ları tek bir canlı ekrandan takip edebiliyor mu?
8. KVKK, veri yedekleme ve yetkilendirme politikaları teknik olarak zorunlu kılınmış mı?

Toplam puan 16-28 aralığındaysa işletme "Acil Süreç ve ERP Dönüşümü" adayıdır; 29-35 aralığındaysa "Entegrasyon ve Özel Yazılım Optimizasyonu" adayıdır.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Teknolojiyi Sorunun Önüne Koymak:** KOBİ patronuna "mikroservis mimarisi" veya "cloud-native" anlatmak satışı öldürür. Patron teknoloji değil; kaçan stoku, geciken tahsilatı ve düşen kâr marjını çözmek ister.
- **Hazır Olmayan Müşteriye Büyük Proje Satmak:** Süreç disiplini sıfır olan Seviye 1 bir firmaya doğrudan büyük bir Dynamics 365 F&O veya özel Java platformu satmak projenin başarısız olmasına ve ekibin itibar kaybetmesine yol açar.
- **Patron Onayı Olmadan Orta Kademe ile İlerlemek:** Türkiye KOBİ kültüründe bütçe ve değişim yetkisi tamamen kurucu ortak veya ikinci nesil yönetim kurulu üyesindedir. Karar verici masada değilse analiz süresi boşa harcanır.
- **Sektörel Regülasyonları Göz Ardı Etmek:** Türkiye'ye özgü e-Fatura, e-İrsaliye, tevkifat, enflasyon muhasebesi ve çek/senet ciro döngülerini bilmeyen global yaklaşımlar sahada çöker.

## 5. Aksiyon Kontrol Listesi

- [ ] KDOM (5 Seviyeli Olgunluk Matrisi) ve 8 soruluk teşhis formunu kurumsal PDF/Notion şablonuna dönüştür.
- [ ] Ekip içindeki 2 İş Analisti ile birlikte hedef 3 sektöre ait tipik "AS-IS darboğaz kütüphanesi" hazırla.
- [ ] MBA tarafından her fırsat alanı için ortalama ROI (yatırım geri dönüş süresi) benchmark tablosu oluştur (hedef: 6-14 ay arası geri dönüş).
- [ ] İlk 20 hedef şirket listesini çıkarırken ciro (100 milyon TL+) ve çalışan sayısı (50+) filtresini zorunlu kriter yap.
- [ ] Keşif toplantılarında teknik jargon yerine finansal kayıp dili (örneğin "yıllık 1,8 milyon TL gizli işçilik ve stok kaybı") kullanma kuralını ekip standardı haline getir.
