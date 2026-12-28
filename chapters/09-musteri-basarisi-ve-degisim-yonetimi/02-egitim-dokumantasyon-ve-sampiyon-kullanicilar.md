# Ders 9.2: Süper Kullanıcı (Key User) Programı, Mikro Eğitim Videoları ve Canlıya Geçiş (Hypercare) Protokolü

> **Yönetici Özeti:** Geleneksel yazılım projelerinde yapılan 4 saatlik konferans salonu eğitimlerinin %80'i 48 saat içinde unutulur. 8 kişilik bir teknoloji ekibinin 50-200 kullanıcılı KOBİ'lerde destek çağrıları altında ezilmeden yüksek memnuniyet sağlamasının tek yolu, müşteri içinde kendi kendine yeten bir "Süper Kullanıcı" ağı kurmak, görev odaklı 2-3 dakikalık mikro eğitim videoları üretmek ve canlıya geçişi disiplinli bir 30 günlük Hypercare (Yoğun Bakım) protokolüyle yönetmektir.

## 1. Bağlam ve Stratejik Önem

8 kişilik bir ekiple aynı anda 3 ila 5 aktif müşteri projesini yürütürken, her kullanıcının "Faturayı nereden iptal ediyordum?" sorusunu doğrudan bizim mühendislerimize veya analistlerimize sorması sürdürülebilir değildir. Böyle bir destek yükü, yüksek katma değerli yazılım geliştirme ve yeni satış kapasitemizi hızla tüketir.

Öte yandan, müşteri tarafında canlıya geçişin ilk 2 haftası (Hypercare dönemi) algının kalıcı olarak şekillendiği kritik penceredir. İlk hafta yaşanan 15 dakikalık bir tıkanıklık hızla çözülürse ekibe duyulan güven artar; aynı tıkanıklık 2 gün sahipsiz kalırsa kullanıcılar "bu sistem çalışmıyor" etiketini yapıştırır. Bu nedenle eğitim, dokümantasyon ve ilk 30 gün desteği rastgele değil, tekrarlanabilir bir fabrika disipliniyle tasarlanmalıdır.

## 2. Çerçeve, Playbook ve Uygulama Adımları

### A. Süper Kullanıcı (Key User) Programı (Eğiticinin Eğitimi)

Her departmandan (Satış, Satınalma, Depo, Üretim, Finans) 1 kişi "Süper Kullanıcı" olarak seçilir. Seçim kriteri kıdem değil, teknolojiye yatkınlık, iletişim gücü ve ekip içinde sözünün dinlenmesidir.
- **Erken Dahiliyet:** Süper kullanıcılar yalnızca eğitimde değil, UAT (Kullanıcı Kabul Testi) aşamasında sisteme dahil edilir. Testi kendi eliyle onaylayan kişi, sahada sistemin en güçlü savunucusu olur.
- **Birinci Seviye Destek (L1) Kalkanı:** Son kullanıcı sorusunu önce kendi departmanındaki Süper Kullanıcıya sorar. Süper Kullanıcı çözemezse bileti bizim destek portalımıza açar. Bu yapı, ekibimize gelen tekrarlı destek taleplerini %65-75 oranında azaltır.
- **Statü ve Sertifika:** Eğitim sonunda şirket yöneticisinin imzaladığı "Dijital Dönüşüm Uzmanı / Süper Kullanıcı Sertifikası" verilir. Bu küçük jest, KOBİ ortamında yüksek motivasyon yaratır.

### B. Mikro Eğitim Videoları ve Görev Odaklı Dokümantasyon

200 sayfalık PDF kullanım kılavuzlarını kimse okumaz. Bunun yerine "Tam Zamanında Öğrenme" (Just-in-Time Learning) mimarisi kurarız:
1. **3 Dakika Kuralı:** Her video tek bir iş görevini anlatır (örneğin: "Yeni Satış Siparişi Oluşturma — 2 dk 15 sn", "İade Faturası Kesme — 1 dk 50 sn").
2. **Görsel İşaretleme:** Ekran kaydı alınırken tıklanan butonlar vurgulanır, gereksiz teknik jargondan kaçınılır.
3. **Erişim Kolaylığı:** Videolar ve 1 sayfalık adım adım görsel kartlar (Cheat Sheet), uygulamanın içine veya müşteri intranetine doğrudan gömülür. Depo gibi bilgisayar başı olmayan alanlarda duvarlara QR kodlu hızlı rehberler asılır; çalışan telefonla okutup 90 saniyelik videoyu izler.

### C. 30 Günlük Hypercare (Yoğun Bakım) Protokolü

Canlıya geçiş (Go-Live) bir bitiş çizgisi değil, kontrollü bir kalkış sürecidir. İlk 30 günü 3 faza böleriz:

| Faz | Zaman Aralığı | Destek Ritmi | Hedef |
| :--- | :--- | :--- | :--- |
| Faz 1: Kırmızı Alarm | 1. - 5. İş Günü | Günlük 15 dk sabah/akşam kontrol | Blokajları 2 saat içinde çözmek |
| Faz 2: Stabilizasyon | 6. - 15. İş Günü | Günlük 15 dk tek kontrol | Tekrarlayan hataları kökünden gidermek |
| Faz 3: Normalleşme | 16. - 30. İş Günü | Haftada 2 kez 20 dk toplantı | Standart SLA ve bakım sözleşmesine geçiş |

