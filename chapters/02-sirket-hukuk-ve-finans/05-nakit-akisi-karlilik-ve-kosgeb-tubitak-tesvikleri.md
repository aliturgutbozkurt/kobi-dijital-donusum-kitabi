# Ders 2.5: Finansal Yönetim, Nakit Akışı ve Müşteriye KOSGEB / TÜBİTAK / Ticaret Bakanlığı Teşvikleriyle Satış

> **Yönetici Özeti:** Kârlı görünen pek çok B2B yazılım firması kârsızlıktan değil, nakit akışı uyumsuzluğundan (geç tahsilat, erken gider) batar. Aynı zamanda Türkiye'de KOBİ'lere dijital dönüşüm satmanın en güçlü hızlandırıcısı, müşterinin bütçe engelini devlet teşvikleriyle (KOSGEB, TÜBİTAK, Ticaret Bakanlığı) aşmaktır. Bu ders, 8 kişilik ekibimizin nakit yönetimi ve proje kârlılık matematiğini kurar; devlet desteklerini ise bir "satış kapatma mekanizmasına" dönüştürür.

## 1. Bağlam ve Türkiye Pazarı Gerçeği

Türkiye'de orta ölçekli işletmelerle B2B iş yaparken iki temel finansal gerçekle yüzleşiriz:
1. **Finansman Maliyeti Çok Yüksektir:** Ticari kredi faizlerinin yüksek olduğu bir ekonomide KOBİ patronları nakit çıkışına karşı son derece hassastır. 60.000 USD'lik bir ERP + Java dönüşüm projesini tamamen kendi öz kaynağından ödemek istemez; ancak devletin bu faturanın yüzde 50-60'ını hibe veya faizsiz/düşük faizli destekle karşıladığını öğrendiğinde satın alma kararı hızla olumluya döner.
2. **Tahsilat Disiplini Hayattır:** KOBİ dünyasında 60-90-120 günlük çek veya açık hesap vade talebi yaygındır. 8 kişilik bir hizmet ekibi müşterisine finansörlük (bankacılık) yapamaz. Nakit akışı disiplini olmayan bir ekip, cirosunu büyütürken batabilir.

Ekibimizde **1 MBA Mezunu** bulunması bu noktada devasa bir rekabet avantajıdır. Rakipler yalnızca "yazılım fiyatı" verirken, biz müşteriye **"Yazılım + Devlet Teşviki + Net Finansman Planı"** paketini tek masada sunabiliriz.

## 2. Stratejik Çerçeve ve Uygulanabilir Model

### Proje Kârlılığı ve Birim Ekonomi Matematiği

Her projenin teklif aşamasında ve kapanışında şu temel kârlılık formülleri MBA tarafından hesaplanır:

