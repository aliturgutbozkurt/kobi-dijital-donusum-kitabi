# Ders 4.2: Microsoft Dynamics 365 (Business Central ve F&O) Hızlı Kurulum, Veri Göçü ve Türkiye Yerelleştirmesi

> **Yönetici Özeti:** Microsoft Dynamics 365, KOBİ ve orta ölçekli şirketler için dünya standartlarında bir ERP çekirdeği sunar; ancak Türkiye'de başarılı bir kurulum, doğru ürün seçimi (Business Central vs Finance & Operations), kusursuz Türkiye yasal yerelleştirmesi (Tek Düzen Hesap Planı, enflasyon muhasebesi, çek/senet, KDV tevkifatı, e-Defter) ve şablonlaştırılmış hızlı veri göçü disiplini gerektirir.

## 1. Bağlam ve Kurumsal İhtiyaç

Türkiye'de birçok KOBİ, büyüme evresinde yerel paket muhasebe yazılımlarının sınırlarına (çoklu şirket/şube konsolidasyonu, gelişmiş üretim maliyeti, uluslararası raporlama/IFRS, yetki denetimi ve kurumsal API eksikliği) takılır. Microsoft Dynamics 365 bu geçişte en güçlü adaydır. Ancak Türkiye'nin mali mevzuatı (VUK - Vergi Usul Kanunu, Tek Düzen Hesap Planı, GİB e-Belgeler, çek/senet ciro ve takas süreçleri, kur farkı faturalaması, KDV tevkifatı, damga vergisi) standart global ERP şablonlarında doğrudan yer almaz.

Tek bir Dynamics 365 Uzmanına sahip 8 kişilik ekibinizin bu projeleri 3-5 ayda kârlı biçimde teslim edebilmesi için **tekrar kullanılabilir Türkiye Kurulum Şablonu (TR RapidStart / Golden Config)** ve otomatikleştirilmiş bir veri göçü fabrikası kurması zorunludur.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. Doğru Ürün Seçimi: Business Central (BC) vs Finance & Operations (F&O)

Müşteriye yanlış Dynamics 365 ürününü satmak projenin baştan batmasına yol açar. Seçim kriterleri:

| Kriter | Dynamics 365 Business Central (BC) | Dynamics 365 Finance & Operations (F&O) |
| :--- | :--- | :--- |
| Hedef Şirket Ölçeği | 10 - 250 kullanıcı, KOBİ ve orta ölçek | 100 - 1000+ kullanıcı, çok şirketli/karmaşık üretim |
| Kurulum Süresi | 8 - 16 hafta (Hızlı kurulum) | 6 - 14 ay (Kapsamlı kurumsal dönüşüm) |
| Geliştirme Dili | AL (VS Code, hafif Extension mimarisi) | X++ (Visual Studio, derin kurumsal uzantı) |
| Minimum Lisans Girişi | 1 kullanıcıdan başlar (~70-100 USD/ay) | Min. 20 kullanıcı (~180-210 USD/ay) |
| 8 Kişilik Ekip Uygunluğu | Ana hedef pazar (1 D365 + 3 Java ideal) | Büyük fazlı projeler veya partner desteğiyle |

**Stratejik Not:** 8 kişilik ekibiniz için **Business Central + Java/Spring Boot** kombinasyonu en yüksek hız ve kâr marjını sunar. F&O projelerinde ise çekirdek kurulumda onaylı bir F&O iş ortağıyla çalışıp entegrasyon ve özel yazılım katmanını ekibinizin üstlenmesi risk yönetimi açısından en sağlıklı modeldir.

### 2.2. Türkiye Yerelleştirmesi (TR Localization) Zorunlu Kapsamı

Bir Dynamics 365 kurulumunun Türkiye'de yasal olarak çalışabilmesi için aşağıdaki 7 bileşen eksiksiz yapılandırılmalıdır (AppSource'taki onaylı TR yerelleştirme paketi + standart konfigürasyon):
1. **Tek Düzen Hesap Planı (TDHP) ve VUK / UFRS Çift Raporlama:** 100-799 hesap planı hiyerarşisi ve paralel yönetim raporlama boyutları (Dimensions).
2. **Çek / Senet Yönetimi:** Portföyde, tahsilde, teminatta, ciroda, karşılıksız ve ödendi durum geçişleri; parçalı tahsilat ve vade farkı hesaplaması.
3. **KDV Tevkifatı ve İstisnalar:** GİB tevkifat oranları (2/10, 4/10, 5/10, 7/10, 9/10), ihraç kayıtlı satışlar (3065/11-1c), KDV1/KDV2 beyanname hazırlık raporları.
4. **Döviz ve Kur Değerleme:** TCMB günlük döviz alış/satış ve efektif kurlarının (Java zamanlanmış servisi ile her gün 15:35'te çekilip D365'e yazılması), dönem sonu kur değerleme ve kur farkı faturası akışı.
5. **e-Defter (Yevmiye & Kebir) ve e-Belge Uyumu:** Yevmiye madde numaralaması, belge tipi/ödeme yöntemi zorunlulukları ve Java entegrasyon katmanı üzerinden GİB'e aktarım.
6. **Ba/Bs ve Mutabakat:** Cari hesap mutabakat mektupları (e-posta/portal üzerinden otomatik onay).
7. **Enflasyon Muhasebesi ve Sabit Kıymet Amortismanı:** VUK uyumlu kıst amortisman ve yeniden değerleme desteği.