### D. Önceliklendirme ve SLA Matrisi (Hypercare Dönemi)

Her talebin "Acil!" olarak etiketlenmesini önlemek için sözleşmeye ve Hypercare el kitabına net bir önem derecesi tablosu konur:

| Seviye | Tanım | İlk Yanıt Süresi | Çözüm Hedefi |
| :--- | :--- | :--- | :--- |
| P1 - Kritik | Tüm sistem kapalı veya sevkiyat/fatura tamamen durdu | 15 dakika | 2 saat |
| P2 - Yüksek | Kritik bir süreçte hata var ama geçici çözüm mevcut | 1 saat | 8 iş saati |
| P3 - Orta | Tekil kullanıcı hatası veya rapor formatı sorunu | 4 iş saati | 2 iş günü |
| P4 - Düşük | Yeni özellik talebi, kozmetik iyileştirme | 1 iş günü | Sonraki sprint |

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

| Ekip Rolü | Eğitim ve Hypercare Sorumluluğu | Çıktı |
| :--- | :--- | :--- |
| 2 İş / Sistem Analisti | Süper kullanıcı eğitimi, video kayıtları, L2 destek | 15-25 adet mikro video ve QR kartlar |
| D365 ERP Uzmanı | ERP rol/yetki hataları ve finansal mutabakat desteği | Hypercare günlük ERP sağlık kontrolü |
| 3 Java Mühendisi | Entegrasyon izleme, P1/P2 bug fix, log analizi | Sıfır veri kayıplı entegrasyon monitörü |
| Product Owner | Gelen P4 taleplerini kapsam dışına (Faz 2 backlog) ayırır | Faz 2 Ürün İş Listesi (Backlog) |
| MBA Mezunu | Hypercare kapanış raporu ve SLA bakım geçişi imzası | Hypercare Kapanış ve Kabul Tutanağı |

### Pratik Şablon: Günlük Hypercare Durum Özeti (Müşteri Sponsoruna Akşam 18:00 Raporu)

Hypercare'in ilk 10 iş gününde müşteri yöneticisine tek paragraflık standart bir özet atmak güveni zirveye taşır:

- **Tarih / Gün:** Hypercare Gün 3 (12 Mart)
- **Genel Durum:** YEŞİL (Tüm kritik sevkiyat ve fatura akışları aktif)
- **Bugün Açılan / Kapatılan Bilet:** 14 açıldı / 12 kapatıldı (2 adet P3 yarın 11:00'e kadar kapanacak)
- **Kritik Metrik:** Bugün sistem üzerinden 184 sipariş işlendi, 162 irsaliye kesildi.
- **Öne Çıkan Gözlem:** Depo ekibinde barkod okutma hızı dün 45 saniyeyken bugün 18 saniyeye düştü.
- **Yarınki Odak:** E-fatura toplu gönderim performans testi ve muhasebe kapanış provası.

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Hata 1: Eğitimi canlıya geçişten 1 ay önce yapmak.** Kullanıcı öğrenip 3 hafta kullanmazsa her şeyi unutur. *Çözüm:* Son kullanıcı eğitimlerini canlıya geçişten en fazla 3-5 iş günü önce gerçekleştirin.
- **Hata 2: WhatsApp gruplarından teknik destek vermek.** WhatsApp'ta talepler kaybolur, öncelik belirlenemez ve 8 kişilik ekip gece 23:00'te bile mesaj yağmuruna tutulur. *Çözüm:* İlk günden itibaren merkezi bir bilet sistemi (Jira Service Management, Linear veya basit bir web portalı) zorunlu kılın; WhatsApp yalnızca P1 acil durum alarm kanalı olsun.
- **Hata 3: Hypercare dönemini yeni özellik geliştirme dönemine çevirmek.** Kullanıcılar "Şuraya bir buton daha eklense güzel olur" demeye başlar. *Çözüm:* Product Owner bu talepleri nazikçe kaydedip "Faz 2 Geliştirme Listesi"ne alır; Hypercare yalnızca mevcut kapsamın hatasız çalışmasına odaklanır.
- **Hata 4: Hypercare'in ne zaman bittiğini resmi olarak ilan etmemek.** Kapanış tutanağı alınmazsa müşteri 6 ay boyunca ücretsiz yoğun bakım bekler. *Çözüm:* 30. günde başarı metriklerini içeren "Hypercare Kapanış ve Bakım Sözleşmesine Geçiş Tutanağı" imzalatın.

## 5. Aksiyon Kontrol Listesi

- [ ] Proje başlangıcında her departman için 1 Süper Kullanıcı atamasını yazılı olarak onayla.
- [ ] En sık yapılan 15-20 kullanıcı işlemi için her biri 3 dakikanın altında mikro eğitim videoları kaydet.
- [ ] Saha çalışanları (depo, üretim hattı) için tek sayfalık, QR kodlu görsel hızlı rehberler hazırla.
- [ ] Canlıya geçişten önce bilet takip sistemini kur ve P1-P4 SLA tablosunu müşteriyle paylaş.
- [ ] İlk 10 iş günü boyunca her akşam saat 18:00'de müşteri sponsoruna 5 satırlık Hypercare Durum Özeti gönder.
- [ ] 30. gün sonunda Hypercare Kapanış Tutanağını imzalatarak ekibi düzenli aylık bakım (retainer) modeline geçir.
