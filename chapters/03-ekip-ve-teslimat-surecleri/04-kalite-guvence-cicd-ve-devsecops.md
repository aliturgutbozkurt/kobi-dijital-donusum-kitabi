# Ders 3.4: Kurumsal Kalite Standartları: CI/CD, Otomatik Test, Kod İnceleme, DevSecOps ve Sıfır Kesinti Yayılımı

> **Yönetici Özeti:** Küçük bir ekipte (3 Java mühendisi + 1 Dynamics 365 uzmanı) kalite güvencesi manuel kontrollere bırakılırsa, 3. müşteriden sonra ekip yeni geliştirme yapamaz hale gelir ve tüm zamanını canlı sistem yangınlarını söndürmeye harcar. Otomatikleştirilmiş CI/CD, katmanlı test piramidi, DevSecOps taramaları ve sıfır kesinti (Zero-Downtime) yayılım stratejisi, 8 kişilik ekibe 30 kişilik kurumsal yazılım fabrikası gücü kazandırır.

## 1. Bağlam ve Kurumsal İhtiyaç

KOBİ projelerinde en sık yapılan hata "Müşteri küçük, hemen sunucuya JAR dosyasını atalım, testleri sonra yazarız" yaklaşımıdır. Ancak bir KOBİ'nin deposunda sevkiyat durduğunda veya ayın son günü e-Fatura gönderilemediğinde yaşanan kriz, büyük bir holdingdeki kriz kadar yakıcıdır. Ayrıca ekibiniz aynı anda birden fazla müşteriye (3-5 aktif proje + bakım müşterileri) hizmet vereceğinden, manuel derleme (build), manuel SQL çalıştırma ve manuel sunucu kopyalama yöntemleri kaçınılmaz olarak insan hatası ve veri kaybı doğurur.

Kurumsal kalite mühendisliği bir lüks değil, **ekibin kapasitesini koruyan en yüksek getirili yatırımdır**. Hem Java/Spring Boot tarafında hem de Dynamics 365 (AL/X++) tarafında tek tuşla, izlenebilir, geri alınabilir (rollback) ve güvenlik taramasından geçmiş yayılım boru hatları (Pipeline) kurulmalıdır.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. Uçtan Uca DevSecOps ve CI/CD Boru Hattı

```text
[Git Push / PR]
       |
       v
+-------------------+     +-------------------+     +--------------------+
| 1. Statik Analiz  | --> | 2. Otomatik Test  | --> | 3. Güvenlik (Sec)  |
| - Checkstyle/Spot |     | - JUnit 5 (Unit)  |     | - OWASP Dep-Check  |
| - SonarQube Gate  |     | - Testcontainers  |     | - Secret Scanning  |
| - AL-Go Analyzer  |     | - Pact Contract   |     | - Trivy Container  |
+-------------------+     +-------------------+     +--------------------+
                                                              |
       +------------------------------------------------------+
       v
+-------------------+     +-------------------+     +--------------------+
| 4. Artifact & DB  | --> | 5. Staging & UAT  | --> | 6. Prod (Zero-DT)  |
| - Docker Image    |     | - Flyway Migrate  |     | - Blue/Green veya  |
| - D365 .app Paket |     | - Smoke Tests     |     |   Rolling Update   |
| - SBOM Üretimi    |     | - PO / Analist OK |     | - Healthcheck & OB |
+-------------------+     +-------------------+     +--------------------+
```

### 2.2. Katmanlı Test Stratejisi (Test Piramidi)

3 Java mühendisinin her satır için %100 yapay kapsama (coverage) kovalaması gerçekçi değildir; bunun yerine **risk odaklı test piramidi** uygulanır:

| Test Katmanı | Araç / Teknoloji | Kapsam ve Hedef | Çalışma Zamanı |
| :--- | :--- | :--- | :--- |
| Birim (Unit) | JUnit 5, Mockito | KDV, tevkifat, iskonto, fiyatlama motoru (%80+ kapsama) | Her commit (< 1 dk) |
| Entegrasyon | Testcontainers (PostgreSQL, RabbitMQ, WireMock) | Repository, Flyway, GİB/Banka/Kargo mock sözleşmeleri | Her PR (2-4 dk) |
| Sözleşme (Contract) | OpenAPI Validator / Spring Cloud Contract | D365 OData ile Java API şema uyumluluğu | Her PR |
| Uçtan Uca (E2E) | Playwright / RestAssured | Kritik 10 iş akışı (Sipariş -> Fatura -> Tahsilat) | Gece (Nightly) & Staging |
| D365 Test | AL Test Runner (BC) / RSAT (F&O) | Kritik ERP uzantıları ve yerelleştirme kuralları | Staging öncesi |

**WireMock ile Türkiye Entegrasyon Testi:** GİB e-Fatura test ortamları veya banka test servisleri sık sık kesintiye uğrar. J2 (Entegrasyon Mühendisi), tüm özel entegratör ve banka yanıtlarını (başarılı zarf, hatalı VKN, zaman aşımı, HTTP 503) WireMock senaryolarına kaydeder. Böylece CI boru hattı dış kurumlara bağımlı olmadan deterministik çalışır.

### 2.3. Kod İnceleme (Code Review) ve Git Stratejisi

