# Ders 8.5: Danışmanlıktan Ürün Şirketine Köprü: Tekrar Eden Java/D365 Modüllerini Lisanslı Yazılıma ve SaaS'a Dönüştürme

> **Yönetici Özeti:** Danışmanlık geliri ekip sayısıyla doğrusal büyür; yazılım ürünü (IP/SaaS) geliri ise ekip sayısından bağımsız olarak üstel büyür. Bu ders, 8 kişilik Java/Spring Boot ve D365 ekibinin müşteri projelerinden elde ettiği nakit akışıyla kendini finanse ederek (bootstrapping) nasıl sıfır yatırımcı riskiyle lisanslı bir B2B mikro-SaaS veya D365 eklenti ürününe geçiş yapacağını, fikri mülkiyet (IP) sözleşme maddelerini ve birim ekonomisi (LTV/CAC) matematiğini ortaya koyar.

## 1. Bağlam ve Türkiye B2B Satış / Kârlılık Gerçeği

Danışmanlık ve özel yazılım geliştirme, yüksek nakit üretmek ve pazarı içeriden tanımak için mükemmel bir başlangıç motorudur. Ancak bir danışmanlık şirketinin doğal bir tavanı vardır: 8 kişilik bir ekip en yüksek verimlilikte dahi yılda belirli bir ciro sınırını aşamaz ve şirket değeri genellikle yıllık kârın 1x – 2x katı civarındadır. Oysa tekrar eden abonelik gelirli (ARR) bir B2B SaaS veya kurumsal yazılım ürünü, yıllık tekrar eden gelirin **4x – 8x** katı değerlemeye ulaşabilir.

Türkiye'deki en büyük girişimcilik hatası, danışmanlığı bir anda bırakıp 12 ay kapalı kapılar ardında kimsenin istemediği bir SaaS ürünü kodlamaya çalışmaktır. Doğru yol **"Müşteri Finanse Eden Ürünleştirme Köprüsü"dür**:
1. Müşteri projelerinde 3 farklı şirkette aynı ihtiyacın tekrar ettiğini görürsünüz (örneğin D365 ile Türkiye e-Fatura/e-İrsaliye + banka ekstresi otomatik mutabakat motoru veya üretim sahası fason/fire takip modülü).
2. Bu modülü tek müşteriye özel spagetti kod yerine, **çok kiracılı (multi-tenant)** ve yapılandırılabilir bir Java/Spring Boot servisi olarak tasarlarsınız.
3. İlk 3 müşterinin proje bütçesi Ar-Ge maliyetini öder; 4. müşteriden itibaren aynı yazılımı kurulum + yıllık/aylık abonelik (SaaS veya On-Prem Lisans) olarak satarsınız.

## 2. Sistem, Formüller ve Uygulama Çerçevesi

### Danışmanlıktan Ürün Şirketine 4 Fazlı Geçiş Modeli

| Faz | Gelir Dağılımı (Hizmet / Ürün) | Odak Noktası | Kritik Kilometre Taşı |
| :--- | :--- | :--- | :--- |
| Faz 1: Çekirdek Danışmanlık | Yüzde 100 Hizmet | Nakit üretimi ve sektör acılarını keşif | 3+ benzer KOBİ projesinde ortak modül tespiti |
| Faz 2: İç Bileşen (Core IP) | Yüzde 85 Hizmet / Yüzde 15 Lisans | Ortak Java/D365 çekirdeğinin soyutlanması | Sözleşmelerde çekirdek IP mülkiyetinin korunması |
| Faz 3: Hibrit (Lisans + Uyarlama) | Yüzde 50 Hizmet / Yüzde 50 Ürün | Ürünün bağımsız fiyatlanması + hızlı kurulum | 15+ aktif lisanslı / aboneli kurumsal müşteri |
| Faz 4: B2B Mikro-SaaS / ISV | Yüzde 20 Hizmet / Yüzde 80 ARR | Microsoft AppSource / Kanal ortaklığı / İhracat | 250.000+ USD ARR, yüzde 80+ brüt ürün marjı |

### SaaS / Lisans Birim Ekonomisi Temel Formülleri

