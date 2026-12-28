# Ders 3.2: Uçtan Uca Proje Yaşam Döngüsü: Discovery, Blueprint, Sprint, UAT, Go-Live ve Hypercare

> **Yönetici Özeti:** KOBİ dijital dönüşüm projelerinde kârlılığı belirleyen ana unsur kod yazma hızı değil, faz geçişlerindeki (Stage-Gate) kontrol disiplinidir. Discovery'den Hypercare'e kadar 6 fazlı hibrit teslimat modeli (Waterfall kapsam disiplini + Agile sprint icrası), hem sabit bütçeli ERP kurulum riskini hem de özel Java geliştirmelerinin belirsizliğini kontrol altına alır.

## 1. Bağlam ve Kurumsal İhtiyaç

Türkiye'de KOBİ sahipleri ve yöneticileri genellikle "Ne zaman canlıya geçeriz ve toplam maliyet ne olur?" sorusuna proje başında net yanıt ister. Saf Agile yaklaşımla açık uçlu bütçe satmak Türkiye KOBİ pazarında çok zordur; saf Waterfall ile 6 ay müşteriden kopuk geliştirme yapmak ise canlıya geçişte ağır uyumsuzluk yaratır.

Bu çelişkiyi çözmenin yolu **Hibrit Teslimat Yaşam Döngüsüdür (Wagile / Stage-Gate Agile)**. Proje başında Discovery ve Blueprint fazları sabit kapsam ve net mimari sözleşmesi üretir; geliştirme fazı 2 haftalık şeffaf sprintlerle ilerler; UAT, Go-Live ve Hypercare fazları ise finansal kapanış (e-Defter/e-Fatura sürekliliği) ve operasyonel kesintisizlik güvencesiyle yürütülür.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. 6 Fazlı Teslimat Akışı ve Kapı (Stage-Gate) Kriterleri

```text
[Faz 1: Discovery] ---> G1 ---> [Faz 2: Blueprint] ---> G2 ---> [Faz 3: Sprintler]
    (1-2 Hafta)                     (2-3 Hafta)                    (6-12 Hafta)
                                                                        |
                                                                       G3
                                                                        v
[Faz 6: Hypercare] <--- G5 <--- [Faz 5: Go-Live]   <--- G4 <--- [Faz 4: UAT & Göç]
    (2-4 Hafta)                    (Cutover: 3 Gün)                (2-3 Hafta)
```

Her fazın sonunda bir **Kapı (Gate)** vardır. Bir kapının çıkış kriteri (Exit Criteria) ve müşteri imzası (Sign-off) tamamlanmadan sonraki faza geçilmez ve ilgili hakediş faturası kesilir.

| Faz | Süre (Orta KOBİ) | Temel Çıktı (Deliverable) | Kapı (Gate) Çıkış Kriteri |
| :--- | :--- | :--- | :--- |
| 1. Discovery | 1-2 Hafta | Mevcut Durum (As-Is), Veri Envanteri | G1: Kapsam sınırları ve risk kaydı onayı |
| 2. Blueprint | 2-3 Hafta | To-Be BPMN, Mimari Tasarım, FDD/TDD | G2: Müşteri Blueprint imzası + %30 hakediş |
| 3. Sprintler | 6-12 Hafta | D365 Konfigürasyon + Spring Boot API | G3: Tüm kritik hikâyelerin DoD onayı |
| 4. UAT & Göç | 2-3 Hafta | Test Raporu, Prova Veri Göçü (Mock) | G4: 0 Kritik/Yüksek hata + UAT imzası |
| 5. Go-Live | 3-4 Gün | Kesim (Cutover), Canlı Veri, İlk Fatura | G5: İlk e-Fatura/e-İrsaliye ve tahsilat onayı |
| 6. Hypercare | 2-4 Hafta | Günlük Destek, İlk Ay Kapanışı | G6: İlk KDV/e-Defter mutabakatı + SLA devri |

### 2.2. Faz Bazlı Kritik Teknik ve İş Detayları

