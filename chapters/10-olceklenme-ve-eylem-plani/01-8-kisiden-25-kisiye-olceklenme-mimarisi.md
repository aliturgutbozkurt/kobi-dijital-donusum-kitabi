# Ders 10.1: 8 Kişiden 25 Kişiye Büyüme: İşe Alım Sırası, Bilgi Paylaşımı ve Kültürün Korunması

> **Yönetici Özeti:** 8 kişilik çekirdek bir ekip, yüksek güven ve doğrudan iletişimle harikalar yaratabilir; ancak 12 kişiyi geçtiğinizde "herkesin her şeyi bilmesi" dönemi biter ve iletişim kaosu başlar. 8 kişiden 25 kişiye büyürken yanlış sırayla işe alım yapmak, nakit akışını tüketir ve teslimat kalitesini düşürür. Bu ders, 3 yıllık büyüme yolculuğunda şahıs şirketinden kurumsal anonim/limited yapıya geçerken hangi pozisyonların ne zaman açılacağını, 2-pod (takım) yapısına geçiş mimarisini, kurumsal hafıza sistemini ve kurucu mühendislik kültürünü bozmadan ölçeklenme kurallarını ortaya koyar.

## 1. Bağlam ve Stratejik Önem

8 kişilik başlangıç kadromuz (3 Java Mühendisi, 1 D365 ERP Uzmanı, 2 İş/Sistem Analisti, 1 Product Owner, 1 MBA Mezunu) aynı anda maksimum 3 ila 4 orta ölçekli projeyi ve 4-6 bakım müşterisini yüksek kalitede taşıyabilir. Bu kapasiteyle yıllık yaklaşık 350.000 - 500.000 USD ciro bandına ulaşılır.

Ancak 1.500.000 USD ve üzeri ciroya çıkmak, hem Türkiye'de pazar lideri olmak hem de Avrupa/MENA'ya ihracat yapmak için 25 kişilik bir organizasyona evrilmek gerekir. Teknoloji hizmet şirketlerinin çoğu "10-15 kişi ölüm vadisinde" tıkanır: kurucular hâlâ her satır kodu ve her müşteri teklifini kendileri yapmak zorunda kalır, yeni işe alınanlar aylarca verimli olamaz ve kâr marjı %35'ten %10'a düşer. Ölçeklenme rastgele adam almak değil, tekrarlanabilir "Teslimat Podları" (Delivery Pods) kurmaktır.

## 2. Çerçeve, Playbook ve Uygulama Adımları

### A. Aşamalı İşe Alım Sırası (8 -> 15 -> 25 Kişi)

İşe alım asla "gelecekte iş gelir" umuduyla değil, **%80 kapasite doluluğu + 6 aylık nakit tamponu** tetikleyicisiyle yapılır. İlk kritik darboğazımız tek olan **D365 ERP Uzmanı** ve **Satış/Ön-Satış** kapasitesidir.

| Büyüme Fazı | Toplam Kişi | Öncelikli Yeni Roller | Tetikleyici Ciro (Yıllık) |
| :--- | :--- | :--- | :--- |
| Faz 1 (Çekirdek) | 8 kişi | Mevcut 8 kişilik kurucu kadro | 0 - 400.000 USD |
| Faz 2 (Kapasite Kilidi) | 15 kişi | +1 D365 Uzmanı, +2 Java/Fullstack, +1 Frontend/UI, +1 QA/Otomasyon, +1 İş Analisti, +1 B2B Satış/SDR | 400.000 - 900.000 USD |
| Faz 3 (Ölçek ve İhracat) | 25 kişi | +2 D365/Power Platform, +3 Java/AI Mühendisi, +1 DevOps/Cloud, +1 Proje Yöneticisi, +1 İhracat Satış, +1 Müşteri Başarısı (CSM), +1 Finans/İK Operasyon | 900.000 - 2.000.000 USD |

### B. "Teslimat Podu" (Delivery Pod) Mimarisine Geçiş

15 kişiyi geçtiğinizde tek bir büyük ekip yönetilemez. Şirketi iki bağımsız ve kârlı teslimat poduna, 25 kişide ise üç poda böleriz:
- **Pod 1 (Türkiye KOBİ ERP & Otomasyon):** 1 Takım Lideri (Kurucu Kıdemli Java veya D365), 2 Geliştirici, 1 Analist, 1 D365 Uzmanı.
- **Pod 2 (İhracat — Avrupa & MENA):** İngilizce akıcılığı yüksek 1 Teknik Lider, 3 Java/AI Mühendisi, 1 D365 Uzmanı, 1 PO/Analist.
- **Ortak Çekirdek (Shared Services):** MBA Mezunu (Genel Yönetim & Büyüme), QA/DevOps, Finans/İK ve Müşteri Başarısı (CSM).

### C. Kişiye Bağımlılığı Bitiren Kurumsal Hafıza (Knowledge Base)

8 kişilik ekipte tek bir D365 uzmanının hastalanması veya işten ayrılması şirketi felç eder ("Bus Factor = 1" riski). Bunu 6. aydan itibaren şu 3 kural ile ortadan kaldırırız:
1. **Zorunlu ADR (Architecture Decision Record):** Her kritik teknik mimari kararı (neden bu kuyruk yapısı seçildi, D365 API limitleri nasıl aşıldı) 1 sayfalık doküman olarak git reposuna kaydedilir.
2. **İç Wiki ve Tekrar Kullanılabilir Bileşen Kütüphanesi:** Müşteriler için yazdığımız ortak modüller (e-Fatura bağlayıcı, D365 senkronizasyon servisi, JWT/KVKK audit katmanı) kurumsal iç kütüphane (Internal Accelerator) olarak paketlenir. Yeni projeler sıfırdan değil, %40 hazır iskeletle başlar.
3. **30-60-90 Gün Oryantasyon Planı:** Yeni katılan bir mühendis veya analist, ilk 30 günde kurumsal şablonları öğrenir ve bir kıdemliyle eşli (pair) çalışır; 60. günde bağımsız modül teslim eder; 90. günde tam kapasite faturalandırılabilir (billable) hale gelir.

