# Ders 4.5: KOBİ'ler İçin Kurumsal Güvenlik, KVKK Teknik Tedbirleri, Bulut/Hibrit Altyapı ve Felaket Kurtarma (DR)

> **Yönetici Özeti:** Türkiye'de KOBİ'lere yönelik fidye yazılımı (ransomware) saldırıları ve KVKK idari para cezaları artık varoluşsal bir iş riskidir. Güvenlik ve yasal uyum, projenin sonunda eklenen bir yama değil; sıfır güven (Zero Trust) mimarisi, KVKK teknik tedbirleri, doğru bulut/hibrit topoloji ve düzenli test edilen Felaket Kurtarma (DR) planıyla ilk günden sisteme gömülen (Security & Privacy by Design) temel mühendislik standardıdır.

## 1. Bağlam ve Kurumsal İhtiyaç

KOBİ yöneticileri genellikle "Biz küçük şirketiz, kim bizi hackler?" yanılgısına düşer. Oysa siber saldırganlar tam da zayıf korunan, yedekleri aynı ağda tutulan ve duruşa tahammülü olmayan KOBİ'leri (üretim tesisleri, lojistik ve dağıtım şirketleri) hedef alır. Tek bir fidye yazılımı saldırısı, şirketin 1 hafta fatura kesememesine ve geri döndürülemez veri kaybına yol açabilir.

Buna ek olarak **6698 Sayılı KVKK** (Kişisel Verilerin Korunması Kanunu) kapsamında müşteri, bayi yetkilisi, çalışan ve son tüketici (e-Arşiv/pazaryeri alıcısı) verilerinin hukuka uygun işlenmesi, saklanması, şifrelenmesi, erişim loglarının (audit) tutulması ve veri ihlali durumunda 72 saat içinde Kurul'a bildirim yapılabilmesi yasal zorunluluktur. 8 kişilik ekibiniz, her müşteriye kurumsal holding düzeyinde ancak KOBİ bütçesine uygun (Right-Sized) güvenlik ve altyapı standardı sunmalıdır.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. Savunma Derinliği (Defense-in-Depth) ve Bulut/Hibrit Topoloji

```text
[İnternet / Kullanıcılar]
           | HTTPS (TLS 1.3)
           v
+-------------------------------------------------------------+
|  WAF + DDoS Koruma + Rate Limiting (Cloudflare / Azure WAF) |
+------------------------------+------------------------------+
                               |
                               v
+-------------------------------------------------------------+
|  Kimlik & Yetki (Microsoft Entra ID / Keycloak - SSO + MFA) |
+------------------------------+------------------------------+
                               | OAuth2 / OIDC / RBAC
                               v
+-------------------------------------------------------------+
|  ÖZEL AĞ (Private VNet / VPC - Dışarıya Kapalı DB & Kuyruk) |
|  [Spring Boot Servisleri] ---> [PostgreSQL + AES-256 Şifre] |
|  [Key Vault / Secrets]    ---> [Değiştirilemez Audit Log]   |
+------------------------------+------------------------------+
                               | Private Endpoint / VPN
                               v
+-------------------------------------------------------------+
|  [Dynamics 365 Cloud]  <---> [Fabrika Yerel Edge / VPN]     |
|  [Coğrafi Yedek (DR): Değiştirilemez (Immutable) Snapshot]  |
+-------------------------------------------------------------+
```

### 2.2. KVKK Teknik Tedbirler Matrisi (Java + Dynamics 365)

Kişisel Verileri Koruma Kurumu'nun yayınladığı Veri Güvenliği Rehberi uyarınca her projede zorunlu teknik kontroller:

