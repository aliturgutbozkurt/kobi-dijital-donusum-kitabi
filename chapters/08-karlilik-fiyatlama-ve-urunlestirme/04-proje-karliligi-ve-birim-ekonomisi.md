# Ders 8.4: Proje Kârlılık Analizi: Brüt Kâr Marjı (%50+ Hedefi), Efor Sapması, Müşteri Kârlılık Skoru ve Kötü Müşteriyi Eleme

> **Yönetici Özeti:** Yüksek ciro, yüksek kâr demek değildir; yanlış fiyatlanan veya kapsamı kontrolsüz büyüyen iki büyük proje, 8 kişilik bir şirketin tüm yıllık kârını silebilir. Bu ders, proje bazlı brüt kâr marjı (yüzde 50+ hedefi) ve gerçekleşen efektif saatlik ücret (ABR) hesaplama formüllerini, efor sapması erken uyarı sistemini, Müşteri Kârlılık Skoru (CPS) matrisini ve zarar ettiren müşteriden profesyonelce çıkış protokolünü kurar.

## 1. Bağlam ve Türkiye B2B Satış / Kârlılık Gerçeği

Türkiye'de birçok yazılım ve danışmanlık şirketi yıl sonunda 15 milyon TL fatura kesip kasasında neredeyse hiç nakit kalmadığını görür. Bunun nedeni "şirket toplamı"na bakıp **proje ve müşteri bazlı birim ekonomisini** ölçmemektir.

8 kişilik bir ekipte kapasite sonludur. Aylık toplam satılabilir mühendislik ve analist kapasitesi yaklaşık **950 – 1.050 saat** civarındadır (tatiller, izinler, iç toplantılar ve satış desteği düşüldükten sonra). Bu kısıtlı kapasiteyi yüzde 18 marjlı, sürekli kapsam zorlayan, ödemeyi 60 gün geciktiren bir müşteriye bağlamak; yüzde 55 marjlı iyi bir müşteriyi geri çevirmek demektir (Fırsat Maliyeti).

Özellikle şahıs şirketi aşamasında artan oranlı gelir vergisi (yüzde 15'ten yüzde 40'a çıkan dilimler) ve geçici vergi ödemeleri nedeniyle, brüt kâr marjı yüzde 45'in altında kalan projeler vergi sonrası gerçekte ekibe büyüme sermayesi bırakamaz. Bu yüzden **Yüzde 50+ Brüt Kâr Marjı** bir temenni değil, hayatta kalma eşiğidir.

## 2. Sistem, Formüller ve Uygulama Çerçevesi

### Proje Birim Ekonomisi Temel Formülleri

```text
Tam Yüklenmiş Saatlik Maliyet (Kişi Bazlı) = (Aylık Brüt Maliyet + Paylaştırılmış Genel Gider) / Aylık Faturalanabilir Saat (130 saat)

Proje Doğrudan Maliyeti = Toplam(Gerçekleşen Saat x Rol Bazlı Tam Yüklenmiş Saatlik Maliyet) + Proje Özel Yazılım/Bulut Gideri

Proje Brüt Kâr Marjı (Yüzde) = ((Proje Net Geliri - Proje Doğrudan Maliyeti) / Proje Net Geliri) x 100

Gerçekleşen Efektif Saatlik Ücret (ABR) = Proje Net Geliri / Projede Harcanan Toplam Gerçek Saat

Efor Sapma Oranı (Yüzde) = ((Gerçekleşen Saat - Planlanan Saat) / Planlanan Saat) x 100
```

### Örnek Proje Kârlılık Tablosu (8 Kişilik Ekip — Gerçekçi Senaryo)

| Proje Adı | Net Gelir | Planlanan Saat | Gerçekleşen Saat | Doğrudan Maliyet | Brüt Marj | Gerçek ABR |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Proje A (Ürünleşmiş B2B Portal) | 750.000 TL | 220 saat | 205 saat | 246.000 TL | Yüzde 67,2 | 3.658 TL/sa |
| Proje B (D365 + Özel Üretim) | 1.350.000 TL | 480 saat | 540 saat | 648.000 TL | Yüzde 52,0 | 2.500 TL/sa |
| Proje C (Kapsam Sapan Özel İş) | 900.000 TL | 350 saat | 610 saat | 732.000 TL | Yüzde 18,7 | 1.475 TL/sa |

Tablo net bir gerçeği ortaya koyar: Proje C ciroda Proje A'dan daha büyük görünse de saat başına yalnızca 1.475 TL kazandırmış ve 610 saatlik kıymetli mühendis kapasitesini kilitleyerek şirkete ağır fırsat maliyeti yaratmıştır.

### Efor Sapması Erken Uyarı Sistemi (Trafik Işığı Kuralı)

Kârlılık proje bittikten sonra değil, **her iki haftalık sprint sonunda** ölçülür:
- **Yeşil (Sapma < Yüzde 10):** Plan dahilinde devam.
- **Sarı (Sapma Yüzde 10 – 20):** Product Owner ve MBA lideri derhal kök neden analizi yapar (teknik tahmin hatası mı, müşteriden gelen kontrolsüz kapsam artışı mı?). Müşteri kaynaklıysa Change Request açılır.
- **Kırmızı (Sapma > Yüzde 20):** Yönetim müdahalesi zorunludur. Müşteri sponsoruyla kapsam yeniden önceliklendirme toplantısı yapılır; kanama durdurulmadan yeni özellik geliştirilmez.

### Müşteri Kârlılık ve Sağlık Skoru (CPS — 100 Puan Üzerinden)

