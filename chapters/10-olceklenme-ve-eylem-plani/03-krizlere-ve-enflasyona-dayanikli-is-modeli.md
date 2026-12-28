# Ders 10.3: Türkiye Ekonomisinde Dayanıklılık: Enflasyon Korumalı Sözleşmeler, Döviz Endeksleme ve Risk Tamponu

> **Yönetici Özeti:** Türkiye'de teknoloji şirketleri teknik yetersizlikten değil, nakit akışı bozulmasından ve enflasyon karşısında eriyen sabit fiyatlı TL sözleşmelerden batar. 12 ay önce sabit TL ile imzalanmış bir bakım veya geliştirme sözleşmesi, yıl ortasında gelen mühendis maaş zamlarıyla şirketi zarara sokar. Bu ders, 8 kişilik ekibimizin yüksek enflasyon, kur şokları ve ekonomik daralma dönemlerinde bile kârlılığını korumasını sağlayan yasal fiyat endeksleme mekanizmalarını, nakit tamponu (runway) yönetimini ve kademeli tahsilat mimarisini somut sözleşme şablonlarıyla sunar.

## 1. Bağlam ve Stratejik Önem

Türkiye'de bir yazılım ve danışmanlık şirketinin maliyetlerinin %75 ila %85'i nitelikli insan kaynağı (mühendis, ERP uzmanı, analist maaşları ve SGK) ve bulut/yazılım lisans giderleridir. Bulut ve Microsoft lisansları doğrudan USD üzerinden fiyatlanır; nitelikli yazılım mühendisi maaşları ise fiilen enflasyon ve kur artışına paralel olarak yılda iki kez güncellenir.

Buna karşılık, müşteri sözleşmelerini 12 aylık sabit TL fiyatla yaparsanız ve tahsilatları 60-90 gün vadeye bırakırsanız, kâğıt üzerinde kârlı görünen bir şirket 6 ay içinde nakit krizine girer. Finansal dayanıklılık (Antifragility), kriz çıktıktan sonra kemer sıkmak değil; sözleşmeyi, fiyatlamayı ve kasa rezervini baştan krize dayanıklı tasarlamaktır.

## 2. Çerçeve, Playbook ve Uygulama Adımları

### A. Sözleşme Fiyatlama ve Enflasyon Koruması (3 Katmanlı Zırh)

Türkiye'deki mevzuata (Türk Parası Kıymetini Koruma Hakkında 32 Sayılı Karar ve ilgili tebliğler — yazılım/bilişim hizmetlerindeki istisnalar her dönem avukatla teyit edilmelidir) tam uyumlu olarak sözleşmeleri şu 3 kuraldan biriyle koruruz:

1. **Döviz Bazlı veya Döviz Endeksli Fiyatlama (Bilişim İstisnası Kapsamında):** Yurt dışı menşeli yazılımların (örneğin Microsoft Dynamics 365 lisans/implementasyon ve ilgili yazılım hizmetleri) yasal istisna çerçevesinde USD veya EUR cinsinden fiyatlanması ve fatura tarihindeki TCMB Döviz Satış Kuru üzerinden TL olarak tahsil edilmesi.
2. **Yarıyıllık Otomatik TÜFE/ÜFE Endeksleme Maddesi:** Sözleşme mecburen TL cinsinden yapılıyorsa, 6 ayda bir (Ocak ve Temmuz aylarında) TÜİK tarafından açıklanan son 6 aylık TÜFE + ÜFE ortalaması oranında otomatik fiyat güncellemesi maddesi eklenir.
3. **Kısa Vadeli Fazlama (Max 12 Hafta):** 1 yıllık tek parça sabit fiyatlı proje sözleşmesi asla imzalanmaz. Büyük projeler 8-12 haftalık bağımsız fazlara bölünür; her yeni faz güncel birim maliyetlerle yeniden fiyatlanır.

### B. Tahsilat ve Nakit Akışı Disiplini (Asla Müşterinin Bankası Olma)

KOBİ'lerde "iş bitsin, faturayı 60 gün sonra ödeyelim" alışkanlığı yaygındır. 8 kişilik bir ekip müşterinin işletme sermayesini finanse edemez. Standart tahsilat modelimiz şudur:
- **Proje Sözleşmelerinde:** %40 Başlangıç Peşinatı (sözleşme imzasında, işe başlama şartı) + %30 UAT / Ara Teslimat + %30 Canlıya Geçiş (Go-Live).
- **Aylık Bakım (Retainer) Sözleşmelerinde:** Her ayın 1'inde peşin faturalama ve en geç 7 iş günü içinde ödeme.
- **Geç Ödeme Freni (SLA Askıya Alma):** Vadesi 15 günü geçen faturalarda yeni geliştirme talepleri otomatik olarak durdurulur; 30 günü geçen gecikmelerde standart SLA desteği askıya alınır (sözleşmede açıkça yazar).

### C. Finansal Risk Tamponu ve Kasa Yönetimi (3-6-12 Kuralı)

Şahıs şirketinden başlayarak kasa yönetiminde 3 katmanlı güvenlik duvarı kurarız:

| Tampon Seviyesi | Hedef Rezerv Tutarı | Saklama Sepeti | Kullanım Amacı |
| :--- | :--- | :--- | :--- |
| Seviye 1: Operasyonel | 1 aylık sabit gider | Vadesiz TL + kısa vadeli fon | Maaş, SGK, vergi, kira |
| Seviye 2: Acil Durum | 3 aylık sabit gider | %50 Döviz/Eurobond + %50 Para Piyasası | Müşteri gecikmesi veya kriz |
| Seviye 3: Büyüme / Yatırım | 6 aylık sabit gider üzeri | Döviz + yatırım rezervi | Yeni işe alım, ihracat, Ar-Ge |

