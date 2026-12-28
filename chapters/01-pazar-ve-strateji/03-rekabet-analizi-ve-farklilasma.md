# Ders 1.3: Rekabet Analizi: Yerel ERP Bayileri, Klasik Yazılım Evleri ve Büyük Danışmanlıklara Karşı Konumlanma

> **Yönetici Özeti:** Türkiye kurumsal yazılım ve dijital dönüşüm pazarında müşteriler üç ana tedarikçi grubu arasında sıkışmıştır: ucuz ama vizyonsuz yerel ERP bayileri, teknik odaklı ama iş sürecini bilmeyen yazılım evleri ve aşırı pahalı büyük danışmanlık/entegratör firmalar. Bu ders, 8 kişilik hibrit ekibimizin bu üç rakip grubunun zayıf noktalarını nasıl fırsata çevireceğini ve "Butik Kurumsal Dönüşüm Ortağı" konumunu nasıl inşa edeceğini ortaya koyar.

## 1. Bağlam ve Türkiye Pazarı Gerçeği

Türkiye'de orta ölçekli bir işletme dijitalleşme kararı aldığında karşısına genellikle üç farklı tedarikçi tipi çıkar ve müşterilerin büyük çoğunluğu bu üç gruptan en az biriyle geçmişte kötü bir deneyim yaşamıştır. KOBİ patronlarının yazılım projelerine şüpheyle yaklaşmasının temel nedeni teknolojiden korkmaları değil, geçmişte yarım kalmış, bütçeyi aşmış veya sahada kullanılmayan projelere para ödemiş olmalarıdır.

Pazardaki mevcut rakiplerin gerçek profili şöyledir:

