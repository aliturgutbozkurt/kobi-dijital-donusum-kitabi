# Ders 9.4: Çeyreklik İş Değerlendirmesi (QBR), Müşteri Sağlık Skoru ve Churn'ü Sıfırlama

> **Yönetici Özeti:** B2B teknoloji hizmetlerinde müşteri kaybı (churn) aniden olmaz; aylar önce başlayan sessiz bir soğumanın sonucudur. Aylık bakım (retainer) gelirlerimizi korumak ve müşteriyi uzun yıllar elimizde tutmak için iki kurumsal mekanizma kurarız: objektif verilere dayalı Müşteri Sağlık Skoru (Customer Health Score) ve her 90 günde bir üst yönetimle yapılan Çeyreklik İş Değerlendirmesi (QBR). Bu ders, 8 kişilik ekibimizin proaktif müşteri başarısı yönetimiyle iptal oranını %5'in altında tutma sistemini anlatır.

## 1. Bağlam ve Stratejik Önem

Türkiye'de yazılım ve ERP danışmanlık firmalarının çoğu "yangın söndürme" modunda çalışır: müşteri aramadığı sürece her şey yolunda sanılır. Oysa müşteri aramayı kestiğinde genellikle iki şeyden biri oluyordur: ya sistemi kullanmayı bırakmışlardır ya da rakip bir firmayla gizlice görüşmeye başlamışlardır.

Şahıs şirketinden kurumsal ölçeğe geçerken en değerli finansal varlığımız yinelenen aylık gelirlerdir (MRR — bakım, destek, yönetilen servis ve lisans gelirleri). Tek bir orta ölçekli müşterinin yıllık 18.000 - 30.000 USD'lik bakım ve geliştirme kontratını kaybetmek, 8 kişilik bir ekip için ciddi bir nakit akışı sarsıntısı demektir. QBR ve Sağlık Skoru, ilişkiyi "tedarikçi — müşteri" çizgisinden çıkarıp "stratejik teknoloji ortağı" seviyesine yükseltir.

## 2. Çerçeve, Playbook ve Uygulama Adımları

### A. Müşteri Sağlık Skoru (0 - 100 Puan Sistemi)

Her ayın ilk iş günü, aktif her müşteri için 5 objektif kriter üzerinden 100 puanlık bir sağlık skoru hesaplanır:

| Kriter | Ağırlık | Ölçüm Yöntemi | Kırmızı Bayrak Eşiği |
| :--- | :--- | :--- | :--- |
| Sistem Kullanımı (Adoption) | %30 | Haftalık aktif kullanıcı oranı | %65'in altı |
| Destek ve Stabilite | %20 | P1/P2 bilet sayısı ve çözüm SLA'sı | Ayda 3'ten fazla P1/P2 |
| Yönetici Etkileşimi | %20 | Sponsorun toplantı ve maillere katılımı | 60 gün cevapsızlık |
| Ticari / Ödeme Disiplini | %15 | Faturaların vadesinde ödenme oranı | 15 günden fazla gecikme |
| Değer Algısı (NPS / CSAT) | %15 | Çeyreklik 2 soruluk memnuniyet anketi | 7/10 altı puan |

**Skor Bazlı Müdahale Protokolü:**
- **80 - 100 (Yeşil — Sağlıklı):** Referans, vaka analizi ve Faz 2/3 genişletme için ideal aday.
- **60 - 79 (Sarı — Dikkat):** 10 gün içinde kök neden analizi yapılır; kullanım düşen departmana ücretsiz 1 saatlik tazeleme oturumu verilir.
- **0 - 59 (Kırmızı — Yüksek Churn Riski):** "Kurtarma Planı" (Save Plan) aktive edilir. MBA mezunu ve Product Owner 48 saat içinde müşteri patronuyla yüz yüze toplantı talep eder, 30 günlük somut iyileştirme taahhüdü sunar.

### B. Çeyreklik İş Değerlendirmesi (QBR — Quarterly Business Review)

QBR bir teknik destek toplantısı değildir; destek biletlerinin tek tek konuşulduğu bir oturum QBR'ı öldürür. QBR, 60 dakikalık bir iş değeri ve gelecek planlama zirvesidir.

**Standart 60 Dakikalık QBR Gündemi:**
1. **Geçen Çeyreğin İş Sonuçları (15 dk):** Sistem üzerinden geçen işlem hacmi, kazanılan adam/saat, azalan hata oranı ve SLA gerçekleşme performansı.
2. **Kullanım ve Adaptasyon Raporu (10 dk):** Hangi departman sistemi en verimli kullanıyor, nerede ek eğitim gerekiyor?
3. **Müşterinin İş Hedefleri Dinlemesi (15 dk):** Önümüzdeki 6-12 ayda yeni şube, ihracat, ürün hattı veya regülasyon değişikliği var mı? (Bu bölümde biz değil, müşteri konuşur.)
4. **Gelecek Çeyrek Yol Haritası ve İnovasyon (15 dk):** Mevcut altyapıdan çıkarılabilecek 2 yeni verimlilik önerisi (AI, BI, otomasyon).
5. **Aksiyon Kararları ve Kapanış (5 dk):** Sorumlular ve tarihler netleştirilir.

