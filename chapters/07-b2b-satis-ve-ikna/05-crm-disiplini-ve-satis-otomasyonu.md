# Ders 7.5: Satış Operasyonu ve CRM Disiplini: Takip Ritimleri, Kazanma Oranı (Win Rate) ve Tahminleme

> **Yönetici Özeti:** 8 kişilik bir teknik şirketin en büyük finansal kabusu "bir ay aşırı yoğunluk, sonraki ay sıfır yeni proje" dalgalanmasıdır (Feast or Famine). Bu ders, sıfır maliyetli veya düşük maliyetli bir CRM kurulumuyla kurumsal satış disiplini oluşturmayı, 7 temaslı takip ritmini, ağırlıklı satış tahminleme (Weighted Forecast) formülünü ve nakit akışını öngören haftalık satış yönetim toplantısını tanımlar.

## 1. Bağlam ve Türkiye B2B Satış / Kârlılık Gerçeği

Türkiye'de yazılım ve danışmanlık şirketlerinin çoğu satış sürecini WhatsApp mesajları, dağınık Excel dosyaları ve satışçının hafızasıyla yönetir. Aktif bir proje teslim edilirken tüm ekip koda gömülür ve 2 ay boyunca tek bir yeni müşteriyle görüşülmez. Proje bittiğinde satış hunisi boştur; maaş ve sabit gider baskısıyla bu kez düşük marjlı, kötü kapsamlı ilk gelen iş kabul edilir.

B2B kurumsal satışta istatistikler nettir: İlk tekliften sonra satışların yüzde 80'i, **5. ile 8. takip teması** arasında kapanır; ancak Türkiye'deki satıcıların çoğu 2. takipten sonra "Müşteriyi rahatsız etmeyeyim" diyerek vazgeçer. Oysa KOBİ patronu teklifi reddettiği için değil, fabrikanın günlük yangınlarından (gümrük, kur, personel, vergi) fırsat bulamadığı için dönmemiştir.

Disiplinli bir CRM operasyonu, 8 kişilik ekibin gelecek 90 gündeki nakit girişini ve geliştirici doluluk oranını yüzde 85 doğrulukla tahmin etmesini sağlar.

## 2. Sistem, Formüller ve Uygulama Çerçevesi

### Temel Satış Metrikleri ve Hedef Değerler

| Metrik | Formül | Hedef Eşik (8 Kişilik Ekip) |
| :--- | :--- | :--- |
| Satış Hızı (Sales Velocity) | (Fırsat Sayısı x Ort. Tutar x Win Rate) / Satış Döngüsü | Aylık 1.500.000+ TL |
| Kazanma Oranı (Win Rate) | Kazanılan Fırsat / Toplam Teklif Verilen Fırsat | Keşif sonrası yüzde 65-75 |
| Ortalama Satış Döngüsü | İlk Temas -> Peşinat Tahsilatı (Gün) | Keşif: 14 gün, Ana Proje: 45 gün |
| Huni Kapsama Oranı | Aktif Açık Pipeline / Çeyreklik Ciro Hedefi | En az 3x (3 katı) |

### Ağırlıklı Satış Tahminleme (Weighted Pipeline Forecast)

Nakit planlaması asla umutla yapılmaz. Her huni aşamasının tarihsel kapanma olasılığı vardır:

```text
Ağırlıklı Tahmin = Toplam(Fırsat Tutarı x Aşama Kapanma Olasılığı)
```

| CRM Aşaması | Kapanma Olasılığı | Örnek Açık Tutar | Ağırlıklı Değer |
| :--- | :--- | :--- | :--- |
| İlk Teşhis (SQL) | Yüzde 15 | 4.000.000 TL | 600.000 TL |
| Paid Discovery Teklifi | Yüzde 35 | 1.800.000 TL | 630.000 TL |
| Paid Discovery İcrada | Yüzde 65 | 2.400.000 TL | 1.560.000 TL |
| Ana Proje Müzakere / Sözleşme | Yüzde 85 | 1.500.000 TL | 1.275.000 TL |
| **Toplam Beklenen 90 Günlük Ciro** | | **9.700.000 TL** | **4.065.000 TL** |

Eğer 8 kişilik ekibin 90 günlük başabaş gideri 2.400.000 TL ise, 4.065.000 TL ağırlıklı pipeline şirketin sağlıklı ve seçici olabilecek durumda olduğunu gösterir. Bu rakam 2.500.000 TL'nin altına düştüğü an "kırmızı alarm" çalar ve MBA lideri derhal dışa dönük (outbound) talep üretimini hızlandırır.

### Değer Odaklı 7 Temaslı Takip Ritmi (30 Günlük Kadans)

"Teklifimize baktınız mı?" şeklinde boş takip mesajları gönderilmez. Her temas müşteriye yeni bir değer veya bakış açısı sunar:

| Gün | Kanal | Mesaj İçeriği (Değer Katkısı) |
| :--- | :--- | :--- |
| Gün 1 | E-posta + WhatsApp | Sunum özeti, 3 seçenek tablosu ve mutabık kalınan karar tarihi |
| Gün 4 | Kısa Telefon | "Teklifteki ROI varsayımlarında mali işlerinizin eklemek istediği bir kalem oldu mu?" |
| Gün 8 | E-posta / LinkedIn | Müşterinin sektöründen kısa bir vaka veya D365/KVKK mevzuat notu |
| Gün 13 | WhatsApp Sesli/Yazılı | "Ekibimizin gelecek ayki sprint takvimini planlıyoruz, başlangıç pencereniz netleşti mi?" |
| Gün 18 | Telefon | Gizli itirazı çıkarma: "Önümüzdeki tek engel bütçe mi, zamanlama mı?" |
| Gün 24 | E-posta | Alternatif küçültülmüş Faz-1 (Quick Win) önerisi |
| Gün 30 | Kapanış Mesajı (Break-up) | Dosyayı nazikçe kapatma ve çeyrek dönem sonra kontrol izni alma |

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Script

