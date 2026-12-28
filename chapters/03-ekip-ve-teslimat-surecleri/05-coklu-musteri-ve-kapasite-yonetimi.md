# Ders 3.5: Aynı Anda 3-5 Müşteriyi Yönetmek: Kapasite Planlama, Utilization Oranı ve Tükenmişliği Önleme

> **Yönetici Özeti:** 8 kişilik bir danışmanlık ve yazılım ekibinin finansal ölçeklenebilirliği, aynı anda kaç projeyi yüksek kalitede yürütebildiğine bağlıdır. Sırrı, tüm müşterileri aynı anda "Go-Live" fazına sokmamak (Kademeli Fazlama / Staggered Portfolio), hedef faturalanabilir doluluk (Utilization) oranını %75 bandında tutmak ve bakım müşterilerini tekrarlayan gelir (MRR) ile standart SLA paketine ayırmaktır.

## 1. Bağlam ve Kurumsal İhtiyaç

Butik kurumsal dönüşüm şirketlerinin en büyük büyüme tuzağı şudur: Ekip 1 büyük müşteriyle çok iyi başlar, ardından satış başarısıyla aynı ay içinde 3 yeni müşteri daha imzalanır. 4 müşterinin tamamı aynı anda Discovery'ye, 2 ay sonra tamamı aynı anda Go-Live'a girer. Tekil kaynak olan Dynamics 365 Uzmanı ve PO kilitlenir; 3 Java mühendisi bağlam değiştirme (Context Switching) yüzünden verimliliğinin %40'ını kaybeder; ekip tükenir (burnout) ve kritik mühendisler istifa eder.

Öte yandan, tek müşteriye bağımlı kalmak da nakit akışı ve ticari risk açısından tehlikelidir. Doğru matematiksel kapasite yönetimi ile 8 kişilik ekibiniz **aynı anda 3 aktif kurulum projesi + 2 ila 5 bakım/destek (SLA) müşterisini** sürdürülebilir, yüksek kârlı ve tükenmişlik yaratmadan yönetebilir.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. 8 Kişilik Ekibin Aylık Kapasite Matematiği

Bir çalışanın ayda ortalama 21 iş günü (168 saat) çalışma süresi vardır. Ancak gerçekçi kapasite planlamasında **%100 doluluk asla hedeflenmez**. Eğitim, iç ürünleştirme (R&D), izinler, teknik borç temizliği ve beklenmedik destek vakaları için mutlaka tampon ayrılmalıdır.

- **Hedef Faturalanabilir Doluluk (Billable Utilization):** %70 - %75 (Aylık ~15 adam/gün/kişi)
- **İç Ürünleştirme & Teknik Borç Tamponu:** %15 (Aylık ~3 adam/gün/kişi)
- **İzin, Eğitim, İdari & Kriz Tamponu:** %10 - %15 (Aylık ~3 adam/gün/kişi)

**Toplam Ekip Net Teslimat Kapasitesi:**
- 3 Java Mühendisi: 3 x 15 = **45 adam/gün/ay**
- 1 Dynamics 365 Uzmanı: 1 x 14 = **14 adam/gün/ay** (SPOF koruması için %67 tavan)
- 2 İş/Sistem Analisti: 2 x 15 = **30 adam/gün/ay**
- 1 Product Owner: 1 x 14 = **14 adam/gün/ay** (Çoklu proje koordinasyonu)
- 1 MBA Mezunu: **Satış, sözleşme, teşvik, finans** (Proje maliyetine genel gider/satış payı olarak yansır)

### 2.2. Kademeli Portföy Fazlama (Staggered Wave Modeli)

3 aktif projeyi aynı anda yönetmenin altın kuralı, projelerin **farklı fazlarda** olmasını sağlamaktır. Özellikle D365 uzmanının yoğun olduğu Blueprint ve Go-Live haftaları asla üst üste bindirilmez.

```text
Zaman (Ay)     Ay 1        Ay 2        Ay 3        Ay 4        Ay 5
---------------------------------------------------------------------------
Müşteri A   [Blueprint] [Sprint 1-2] [Sprint 3-4] [UAT/Go-Live][Hypercare ]
Müşteri B               [Discovery ] [Blueprint ] [Sprint 1-2] [Sprint 3-4]
Müşteri C                                         [Discovery ] [Blueprint ]
SLA Havuzu  [================ L1/L2 Destek (Sabit %15 Kota) ==============]
```

Bu kademeli yapı sayesinde:
- Müşteri A **Sprint (Java yoğun)** fazındayken, Müşteri B **Discovery/Blueprint (Analist + D365 yoğun)** fazındadır.
- Müşteri A **Go-Live** yaparken, Müşteri B henüz başlangıç sprintindedir ve Müşteri C yeni keşfe başlar.
- Böylece hem 3 Java mühendisi hem 2 Analist hem de 1 D365 uzmanı dengeli yükle çalışır; darboğaz oluşmaz.

### 2.3. Bağlam Değiştirmeyi (Context Switching) Azaltma Kuralları

