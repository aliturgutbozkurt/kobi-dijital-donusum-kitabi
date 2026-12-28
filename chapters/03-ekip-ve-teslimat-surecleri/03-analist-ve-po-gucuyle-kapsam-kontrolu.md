# Ders 3.3: 2 Analist + 1 PO Süper Gücü: Scope Creep'i Önleme, BPMN Süreç Haritalama ve Değişiklik Yönetimi (CR)

> **Yönetici Özeti:** Bir yazılım ve ERP dönüşüm projesinde kâr marjını eriten en sinsi düşman, kayıt dışı büyüyen kapsam kaymasıdır (Scope Creep). 8 kişilik ekibinizin 3 üyesinin (2 İş/Sistem Analisti + 1 Product Owner) analiz ve ürün yönetimine ayrılmış olması nadir bir rekabet avantajıdır; bu yapı BPMN süreç haritalama, net kabul kriterleri ve disiplinli Değişiklik Yönetimi (Change Request - CR) ile projeleri koruyan zırha dönüşür.

## 1. Bağlam ve Kurumsal İhtiyaç

Türkiye KOBİ kültüründe sözlü iletişim çok yaygındır. Proje ilerlerken satış müdürü "Şuraya bir de plasiyer prim raporu ekleyelim, 10 dakikalık iş" der; finans müdürü "Çek bordrosunda bir kolon daha olsun" der; depo sorumlusu el terminalinde farklı bir barkod akışı ister. Teknik ekipler (Java ve D365 geliştiricileri) doğrudan müşteriyle muhatap olduğunda, iyi niyetle "hallederiz" diyerek bu küçük istekleri yapar. Sonuç: Yüzlerce küçük "10 dakikalık iş" birikir, proje 2 ay gecikir, ekip hafta sonu mesai yapar ve şirket projeden zarar eder.

2 Analist + 1 PO yapısı, teknik ekibi (3 Java + 1 D365) bu gürültüden tamamen yalıtır. Analistler iş süreçlerini mühendislik kesinliğinde modeller; PO ise her talebi "Sözleşme Kapsamı vs Değişiklik Talebi (CR) vs Ürün Yol Haritası" süzgecinden geçirerek hem kârlılığı hem de müşteri memnuniyetini aynı anda korur.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. BPMN 2.0 ile Süreç Haritalama ve Sistem Sınırı Çizme

Sözlü tarifler her zaman farklı yorumlanır. Analistler (A1 ve A2) her ana süreci BPMN 2.0 mantığıyla **Yüzme Kulvarları (Swimlanes)** kullanarak çizer. Bu diyagram, hangi adımın **Müşteri Personeli**, hangi adımın **Dynamics 365 ERP**, hangi adımın **Java/Spring Boot Katmanı** tarafından yürütüleceğini tartışmasız hale getirir.

```text
[Müşteri Satış]  Sipariş Gir (B2B Portal)
                         |
                         v
[Java / Spring]   Stok & Risk Limiti Kontrol ---> [Limit Aşıldı?] --Evet--> [Finans Onay Akışı]
                         | (Hayır)                                                 | (Onay)
                         v                                                         v
[Dynamics 365 ]   Satış Siparişi Oluştur ---> Depo Sevk Emri ---> e-İrsaliye / e-Fatura Taslak
                         |
                         v
[Java / Spring]   GİB Entegratör Gönderim ---> Kargo Barkod API ---> Müşteriye SMS/E-posta
```

Bu basit akışta bile kapsam sınırı nettir: "Finans Onay Akışı"nın mobil bildirimle mi yoksa e-posta ile mi yapılacağı, risk limitine müşteri çeklerinin dahil edilip edilmeyeceği tasarım aşamasında (Blueprint) yazılı hale getirilir.

### 2.2. Gereksinim Kalite Standardı: Definition of Ready (DoR)

Geliştirme ekibine (Java veya D365) eksik bir iş kaydı (Ticket) asla atanmaz. Bir işin sprinte girebilmesi için **DoR** şartlarını sağlaması gerekir:
1. **İş Kuralı Netliği:** Tüm istisnalar (iptal, iade, KDV tevkifatı, kısmi sevkiyat) yazılıdır.
2. **Kabul Kriterleri (BDD / Given-When-Then):** Test edilebilir net senaryolar yazılmıştır.
3. **Veri Sözleşmesi (Field Mapping):** Kaynak alan, hedef alan, veri tipi, zorunluluk ve doğrulama kuralı tabloya dökülmüştür.
4. **Bağımlılık Kontrolü:** Gerekli dış API anahtarı (GİB, banka, kargo) veya D365 alanı hazırdır.

### 2.3. Değişiklik Yönetimi (Change Request - CR) Akışı

Kapsam dışı bir talep geldiğinde "Hayır, sözleşmede yok" demek yerine yapıcı ve profesyonel **CR mekanizması** işletilir:

| Adım | Sorumlu | Süre SLA | Eylem |
| :--- | :--- | :--- | :--- |
| 1. Kayıt | A1 / A2 | Aynı gün | Talep CR şablonuna alınır, mevcut Blueprint referansı eklenir |
| 2. Etki Analizi | D365 / J1 | 24-48 saat | Teknik efor (adam/gün), mimari risk ve takvim etkisi hesaplanır |
| 3. Değerlendirme | PO | 24 saat | Üç karar: (a) Ücretli CR, (b) Kapsam takası (Swap), (c) Faz 2'ye ertele |
| 4. Fiyatlama | MBA | 24 saat | Adam/gün bedeli (ör. 600-900 EUR/gün) ve yeni teslim tarihi teklif edilir |
| 5. Onay & İcra | Müşteri + PO | Onay sonrası | Yazılı onay sonrası sprint backlog'a alınır |