### 2.3. 4 Aşamalı Veri Göçü Fabrikası (ETL Pipeline)

Logo, Mikro, Netsis veya Excel'den Dynamics 365'e geçişte en çok zaman kaybedilen yer veri göçüdür. Manuel Excel kopyalaması yerine Java (J3) + D365 Uzmanı ortaklığında şu boru hattı kurulur:

```text
[Eski ERP DB / Excel] ---> [Java ETL Doğrulayıcı] ---> [Staging / Hata Raporu]
  (Logo/Mikro/Netsis)       - VKN/TCKN Algoritma         (Müşteriye Temizlik
                            - IBAN Mod-97 Kontrol         Listesi Gönderilir)
                            - Mükerrer Cari Tespiti
                                      | (Hata = 0)
                                      v
                           [D365 RapidStart / DMF / API]
                            - 1. Ana Veriler (Cari, Stok, BOM)
                            - 2. Açık Bakiyeler & Açılış Mizanı
                            - 3. Açık Siparişler & Çek Portföyü
                                      |
                                      v
                           [Otomatik Mutabakat Raporu]
                            (Eski Sistem Toplam TL == D365 Toplam TL)
```

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

| İş Paketi | Birincil Sorumlu | Destek Roller |
| :--- | :--- | :--- |
| BC vs F&O Seçimi ve Lisans Bütçesi | D365 Uzmanı + MBA | PO |
| TR Golden Config (TDHP, KDV, Boyutlar) | D365 Uzmanı | A1 (Mali Mevzuat) |
| AL/X++ Custom API ve Hafif Uzantılar | D365 Uzmanı | J1 (API Sözleşmesi) |
| TCMB Kur Servisi & ETL Veri Doğrulayıcı | J3 (Veri/API) | J2, D365 |
| Müşteri Veri Temizliği Takibi ve Mizan Kontrol | A1 (Finans) & A2 (Stok) | Müşteri SMMM |
| Son Kullanıcı Eğitim Kılavuzu ve Video | A1, A2 | PO |

### Pratik Şablon: Hızlı Kurulum (BC) Golden Configuration Paketi

Her yeni KOBİ müşterisinde sıfırdan ayar yapmak yerine, ekibinizin git deposunda saklayacağı **TR-BC-Starter** paketi şunları hazır getirir:
- Hazır Tek Düzen Hesap Planı (100-799) ve Defter Kayıt Grupları (Posting Groups).
- Türkiye KDV İş/Ürün Kayıt Grupları (%1, %10, %20, İstisna, Tevkifat).
- Standart Boyutlar (Dimensions): Şube, Departman, Proje, Satış Kanalı (B2B/Pazaryeri/İhracat).
- Standart Onay Akışları (Satın Alma ve Satış Risk Limiti şablonları).
- Hazır Custom API (AL Extension) paketi: Java katmanının ihtiyaç duyduğu `api/kobi/v1/items`, `customers`, `salesOrders`, `inventoryLevels`, `exchangeRates` uç noktaları.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Eski ERP'nin 10 Yıllık Çöp Verisini Taşımak:** Müşteriler genellikle "10 yıllık tüm faturalarımız yeni ERP'ye geçsin" ister. Bu hem göç süresini 3 katına çıkarır hem yeni veritabanını şişirir. Doğru yaklaşım: D365'e yalnızca **aktif ana veriler, açık bakiyeler (açılış mizanı), mevcut stoklar ve açık siparişler** taşınır; 10 yıllık tarihçe salt okunur olarak Java Veri Ambarı / BI katmanına (Ders 4.4) aktarılır.
- **Standart ERP Akışını Bozan Ağır Kodlama (Over-Customization):** Müşterinin "Eski sistemde ekran böyleydi, aynısını yapalım" talebine uyup D365 çekirdek tablolarını değiştirmek yükseltme kâbusu yaratır. Önce iş sürecini standart ERP en iyi pratiğine uyarlayın, farklılık gerekiyorsa Java katmanında çözün.
- **Mali Müşaviri (SMMM) Sürece Geç Dahil Etmek:** Hesap planı ve KDV/tevkifat kurulumu Go-Live'dan 1 hafta önce SMMM'ye gösterilirse mutlaka revizyon çıkar. A1, daha Discovery haftasında SMMM ile mutabakat yapmalıdır.
- **TCMB Kur Güncellemesini Manuel Bırakmak:** Muhasebe personeli bir gün kuru girmeyi unutursa o gün kesilen tüm dövizli faturalar yanlış TL karşılığıyla muhasebeleşir. Java servisiyle tam otomatik TCMB kur entegrasyonu standart olmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] Ekibiniz için tekrar kullanılabilir `TR-BC-Starter` (RapidStart + AL Custom API) şablon paketini oluşturun ve versiyonlayın.
- [ ] Onaylı bir Türkiye yerelleştirme (TR Localization) AppSource iş ortağı ile iş birliği ve lisans modelini netleştirin.
- [ ] VKN, TCKN, IBAN ve mükerrer kayıt kontrolü yapan Java tabanlı ETL Ön-Doğrulama aracını geliştirin.
- [ ] Her gün 15:35'te TCMB XML servisinden kurları çekip D365'e yazan (resmi tatil kontrollü) mikro servisi standart pakete ekleyin.
- [ ] Veri göçünde en az 2 kez "Mock Migration" (Prova Göçü) yapılmasını ve mizan eşitlik tutanağının imzalanmasını zorunlu kural haline getirin.