| KVKK Tedbiri | Teknik Uygulama (Spring Boot + D365) | Doğrulama Yöntemi |
| :--- | :--- | :--- |
| Erişim ve Yetki Yönetimi | Microsoft Entra ID (Azure AD) SSO + zorunlu MFA; En Az Yetki (Least Privilege) RBAC | 3 ayda bir yetki gözden geçirme raporu |
| Veri Şifreleme | Aktarımda TLS 1.3; diskte TDE/AES-256; hassas sütunlarda (TCKN, IBAN, maaş) uygulama seviyesi AES-256-GCM | DB dump incelemesinde düz metin 0 |
| İz Kaydı (Audit Logging) | Kim, ne zaman, hangi IP'den hangi kişisel veriyi okudu/değiştirdi/dışa aktardı (Append-only log) | 5651 / KVKK log bütünlük ve zaman damgası |
| Maskeleme & Anonimleştirme | Test/Staging ortamlarına canlı veri asla kopyalanmaz; maskelenmiş/sentetik veri kullanılır; loglarda TCKN/telefon maskelenir | CI/CD ve Staging veri denetimi |
| Saklama ve İmha (md.7) | Yasal süre (VUK/TTK 5-10 yıl) dolan veya rızası çekilen kayıtlar için otomatik anonimleştirme (Spring Batch işi) | Yıllık periyodik imha raporu |
| Veri Sızıntısı Önleme (DLP) | Toplu Excel dışa aktarma (Export) işlemlerinde rol kısıtı, satır limiti ve yönetici bildirimi | Anormal indirme alarmı (SIEM/Grafana) |

### 2.3. Bulut vs Hibrit Altyapı Kararı ve Maliyet Optimizasyonu

Türkiye'de KOBİ'lerde üç temel altyapı senaryosu vardır:
1. **Tam Bulut (Azure + D365 SaaS):** En düşük bakım maliyeti, yüksek erişilebilirlik (%99.9 SLA) ve kolay ölçekleme. KVKK açısından yurt dışı veri aktarımı kuralları (2024 değişikliği ile Standart Sözleşmeler - SCC) mutlaka MBA ve müşteri hukuk müşaviri tarafından imzalanmalıdır.
2. **Türkiye Veri Merkezi + Bulut Hibrit:** Kişisel verilerin ve Java/PostgreSQL uygulamalarının Türkiye'deki Tier-3 veri merkezlerinde (KVKK hassasiyeti yüksek veya kamu/savunma tedarikçisi KOBİ'ler) barındırılması, D365 ile şifreli VPN üzerinden haberleşmesi.
3. **Fabrika Yerel Edge + Bulut:** Üretim tesisinde internet kesintisine karşı yerel mini-sunucuda çalışan Edge Agent (Docker/Spring Boot) ve bulutta merkezi ERP/Portal.

### 2.4. Yüksek Erişilebilirlik (HA) ve Felaket Kurtarma (DR) — 3-2-1-1-0 Kuralı

Fidye yazılımlarına karşı tek gerçek sigorta, saldırganın şifreleyemeyeceği **Değiştirilemez (Immutable) Yedeklerdir**:
- **3 Kopya:** Canlı veri + 2 yedek.
- **2 Farklı Ortam:** Bulut disk snapshot + ayrı nesne depolama (Object Storage / Blob).
- **1 Farklı Coğrafya:** Farklı veri merkezi bölgesinde (Geo-Redundant) yedek.
- **1 Değiştirilemez (Immutable / Air-Gapped):** En az 30 gün boyunca root/admin yetkisiyle bile silinemeyen (WORM - Write Once Read Many) kopya.
- **0 Hata:** Her çeyrekte (3 ayda bir) otomatik geri yükleme provası (DR Drill) yapılarak sıfır hatayla doğrulama.

**Hedef KOBİ DR Metrikleri:**
- **RPO (Kurtarma Noktası Hedefi / Maks. Veri Kaybı):** 15 dakika (PostgreSQL WAL arşivleme + D365 Point-in-Time Restore).
- **RTO (Kurtarma Süresi Hedefi / Maks. Kesinti):** Kritik sistemler için 2 saat, tam sistem için 4 saat.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