- **Trunk-Based Development (veya kısa ömürlü Feature Branch):** Dallar en fazla 2-3 gün yaşar. Uzun yaşayan dallar birleştirme (merge) cehennemi yaratır.
- **Zorunlu PR Kuralı:** `main` ve `release` dallarına doğrudan push yasaktır. Her PR en az 1 kıdemli geliştirici (genellikle J1) tarafından onaylanmalı ve CI kapılarından yeşil geçmelidir.
- **İnceleme Kontrol Listesi:** Güvenlik (SQL injection, IDOR, loglarda TCKN/kart verisi sızıntısı), veritabanı performansı (N+1 sorgu, eksik indeks, pagination zorunluluğu), işlem sınırları (`@Transactional`), idempotency (aynı faturanın veya banka ödemesinin iki kez işlenmemesi).

### 2.4. Sıfır Kesinti Yayılımı (Zero-Downtime Deployment) ve Veritabanı Göçü

Canlı sistemde çalışma saatlerinde bile güvenli güncelleme yapabilmek için **Expand-and-Contract** veritabanı göç deseni (Flyway/Liquibase ile) uygulanır:
1. **Expand (Genişlet):** Yeni sütun nullable olarak eklenir, uygulama hem eski hem yeni sütunu destekler.
2. **Migrate (Taşı):** Arka plan işi ile eski veriler yeni yapıya aktarılır.
3. **Contract (Daralt):** Yeni sürüm tüm düğümlerde (Blue/Green veya Kubernetes Rolling Update + Spring Boot Graceful Shutdown) aktif olduktan sonra bir sonraki sürümde eski sütun kaldırılır.
4. **D365 Tarafı:** Business Central için **AL-Go for GitHub** veya Azure DevOps pipeline kullanılır; `.app` paketleri önce Sandbox'a, otomatik test sonrası bakım penceresinde Production'a yüklenir.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

| Sorumluluk Alanı | Birincil Sorumlu | İkincil / Destek |
| :--- | :--- | :--- |
| CI/CD Pipeline, SonarQube, Docker/K8s, DevSecOps | J1 (Lead) | J2 |
| WireMock Entegrasyon Testleri ve İdempotency | J2 | J1 |
| Flyway DB Göçleri ve Performans/Pagination Testi | J3 | J1 |
| D365 AL-Go / Azure DevOps Paketleme ve Sandbox | D365 Uzmanı | J1 |
| UAT Test Senaryoları ve Staging Kabul Onayı | A1, A2 | PO |
| Canlıya Geçiş (Release) Zamanlama ve Müşteri Duyurusu | PO | MBA (Kritik SLA) |

### Pratik Şablon: Definition of Done (DoD) — Kurumsal Kalite Kapısı

Bir geliştirme görevinin "Tamamlandı" sayılabilmesi için aşağıdaki tüm maddeler sağlanmalıdır:
1. Kod incelemesi (PR) en az 1 ekip üyesi tarafından onaylandı.
2. SonarQube kalite kapısı geçti (0 Yeni Kritik/Yüksek Güvenlik Açığı, 0 Blocker Bug).
3. OWASP Dependency-Check / Trivy taramasında kritik CVE bulunmadı; loglarda KVKK kapsamındaki kişisel veriler maskelendi.
4. Birim ve Testcontainers entegrasyon testleri yazıldı ve CI'da geçti.
5. Veritabanı değişikliği Flyway betiği olarak eklendi ve geri alma (rollback) notu yazıldı.
6. API sözleşmesi (OpenAPI/Swagger) güncellendi; Staging ortamında A1 veya A2 tarafından kabul edildi.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Loglarda Hassas Veri Sızdırmak:** Hata ayıklamak için tüm HTTP gövdesini loglamak; müşterilerin TCKN, VKN, IBAN, kredi kartı veya KVKK kapsamındaki verilerini düz metin olarak log sunucusuna yazar. Log maskeleme (Logback/SLF4J masking pattern) ilk günden zorunlu olmalıdır.
- **İdempotency Eksikliği:** KOBİ entegrasyonlarında ağ kopmaları sıktır. Bir banka tahsilatı veya e-Fatura isteği zaman aşımına uğrayıp yeniden denendiğinde (retry), `idempotency_key` kontrolü yoksa çift muhasebe kaydı veya mükerrer fatura oluşur.
- **Bağımlılık ve Sır (Secret) Yönetimi Zafiyeti:** GİB özel entegratör şifreleri veya D365 OAuth2 Client Secret değerleri asla `application.yml` içinde Git'e konmaz; HashiCorp Vault, Azure Key Vault veya Kubernetes Secrets üzerinden enjekte edilir.
- **D365 ve Java Sürüm Uyumsuzluğu:** Microsoft Dynamics 365 yılda iki kez (Wave 1 ve Wave 2) zorunlu güncelleme yayınlar. D365 Sandbox ortamında yeni Wave önizlemesi açıldığı anda Java entegrasyon kontrat testleri çalıştırılmazsa, canlı güncelleme günü OData entegrasyonları kırılabilir.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm Java projeleri için ortak bir Spring Boot kurumsal başlangıç şablonu (Starter Template: Security, Flyway, Log Masking, Actuator, OpenAPI, CI YAML) oluşturun.
- [ ] GitHub Actions / GitLab CI / Azure DevOps üzerinde SonarQube + OWASP/Trivy + Gitleaks güvenlik taramalarını zorunlu kapı haline getirin.
- [ ] GİB, banka ve pazaryeri entegrasyonları için WireMock test paketini standartlaştırın.
- [ ] Dynamics 365 Business Central projelerinde AL-Go veya Azure DevOps otomatik derleme/test hattını devreye alın.
- [ ] Tüm canlı servislerde Spring Boot Graceful Shutdown, `/actuator/health/readiness` ve otomatik Prometheus/Grafana alarm eşiklerini yapılandırın.
