# Ders 7.1: Türkiye'de KOBİ Patronu ve Orta Ölçekli Şirket Satın Alma Psikolojisi: Güven, Hız ve Somut Kazanç

> **Yönetici Özeti:** Türkiye'de 50 ila 500 çalışanlı KOBİ ve orta ölçekli şirketlerde teknoloji satın alma kararı, teknik şartname yarışından çok "patronun risk algısını düşürme ve nakit akışını koruma" sürecidir. Bu ders, 8 kişilik Java/Spring Boot ve Microsoft Dynamics 365 ekibinin teknik üstünlüğünü patron diline çevirmeyi, gizli karar mekanizmalarını haritalamayı ve şahıs şirketi yapısını yüksek çeviklik avantajı olarak konumlandırmayı öğretir.

## 1. Bağlam ve Türkiye B2B Satış / Kârlılık Gerçeği

Türkiye'deki orta ölçekli üretim, dağıtım ve ticaret şirketlerinin (yıllık 100 milyon TL – 1,5 milyar TL ciro bandı) ezici çoğunluğu aile şirketidir. Silikon Vadisi veya Kuzey Avrupa B2B literatüründeki "komite bazlı, rasyonel skorlama tablolu satın alma" modeli Türkiye'de nadiren saf haliyle çalışır. Bir şirket 300 çalışanlı ve profesyonel genel müdürlü olsa bile, 500.000 TL üzerindeki her yazılım veya ERP yatırımında son imza ve fiili veto yetkisi kurucu patrondadır.

KOBİ patronunun teknolojiye bakışını üç temel travma şekillendirir:
1. **Geçmişte Yarım Kalan ERP Travması:** Birçok patron daha önce pahalı lisans alıp aylarca uyarlama beklediği, sonunda çalışanların yine Excel'e döndüğü bir proje yaşamıştır. Bu yüzden "dijital dönüşüm", "mikroservis", "bulut mimarisi" gibi kavramlar patronun zihninde değer değil, belirsiz maliyet ve iş kaybı çağrıştırır.
2. **Nakit Akışı ve Enflasyon Baskısı:** Yüksek finansman maliyeti ortamında patron için paranın bugünkü değeri kritiktir. 18 ay sonra meyve verecek bir proje yerine, 60 gün içinde stok fazlasını azaltan, tahsilatı hızlandıran veya fireyi düşüren somut çıktılar satın alır.
3. **Kişiye Bağımlılık Korkusu:** Şirketteki kritik iş akışları genellikle muhasebe müdürü, üretim şefi veya kıdemli satışçının kafasındadır. Patron bu bağımlılıktan kurtulmak ister ama o kilit personeli de karşısına almaktan çekinir.

Bu gerçeklikte teknik ekip "Java 21, Spring Boot 3, Event-Driven Architecture ve D365 entegrasyonu yapıyoruz" dediğinde satış kaybedilir. Satış şu cümleyle kazanılır: "Fabrikanızda her ay kaybolan yüzde 4'lük hammadde firesini ve 12 gün geciken tahsilat takibini 90 günde tek ekranda kontrol altına alıyoruz."

## 2. Sistem, Formüller ve Uygulama Çerçevesi

Türkiye B2B satışında karar mekanizmasını yönetmek için **GÜVEN-HIZ-KAZANÇ (GHK) Değer Denklemi** kullanılır:

```text
Algılanan Satın Alma Değeri = (Somut Finansal Kazanç x Güven Katsayısı) / (Uygulama Süresi x Operasyonel Sürtünme)
```

Bu denklemde patronu ikna etmenin yolu sadece payı (kazancı) büyütmek değil, paydadaki uygulama süresini ve operasyonel sürtünmeyi (ekibin günlük işinin aksama korkusunu) küçültmektir.

### Satın Alma Komitesi Haritalaması (Türkiye KOBİ Modeli)

| Rol | Şirket İçi Konumu | Temel Motivasyonu | Gizli Korkusu | Satış Mesajımız |
| :--- | :--- | :--- | :--- | :--- |
| Ekonomik Karar Verici | Patron / Yönetim Kurulu | Kâr, nakit, kontrol | Paranın batması, duruş | 90 günde geri dönüş ve ölçülebilir KPI |
| İç Şampiyon | Mali İşler / Üretim Müd. | Kendi yükünün azalması | Ekibin isyan etmesi | Fazlı geçiş, sıfır operasyonel kesinti |
| Teknik Kapı Bekçisi | Bilgi İşlem Sorumlusu | Sistem istikrarı | Kendi yetkisinin aşınması | Sizi güçlendiren, dokümante edilmiş mimari |
| Gizli Sabotajcı | Eski Düzenin Sahipleri | Mevcut gücünü korumak | Şeffaflık ve denetim | İşlerini kolaylaştıran sade arayüz |

### İlk Temastan Güvene 4 Aşamalı Patron İkna Protokolü