### Haftalık 30 Dakikalık Pipeline ve Kapasite Senkronizasyonu (Her Pazartesi 09:00)

- **Katılımcılar:** MBA Mezunu (Satış Lideri), Product Owner, Kıdemli Java Mimar (temsilen), D365 Uzmanı.
- **Gündem (Katı 30 Dakika):**
  1. **İlk 10 Dakika (Huni Kontrolü):** Sonraki 30 günde kapanacak fırsatlar, tıkanan anlaşmalar ve tek tek sonraki aksiyon tarihleri. (Sonraki aksiyon tarihi olmayan fırsat CRM'de ölü sayılır.)
  2. **Orta 10 Dakika (Kapasite Eşleştirme):** Satış aşamasındaki projeler onaylanırsa 3 Java mühendisi, 1 D365 uzmanı ve 2 iş analistinin gelecek 60 günlük doluluk oranı yüzde kaç olacak? (Yüzde 85 üzeri dolulukta teslimat tarihleri öne değil ileri verilir.)
  3. **Son 10 Dakika (Teknik Destek İhtiyacı):** Satış liderinin bu hafta keşif veya teklif sunumu için ihtiyaç duyduğu mühendis/analist saatlerinin takvimlenmesi.

### 30. Gün Nazik Dosya Kapatma (Break-up) Scripti

Bu mesaj Türkiye B2B satışında en yüksek geri dönüş (yüzde 35+) alan taktiklerden biridir çünkü kayıp korkusunu tetikler ve baskıyı sıfırlar:

> "Merhaba Hakan Bey, geçen ay sunduğumuz üretim takip ve D365 entegrasyon teklifimizle ilgili yoğunluğunuzdan dolayı henüz görüşemedik. Şu an şirketinizde başka önceliklerin öne geçtiğini varsayarak bu dönemin uygulama takvimini kapatıyorum ve mühendislik kapasitemizi sıradaki projeye ayırıyorum. Önümüzdeki çeyrekte yeniden gündeme alırsanız mevcut keşif notlarınız bizde saklı, kaldığımız yerden hızla devam edebiliriz. İyi çalışmalar dilerim."

### Minimum CRM Veri Hijyeni Kuralları (HubSpot Free / Pipedrive / Dynamics 365 Sales)

Kendi ekibiniz D365 uzmanı barındırdığı için tercihen **Dynamics 365 Sales** (hem kendi operasyonunuz hem de müşteriye canlı demo aracı olarak) veya başlangıçta hafif bir CRM (Pipedrive/HubSpot) kullanılmalıdır. Her fırsat kartında şu 6 alan zorunludur:
1. Şirket Cirosu / Çalışan Sayısı (ICP skoru)
2. Ekonomik Karar Verici (Patron/CFO) iletişim bilgisi
3. Tanımlanmış İş Acısı ve Aylık Kayıp Tahmini (TL)
4. Tahmini Proje Tutarı ve Kapanma Tarihi
5. Bir Sonraki Somut Aksiyon ve Tarihi (Boş bırakılamaz)
6. Kayıp Nedeni (Kapanan başarısız fırsatlarda zorunlu)

## 4. Yaygın Hatalar ve Kritik Riskler

- **Umut Dolu (Şişirilmiş) Pipeline:** 60 gündür cevap vermeyen bir müşteriyi hâlâ "Yüzde 75 Kapanır" sütununda tutmak nakit tahminini çökertir. 30 gün hareketsiz kalan her fırsat otomatik olarak "Uyuyan (Nurture)" havuzuna çekilir.
- **Satış ve Teslimat Kapasitesini Koparmak:** Satış lideri 3 büyük projeyi aynı ay kapatıp 1 D365 uzmanını klonlamaya çalışırsa tüm projeler gecikir ve itibar yanar. Satış takvimi her Pazartesi teslimat kapasitesiyle eşleştirilmelidir.
- **Sadece Gelen Talebe (Inbound) Bel Bağlamak:** Referanslar harikadır ama öngörülebilir değildir. CRM'de her hafta en az 10 yeni hedef KOBİ (LinkedIn, OSB listeleri, sektörel dernekler) üzerinde proaktif temas yürütülmelidir.
- **CRM'i Ceza Aracına Çevirmek:** 40 zorunlu alanlı karmaşık CRM formları kimse tarafından doldurulmaz. Sistem yalın, mobil uyumlu ve karar vermeye yarayan 6 çekirdek alan üzerine kurulmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] CRM aracını seç (tercihen Dynamics 365 Sales veya Pipedrive) ve 6 aşamalı huni ile olasılık yüzdelerini tanımla.
- [ ] "Sonraki aksiyon tarihi boş fırsat bırakmama" ve "30 gün hareketsiz fırsatı arşivleme" kurallarını aktif et.
- [ ] 7 temaslı 30 günlük değer odaklı takip mesaj şablonlarını CRM otomasyonuna yükle.
- [ ] Her Pazartesi 09:00'a 30 dakikalık "Pipeline ve Kapasite Senkronizasyonu" toplantısını kalıcı olarak takvime koy.
- [ ] Çeyreklik ciro hedefinin en az 3 katı tutarında nitelikli açık pipeline (3x coverage) oluşturma hedefini haftalık takip et.