- **Brüt Proje Kâr Marjı:** `((Proje Net Geliri - Doğrudan Ekip Efor Maliyeti - Proje Özel Giderleri) / Proje Net Geliri) x 100` -> **Hedef: Minimum yüzde 45-55** (8 kişilik çekirdek modelde 4 havuz sisteminin sağlıklı dönmesi için).
- **Net İşletme Kâr Marjı (EBITDA):** Tüm genel giderler, satış primleri ve hakedişler sonrası şirkette kalan net oran -> **Hedef: Yüzde 20-30**.
- **Nakit Dönüşüm Kuralı (30-30-30-10):**
  - Sözleşme imzasında **yüzde 30 peşin** (proje başlamadan nakit pozitif oluruz).
  - Analiz ve tasarım onayında **yüzde 30**.
  - UAT (kullanıcı kabul testi) tesliminde **yüzde 30**.
  - Canlıya geçişte **yüzde 10** (kesinlikle yüzde 30-40'ı son aşamaya bırakma).

### 13 Haftalık Dönen Nakit Akışı (Rolling Cash Flow) Takibi

Aylık gelir tablosu (P&L) kâr gösterir ama kasanın ne zaman eksiye düşeceğini göstermez. MBA her hafta sonu güncellenen **13 Haftalık Nakit Akışı Tablosu** tutar:
- **Girişler:** Kesinleşmiş tahsilatlar (fatura vadesi bazlı) ve yüksek olasılıklı (yüzde 80+) yeni sözleşme peşinatları.
- **Çıkışlar:** Alt yüklenici hakedişleri, KDV/Geçici Vergi/Stopaj ödemeleri, yazılım/bulut lisansları, avukat/SMMM ücretleri.
- **Kırmızı Çizgi:** Kasadaki nakit rezervi (Nakit Pisti) hiçbir zaman **3 aylık sabit operasyon giderinin** altına inmemelidir; hedef **4-6 ay** güvenli pisttir.

### Müşteriye Devlet Teşvikleriyle Satış Rehberi (Türkiye Ekosistemi)

Devlet destekleri dinamik olup çağrı dönemleri ve üst limitleri her yıl güncellenir; bu nedenle MBA güncel çağrıları takip eder ve gerektiğinde akredite bir teşvik danışmanıyla (çözüm ortağı) birlikte çalışır. Ekibimizin ICP'sine (Üretim, Toptan Dağıtım, İhracatçı KOBİ) en uygun 4 ana destek kanalı şunlardır:

| Destek Kurumu / Program | Hedef Müşteri | Desteklenen Kalemler (Bizim Hizmetimiz) | Tipik Destek Oranı / Yapısı |
| :--- | :--- | :--- | :--- |
| KOSGEB (KOBİ Dijital Dönüşüm / Kapasite Geliştirme) | İmalat ve belirli sektör KOBİ'leri | ERP yazılım lisansı, yazılım geliştirme, DDX/dijital danışmanlık | Kredi faiz desteği veya çağrı bazlı yüzde 50-60 hibe |
| TÜBİTAK 1707 (Siparişe Dayalı Ar-Ge) | Teknoloji talep eden KOBİ/Büyük Firma | Biz (Tedarikçi KOBİ) müşteriye özel Ar-Ge yazılımı geliştiririz | Yüzde 40 - 75 arası hibe (doğrudan Ar-Ge faturasına) |
| TÜBİTAK 1507 / 1501 (KOBİ Ar-Ge) | Kendi Ar-Ge projemiz (Ürünleşme) | Ekibimizin B2B Portal / Integration Hub Ar-Ge geliştirme giderleri | Yüzde 75'e varan hibe (personel, hizmet alımı, ekipman) |
| Ticaret Bakanlığı (E-İhracat & Bilişim Destekleri) | İhracatçı KOBİ'ler ve bizim yurtdışı satışımız | Yurtdışı dijital pazarlama, B2B e-ihracat entegrasyonları, yazılım tescil | Yüzde 50 - 70 arası hibe (yıllık yüksek üst limitler) |

### Teşvikli Satışın 3 Adımlı Uygulama Akışı

1. **Keşif Aşamasında Uygunluk Taraması:** Müşterinin NACE kodu, KOBİ statüsü, ihracat durumu ve son 2 yıl bilançosu üzerinden hangi desteklere (örneğin KOSGEB Dijital Dönüşüm veya TÜBİTAK 1707) uygun olduğu MBA tarafından belirlenir.
2. **Çift Senaryolu Teklif Sunumu:** Teklifte iki sütun gösterilir:
   - *Sütun A (Standart Proje Bedeli):* 60.000 USD
   - *Sütun B (Teşvik Sonrası Tahmini Net Müşteri Maliyeti):* 28.000 - 35.000 USD (ilgili programın onaylanması şartıyla).
3. **Sözleşme Koruması (Kritik Kural):** Bizim proje ödememiz **devlet hibesinin müşterinin hesabına yatmasına bağlanmaz**. Sözleşmede şu madde yer alır: "Teşvik başvurusu müşteri adına desteklenir; ancak ödeme yükümlülüğü hibe onayına veya ödeme takvimine bağlı değildir." (Devlet destekleri çoğunlukla "önce harca ve fatura öde, sonra belgeleyip hibe al" esasıyla işler.)

### Kendi Ekibimiz İçin İç Teşvik Kaldıraçları

Yalnızca müşteriye değil, kendi 8 kişilik yapımıza da şu destekleri uygularız:
- **KOSGEB Girişimci Destek Programı:** Yeni kurulan yazılım şirketinin kuruluş, makine/teçhizat (bilgisayar/sunucu) ve yazılım giderleri için destek.
- **TÜBİTAK 1507 (KOBİ Ar-Ge Başlangıç):** Kendi ürünümüzü (Integration Hub / B2B Portal) geliştirirken 18 ay boyunca mühendis/analist maliyetlerimizin yüzde 75'ine kadarını hibe olarak almak.
- **Ticaret Bakanlığı Bilişim Sektörü Destekleri (5447 Sayılı Karar):** 2. ve 3. yılda Avrupa/MENA pazarına açılırken yurtdışı reklam, fuar, marka tescili, pazara giriş raporu ve yazılım sertifikasyon giderlerinde yüzde 50-70 hibe.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

| Rol | Kişi | Finans, Nakit ve Teşvik Sorumluluğu |
| :--- | :--- | :--- |
| MBA Mezunu | 1 | 13 Haftalık Nakit Akışı, proje kârlılık analizi, teşvik haritası ve partnerlik |
| Product Owner | 1 | TÜBİTAK/KOSGEB projeleri için teknik iş paketi ve teslimat belgeleri |
| İş / Sistem Analisti | 2 | KOSGEB DDX (Dijital Dönüşüm Değerlendirme) uyumlu analiz raporları |
| Java & D365 Mühendisleri | 4 | TÜBİTAK Ar-Ge teknik raporları ve zaman çizelgesi uyumu |

### Pratik Şablon: Proje Teklifi Öncesi "Finansal Sağlık Kontrol Kartı"

Hiçbir teklif aşağıdaki 5 sorudan geçer not almadan müşteriye gönderilmez:
1. **Fiyatlama Döviz Korumalı mı?** (USD/EUR bazlı sözleşme ve TCMB kur maddesi var mı?)
2. **Peşinat Oranı En Az Yüzde 30 mu?** (İlk ayın ekip maliyetini sıfır riskle karşılıyor mu?)
3. **Brüt Kâr Marjı Yüzde 45 Üzerinde mi?** (Kapsam dışı risk payı yüzde 15 buffer eklendi mi?)
4. **Müşterinin Ödeme Gücü Doğrulandı mı?** (Açık hesap/uzun vadeli çek dayatması reddedildi mi?)
5. **Teşvik Fırsatı Masaya Kondu mu?** (KOSGEB/TÜBİTAK/Ticaret Bakanlığı uygunluğu kontrol edildi mi?)

## 4. Yaygın Hatalar ve Kritik Riskler

- **"Hibe Çıkarsa Öderim" Şartını Kabul Etmek:** Kamu kurumu değerlendirmeleri 3-6 ay sürebilir ve ret riski her zaman vardır. Proje takvimi ve fatura tahsilatı kesinlikle hibe sonucuna bağlanmamalıdır.
- **Teşvik Danışmanlığını Ana İşin Önüne Koymak:** Biz teşvik takip bürosu değiliz; kurumsal dijital dönüşüm ortağıyız. Bürokrasi ve evrak takibi için başarı primli çalışan uzman bir teşvik danışmanlık firmasıyla çözüm ortaklığı kurmak en verimli yoldur.
- **Kur ve Enflasyon Kaybını Fark Etmemek:** 90 gün vadeli TL tahsilat, yıllık yüzde 40-50 enflasyon ortamında faturanın reel değerinden yüzde 10-12'sinin buharlaşması demektir. Vadeli ödeme istenirse vade farkı veya kur güncellemesi fiyata eklenmelidir.
- **Proje Sonrası Gerçekleşen Kârlılığı (Post-Mortem) Ölçmemek:** 50.000 USD'lik proje planlanan 500 saat yerine 850 saatte bittiyse aslında zarar edilmiştir. Her proje kapanışında "Planlanan Saat vs. Gerçekleşen Saat" ve "Etkin Saatlik Gelir (EHR)" mutlaka hesaplanmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] 13 Haftalık Dönen Nakit Akışı (Rolling Cash Flow) tablosunu MBA liderliğinde kur ve her Cuma güncelle.
- [ ] Standart ödeme planını (Yüzde 30 Peşin - Yüzde 30 Tasarım - Yüzde 30 UAT - Yüzde 10 Canlı) tüm teklif şablonlarına sabitle.
- [ ] KOSGEB, TÜBİTAK (1507/1707) ve Ticaret Bakanlığı desteklerinde deneyimli 2 teşvik danışmanlık firmasıyla çözüm ortaklığı görüşmesi yap.
- [ ] Satış sunumuna "Devlet Teşvikleriyle Dijital Dönüşüm Finansmanı" başlıklı 2 slaytlık özet bölüm ekle.
- [ ] Her proje kapanışında "Planlanan vs. Gerçekleşen Kârlılık (EHR)" raporunu Aylık Finans Kurulunun zorunlu gündem maddesi yap.