**Kapsam Takası (Scope Swap) Tekniği:** KOBİ müşterileri ek fatura ödemeye dirençli olabilir. PO, yeni gelen 3 adam/günlük talebi karşılarken henüz başlanmamış ve önceliği düşük 3 adam/günlük başka bir raporu Faz 2'ye erteleyerek "ek maliyetsiz takas" önerebilir. Bu yaklaşım bütçeyi ve takvimi bozmadan müşteride yüksek güven oluşturur.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

### Pratik Şablon: Değişiklik Talebi (CR) ve Etki Analizi Formu

```text
DEĞİŞİKLİK TALEBİ (CR) FORMU
-------------------------------------------------------------------------
CR No          : CR-2026-014
Proje / Müşteri: ABC Makine A.Ş. - Hibrit ERP Dönüşümü
Talep Eden     : Ahmet Yılmaz (Finans Müdürü)  | Tarih: 14.05.2026
İlgili Modül   : Java Entegrasyon (Banka/Tahsilat) + D365 Finans

1. TALEP ÖZETİ:
   Sözleşmede 2 banka (Garanti, İş Bankası) otomatik ekstre entegrasyonu
   yer almaktadır. Müşteri ek olarak VakıfBank MT940/API entegrasyonu ve
   POS komisyon ayrıştırma kuralı talep etmektedir.

2. TEKNİK ETKİ VE EFOR ANALİZİ (J2 + D365):
   - VakıfBank API adaptörü (Spring Boot)    : 2.5 adam/gün (J2)
   - D365 POS komisyon hesap eşleştirmesi    : 1.0 adam/gün (D365)
   - UAT ve mutabakat testi                  : 1.0 adam/gün (A1)
   - Toplam Efor                             : 4.5 adam/gün

3. TAKVİM VE BÜTÇE ETKİSİ (PO + MBA):
   - Go-Live Etkisi : Mevcut sprinti etkilemez, Faz 1.1 (Go-Live +1 hafta)
   - Ticari Bedel   : 4.5 x 750 EUR = 3.375 EUR + KDV
   - Alternatif     : B2B Portal Excel toplu sipariş modülü Faz 2'ye
                      alınırsa ek ücret 0 EUR (Kapsam Takası).

4. ONAY: [ ] Ücretli CR Onayı  [ ] Kapsam Takası  [ ] Faz 2'ye Ertele
   Müşteri Yetkilisi İmza: _______________   Tarih: ___/___/2026
```

### Pratik Şablon: BDD Kabul Kriteri Örneği (A1 Tarafından Yazılır)

- **Hikâye:** `FIN-108` — KDV Tevkifatlı Satış Faturasının GİB'e Gönderimi
- **Koşul (Given):** Müşteri kartında `e-Fatura Mükellefi = Evet` ve ürün kartında `Tevkifat Kodu = 601 (4/10)` tanımlıdır.
- **Eylem (When):** D365 üzerinden satış faturası onaylanıp Java e-Fatura servisine iletildiğinde.
- **Sonuç (Then):** UBL-TR XML çıktısında `WithholdingTaxTotal` düğümü 4/10 oranıyla oluşmalı, genel toplam tevkifat düşülerek hesaplanmalı ve GİB zarf ID'si 5 saniye içinde D365 fatura kaydına geri yazılmalıdır.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Teknik Ekibin Doğrudan Müşteriden İş Alması:** Geliştirici müşterinin aramasıyla doğrudan iş yaparsa PO kör kalır, sprint hızı (velocity) bozulur. Kural: Teknik ekip müşteriden gelen her yeni talebi nazikçe PO/Analist kanalına yönlendirir.
- **Belirsiz Kabul Kriterleri ("Hızlı Çalışsın", "Kullanıcı Dostu Olsun"):** Ölçülemeyen kriterler UAT'de sonsuz revizyona yol açar. Her kriter sayısal veya ikili (Geçti/Kaldı) olmalıdır ("Rapor 50.000 satırda 3 saniyenin altında açılır").
- **Ürünleştirme Fırsatını Kaçırmak:** Bir müşterinin CR olarak ödediği modül (örneğin VakıfBank adaptörü veya kargo takip ekranı), eğer PO tarafından jenerik (tenant-aware) tasarlatılırsa sonraki 10 müşteriye hazır ürün olarak satılabilir. Müşteriye özel hard-coded kod yazmak en büyük stratejik kayıptır.
- **Analistlerin Sadece Başta Çalışıp Sonra Boşa Çıkması:** Sprintler sırasında Analistler (A1/A2) boş durmaz; bir sonraki sprintin DoR hazırlığını yapar, mevcut sprintin testlerini (QA/UAT) yürütür ve son kullanıcı eğitim videolarını/kılavuzlarını hazırlar.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm projeler için standart BPMN 2.0 çizim aracı (Camunda Modeler, Draw.io veya Miro) ve yüzme kulvarı şablonu belirleyin.
- [ ] Jira/Azure DevOps üzerinde zorunlu alanları (Kabul Kriterleri, Veri Mapping, Etkilenen Sistem) içeren DoR kontrol listesi tanımlayın.
- [ ] Sözleşmelere standart "Değişiklik Yönetimi (CR) ve Adam/Gün Birim Fiyat" maddesi ekleyin.
- [ ] Her hafta Cuma günü 30 dakikalık "PO + Analistler + MBA Kapsam ve CR Değerlendirme" toplantısı sabitleyin.
- [ ] CR olarak geliştirilen tüm Java modüllerini çok kiracılı (multi-tenant) veya konfigüre edilebilir paket kütüphane olarak ürün kataloğuna ekleyin.
