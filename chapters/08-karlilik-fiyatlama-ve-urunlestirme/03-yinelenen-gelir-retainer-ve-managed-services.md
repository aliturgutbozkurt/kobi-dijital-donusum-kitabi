# Ders 8.3: Öngörülebilir Gelir (MRR/ARR): Bakım, SLA, Yönetilen ERP/Bulut ve Sürekli İyileştirme (Retainer) Sözleşmeleri

> **Yönetici Özeti:** Her ayın 1'ine sıfır TL fatura ile başlamak, 8 kişilik bir teknik ekip için sürdürülemez bir stres ve nakit akışı riskidir. Bu ders, proje teslimatını bir son değil yinelenen gelir (MRR/ARR) başlangıcı haline getiren 3 katmanlı SLA ve Yönetilen Hizmet (Managed Services) sözleşme mimarisini, şahıs şirketi giderlerini yüzde 100 karşılayan "Sabit Gider Kalkanı" formülünü ve kârlı retainer yönetimi disiplinini sunar.

## 1. Bağlam ve Türkiye B2B Satış / Kârlılık Gerçeği

Proje bazlı çalışan danışmanlık firmaları yüksek gelir dalgalanması yaşar. Büyük bir proje teslim edildiğinde kasa dolar; yeni proje 2 ay geciktiğinde nakit hızla erir. Oysa sağlıklı bir teknoloji şirketinin en büyük finansal hedefi, **Aylık Yinelenen Gelirinin (MRR)** ekibin tüm sabit maaş, vergi ve operasyon giderlerini tek başına karşılamasıdır.

Türkiye'deki KOBİ'ler proje bittikten sonra sistemi kendi başlarına yaşatamazlar:
- Microsoft Dynamics 365 düzenli bulut güncellemeleri alır; entegrasyonlar bakım ister.
- Türkiye'de GİB e-Fatura, e-İrsaliye, KVKK ve SGK mevzuatı sürekli değişir.
- Müşterinin yeni depoları, yeni bayileri ve yeni rapor ihtiyaçları her ay ortaya çıkar.

Buna rağmen birçok yazılım ekibi proje bitince müşteriyi ücretsiz WhatsApp desteğiyle idare etmeye çalışır. Bu hem ekibi böler hem de masada milyonlarca TL'lik düzenli geliri bırakır. Profesyonel bir **SLA + Sürekli İyileştirme (Retainer)** modeli, müşteriye "iş sürekliliği ve mevzuat güvencesi", 8 kişilik ekibe ise öngörülebilir nakit ve şirket değerlemesinde 3x – 5x çarpan artışı sağlar.

## 2. Sistem, Formüller ve Uygulama Çerçevesi

### Sabit Gider Kalkanı ve MRR / ARR Formülleri

```text
MRR (Aylık Yinelenen Gelir) = Toplam Aktif Aylık Bakım, SLA ve Retainer Sözleşme Bedelleri
ARR (Yıllık Yinelenen Gelir) = MRR x 12
Sabit Gider Karşılama Oranı = MRR / Aylık Toplam Sabit Şirket Gideri
```

**Stratejik Hedef (18. Ay):** 8 kişilik ekibin aylık sabit gideri (maaşlar, vergiler, bulut/araç lisansları, muhasebe) yaklaşık 800.000 TL ise, ortalama 80.000 TL/ay tutarında **10 aktif retainer müşterisi** (800.000 TL MRR = 9.600.000 TL ARR) tüm sabit giderleri sıfır yeni satışla bile karşılar. Bu noktadan sonra satılan her yeni proje doğrudan net kâra ve ürün geliştirme (Ar-Ge) bütçesine akar.

### 3 Katmanlı SLA ve Yönetilen Hizmetler (Retainer) Paket Mimarisi

| Özellik | Katman 1: Güvence (Bakım) | Katman 2: Büyüme (Önerilen) | Katman 3: Stratejik Ortak |
| :--- | :--- | :--- | :--- |
| Aylık Bedel | 45.000 TL (1.250 USD) | 95.000 TL (2.650 USD) | 180.000 TL (5.000 USD) |
| Yanıt Süresi (Kritik Hata) | 8 iş saati | 2 iş saati (7/24 izleme) | 30 dakika (Öncelikli hat) |
| Kapsam | Güvenlik yaması, yedek, D365 takip | Bakım + Aylık 20 saat yeni geliştirme | Tam yönetilen ERP/Java + 45 saat geliştirme |
| Stratejik Gözden Geçirme | Yılda 2 kez | Çeyreklik KPI ve yol haritası toplantısı | Aylık yönetim kurulu ve PO danışmanlığı |
| Devretme Kuralı | Kullanılmayan saat devretmez | En fazla yüzde 25 bir sonraki aya devreder | Aylık sprint kapasitesi rezerveli |

### Retainer Sözleşmesi Kârlılık Kuralları

