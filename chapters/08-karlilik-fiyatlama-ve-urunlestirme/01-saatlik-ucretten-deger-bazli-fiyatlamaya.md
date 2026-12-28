# Ders 8.1: Saatlik Ücret Tuzağından Çıkış: Değer Bazlı (Value-Based) ve 3 Seçenekli Katmanlı Fiyatlama

> **Yönetici Özeti:** Efor (adam/gün veya saatlik) bazlı fiyatlama, deneyimli ve hızlı çalışan mühendislik ekiplerini cezalandırır; yavaş çalışanı ödüllendirir. Bu ders, 8 kişilik Java/Spring Boot ve D365 ekibinin maliyet+marj tuzağından çıkıp "Değer Bazlı Fiyatlama"ya geçişini, 3 seçenekli (İyi-Daha İyi-En İyi) psikolojik çıpalama mimarisini ve enflasyonist ortamda döviz/endeks korumalı fiyatlama matematiğini kurar.

## 1. Bağlam ve Türkiye B2B Satış / Kârlılık Gerçeği

Türkiye'de yazılım ve ERP danışmanlık şirketlerinin yüzde 85'i hâlâ "adam-gün x birim fiyat" modeliyle teklif verir. Bu modelin üç ölümcül yapısal kusuru vardır:
1. **Verimlilik Cezası:** Kıdemli bir Java mimarı ve D365 uzmanı, önceden geliştirdiği şablonlar sayesinde bir orta düzey geliştiricinin 40 günde yapacağı entegrasyonu 10 günde, çok daha yüksek kalitede bitirebilir. Adam-gün satıyorsanız hızınız yüzünden gelirinizin yüzde 75'ini kaybedersiniz.
2. **Müşteriyle Çıkar Çatışması:** Müşteri işin en kısa sürede bitmesini, saatlik satan firma ise eforun uzamasını ister. Bu durum proje boyunca "Neden 5 gün sürdü, 2 günde bitmez miydi?" gerilimi doğurur.
3. **Emtialaşma (Commoditization):** Teklifinizde "Java Geliştirici: 12.000 TL/gün" yazdığınız an patron sizi piyasada 5.000 TL/gün isteyen serbest çalışanlarla kıyaslar. Değer değil saat kıyaslanır.

Değer bazlı fiyatlamada fiyat, harcanan saate göre değil; müşterinin elde edeceği yıllık finansal etkiye ve çözdüğümüz riskin büyüklüğüne göre belirlenir. Şahıs şirketi olarak düşük sabit gider avantajına sahip 8 kişilik ekip, değer bazlı fiyatlama uyguladığında sektör ortalamasının (yüzde 25-30) iki katı olan **yüzde 50-65 brüt kâr marjına** ulaşabilir.

## 2. Sistem, Formüller ve Uygulama Çerçevesi

### Değer Bazlı Fiyatlama 10'da 1 Kuralı ve Taban/Tavan Formülü

Bir B2B projenin fiyatı iki sınır arasında konumlandırılır:

```text
Taban Fiyat (Asla Altına İnme) = (Tahmini İç Maliyet x 1,20 Risk Tamponu) / (1 - Hedef Brüt Marj)
Örnek: İç Maliyet = 400.000 TL, Tamponlu Maliyet = 480.000 TL, Hedef Marj = 0,55
Taban Fiyat = 480.000 / 0,45 = 1.066.667 TL

Değer Tavanı (Müşteri Kazancı Bazlı) = Müşterinin 1. Yıl Net Finansal Kazancı x (0,20 ile 0,35 arası)
Örnek: Yıllık Kazanç = 3.500.000 TL -> Değer Fiyatı Bandı = 700.000 TL ile 1.225.000 TL (veya 2 yıllık kazancın yüzde 20'si = 1.400.000 TL)
```

Kural: Eğer Değer Tavanı, Taban Fiyatın altındaysa o proje kârlı değildir — ya kapsam daraltılarak taban fiyat düşürülür ya da proje reddedilir.

### 3 Seçenekli Katmanlı Fiyatlama (Good / Better / Best) ve Çıpalama

İnsan beyni tek bir fiyatı değerlendirmekte zorlanır ama üç seçeneği kolayca kıyaslar. **1x – 1,6x – 2,5x** oranlaması kullanılarak orta seçenek (Seçenek B) bilinçli olarak en cazip değer/fiyat oranına yerleştirilir:

| Özellik / Teslimat | Seçenek A: Temel (1x) | Seçenek B: Önerilen (1,6x) | Seçenek C: Dönüşüm (2,5x) |
| :--- | :--- | :--- | :--- |
| Kapsam | Tek kritik darboğaz + D365 temel bağ | Uçtan uca süreç + Java portal + BI | Tüm departmanlar + mobil + AI raporlama |
| Teslim Süresi | 6 Hafta | 12 Hafta | 20 Hafta |
| Eğitim ve Saha Geçişi | Online eğitim (4 saat) | Sahada 1 hafta birebir destek | 1 ay yerinde hiper-bakım + video kütüphane |
| Garanti ve SLA | 30 gün hata garantisi | 90 gün garanti + 6 ay SLA dahil | 12 ay tam yönetilen SLA + öncelikli hat |
| Yatırım Bedeli | 850.000 TL (24.000 USD) | 1.350.000 TL (38.000 USD) | 2.150.000 TL (60.000 USD) |