1. **Sektörel Dil ve Teşhis (İlk 15 Dakika):** Kendi şirketinizi 20 slaytla anlatmayın. Patronun sektöründeki üç bilinen kanayan yarayı (örneğin otomotiv yan sanayinde kalıp takip kaosu, gıdada SKT/parti izlenebilirliği, tekstilde fason fire takibi) masaya koyun. Patron "Bu ekip bizim işi biliyor" dediği an fiyat direnci yüzde 40 düşer.
2. **Hızlı Kazanım (Quick Win) Taahhüdü:** Büyük dönüşümü 12 aylık monolitik bir sözleşme olarak satmayın. İlk 45-60 günde canlıya çıkacak, patronun cep telefonundan görebileceği tek bir kritik çıktı (örneğin D365 verilerini çeken anlık kârlılık ve nakit akışı ekranı) tanımlayın.
3. **Referans ve Somut Demo:** Boş slayt yerine çalışan bir prototip veya benzer sektörden anonimleştirilmiş veriyle canlı gösterim yapın. Türkiye'de patronlar dokunabildiği, ekranda kendi verisine benzeyen rakamları gördüğü yazılıma güvenir.
4. **Şahıs Şirketi Konumlandırması:** Büyük danışmanlık firmalarının aksine, projeyi satıp junior ekibe devretmediğinizi, doğrudan 8 kişilik kıdemli çekirdek ekiple ve tek muhatap sorumluluğuyla çalıştığınızı vurgulayın. Patron kurumsal bürokrasi değil, telefonunu açan sorumlu mühendis ister.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Script

| Ekip Rolü | Satın Alma Psikolojisindeki Görevi | Somut Çıktı |
| :--- | :--- | :--- |
| MBA Mezunu (Satış Lideri) | Patronla finansal dilde ilişki kurma, risk yönetimi | Patron özet brifingi (1 sayfa) |
| 2 İş / Sistem Analisti | Saha gözlemi, gizli sabotajcıları ve darboğazları bulma | Süreç darboğaz ve kayıp haritası |
| 1 D365 ERP Uzmanı | Mevcut ERP/muhasebe verisindeki kopuklukları teşhis | Entegrasyon ve veri bütünlüğü notu |
| 3 Java / Spring Boot Müh. | Hızlı prototip (PoC) ve güven veren mimari standart | 48 saatlik canlı mikro-demo |
| 1 Product Owner | Fazlı yol haritası ve 60 günlük Quick Win kapsamı | Faz-1 kapsam ve teslimat takvimi |

### Patronla İlk Keşif Toplantısı Açılış Scripti (MBA Lideri)

> "Ahmet Bey, zamanınız kıymetli, bu yüzden size kendi şirketimizin tarihçesini 20 slaytla anlatmayacağım. Sizin ölçeğinizdeki üretim firmalarında en sık gördüğümüz üç nakit kaçağı var: siparişe özel gerçek kârlılığın ay sonundan önce görülememesi, ERP ile üretim sahası arasındaki Excel kopukluğu ve manuel onay süreçlerinin tahsilatı uzatması. Bugün 30 dakika boyunca bunların hangisinin sizde en çok can yaktığını dinlemek istiyoruz. Eğer 90 gün içinde yatırımını geri ödeyecek net bir tablo çıkmazsa, size hiç teklif bile vermeyeceğiz."

Bu açılış üç psikolojik bariyeri aynı anda yıkar: satıcı baskısını ortadan kaldırır, maliyeti değil nakit kaçağını gündeme getirir ve patrona kontrolün kendisinde olduğu hissini verir.

### Bilgi İşlem Sorumlusunu Müttefike Çevirme Scripti (Java Mimar / D365 Uzmanı)

> "Buraya mevcut ekibin yerine geçmeye değil, üzerinizdeki tekrar eden entegrasyon ve raporlama yükünü almaya geliyoruz. Kuracağımız Java/Spring Boot servisleri ve D365 bağlantıları tamamen sizin kontrolünüzde olacak; kaynak kodu, API dokümantasyonu ve bakım yetkisi sizin ekibinize devredilecek."

## 4. Yaygın Hatalar ve Kritik Riskler

- **Teknik Jargonla Patronu Boğmak:** Toplantıda Docker, Kubernetes, Spring Security veya OData anlatmak patronun zihninde "Bunlar benim işimi anlamıyor, kendi oyuncaklarını satıyor" algısı yaratır. Teknik mimari sadece IT ekibiyle konuşulur.
- **Sadece IT Müdürüyle Görüşüp Teklif Göndermek:** Türkiye'de IT müdürünün bütçe onayı nadiren 200.000 TL'yi aşar. Patronla veya CFO ile hiç temas kurmadan hazırlanan teklifler aylarca "değerlendiriyoruz" aşamasında çürür.
- **Saha Ziyareti Yapmadan Fiyat Vermek:** Fabrikaya veya depoya girmeden, operatörün kullandığı ekranı görmeden verilen teklifler hem güven vermez hem de kapsam sapması riski taşır.
- **Şahıs Şirketi Yapısından Çekinmek:** Ekip kendi hukuki yapısından utanırsa patron bunu anında hisseder. Şahıs şirketi, düşük genel gider (overhead) sayesinde aynı kıdemli mühendisliğe yüzde 35 daha verimli bütçeyle erişim modeli olarak özgüvenle anlatılmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] Hedeflenen her dikey sektör (üretim, dağıtım, perakende) için patronun dilinden yazılmış "3 Kritik Nakit Kaçağı" kartını hazırla.
- [ ] İlk toplantı öncesinde müşterinin karar haritasını (Ekonomik Karar Verici, İç Şampiyon, IT Kapı Bekçisi, Gizli Direnç) CRM'de doldur.
- [ ] Şirket tanıtım sunumunu maksimum 5 slayta indir; ilk 3 slaytı tamamen sektör problemlerine ve somut finansal kazanımlara ayır.
- [ ] Patronla doğrudan temas kurulmayan hiçbir fırsatta detaylı mühendislik teklifi yazmama kuralını ekibe ilan et.
- [ ] Her ilk keşif görüşmesinde 60 günlük ölçülebilir bir "Hızlı Kazanım" hipotezi çıkar.