### D. Kültürü ve Mühendislik Kalitesini Korumak

Büyürken kaliteyi korumanın yolu kurucu ekipteki 8 kişinin "oyuncu" rolünden "oyuncu-koç" rolüne geçmesidir:
- **Kod İnceleme (Code Review) Kuralı:** Kurucu 3 Java mühendisi ve D365 uzmanı, üretim ortamına (production) giden her kritik birleştirmenin mimari kalitesini denetler.
- **Kâr Paylaşımı ve Performans Primi:** Sadece sabit maaşla yıldız mühendisler elde tutulamaz. Şirket yıllık net kârının %10-15'ini performans, müşteri memnuniyeti (NPS) ve proje kârlılığına bağlı şeffaf bir prim havuzuna bağlamak, çalışanları şirket ortağı gibi düşünmeye iter.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

| Kurucu Rol | 25 Kişilik Şirketteki Yeni Rolü (3. Yıl) | Temel Liderlik Sorumluluğu |
| :--- | :--- | :--- |
| MBA Mezunu | Genel Müdür / Büyüme ve İhracat Direktörü | Strateji, finans, uluslararası satış ve ortaklıklar |
| Product Owner | Ürün ve Teslimat Direktörü (Head of Delivery) | Pod yönetimi, proje kârlılığı, ürünleştirme |
| 1. Java Mühendisi | CTO / Baş Mimar | Teknik standartlar, AI/Cloud mimarisi, güvenlik |
| 2. ve 3. Java Mühendisi | Pod 1 ve Pod 2 Mühendislik Liderleri | Kod kalitesi, teknik mentorluk, işe alım mülakatı |
| D365 ERP Uzmanı | ERP Pratik Lideri (ERP Practice Lead) | D365 ekibini yetiştirme, Microsoft iş ortaklığı |
| 2 İş / Sistem Analisti | Kıdemli İş Analizi ve Müşteri Başarısı Liderleri | Analiz metodolojisi, QBR ve adaptasyon standartları |

### Pratik Şablon: İşe Alım Onay Skor Kartı (Hiring Gate)

Yeni bir kişi işe alınmadan önce aşağıdaki 4 kapının tamamı "EVET" olmalıdır:
1. **Doluluk Kapısı:** İlgili roldeki mevcut ekibin faturalandırılabilir doluluğu son 60 günde %80'in üzerinde mi?
2. **Nakit Kapısı:** Yeni çalışanın 6 aylık brüt maliyeti (SGK + yan haklar dahil) kasa tamponunu bozmadan karşılanabiliyor mu?
3. **Süreç Kapısı:** Bu kişinin ilk 30 gününde okuyacağı dokümantasyon ve ona mentorluk yapacak lider belirlendi mi?
4. **Kültür Kapısı:** Aday yalnızca teknik testten değil, "müşteri odaklılık, egosuz geri bildirim ve sorumluluk alma" mülakatından da geçti mi?

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Hata 1: İlk işe alımları sadece en ucuz yeni mezunlardan (junior) yapmak.** Junior çalışanları eğitecek zaman kıdemlilerin vaktini yer ve üretim hızı düşer. *Çözüm:* 8'den 15'e çıkarken en az 1 kıdemli (senior) veya orta seviye (mid-level) + 1 yetiştirilecek (junior) dengesini koruyun.
- **Hata 2: Kurucu ekibin unvan ve görev karmaşası yaşaması.** Büyürken kimin son kararı vereceği belirsiz kalırsa içeride çatlak oluşur. *Çözüm:* Şahıs şirketinden Limited/Anonim şirkete geçerken kurucu ortaklık sözleşmesini, yetki matrisini (RACI) ve hisse hak ediş (vesting) kurallarını yazılı hale getirin.
- **Hata 3: Satış büyümeden sabit gideri (ofis, gereksiz yönetici) şişirmek.** Lüks ofis ve erken orta kademe yönetici alımı kâr marjını eritir. *Çözüm:* Hibrit veya uzaktan çalışma disiplinini koruyun; gelir üretmeyen (non-billable) rollerin toplam kadroya oranını %20'nin altında tutun.
- **Hata 4: Dokümantasyonu "işler sakinleşince yaparız" diye ertelemek.** İşler asla sakinleşmez. *Çözüm:* Her sprintin %10'unu teknik borç azaltma ve iç dokümantasyon güncellemesine ayırın.

## 5. Aksiyon Kontrol Listesi

- [ ] Tek nokta arıza riski taşıyan (özellikle D365) alanlarda çapraz yedekleme ve bilgi aktarımı oturumlarını başlat.
- [ ] Şirket içi ortak Java/Spring Boot ve D365 entegrasyon şablonları için merkezi bir "Accelerator" reposu oluştur.
- [ ] Yeni katılacak çalışanlar için standart 30-60-90 Gün Oryantasyon Rehberi yaz.
- [ ] 12. kişiye ulaşmadan önce şahıs şirketinden Limited veya Anonim Şirket yapısına geçişin mali ve hukuki hazırlığını tamamla.
- [ ] Her çeyrekte ekip kapasite doluluk oranını ve kişi başı ciro (Revenue per Employee) metriğini takip et (Hedef: kişi başı yıllık en az 65.000 - 85.000 USD).