1. **Faz 1 — Discovery (Keşif):** Müşterinin mevcut ERP'si (Logo, Mikro, Netsis, ETA veya Excel), GİB özel entegratörü, çalıştığı bankalar, kargo firmaları ve pazaryerleri envantere alınır. "Görünmez süreçler" (patronun Excel'deki özel iskonto tablosu, muhasebenin ay sonu manuel virmanları) bu fazda tespit edilir.
2. **Faz 2 — Blueprint (Mavi Kopya):** Fit-Gap (Uyum-Fark) analizi yapılır. Her gereksinim üç kategoriye ayrılır:
   - **Standart D365:** Konfigürasyonla çözülür.
   - **D365 Extension (AL/X++):** Çekirdeği bozmayan küçük alan/kural eklemesi.
   - **Java/Spring Boot Katmanı:** Karmaşık entegrasyon, yüksek trafikli B2B portal, özel fiyatlama veya MES bağlantısı.
   Bu fazın sonunda veritabanı/API sözleşmeleri (OpenAPI/Swagger taslakları) ve ana veri (Master Data: Cari, Stok, BOM, Hesap Planı) temizlik sorumlulukları müşteriye teslim edilir.
3. **Faz 3 — Sprint İcrası:** 2 haftalık sprintler uygulanır. Her sprint sonunda müşteriye çalışan yazılım (Demo) gösterilir. D365 sandbox ortamı ile Spring Boot entegrasyon servisleri daha 2. sprintte birbirine bağlanır; entegrasyon asla son haftaya bırakılmaz.
4. **Faz 4 — UAT ve Prova Veri Göçü (Mock Cutover):** Müşterinin gerçek son kullanıcıları (muhasebe, depo, satış) uçtan uca senaryoları (Sipariş -> Depo Sevk -> e-İrsaliye -> e-Fatura -> Banka Tahsilat -> Muhasebe Fişi) canlıya özdeş verilerle test eder. Gerçek veri göçü en az 2 kez prova edilir ve geçiş süresi (örneğin 6 saat) kronometre ile ölçülür.
5. **Faz 5 — Go-Live (Canlıya Geçiş / Cutover):** Türkiye'de muhasebe ve mali dönem uyumu nedeniyle Go-Live için en ideal tarihler **ay başı (ayın 1'i)** veya **yıl başıdır (1 Ocak)**. Hafta sonu (Cuma 18:00 - Pazar 20:00) kesim penceresi açılır:
   - Eski sistemde belge girişi dondurulur (Freeze).
   - Açık cari bakiyeler, stok miktar/maliyetleri ve açık siparişler D365'e aktarılır.
   - Mizan ve stok değerleme mutabakatı imzalanır.
   - Pazartesi sabahı ilk gerçek e-İrsaliye ve e-Fatura GİB'e başarıyla iletilir.
6. **Faz 6 — Hypercare (Yoğun Bakım):** İlk 2-4 hafta boyunca günlük 15 dakikalık kriz değerlendirme (War Room) toplantısı yapılır. Hypercare, müşterinin yeni sistemde **ilk aylık KDV beyannamesi hazırlığı ve banka/cari mutabakatı** tamamlandığında resmen kapatılır ve destek SLA sözleşmesine devredilir.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

| Faz | Lider (Accountable) | Aktif Uygulayıcılar (Responsible) | Destek / Gözden Geçiren |
| :--- | :--- | :--- | :--- |
| Discovery | PO | A1, A2, MBA (Kapsam/Bütçe) | D365, J1 |
| Blueprint | PO | A1, A2, D365, J1 | J2, J3, MBA |
| Sprint İcrası | PO (Kapsam) / J1 (Teknik) | J1, J2, J3, D365 | A1, A2 (Kabul Testi) |
| UAT & Veri Göçü | PO | A1, A2 (UAT), D365 & J3 (ETL) | J1, J2 |
| Go-Live (Cutover) | PO | D365, J1, J2, J3, A1, A2 | MBA (Üst Yönetim) |
| Hypercare | PO -> Destek Lideri (A1/A2) | A1, A2 (L1), D365 & Java (L2/L3) | MBA (Kapanış & Tahsilat) |

