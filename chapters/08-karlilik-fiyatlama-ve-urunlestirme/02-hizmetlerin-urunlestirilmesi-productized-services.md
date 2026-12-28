# Ders 8.2: Hizmetleri Ürünleştirmek (Productized Services): Paketlenmiş KOBİ Dijital Dönüşüm Çözümleri

> **Yönetici Özeti:** Her müşteriye sıfırdan özel yazılım yazmak ölçeklenemez ve yüksek efor riski taşır. Hizmet ürünleştirme (Productized Services), ekibin tekrar eden uzmanlığını sabit kapsamlı, sabit süreli, önceden fiyatlandırılmış ve yüzde 70'i hazır bileşenlerden oluşan "kutulu" çözümlere dönüştürme stratejisidir. Bu ders, 8 kişilik Java/Spring Boot ve D365 ekibi için Türkiye KOBİ pazarında hızla satılabilecek 4 amiral gemisi ürünleştirilmiş paketi tasarlar.

## 1. Bağlam ve Türkiye B2B Satış / Kârlılık Gerçeği

Özel yazılım ajanslarının büyüyememesinin temel nedeni "her projenin bir kar tanesi gibi eşsiz olması"dır. Her yeni müşteride sıfırdan analiz yapılır, sıfırdan mimari kurulur, sıfırdan kimlik doğrulama ve ERP bağlayıcısı yazılır. Sonuç: teslimat süreleri uzar, hata oranları artar ve ekip 8 kişiden 16 kişiye çıkmadan ciroyu ikiye katlayamaz.

Hizmet ürünleştirme bu denklemi tersine çevirir. Müşteri bir "danışmanlık saati" değil, adı, süresi, teslimatları ve fiyatı önceden belli olan somut bir **çözüm paketi** satın alır.

KOBİ patronu için ürünleştirilmiş hizmetin cazibesi büyüktür:
- Ne alacağını, kaç günde teslim alacağını ve ne ödeyeceğini ilk günden bilir.
- Belirsizlik ortadan kalktığı için satış döngüsü 60 günden 15 güne iner.
- Ekip aynı çözümü 2., 3. ve 5. müşteriye uygularken kendi hazır Java/Spring Boot şablonlarını ve D365 konektörlerini yeniden kullandığı için iç maliyet her projede yüzde 30-50 düşerken satış fiyatı aynı kalır (veya artar). Brüt kâr marjı yüzde 65-75 bandına tırmanır.

## 2. Sistem, Formüller ve Uygulama Çerçevesi

### Ürünleştirme Kaldıraç Formülü (Yeniden Kullanım Oranı)

```text
Paket Teslimat Maliyeti (N. Müşteri) = (Çekirdek Hazır Kod Oranı x Konfigürasyon Eforu) + (Özel Uyarlama Oranı x Geliştirme Eforu)
```

Hedef: **80/20 Kuralı.** Bir ürünleştirilmiş hizmetin yüzde 80'i önceden hazırlanmış standart mimari (Java Spring Boot boilerplate, KVKK loglama, JWT/RBAC, e-Fatura/D365 konektörleri, standart UI bileşenleri) olmalı; yalnızca yüzde 20'si müşterinin logosu, iş kuralları ve ERP alan eşleştirmesi için özelleştirilmelidir.

### 8 Kişilik Ekip İçin 4 Amiral Gemisi Ürünleştirilmiş KOBİ Paketi

| Paket Adı | Hedef Problem | Sabit Süre | Sabit Fiyat Bandı | Tekrar Kullanım Payı |
| :--- | :--- | :--- | :--- | :--- |
| 1. Dijital Olgunluk Röntgeni | Nereden başlayacağını bilmeme | 10 İş Günü | 110.000 TL (3.000 USD) | Yüzde 70 (Şablonlar) |
| 2. D365 + B2B Bayi/Sipariş Portalı | WhatsApp/telefonla sipariş kaosu | 6 Hafta | 750.000 TL (21.000 USD) | Yüzde 80 (Hazır Java Core) |
| 3. Patron Kokpiti ve Nakit Akışı BI | Ay sonu beklenmeden kârlılık takibi | 4 Hafta | 420.000 TL (12.000 USD) | Yüzde 85 (Hazır Veri Modeli) |
| 4. D365 e-Belge ve Üretim Saha Köprüsü | Excel'de kalan üretim/stok verisi | 8 Hafta | 980.000 TL (27.500 USD) | Yüzde 75 (Konektör Kit) |

### Paket Tasarımında 5 Zorunlu Kural