1. **Proje Sözleşmesine Baştan Bağlama:** Bakım/SLA sözleşmesi proje bittikten sonra değil, ana proje imzalanırken ek protokol olarak sunulur ("Canlıya geçişten sonraki 30 gün garanti kapsamındadır; 31. günden itibaren seçilen SLA paketi otomatik başlar").
2. **Sınırsız Destek Tuzağından Kaçınma:** Hiçbir retainer "sınırsız geliştirme" içermez. Bakım (hata giderme ve sistem ayakta tutma) ile geliştirme (yeni rapor, yeni ekran, yeni entegrasyon) kesin çizgilerle ayrılır.
3. **Otomatik Yıllık Yenileme ve Enflasyon Güncellemesi:** Sözleşmeler 12 aylık yapılır; bitişten 30 gün önce yazılı fesih gelmezse güncel kur veya TÜFE/ÜFE oranıyla otomatik yenilenir.
4. **Üç Aylık Değer Raporu (QBR - Quarterly Business Review):** Müşteri sorun yaşamadığı bir sistem için 6. ayda "Biz her ay 95.000 TL neye ödüyoruz?" diye sorabilir. Bunu önlemek için her 3 ayda bir 2 sayfalık "Sistem Çalışma Süresi (Yüzde 99,9), Çözülen Talepler, Engellenen Güvenlik Riskleri ve Üretilen Yeni Özellikler" raporu patrona sunulur.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Script

### Retainer Operasyonunda Ekip Yük Dağılımı (Ana Projeleri Bölmeden)

Retainer taleplerinin yeni proje geliştirme hızını (sprintleri) sabote etmemesi için **Rotasyonlu Destek Mühendisi (On-Call Rotation)** modeli uygulanır:

| Ekip Rolü | Retainer Operasyonundaki Görevi | Haftalık Zaman Bütçesi |
| :--- | :--- | :--- |
| 1 Product Owner | Gelen talepleri "Hata (Bakım)" vs. "Yeni Özellik (Kredi)" olarak sınıflandırma | 4 saat/hafta |
| 3 Java Müh. (Dönüşümlü) | Her hafta 1 mühendis "Destek/Retainer Nöbeti" tutar; diğer 2'si bölünmez | Nöbetçi: 15 saat/hafta |
| 1 D365 ERP Uzmanı | D365 güncelleme takibi, entegrasyon izleme ve aylık küçük uyarlamalar | 6 saat/hafta |
| 2 İş Analisti | Kullanıcı destek biletlerinin (ticket) ilk karşılanması ve dokümantasyon | 6 saat/hafta |
| MBA Mezunu (Satış/Finans) | Çeyreklik QBR sunumları, yenileme ve üst pakete geçiş (upsell) | 3 saat/hafta |

### "Sistem Çalışıyorsa Neden Her Ay Para Ödeyelim?" İtiraz Scripti

> "Turgut Bey, fabrikanızdaki CNC tezgahlarını veya jeneratörleri bozulmadan önce periyodik bakıma sokuyorsunuz çünkü üretimin 1 gün durmasının maliyeti 1 yıllık bakım bedelinden fazla. Kurduğumuz Java ve D365 altyapısı da şirketinizin sinir sistemi. Microsoft yılda 2 büyük güncelleme yayınlıyor, GİB e-belge kuralları değişiyor, siber saldırı tehditleri artıyor. Aylık 95.000 TL'lik Büyüme Paketimizle hem sistemin yüzde 99,9 ayakta kalmasını garanti altına alıyoruz hem de her ay 20 saatlik geliştirme kredisiyle şirketinize yeni raporlar ve otomasyonlar eklemeye devam ediyoruz. İçeride tek bir yazılımcı tutsanız aylık maliyeti 180.000 TL'yi geçer; burada 8 kişilik uzman kadroya yarım personel maliyetine abonesiniz."

## 4. Yaygın Hatalar ve Kritik Riskler

- **WhatsApp Üzerinden Kayıtsız Destek Vermek:** Müşterinin gece 22:00'de mühendise WhatsApp'tan yazdığı her istek hem ücretsiz emeğe dönüşür hem de ekip tükenmişliği (burnout) yaratır. Tüm retainer talepleri merkezi bir bilet sisteminden (Jira Service Management / Linear / Zendesk) geçmek zorundadır.
- **Kullanılmayan Saatlerin Sınırsız Devretmesi:** Müşteri 5 ay hiç talep açmayıp 6. ayda biriken 100 saati tek seferde isterse ekibin tüm teslimat planı çöker. Devir limiti en fazla yüzde 25 ve en fazla 1 ay ile sınırlandırılmalıdır.
- **Değer Raporu (QBR) Sunmamak:** Görünmeyen hizmet ilk bütçe kesintisinde iptal edilir. QBR toplantıları sadece yenilemeyi garantilemekle kalmaz, yeni projeler için en sıcak upsell kanalıdır.
- **Düşük Fiyatlı ve Yüksek Eforlu Retainer İmzalamak:** Eski, dokümantasyonsuz, başkasının yazdığı spagetti kodlu bir sistem için düşük bedelli SLA imzalamak şirketi zarar ettirir. Kendi yazmadığınız sistemler için önce ücretli teknik denetim (Code Audit) şartı konmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] 3 katmanlı (Güvence / Büyüme / Stratejik Ortak) SLA ve Retainer sözleşme şablonunu oluştur.
- [ ] Merkezi destek bilet sistemini (ticket portal) kur ve WhatsApp üzerinden teknik talep kabul etmeme politikasını müşterilere tebliğ et.
- [ ] 3 Java mühendisi için haftalık dönüşümlü "Retainer Nöbeti" takvimini oluştur.
- [ ] Çeyreklik Değer Raporu (QBR) 2 sayfalık standart şablonunu (Uptime, SLA uyumu, yapılan geliştirmeler, sonraki çeyrek önerisi) hazırla.
- [ ] Şirket CFO panosunda "MRR / Aylık Sabit Gider" oranını bir numaralı büyüme KPI'ı olarak her ay takip et.