### Pratik Şablon: Go-Live (Cutover) Runbook Kontrol Çizelgesi

```text
CUTOVER RUNBOOK - ÖRNEK HAFTA SONU PLANI
-------------------------------------------------------------------------
Saat        Adım                                 Sorumlu   Doğrulama
-------------------------------------------------------------------------
Cuma 18:00  Eski ERP belge girişi dondurma       Müşteri   Son fatura no kaydı
Cuma 19:00  Cari/Stok/Mizan son dışa aktarım     J3 + A1   Satır sayısı & bakiye
Cuma 22:00  D365 ana veri ve açılış fişi yükleme D365      Mizan eşitlik kontrolü
Cmt  10:00  Stok miktar ve birim maliyet kontrol A2 + Müş. Toplam TL değer onayı
Cmt  14:00  Spring Boot entegrasyon token/prod   J1 + J2   GİB & Banka ping testi
Cmt  18:00  Duman Testi (Smoke Test) 10 senaryo  A1 + A2   Test iptal faturası OK
Paz  12:00  Go / No-Go Karar Toplantısı          PO + MBA  Yazılı onay / Rollback
Pzt  08:30  Canlı Operasyon & War Room Başlangıç Tüm Ekip  İlk 5 gerçek belge OK
```

## 4. Yaygın Hatalar ve Kritik Riskler

- **Müşteri Veri Temizliğini Üstlenmek:** KOBİ'lerin eski sistemlerinde mükerrer cariler, hatalı VKN/TCKN kayıtları ve eksiye düşmüş stoklar bulunur. Ekibiniz bu veriyi manuel temizlemeye kalkarsa 3 hafta kaybeder. Veri temizliği kuralı: Ekibiniz doğrulama şablonu ve otomatik hata raporu verir, veriyi düzeltme sorumluluğu sözleşmeyle müşteriye aittir.
- **Blueprint İmzalanmadan Kodlamaya Başlamak:** "Zaman kazanalım, bir yandan başlayalım" yaklaşımı her zaman yeniden iş (rework) yaratır. G2 imzası olmadan yalnızca standart altyapı (CI/CD, temel repo, D365 sandbox kurulumu) hazırlanmalıdır.
- **Ay Ortasında Go-Live Yapmak:** Ay ortasında ERP değiştirmek, aynı ay içinde iki farklı sistemden e-Defter ve KDV beyannamesi birleştirmek anlamına gelir; mali müşavirle ciddi kriz çıkarır. Zorunlu olmadıkça ayın 1'i hedeflenmelidir.
- **Geri Dönüş (Rollback) Planı Olmaması:** Pazar öğlen 12:00'deki Go/No-Go kararında mizan tutmuyorsa veya GİB entegrasyonu çalışmıyorsa, eski sistemi Pazartesi sabahı açacak geri dönüş planı önceden yazılı olmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm projeler için standart 6 fazlı proje şablonunu (Jira/Azure DevOps epikleri ve Gate kontrol listeleriyle) oluşturun.
- [ ] Sözleşme ödeme takvimini mutlaka Gate imzalarına (G2 Blueprint, G4 UAT, G5 Go-Live) bağlayın.
- [ ] Veri göçü için tekrar kullanılabilir Excel/CSV şablonlarını ve VKN/TCKN/IBAN doğrulayıcı Spring Boot aracını standartlaştırın.
- [ ] Go-Live tarihini müşterinin mali müşaviri (SMMM/YMM) ile en az 6 hafta önceden teyit edin.
- [ ] Hypercare çıkış kriterini netleştirin ("Kritik hata 0, ilk aylık mizan ve KDV raporu mutabık") ve SLA sözleşmesine geçiş tarihini sözleşmeye yazın.