**Psikolojik Etki:** Seçenek C (2.150.000 TL) masaya konduğunda patronun zihninde yüksek bir çıpa (anchor) oluşur. Ardından Seçenek B (1.350.000 TL) hem çok makul hem de kapsamlı görünür. İstatistiksel olarak müşterilerin yüzde 60-65'i Seçenek B'yi, yüzde 15-20'si ise şaşırtıcı biçimde Seçenek C'yi seçer.

### Enflasyon ve Kur Koruma Kuralı (Türkiye Gerçeği)

- **60 Günden Kısa Projeler:** Sabit TL fiyat verilebilir, ancak yüzde 50 peşin + yüzde 50 teslimat tahsilatı zorunludur.
- **60 Günden Uzun Projeler:** Teklif mutlaka **USD veya EUR** bazlı düzenlenir; ödeme günündeki TCMB Döviz Satış Kuru üzerinden TL fatura kesilir. Müşteri kesinlikle TL sözleşme isterse, her 3 ayda bir TÜİK (TÜFE + ÜFE) / 2 ortalaması kadar otomatik güncelleme maddesi eklenir.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Script

| Ekip Rolü | Değer Bazlı Fiyatlamadaki Katkısı |
| :--- | :--- |
| MBA Mezunu (Satış/Finans Lideri) | Müşteri kazanç değerini (ROI) hesaplama, 3'lü fiyat paketini kurma |
| 1 Product Owner | Seçenek A, B ve C arasındaki net kapsam sınırlarını ve teslimatları yazma |
| 2 İş / Sistem Analisti | Keşifte müşterinin yıllık gizli maliyetlerini (fire, mesai, iade) ölçme |
| 3 Java Müh. + 1 D365 Uzmanı | Yalnızca iç maliyet ve taban fiyat doğrulaması için gerçekçi efor tahmini |

### "Bize Adam-Gün Kırılımı Gönderin" Talebini Karşılama Scripti

Müşteriler fiyatı aşağı çekmek için sık sık "Kaç adam-gün çalışacaksınız, günlüğü kaç lira?" diye sorar. Asla saatlik kırılım vermeyin; şu cevabı verin:

> "Murat Bey, biz saat değil, çalışan ve taahhüt ettiğimiz tarihte canlıya geçen iş sonucu satıyoruz. Adam-gün kırılımı verdiğimizde tüm riski sizin sırtınıza yüklemiş oluruz — yani bir entegrasyon 5 gün yerine 12 gün sürerse faturanız kabarır. Sabit değer fiyatlamasında ise geliştirme riski tamamen bizde. İster 300 saat sürsün ister 500 saat, taahhüt ettiğimiz D365 ve sipariş portalı çıktısını 1.350.000 TL sabit bütçeyle teslim etmeyi garanti ediyoruz."

## 4. Yaygın Hatalar ve Kritik Riskler

- **Seçenek A'yı Kullanılamaz Derecede Kötü Yapmak:** Temel paket gerçekten iş görür ve kendi başına değer üretir olmalıdır; aksi halde müşteri yapay bir satış oyunu oynandığını hisseder.
- **Kapsam Kaymasını (Scope Creep) Ücretsiz Kabul Etmek:** Sabit değer fiyatlamasında müşteri yeni bir özellik istediğinde, Product Owner derhal "Değişiklik Talebi (Change Request)" formu açar. "Bu ek rapor Seçenek B'de yok; ya mevcut bir ekranla takas edelim ya da 85.000 TL ek iş paketi olarak planlayalım" denmelidir.
- **İç Maliyeti Yanlış Hesaplamak:** Maliyet hesabına sadece mühendis maaşını koymak hatadır. SGK, vergi, bilgisayar/lisans gideri, faturalanamayan (non-billable) toplantı/satış saatleri ve şahıs şirketi gelir vergisi dilimi (yüzde 35-40) tam yüklenmiş maliyete (fully loaded cost) eklenmelidir.
- **Müşterinin Bütçe Ölçeğini Göz Ardı Etmek:** Yıllık cirosu 20 milyon TL olan bir mikro işletmeye 1.500.000 TL'lik özel Java projesi satmaya çalışmak zaman kaybıdır. Değer bazlı fiyatlama yalnızca yüksek acısı ve bütçe gücü olan orta ölçekli firmalarda çalışır.

## 5. Aksiyon Kontrol Listesi

- [ ] 8 kişilik ekibin tam yüklenmiş (maaş + vergi + genel gider + yüzde 25 boşluk payı) gerçek günlük iç maliyet tablosunu çıkar.
- [ ] Tüm yeni tekliflerde adam-gün fiyatlamasını kaldır; 1x – 1,6x – 2,5x oranlı 3 seçenekli şablona geç.
- [ ] Sözleşme şablonuna "Değişiklik Talebi (Change Request)" ve "Kur/Enflasyon Koruma" maddelerini hukukçu onayıyla ekle.
- [ ] Satış öncesi keşifte müşterinin en az 2 ölçülebilir yıllık kayıp kalemini yazılı teyit almadan fiyat belirleme.