| Kriter | Ağırlık | 5 Puan (İdeal) | 1 Puan (Toksik) |
| :--- | :--- | :--- | :--- |
| Brüt Kâr Marjı | Yüzde 35 | Yüzde 55 ve üzeri | Yüzde 30 altı |
| Tahsilat Disiplini | Yüzde 25 | Vadesinde veya peşin ödeme | 30+ gün sürekli gecikme |
| Kapsam ve İletişim Uyumu | Yüzde 20 | Karar verici hızlı, yazılı süreç | Sürekli WhatsApp krizi, kapsam zorlama |
| Büyüme / Referans Potansiyeli | Yüzde 20 | Retainer + ek faz + güçlü referans | Tek seferlik iş, referans vermiyor |

- **80 – 100 Puan (A Sınıfı Müşteri):** VIP öncelik, proaktif QBR, yeni ürünlerde pilot ortaklık.
- **60 – 79 Puan (B Sınıfı Müşteri):** Standart SLA, marj iyileştirme ve ürünleştirme ile A sınıfına taşıma.
- **60 Puan Altı (C/D Sınıfı — Kötü Müşteri):** Yenileme döneminde fiyatı yüzde 35-50 artırarak ya kârlı hale getirme ya da profesyonelce yolları ayırma (firing bad clients).

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Script

| Ekip Rolü | Kârlılık Takibindeki Sorumluluğu |
| :--- | :--- |
| Tüm 8 Kişi (Zorunlu Disiplin) | Günlük 2 dakikada proje bazlı gerçek saat girişi (Clockify / Harvest / Jira) |
| MBA Mezunu (CFO Şapkası) | Aylık Proje Kârlılık Tablosu, ABR analizi, nakit akışı ve vergi planlaması |
| 1 Product Owner | Sprint sonu "Tamamlanan İş Yüzdesi vs. Harcanan Efor Yüzdesi" (Burn-up) kontrolü |
| 2 İş Analisti + D365/Java Lideri | Geçmiş sapmalara göre yeni teklif tahmin katsayılarını (buffer) kalibre etme |

### Kötü Müşteriyi Profesyonelce Eleme veya Fiyat Yenileme Scripti

Zarar ettiren bir müşteriye asla kaba davranılmaz; iş modeli değişikliği gerekçe gösterilerek net ve saygılı bir sınır çizilir:

> "Orhan Bey, son 6 aydaki çalışmamızı operasyonel olarak gözden geçirdik. Ekibimizin standart destek ve geliştirme kapasitesini yeni dönemde yalnızca tam kapsamlı Büyüme Paketi (aylık 95.000 TL) ve yazılı bilet sistemi üzerinden sunma kararı aldık. Önümüzdeki ay yenileme dönemimizde bu standartla devam etmek isterseniz memnuniyetle sürdürürüz; bütçenize uymuyorsa da 30 gün içinde tüm kaynak kodlarınızı ve dokümantasyonunuzu yeni seçeceğiniz ekibe sorunsuz devretmek için elimizden geleni yapacağız."

Bu yaklaşım ya müşteriyi kârlı hale getirir ya da itibarınızı koruyarak ekibinizin en değerli kaynağını (zamanını) yüksek marjlı müşterilere açar.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Zaman Takibini (Time Tracking) "Mikro Yönetim" Sanıp Yapmamak:** Saatlik fatura kesmeseniz bile iç maliyeti ölçmek için zaman takibi şarttır. Zaman takibi personeli gözetlemek için değil, hangi projenin ve hangi ürün paketinin para kazandırdığını görmek için yapılır.
- **Satış Öncesi ve Proje Yönetimi Saatlerini Maliyete Eklememek:** Sadece Java yazılımcısının saatini sayıp PO, İş Analisti ve MBA liderinin projede harcadığı saatleri sıfır kabul etmek marjı kağıt üzerinde yüzde 15-20 şişirir.
- **Geç Ödeyen Müşteriye Çalışmaya Devam Etmek:** Faturası 15 gün geciken müşteride yeni sprint açmak, kendi nakdinizle müşteriyi finanse etmek demektir. Sözleşmede "vadesi 15 gün geçen ödemede geliştirme durdurma hakkı" yer almalıdır.
- **Şahıs Şirketinde Kârı Şahsi Harcamayla Karıştırmak:** Şahıs şirketinde banka hesabı ayrı tutulmazsa brüt kâr ile vergi borcu birbirine karışır. Her gelen faturanın KDV'si ve tahmini yüzde 30 gelir vergisi karşılığı anında ayrı bir "Vergi ve Rezerv Hesabı"na aktarılmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm 8 kişilik ekip için basit bir zaman takip aracı (Clockify/Harvest) kur; proje ve "Bakım / Yeni Geliştirme / İç Toplantı" etiketlerini tanımla.
- [ ] Her rol için tam yüklenmiş saatlik iç maliyet tablosunu çıkar (3 ayda bir enflasyona göre güncelle).
- [ ] Her ayın 5'inde "Aylık Proje Brüt Kâr Marjı ve Efektif Saatlik Ücret (ABR)" raporunu yönetim toplantısında incele.
- [ ] Mevcut tüm müşterileri 100 puanlık CPS matrisinde skorla; 60 puanın altındaki müşteriler için fiyat artışı veya çıkış takvimi belirle.
- [ ] Her tahsilatta KDV + tahmini gelir vergisi payını otomatik olarak ayrı bir rezerv hesabına ayırma kuralını başlat.