1. **Keskin Kapsam Sınırı (Kutu İçi / Kutu Dışı):** Her paketin 1 sayfalık teknik bilgi föyünde (Datasheet) dahil olan maksimum ekran sayısı, entegrasyon noktası ve kullanıcı eğitimi saati net yazılır. Örneğin "D365 + B2B Bayi Portalı: 1 ERP bağlantısı, 12 standart ekran, 1 sanal POS entegrasyonu, en fazla 2 revizyon turu."
2. **Standartlaştırılmış Müşteri Başlangıç Kiti (Onboarding Kit):** Sözleşme imzalandığı gün müşteriye otomatik olarak veri şablonları, VPN/API erişim talep listesi ve proje takvimi gönderilir. Analizde zaman kaybı yaşanmaz.
3. **Süreklilik Köprüsü:** Her paket zorunlu olarak aylık bir bakım/barındırma aboneliğine (Retainer) bağlanır. Tek seferlik kurulum + aylık düzenli gelir yapısı kurulur.
4. **Hızlı Canlıya Geçiş Garantisi:** Müşteri verilerini zamanında sağladığı takdirde 4 ila 8 haftada canlıya geçiş taahhüt edilir. Bu hız, büyük ERP danışmanlık firmalarının 9 aylık projelerine karşı ezici bir satış üstünlüğüdür.
5. **Eklenti (Add-on) Menüsü:** Müşteri kutunun dışına çıkmak isterse paket bozulmaz; sabit fiyatlı eklentiler satılır (örneğin "Ek depo barkod entegrasyonu: +140.000 TL / +2 hafta").

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Script

### Ürünleştirme Fabrikası Rol Dağılımı

| Ekip Rolü | Ürünleştirilmiş Hizmetteki Görevi |
| :--- | :--- |
| 1 Product Owner | Paket kapsam föyleri (Datasheet), eklenti menüsü ve sürüm yönetimi |
| 3 Java / Spring Boot Müh. | Ortak çekirdek repo (multi-tenant hazır mimari, auth, audit log, KVKK şifreleme) |
| 1 D365 ERP Uzmanı | Yeniden kullanılabilir D365 OData/REST entegrasyon şablonları ve veri eşleştirme |
| 2 İş / Sistem Analisti | Standart onboarding anketleri, hazır eğitim videoları ve test senaryoları |
| MBA Mezunu (Satış Lideri) | Paketlerin web sitesi konumlandırması, satış sunumları ve fiyat optimizasyonu |

### Paket Satışı İçin Patrona Sunum Scripti

> "Kemal Bey, sıfırdan özel yazılım yazdırmak hem 8 ay sürer hem de 2 milyon TL'nin üzerinde risk taşır. Biz sizin gibi üretim ve dağıtım yapan 100-400 kişilik firmalar için en çok ihtiyaç duyulan B2B Bayi Sipariş ve D365 Entegrasyon yapısını hazır, test edilmiş bir paket haline getirdik. Çekirdek mimarimiz hazır olduğu için 6 haftada canlıya geçiyoruz, sürpriz ek maliyet çıkmıyor ve fiyatımız sıfırdan yazılımın yarısı seviyesinde: 750.000 TL sabit bütçe."

## 4. Yaygın Hatalar ve Kritik Riskler

- **Her Müşteride Paketi Özelleştirip Bozmak:** Satış lideri "Tamam o 5 özel ekranı da pakete dahil edelim" dediği an ürünleştirme ölür ve eski ajans kaosuna dönülür. Kural: Paket dışı her istek ya Eklenti (Add-on) olarak fiyatlanır ya da Faz-2'ye bırakılır.
- **Müşteri Hazır Olmadan Kronometreyi Başlatmak:** 6 haftalık paket satıp, müşterinin D365 API erişimini 4 hafta beklemesi ekibin takvimini kilitler. Sözleşmede "6 haftalık süre, Müşteri Ön Koşul Kontrol Listesi'nin eksiksiz teslim edildiği gün başlar" maddesi şarttır.
- **Sadece Tek Bir Pakete Bağımlı Kalmak:** Pazar talebini test etmeden 4 paketi aynı anda kodlamaya çalışmak hatadır. Önce en çok talep gören 1 giriş paketi (Dijital Olgunluk Röntgeni) ve 1 amiral uygulama paketi (B2B Portal veya Patron Kokpiti) sahada satılarak olgunlaştırılır.
- **Dokümantasyonu ve İç Şablonları Güncellememek:** Her teslimattan sonra yapılan iyileştirmeler ana çekirdek repoya (Core Template) geri aktarılmazsa yeniden kullanım avantajı kaybolur.

## 5. Aksiyon Kontrol Listesi

- [ ] Ekibin son 2 yılda en hızlı ve en sorunsuz teslim ettiği 2 çözüm alanını seç ve ilk 2 ürünleştirilmiş paketi tanımla.
- [ ] Her paket için 1 sayfalık "Kapsam, Süre, Kutu Dışı Maddeler ve Fiyat" bilgi föyü (Datasheet) hazırla.
- [ ] Java/Spring Boot mühendisleri için ortak çekirdek şablon (Auth, KVKK şifreleme, Audit Log, D365 bağlayıcı iskeleti) reposunu kur.
- [ ] Sabit fiyatlı 6 maddelik bir "Eklenti (Add-on) Menüsü" oluştur.
- [ ] Müşteri Onboarding Ön Koşul Kontrol Listesi'ni sözleşme eki haline getir.