| Güvenlik / Altyapı Alanı | Birincil Sorumlu | Destek |
| :--- | :--- | :--- |
| Zero Trust, WAF, Key Vault, AES-256, DR Otomasyon | J1 (Lead / DevSecOps) | J2 |
| API Güvenliği (Rate Limit, OAuth2, Webhook İmza) | J2 (Entegrasyon) | J1 |
| Audit Log, Veri Maskeleme & İmha Batch Servisleri | J3 (Veri/API) | J1 |
| D365 Rol/Yetki Matrisi, Entra ID SSO, MFA | D365 Uzmanı | A1 |
| KVKK Veri Envanteri, Aydınlatma & Açık Rıza Akışları | A1 (Mevzuat/Uyum) | A2 |
| KVKK Standart Sözleşme (SCC), SLA ve Siber Sigorta | MBA + PO | Müşteri Hukuk |

### Pratik Şablon: Çeyreklik Felaket Kurtarma (DR Drill) Tatbikat Raporu

```text
DR TATBİKAT RAPORU - ÇEYREK: 2026-Q2
-------------------------------------------------------------------------
Müşteri / Sistem : ABC Makine A.Ş. - Hibrit ERP & Entegrasyon Hub
Senaryo          : Ana veritabanı ve uygulama düğümü tamamen erişilemez
Başlangıç Saati  : 14:00 (İzole DR Ortamında)
1. Immutable yedekten PostgreSQL PITR geri yükleme : 22 dakika (OK)
2. Terraform / IaC ile Spring Boot servis ayağa k. : 14 dakika (OK)
3. DNS / Load Balancer yönlendirme ve Smoke Test   : 18 dakika (OK)
4. Ölçülen RTO / RPO                               : 54 dk / 4 dk (Hedef: 2s / 15dk)
Sonuç            : BAŞARILI | Sorumlu: J1 | Onay: PO
```

## 4. Yaygın Hatalar ve Kritik Riskler

- **Canlı Veritabanını Test Ortamına Maskelemeden Kopyalamak:** Geliştiricinin bilgisayarında veya test sunucusunda gerçek müşteri TCKN, telefon ve maaş bilgilerinin bulunması ağır bir KVKK ihlalidir. Test ortamları için otomatik veri maskeleme (anonimleştirme) betiği zorunludur.
- **Yedekleri Aynı Hesapta ve Silinebilir Bırakmak:** Fidye yazılımı saldırganları önce yedekleri siler, sonra canlı sunucuyu şifreler. Yedekler mutlaka ayrı bir bulut hesabında (ayrı kimlik bilgileriyle) ve Immutable (WORM) kilidiyle saklanmalıdır.
- **Admin Şifrelerini Ortak Kullanmak:** "destek@sirket.com" veya "sa / admin" hesabını 5 kişinin ortak kullanması durumunda KVKK denetiminde olayın faili tespit edilemez. Her kullanıcı ve her servis (Service Principal) bireysel kimliğe ve MFA'ya sahip olmalıdır.
- **Sızma Testini (Pentest) Atlamak:** Dış dünyaya açılan her B2B portal veya mobil API, canlıya geçişten önce OWASP Top 10 ve API Security Top 10 (özellikle BOLA/IDOR - bir bayinin başka bayinin faturasını görmesi) açısından otomatik (OWASP ZAP) ve manuel güvenlik testinden geçirilmelidir.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm müşteri projelerinde Microsoft Entra ID (veya Keycloak) üzerinden zorunlu MFA ve rol tabanlı erişim (RBAC) standardını uygulayın.
- [ ] Spring Boot uygulamalarında KVKK hassas alan şifreleme (AES-256-GCM), log maskeleme ve değiştirilemez `audit_logs` modülünü çekirdek şablona ekleyin.
- [ ] Bulut/hibrit altyapıyı manuel tıklamalar yerine Kod Olarak Altyapı (Terraform / Bicep) ile versiyonlayın.
- [ ] 3-2-1-1-0 kuralına uygun, değiştirilemez (Immutable) yedekleme politikasını kurun ve 3 ayda bir DR geri yükleme tatbikatı planlayın.
- [ ] Canlıya geçiş (G5) öncesinde OWASP ZAP taraması ve IDOR/yetki aşımı güvenlik testini zorunlu Go-Live kapısı haline getirin.