```text
CAC (Müşteri Edinme Maliyeti) = Toplam Satış ve Pazarlama Gideri / Kazanılan Yeni Abone Sayısı
LTV (Müşteri Yaşam Boyu Değeri) = (Aylık Abonelik Geliri x Ürün Brüt Marjı) / Aylık Kayıp Oranı (Churn)
LTV / CAC Oranı = LTV / CAC (Sağlıklı B2B SaaS hedefi: En az 3x, ideal 5x+)
CAC Geri Ödeme Süresi = CAC / (Aylık Abonelik Geliri x Ürün Brüt Marjı) (Hedef: 12 aydan kısa)
```

**Somut B2B Mikro-SaaS Örneği (D365 + Java Otomatik Tahsilat ve Banka Mutabakat Modülü):**
- Aylık Abonelik (ARPA): 18.000 TL (500 USD) + 75.000 TL tek seferlik kurulum.
- Ürün Brüt Marjı: Yüzde 82 (bulut sunucu + destek maliyeti düştükten sonra).
- Aylık Kayıp Oranı (Churn): Yüzde 1,5 (yıllık ortalama 66 ay müşteri ömrü — kurumsal ERP eklentilerinde churn çok düşüktür).
- LTV = (18.000 x 0,82) / 0,015 = **984.000 TL**.
- CAC = 120.000 TL (satış lideri zamanı + demo + pazarlama).
- **LTV / CAC = 8,2x** (olağanüstü sağlıklı bir birim ekonomisi).
- 40 KOBİ müşterisine ulaşıldığında yalnızca bu tek modül ayda **720.000 TL MRR (8.640.000 TL ARR)** üretir ve 8 kişilik ekibin neredeyse tüm maliyetini tek başına karşılar.

### Kritik Hukuki Şart: Fikri Mülkiyet (IP) Ayrımı Maddesi

Danışmanlıktan ürüne geçemeyen ekiplerin yaptığı en büyük hata, proje sözleşmesinde "Yazılan tüm kodların telif hakkı münhasıran Müşteriye aittir" maddesini imzalamaktır. Bu maddeyi imzalarsanız kendi çekirdek kütüphanenizi başka müşteride kullanamazsınız.

**Sözleşmeye Eklenecek Doğru IP Ayrımı Yapısı:**
- **Özel Geliştirme Kodu (Foreground IP):** Müşterinin iş kurallarına özel yazılan ekranlar ve entegrasyon haritaları müşteriye aittir (Git reposuna teslim edilir).
- **Çekirdek Platform ve Kütüphaneler (Background IP):** Ekibin önceden geliştirdiği veya genel amaçlı Java/Spring Boot mimari bileşenleri, D365 konektör motoru ve standart modüllerin fikri mülkiyeti geliştirici şirkete aittir; müşteriye bu çekirdek için **süresiz, geri alınamaz şirket içi kullanım lisansı** verilir.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Script

### Yüzde 20 Ürün Ar-Ge Zaman Bütçesi (Bootstrapping Modeli)

Danışmanlık gelirini bozmadan ürün çıkarmanın formülü **Cuma Günü Ürün Sprinti (Haftalık yüzde 20 Kapasite)** disiplinidir:

| Ekip Rolü | Ürünleştirme ve SaaS Geçişindeki Görevi |
| :--- | :--- |
| 1 Product Owner | Müşteri taleplerindeki ortak örüntüleri yakalama, ürün yol haritası (Product Backlog) |
| 3 Java / Spring Boot Müh. | Multi-tenant mimari, lisans/abonelik yönetimi, API güvenliği ve bulut dağıtımı |
| 1 D365 ERP Uzmanı | Microsoft AppSource standartlarına uygun D365 eklenti paketleme ve sertifikasyon |
| 2 İş / Sistem Analisti | Self-servis kurulum dokümantasyonu, onboarding akışları ve kullanıcı testleri |
| MBA Mezunu (Satış/Finans) | Pilot müşteri satışı, SaaS fiyatlama, Limited/A.Ş. ve Teknopark geçiş planı |

### Şahıs Şirketinden Teknopark / Sermaye Şirketine Geçiş Eşiği