**Müşteri Yoğunlaşma Limiti (Concentration Risk):** Tek bir müşterinin toplam yıllık ciromuz içindeki payı asla %30'u geçmemelidir. Tek bir büyük müşteriye bağımlı şirket, o müşteri daralmaya girdiğinde hayatta kalamaz.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

| Ekip Rolü | Finansal Dayanıklılıktaki Sorumluluğu | Çıktı |
| :--- | :--- | :--- |
| MBA Mezunu | Nakit akışı projeksiyonu, fiyat revizyonu, tahsilat takibi | 13 Haftalık Kayan Nakit Akışı Tablosu |
| Product Owner | Kapsam kaymasını (scope creep) engelleme, ek iş (CR) fiyatlama | Aylık Proje Kârlılık (Brüt Marj) Raporu |
| 2 İş / Sistem Analisti | Faz kapanış kabullerini zamanında imzalatma (fatura tetikleyici) | İmzalı Faz Kabul ve Teslim Tutanakları |
| D365 & 3 Java Mühendisi | Saat/efor takibi (time-tracking) ve bulut maliyet optimizasyonu | Proje Bazlı Gerçekleşen Efor vs. Planlanan Efor |

### Pratik Şablon: Sözleşme Fiyat Revizyon ve Kur Koruma Maddesi (Taslak)

*(Not: Yürürlükteki mevzuata uyum için ticaret hukuku avukatınızla nihai metni onaylayınız.)*

> **Madde X — Fiyat Güncelleme ve Ödeme Güvenliği:**
>
> **X.1. Döviz Endeksli Hizmetler (Yasal İstisna Kapsamında):** İşbu sözleşme kapsamındaki yazılım geliştirme, lisanslama ve kurumsal ERP danışmanlık hizmet bedelleri [USD/EUR] cinsinden belirlenmiş olup, fatura düzenleme tarihindeki Türkiye Cumhuriyet Merkez Bankası (TCMB) Döviz Satış Kuru esas alınarak Türk Lirası olarak ödenir.
>
> **X.2. Türk Lirası Bazlı Sürekli Bakım Hizmetleri:** Türk Lirası cinsinden belirlenen aylık bakım ve destek bedelleri, her yılın Ocak ve Temmuz aylarında, TÜİK tarafından ilan edilen bir önceki 6 aylık Tüketici Fiyat Endeksi (TÜFE) ve Yurt İçi Üretici Fiyat Endeksi (Yİ-ÜFE) değişim oranlarının aritmetik ortalaması oranında ek bir bildirime gerek olmaksızın otomatik olarak güncellenir.
>
> **X.3. Gecikme ve Hizmetin Durdurulması:** Fatura tarihinden itibaren 7 iş günü içinde ödenmeyen bedeller için vade tarihinden itibaren aylık [yasal ticari temerrüt oranı] gecikme faizi uygulanır. Ödemenin vadeden itibaren 15 iş günü gecikmesi halinde Yüklenici, yeni geliştirme ve destek hizmetlerini ödeme yapılana kadar geçici olarak durdurma hakkına sahiptir.

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Hata 1: Kârlı göründüğü halde nakitsiz kalmak (Kâr vs. Nakit yanılgısı).** Fatura kesip 90 gün tahsilat beklerken KDV ve maaşları peşin ödemek şirketi batırır. *Çözüm:* Her pazartesi 13 haftalık nakit akışı tablosuna bakın; "tahsil edilmemiş fatura"yı kasa parası saymayın.
- **Hata 2: Kapsam kaymasını (Scope Creep) bedava yapmak.** Müşteri "Şu küçük raporu da ekleyin" dedikçe 8 haftalık proje 14 haftaya uzar ve kâr marjınız sıfırlanır. *Çözüm:* Sözleşme kapsamı dışındaki her talep için basit bir "Değişiklik Talebi" (Change Request — CR) formu ve ek adam/gün onayı alın.
- **Hata 3: Vergi ve KDV ödemesini operasyonel kasada tutup harcamak.** Ay sonunda yüksek KDV veya geçici vergi çıktığında panik yaşanır. *Çözüm:* Gelen her tahsilatın KDV'si ve tahmini gelir/kurumlar vergisi karşılığı geldiği gün ayrı bir "Vergi Hesabı"na aktarılır; o paraya asla dokunulmaz.
- **Hata 4: Kriz anında panikle fiyattan %40 indirim yapmak.** İndirimle alınan kârsız müşteri, ekibinizin tüm enerjisini tüketir ve kârlı müşteri almanızı engeller. *Çözüm:* Fiyattan indirim yapmak yerine kapsamı daraltın (örneğin 3 modül yerine önce 1 modülle başlayın) ama adam/gün birim değerinizi asla düşürmeyin.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm proje ve aylık bakım sözleşmelerini avukat desteğiyle enflasyon/döviz koruma ve geç ödeme freni maddeleriyle güncelle.
- [ ] Şirket banka yapısında "Operasyon Hesabı", "Vergi Hesabı" ve "Acil Durum Rezerv Hesabı" şeklinde 3 ayrı alt hesap aç.
- [ ] 13 haftalık kayan nakit akışı (Cash Flow Forecast) tablosunu kur ve her Pazartesi sabahı güncelle.
- [ ] İlk 12 ayda 3 aylık sabit gider tamponunu, 24. ayda 6 aylık sabit gider tamponunu oluşturmayı birincil finansal hedef koy.
- [ ] Proje bazlı planlanan saat vs. gerçekleşen saat takibini zorunlu hale getir; brüt kâr marjı %40'ın altına düşen projelerde kapsam ve verimlilik incelemesi yap.