Araştırmalar, bir yazılım mühendisinin aynı gün içinde 3 farklı proje arasında gidip gelmesinin net üretkenliği %40 düşürdüğünü gösterir. Bunu önlemek için **Blok Zamanlama (Time-Blocking)** uygulanır:
- **Geliştirici Kuralı:** Bir Java mühendisi aynı sprint içinde en fazla **1 ana proje + 1 küçük bakım/destek nöbeti** alır. Günlük bazda proje değiştirilmez; gerekirse Pazartesi-Çarşamba Proje A, Perşembe-Cuma Proje B şeklinde gün bazlı bloklanır.
- **Haftalık Destek Nöbetçisi (Batman / On-Call Rotation):** Canlıya geçmiş SLA müşterilerinden gelen L2/L3 teknik biletleri her hafta dönüşümlü olarak tek bir Java mühendisi (örneğin bu hafta J3) karşılar. Diğer 2 mühendis (J1, J2) kesintisiz proje geliştirme (Deep Work) yapar.
- **L1 Destek Kalkanı:** Tüm SLA biletleri önce Analist havuzuna (A1/A2) düşer. Kullanıcı hatası ve eğitim kaynaklı taleplerin %70'i geliştiriciye hiç ulaşmadan çözülür.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

### Örnek Aylık Kapasite Dağılım Tablosu (3 Aktif Proje + 4 SLA Müşterisi)

| Rol | Müşteri A (UAT/Go-Live) | Müşteri B (Sprint) | Müşteri C (Discovery) | SLA & Ürünleştirme | Toplam (Gün) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| J1 (Lead Java) | 4 gün | 6 gün | 1 gün | 4 gün (Mimari/R&D) | 15 gün |
| J2 (Entegrasyon) | 5 gün | 7 gün | 0 gün | 3 gün (SLA/R&D) | 15 gün |
| J3 (API/Portal) | 3 gün | 8 gün | 1 gün | 3 gün (SLA Nöbet) | 15 gün |
| D365 Uzmanı | 6 gün | 3 gün | 3 gün | 2 gün (SLA/R&D) | 14 gün |
| A1 (Finans Analist) | 6 gün | 3 gün | 4 gün | 2 gün (L1 Destek) | 15 gün |
| A2 (SCM Analist) | 5 gün | 4 gün | 4 gün | 2 gün (L1 Destek) | 15 gün |
| Product Owner | 4 gün | 4 gün | 4 gün | 2 gün (Ürün Yol H.) | 14 gün |

### Erken Uyarı (Trafik Işığı) Kapasite Metrikleri

MBA ve PO her Pazartesi 30 dakikalık **Portföy Kapasite Kontrolü** yapar ve şu eşikleri izler:
- **Yeşil (Sağlıklı):** Ekip doluluğu %65-%78, D365 uzmanı doluluğu <= %70, haftalık fazla mesai 0 saat, açık kritik SLA bileti 0.
- **Sarı (Dikkat):** Herhangi bir rol %80'i aştıysa veya 2 müşterinin Go-Live tarihi 2 haftadan fazla yaklaştıysa. Aksiyon: Yeni satış başlangıç tarihi (Kick-off) 3 hafta ötelenir veya kapsam takası yapılır.
- **Kırmızı (Kriz / Tükenmişlik Riski):** 2 hafta üst üste fazla mesai veya D365 uzmanının doluluğu %85 üstü. Aksiyon: MBA tarafından geçici dış kaynak (freelance/partner D365 danışmanı) devreye alınır ve yeni müşteri alımı geçici durdurulur.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Satışın Kapasiteye Bakmadan Teslim Tarihi Vermesi:** MBA'nın PO ile kapasite tablosunu kontrol etmeden "Haftaya başlıyoruz, 2 ayda canlıdayız" sözü vermesi tüm portföyü domino etkisiyle bozar. Her yeni teklif, kapasite haritasındaki boş yuvaya (slot) göre başlangıç tarihi almalıdır.
- **%95+ Dolulukla Bütçe Planlamak:** Kağıt üzerinde kârlı görünür ama tek bir hastalık izni, resmi tatil veya beklenmedik GİB mevzuat değişikliğinde tüm projeler gecikir ve ceza/itibar kaybı doğar.
- **Ücretsiz ve Sınırsız Destek Vermek:** Go-Live sonrası SLA sözleşmesi imzalanmazsa eski müşteriler sürekli telefonla ücretsiz destek ister; bu "görünmez iş yükü" yeni projelerin kârını yok eder. Her canlı müşteri aylık sabit saatli (ör. 10 veya 20 saat/ay) SLA paketine bağlanmalıdır.
- **Ürünleştirme (%15) Zamanını Sürekli Kısarak Yangın Söndürmek:** Ortak Java kütüphanelerine (GİB, banka, kargo) yatırım yapılmazsa, 5. müşteride de 1. müşterideki kadar efor harcanır; ekip büyüyemez.

## 5. Aksiyon Kontrol Listesi

- [ ] Aylık rol bazlı kapasite ve doluluk takip tablosunu (12 haftalık ileri görünümle) kurun.
- [ ] Satış öncesi (Presales) sürecine "PO Kapasite Onayı (Slot Rezervasyonu)" zorunluluğu ekleyin.
- [ ] Canlı müşteriler için haftalık dönüşümlü "Destek Nöbetçisi (On-Call)" takvimi ve L1 (Analist) -> L2/L3 (Mühendis) eskalasyon kuralını devreye alın.
- [ ] Tüm ekibin haftalık efor girişini (Proje, CR, SLA, İç Ürünleştirme kategorileriyle) takip ederek gerçek proje kârlılığını aylık ölçün.
- [ ] D365 uzmanı için onaylı 1-2 yedek freelance/partner uzman havuzunu (NDA ve birim fiyat sözleşmesiyle) önceden hazır tutun.