### C. Erken Uyarı Sinyalleri ve Churn Önleme

Sağlık skoru düşmeden önce sahada görülen şu 4 sinyal derhal alarm olarak kabul edilir:
- Müşteri tarafındaki proje şampiyonunun veya IT yöneticisinin işten ayrılması.
- Destek biletlerinin aniden sıfıra düşmesi (kullanımın durduğunun işaretidir).
- "Faturayı bu ay biraz öteleyelim" veya "Bakım paketini küçültelim" cümlelerinin duyulması.
- Yeni bir ERP veya yazılım firmasının LinkedIn'de müşteri yöneticisiyle etkileşime girmesi.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

| Ekip Rolü | QBR ve Sağlık Skoru Sorumluluğu | Çıktı |
| :--- | :--- | :--- |
| MBA Mezunu | QBR moderasyonu, yönetici ilişkisi, kurtarma planı lideri | QBR Yönetici Özeti Sunumu |
| Product Owner | Sağlık skoru takibi, gelecek çeyrek yol haritası kurgusu | Aylık Müşteri Sağlık Panosu |
| 2 İş / Sistem Analisti | Departman kullanım verisi ve tasarruf hesaplaması | QBR İş Değeri Metrik Tablosu |
| D365 ERP Uzmanı | Microsoft yeni sürüm/özellik fırsatlarını raporlar | D365 Güncelleme ve Optimizasyon Notu |
| 3 Java Mühendisi | Sistem uptime, hız, entegrasyon başarı oranını çıkarır | Teknik Performans ve SLA Karnesi |

### Pratik Şablon: 1 Sayfalık QBR Yönetici Karnesi

Her QBR toplantısının ilk slaytı aşağıdaki özet tablo ile açılır:

| Performans Göstergesi | Geçen Çeyrek | Bu Çeyrek | Değişim |
| :--- | :--- | :--- | :--- |
| Sistem Çalışma Süresi (Uptime) | %99,4 | %99,9 | +%0,5 |
| İşlenen Toplam Sipariş Adedi | 4.120 | 5.380 | +%30,6 |
| Ortalama SLA Çözüm Süresi | 3,8 saat | 1,9 saat | %50 hızlandı |
| Aktif Kullanıcı Adaptasyonu | %74 | %89 | +15 puan |
| Tahmini Aylık Zaman Tasarrufu | 110 saat | 165 saat | +55 saat/ay |

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Hata 1: QBR'a hazırlıksız gidip sadece "Nasılsınız, bir sorun var mı?" diye sormak.** Bu soru müşterinin aklına sadece şikayetleri getirir ve toplantıyı verimsizleştirir. *Çözüm:* Toplantıdan 48 saat önce veriye dayalı QBR Yönetici Karnesini e-posta ile gönderin; konuşmayı yarattığınız ölçülebilir değer üzerine kurun.
- **Hata 2: Sadece sorun çıktığında müşteriyle görüşmek.** Müşteri sizi yalnızca krizlerle ilişkilendirir. *Çözüm:* Her şey kusursuz giderken bile 90 günde bir QBR disiplinini aksatmayın.
- **Hata 3: Sağlık skorunu sübjektif hislerle doldurmak.** "Patronla aramız iyi, puanı 90" yaklaşımı sahadaki çürümeyi gizler. *Çözüm:* Skorun en az %70'i sistem loglarından, bilet sisteminden ve muhasebe ödeme tarihlerinden otomatik veya objektif olarak çekilmelidir.
- **Hata 4: Şampiyon ayrıldığında geç kalmak.** Müşteri tarafındaki ana kontak işten ayrıldığında yeni gelen yönetici kendi tanıdığı tedarikçiyi getirmek ister. *Çözüm:* Değişikliği öğrendiğiniz ilk hafta yeni yöneticiye "Hoş Geldiniz ve Mevcut Sistem Brifingi" düzenleyip 1 saatlik ücretsiz özet sunun.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm aktif müşteriler için 5 kriterli Müşteri Sağlık Skoru tablosunu kur ve her ayın 1. iş günü güncelle.
- [ ] 60 puanın altına düşen her müşteri için 48 saat içinde devreye girecek standart "30 Günlük Kurtarma Planı" şablonu hazırla.
- [ ] Her aktif müşterinin yıllık 4 adet QBR toplantı tarihini yıl başında takvime sabitle.
- [ ] QBR sunumunu 8 slaytla sınırla: 4 slayt geçmiş değer kanıtı, 4 slayt gelecek büyüme ve otomasyon önerisi olsun.
- [ ] Her QBR sonrasında tek soruluk NPS ("Bizi bir iş arkadaşınıza 0-10 arası ne kadar önerirsiniz?") ölçümü yap ve kaydet.