1. **Yerel ERP ve Muhasebe Yazılımı Bayileri (Logo, Mikro, Netsis, Dia ekosistemi):** Türkiye genelinde binlerce bayi vardır. Güçlü yanları yerel mevzuat ve düşük başlangıç maliyetidir. Ancak çoğu bayi yalnızca "lisans satıp temel kurulum yapan" küçük ofislerdir. Süreç analizi (BPMN), kurumsal yazılım mimarisi, modern API entegrasyonları ve ölçeklenebilir özel modül geliştirme yetkinlikleri son derece sınırlıdır. Karmaşık bir talep geldiğinde yazılıma yama (SQL trigger veya kırılgan script) atarlar; versiyon güncellemesinde sistem çöker.
2. **Klasik Yazılım Evleri ve Ajanslar:** Genellikle 5-25 kişilik geliştirici ekipleridir. Kod yazma yetenekleri iyidir ancak muhasebe, maliyet, stok değerleme, ERP veri modeli ve kurumsal iş süreçleri hakkında derin domain bilgileri yoktur. Müşterinin "şöyle bir ekran yap" dediğini sorgulamadan kodlarlar. Sonuç: ERP ile konuşmayan, iş kuralı eksik, bakım maliyeti yüksek "terzi işi adacıklar".
3. **Büyük Danışmanlıklar ve Tier-1 Entegratörler (Big4, büyük SAP/Microsoft Gold Partner'lar):** Kaliteli metodolojileri ve güçlü markaları vardır. Ancak KOBİ ve orta ölçekli şirketler için iki büyük sorun yaratırlar: Birincisi, günlük danışmanlık ücretleri (600-1.200 USD/gün) ve 250.000 USD+ proje bütçeleri orta ölçekli firmaları aşar. İkincisi, satış toplantısına kıdemli ortaklar gelir ama projeyi sahada 1-2 yıllık junior danışmanlar yürütür; müşteri kendini önemsiz hisseder.

## 2. Stratejik Çerçeve ve Uygulanabilir Model

Ekibimizin rekabet avantajı, bu üç grubun **hiçbirinin tek başına sunamadığı hibrit yapıda** gizlidir: **Global ERP (Dynamics 365) + Kurumsal Özel Yazılım (Java/Spring Boot) + Profesyonel İş Analizi (2 Analist + 1 PO) + İşletme/Finans Zekası (MBA)**.

### Rekabetçi Konumlandırma Matrisi

| Değerlendirme Kriteri | Yerel ERP Bayisi | Klasik Yazılım Evi | Büyük Entegratör | Bizim 8 Kişilik Ekibimiz |
| :--- | :--- | :--- | :--- | :--- |
| Süreç ve İş Analizi | Zayıf | Yok / Zayıf | Çok Güçlü | Güçlü (2 Analist + PO) |
| Global ERP Yetkinliği | Yok (Yerel ERP) | Yok | Çok Güçlü | Güçlü (D365 BC & F&O) |
| Özel Yazılım / Entegrasyon | Kırılgan yamalar | Güçlü | Yavaş ve pahalı | Çok Güçlü (3 Java Müh.) |
| Fiyat / Erişilebilirlik | Ucuz | Orta | Çok Pahalı | Rekabetçi (Orta-Üst) |
| Kıdemli Ekip Erişimi | Değişken | Orta | Zayıf (Junior) | Yüzde 100 Kıdemli Ekip |

### "Mavi Okyanus" Konumlandırma Cümlesi

Satış görüşmelerinde ve web sitemizde kendimizi şu net çerçeveyle konumlandırırız:
> "Büyük danışmanlıkların kurumsal mimari ve süreç disiplinini, orta ölçekli Türk işletmelerinin hızına ve bütçesine uygun biçimde; Dynamics 365 ve Java/Spring Boot gücünü tek çatı altında birleştirerek sunuyoruz."

### Rakiplere Karşı Satış İtirazı Kırma Rehberi (Battlecards)

**Senaryo A — Rakip: Yerel ERP Bayisi ("Logo/Mikro bayisi bunun yarı fiyatına yaparız dedi")**
- **Yanıt Stratejisi:** Fiyatı savunmak yerine Toplam Sahip Olma Maliyetini (TCO) ve gizli kayıpları masaya koy. "Bayi size sadece muhasebe kaydı açar. Sizin üretim firenizi, B2B bayi sipariş otomasyonunuzu ve anlık kârlılık analizinizi çözemez. Ucuz kurulum sonrası 2 yıl boyunca 3 personelin Excel'e harcayacağı maaş maliyeti zaten farkın 3 katıdır."

**Senaryo B — Rakip: Klasik Yazılım Evi ("Sıfırdan bize özel ERP/sistem yazalım diyorlar")**
- **Yanıt Stratejisi:** Risk ve sürdürülebilirlik vurgusu yap. "Sıfırdan muhasebe ve ERP çekirdeği yazmak hem 18 ay sürer hem de sizi o yazılım evine ömür boyu bağımlı kılar. Biz tekerleği yeniden icat etmiyoruz: standart finans, stok ve üretim omurgasını Microsoft Dynamics 365 üzerine kuruyor, Java/Spring Boot mühendislerimizle yalnızca size rekabet avantajı sağlayan özel süreçleri ve entegrasyonları geliştiriyoruz."

**Senaryo C — Rakip: Büyük Entegratör ("Büyük bir partner ile görüşüyoruz, kurumsal güven veriyorlar")**
- **Yanıt Stratejisi:** Kıdemli odaklanma ve hız vurgusu yap. "Büyük firmalarda 50.000 USD'lik proje küçük müşteri kategorisindedir ve sahaya junior ekip atanır. Bizde masada oturan kıdemli mimar, ERP uzmanı ve iş analistleri projenizi bizzat teslim eder; ayrıca entegrasyon ve özel geliştirmede 3 kat daha hızlıyız."

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

Rekabetçi konumlanmayı yalnızca sözde bırakmamak, satış sürecinde somut olarak kanıtlamak gerekir:

| Rol | Kişi | Rekabetçi Kanıt Üretme Sorumluluğu |
| :--- | :--- | :--- |
| MBA Mezunu | 1 | TCO (3 Yıllık Toplam Sahip Olma Maliyeti) karşılaştırma tablosu |
| Product Owner | 1 | Kapsam, sprint planı ve garantili teslimat takvimi sunumu |
| İş / Sistem Analisti | 2 | İlk keşif sonrası 1 haftada örnek BPMN süreç iyileştirme diyagramı |
| Dynamics 365 Uzmanı | 1 | Yerel ERP vs. Dynamics 365 fonksiyon/ölçek karşılaştırma demosu |
| Java/Spring Boot Müh. | 3 | Güvenlik, performans, API mimarisi ve temiz kod standartları dokümanı |

### Pratik Şablon: 3 Yıllık Toplam Sahip Olma Maliyeti (TCO) Kıyaslama Tablosu

Teklif ekinde müşteriye sunulan bu tablo, "neden en ucuz seçenek en pahalısıdır?" sorusunu rakamlarla yanıtlar (Örnek: 100 çalışanlı üretim firması):

| Maliyet Kalemi (3 Yıllık) | Ucuz Yerel Bayi | Sıfırdan Özel Yazılım | Bizim Hibrit Model (D365 + Java) |
| :--- | :--- | :--- | :--- |
| Başlangıç Kurulum / Geliştirme | 18.000 USD | 95.000 USD | 55.000 USD |
| 3 Yıllık Lisans ve Altyapı | 12.000 USD | 15.000 USD | 28.000 USD |
| Manuel İşçilik / Excel Kaybı | 90.000 USD | 25.000 USD | 10.000 USD |
| Yama, Hata ve Bakım Riski | 35.000 USD | 60.000 USD | 18.000 USD |
| **3 Yıllık Gerçek Toplam** | **155.000 USD** | **195.000 USD** | **111.000 USD** |

Bu tablo, CFO ve şirket sahibinin odak noktasını "başlangıç faturası"ndan "3 yıllık net kârlılık"a çevirir.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Rakipleri Kötülemek:** Müşterinin mevcut yazılımını veya çalıştığı yerel bayiyi doğrudan aşağılamak, o kararı zamanında vermiş olan patronu veya IT müdürünü savunmaya iter. Bunun yerine "Mevcut sisteminiz 50 milyon TL ciroda işinizi harika görmüş; ancak 300 milyon TL ölçeğine artık dar geliyor" yaklaşımı benimsenmelidir.
- **Fiyat Kırarak Yarışmaya Girmek:** Yerel bayilerle fiyat rekabetine girmek 8 kişilik kıdemli ekibin saatlik maliyetini kurtarmaz ve kaliteyi düşürür. Fiyat yerine kapsam, teslimat hızı ve iş sonucu üzerinden rekabet edilmelidir.
- **Teknolojik Üstünlüğü Aşırı Abartmak:** Müşteriye sadece Java veya Microsoft logosu satmak yeterli değildir; yerel mevzuat (GİB, e-Defter, enflasyon muhasebesi, çek/senet) hakimiyeti mutlaka kanıtlanmalıdır.
- **Referans ve Kanıt Eksikliği:** İlk 2 projede henüz büyük logo referansı yokken, ekibin bireysel geçmiş projeleri (gizlilik sınırları içinde, anonimleştirilmiş vaka özetleriyle) ve çalışan canlı demo ortamları güven köprüsü olarak kullanılmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] 3 ana rakip grubu için (Yerel Bayi, Yazılım Evi, Büyük Entegratör) 1'er sayfalık güncel Battlecard hazırla.
- [ ] Müşteri tekliflerine eklenecek parametrik "3 Yıllık TCO ve ROI Hesaplayıcı" Excel/Google Sheets aracını MBA liderliğinde oluştur.
- [ ] Ekibin geçmiş bireysel başarılarından 5 adet anonimleştirilmiş "Önce/Sonra Vaka Özeti" (Case Study) yaz.
- [ ] Satış sunumunun ilk 5 slaytından tüm genel geçer yazılım klişelerini çıkar; doğrudan süreç, kârlılık ve mimari farka odaklan.
- [ ] Her kaybedilen teklif sonrası 15 dakikalık "Kayıp Analizi" (Loss Review) yapıp neden kaybettiğimizi (fiyat, güven, zamanlama, kapsam) kayıt altına al.