Başlangıçta şahıs şirketi hız ve düşük kuruluş maliyeti sağlar; ancak ürün gelirleri ve Ar-Ge eforu başladığında stratejik geçiş planlanmalıdır:
- **Ne Zaman A.Ş. / Limited + Teknopark?** Yıllık net kâr şahıs şirketinde yüzde 35-40 vergi dilimine dayanmaya başladığında (veya ilk lisanslı ürünün 5+ müşteriye ulaştığı anda) Teknopark bünyesinde sermaye şirketine geçiş yapılmalıdır.
- **Finansal Avantaj:** 4691 sayılı Teknoloji Geliştirme Bölgeleri Kanunu kapsamında yazılım ürününden elde edilen gelirlerde Kurumlar Vergisi istisnası, Ar-Ge personelinde Gelir Vergisi stopaj teşviki ve SGK işveren hissesi desteği, ürün kârlılığını net yüzde 30'un üzerinde artırır.

### İlk 5 Pilot Müşteriye Ürün Satış Scripti (Design Partner Programı)

> "Bülent Bey, şu an üretim ve D365 kullanan 4 farklı firmada aynı otomatik banka mutabakatı ve nakit akışı modülüne ihtiyaç olduğunu gördük. Bunu artık standart, sürekli güncellenen bulut ürünümüz haline getiriyoruz. İlk 5 'Kurucu Pilot Ortağımız' arasına girerseniz, normalde 450.000 TL kurulum + aylık 20.000 TL olan bu modülü size 120.000 TL kurulum + 2 yıl sabit 12.000 TL/ay bedelle veriyoruz. Karşılığında yalnızca ilk 60 gün boyunca finans ekibinizden haftada 30 dakika ürün geri bildirimi istiyoruz."

## 4. Yaygın Hatalar ve Kritik Riskler

- **Tek Bir Müşterinin Özel İsteğini "Ürün" Sanmak:** Bir fikrin SaaS/ürün adayı olabilmesi için en az 3 farklı şirketin aynı acı için ödeme yapmaya hazır olması gerekir. Tek müşterinin niş ihtiyacını ürüne çevirmeye çalışmak zaman kaybıdır.
- **Sözleşmede Background IP Maddesini Unutmak:** İlk 2 büyük projede tüm telif haklarını devrederseniz, ürünleştirmek istediğiniz kodu hukuken sıfırdan yazmak zorunda kalırsınız.
- **Ürünü Satmadan 6 Ay Kodlamak:** İlk pilot satış (Design Partner anlaşması) yapılmadan, sadece mühendislerin varsayımıyla ürün geliştirmek en pahalı hatadır. Önce 5 pilot müşteriden ön ödeme alınır, ürün onlarla birlikte canlı veride olgunlaştırılır.
- **Global / Microsoft Ekosistemi Fırsatını Görmezden Gelmek:** 1 D365 ERP uzmanı ve 3 Java mühendisi nadir ve güçlü bir kombinasyondur. Türkiye'de doğrulanan bir D365 eklentisini İngilizce dokümantasyonla **Microsoft AppSource** üzerinden Avrupa ve MENA bölgesine USD/EUR cinsinden satmak, döviz geliri ve küresel ölçeklenme kapısını açar.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm yeni hizmet sözleşmelerine "Özel Kod (Foreground IP) vs. Çekirdek Platform (Background IP)" ayrım maddesini hukukçu desteğiyle ekle.
- [ ] Son 6 ayda müşterilerden gelen talepleri tarayarak en az 3 şirkette tekrar eden 1 çekirdek Java/D365 modülünü "İlk Ürün Adayı" olarak seç.
- [ ] Ekip takviminde haftalık yüzde 20 (veya her 5. sprintte 1 sprint) "Çekirdek Ürün ve IP Geliştirme" zamanı bloke et.
- [ ] İlk 5 "Kurucu Pilot Ortak (Design Partner)" için 1 sayfalık teklif ve indirimli abonelik paketini hazırla.
- [ ] Yıllık kâr hedefi yüzde 35 vergi dilimine yaklaştığında Teknopark / Sermaye Şirketi (A.Ş.) geçiş fizibilitesini mali müşavirle birlikte tamamla.
