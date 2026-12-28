# Ders 5.3: Hibrit Otomasyon Motoru: n8n, Microsoft Power Automate ve Java Mikroservislerinin Birlikte Kullanımı

> **Yönetici Özeti:** Her otomasyonu Java ile yazmak yavaş ve pahalıdır; her şeyi low-code araçlarla çözmek ise karmaşık iş mantığında kırılganlık ve lisans patlaması yaratır. Bu ders, 8 kişilik ekibin n8n, Microsoft Power Automate ve Spring Boot mikroservislerini "Hibrit Otomasyon Motoru" mimarisinde nasıl konumlandıracağını ve hangi işin hangi katmanda çözülmesi gerektiğini net kurallara bağlar.

## 1. Bağlam ve Fırsat Alanı

KOBİ'lere otomasyon satan ajansların büyük bölümü iki uçtan birinde sıkışır. Ya sadece no-code/low-code araçları kullanan küçük ekiplerdir — karmaşık ERP entegrasyonlarında, yüksek hacimli kuyruklarda ve güvenlik denetimlerinde tıkanırlar — ya da her basit bildirim akışını sıfırdan özel yazılımla yazan geleneksel yazılım evleridir — bu da proje süresini ve maliyetini KOBİ bütçesinin dışına taşırır.

Bizim ekibimizin rekabet avantajı, bu iki dünyayı bilinçli bir mimari standartla birleştirmektir. Microsoft ekosistemi kullanan (Microsoft 365, Teams, SharePoint, Dynamics 365) bir KOBİ'de Power Automate doğal bir uzantı sunar. Maliyet hassasiyeti yüksek, çoklu dış API (pazaryeri, kargo, WhatsApp, e-Fatura, webhook) entegrasyonu gerektiren senaryolarda kendi sunucumuzda (self-hosted) çalışan **n8n** olağanüstü hız ve düşük lisans maliyeti sağlar. Ağır veri işleme, finansal doğrulama, yüksek güvenlik ve yeniden kullanılabilir çekirdek servisler ise **Java/Spring Boot** mikroservislerinde yaşar.

## 2. Metodoloji, Mimari ve Uygulama Sistemi

Ekip içinde "Bunu neyle yapalım?" tartışmasını bitirmek için **3 Katmanlı Karar Matrisi** kullanılır.

### Hangi Araç Ne Zaman Seçilir?

| Kriter | Microsoft Power Automate | Self-Hosted n8n | Java / Spring Boot |
|---|---|---|---|
| En Güçlü Alan | M365, Teams, SharePoint, D365 içi onay | Çoklu dış API, webhook, AI zincirleri | Ağır iş mantığı, finans, yüksek hacim |
| Maliyet Modeli | Kullanıcı/Akış başı Microsoft lisansı | Sabit sunucu maliyeti (sıfır görev ücreti) | Geliştirme eforu + düşük bulut maliyeti |
| Geliştirme Hızı | Çok Hızlı (Saatler - 2 gün) | Çok Hızlı (Saatler - 3 gün) | Orta (1 - 3 hafta) |
| Karmaşık İş Kuralı | Zayıf (Bakımı zorlaşır) | Orta (JS/Python düğümü ile esnek) | Mükemmel (Test edilebilir, tip güvenli) |
| Kurumsal Yönetişim | Yüksek (Entra ID, DLP politikaları) | Orta-Yüksek (Docker, RBAC, Git yedek) | Çok Yüksek (CI/CD, tam izlenebilirlik) |

### Hibrit Mimari Akış Modeli

Gerçek bir kurumsal otomasyonda bu üç bileşen birbirinin rakibi değil, tamamlayıcısıdır:

1. **Yakala (Capture) — n8n veya Power Automate:** Dış dünyadan gelen tetikleyiciyi yakalar (yeni e-posta eki, web formu, WhatsApp mesajı, SharePoint'e yüklenen dosya, zamanlanmış görev).
2. **İşle ve Doğrula (Process & Validate) — Java / Spring Boot:** Ham veriyi alır; şema doğrulaması yapar, ERP kurallarıyla (KDV oranı, risk limiti, stok kontrolü, mükerrer kayıt engeli — idempotency) çapraz kontrol eder, gerekirse Spring AI ile sınıflandırır ve veritabanına denetim kaydı düşer.
3. **Dağıt ve Onaylat (Act & Notify) — Power Automate veya n8n:** Sonucu Microsoft Teams üzerinden ilgili yöneticiye "Onayla / Reddet" (Adaptive Card) olarak gönderir; onay gelince Dynamics 365'e yazar ve müşteriye e-posta/WhatsApp bildirimi çıkar.

### Kırılganlığı Önleyen 5 Mühendislik Kuralı

Low-code araçların "spagetti akışa" dönüşmesini engellemek için tüm projelerde şu standartlar zorunludur:

- **İdempotency (Tekrar Çalıştırma Güvenliği):** Aynı webhook iki kez gelirse aynı sipariş iki kez açılmamalıdır. Her işlem benzersiz bir `correlationId` (örneğin fatura UUID veya mesaj ID) ile Java servisinde kontrol edilir.
- **Merkezi Hata Yakalama (Dead Letter Queue):** n8n veya Power Automate akışı hata verdiğinde sessizce durmamalı; standart bir "Error Workflow" tetiklenerek hem teknik ekibin Slack/Teams kanalına hem de izleme veritabanına alarm düşmelidir.
- **Gizli Bilgi Yönetimi (Secrets):** API anahtarları ve ERP şifreleri akışların içine açık metin yazılmaz; Azure Key Vault veya şifreli ortam değişkenleri üzerinden çekilir.
- **Versiyonlama:** n8n akış JSON'ları her değişiklikte otomatik olarak Git deposuna yedeklenir; Power Automate akışları ise mutlaka "Solution" paketi içinde Dev -> Test -> Prod ortamlarına taşınır.
- **Zaman Aşımı (Timeout) Tasarımı:** 30 saniyeden uzun sürecek OCR veya toplu veri işleme görevleri senkron HTTP çağrısıyla beklenmez; Spring Boot servisi `202 Accepted` döner, iş bitince n8n/Power Automate webhook'unu geri çağırır (Callback Pattern).

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Senaryo

| Rol | Hibrit Motor Sorumluluğu |
|---|---|
| 2 İş / Sistem Analisti | Süreci atomik adımlara bölme, hangi adımın low-code hangi adımın Java olacağını işaretleme |
| 1 D365 ERP Uzmanı | Power Automate Solution tasarımı, Teams Adaptive Card onayları, D365 konnektörleri |
| 3 Bilgisayar Mühendisi | Self-hosted n8n Docker/Kubernetes altyapısı, Spring Boot çekirdek API'leri, hata izleme |
| Product Owner | Yeniden kullanılabilir "Akış Kataloğu" yönetimi, müşteri bazlı lisans optimizasyonu |
| MBA Mezunu | Müşteriye düşük lisans maliyeti avantajını anlatma (n8n ile aylık binlerce USD tasarruf) |

### Pratik Senaryo: Çok Kanallı Satın Alma Onay ve Tedarikçi Bildirim Sistemi

Yıllık 350 milyon TL cirolu bir tekstil firmasında satın alma talepleri e-posta ve Excel ile yürüyor; 100.000 TL üzeri alımlarda genel müdür onayı günlerce bekliyor.

- **Adım 1 (Power Automate):** Departman yöneticisi SharePoint / Power Apps üzerinden satın alma talebi girer.
- **Adım 2 (Spring Boot Mikroservisi):** Talep tutarını, ilgili departmanın yıllık bütçe kalanını (Dynamics 365'ten çekerek) ve tedarikçinin yasaklı/onaylı listesini kontrol eder. Onay matrisini (50.000 TL altı Birim Müdürü, 50.000-150.000 TL Finans Müdürü, üstü Genel Müdür) belirler.
- **Adım 3 (Power Automate + Teams):** İlgili yöneticinin Teams ekranına bütçe özetli "Onayla / Revize İste / Reddet" kartı düşer. 24 saat yanıt gelmezse hatırlatma atar.
- **Adım 4 (n8n):** Onay tamamlandığında Dynamics 365'te Satın Alma Siparişi (PO) açılır, n8n bu siparişin PDF'ini oluşturup tedarikçinin hem e-postasına hem de WhatsApp hattına iletir ve tedarikçinin "Siparişi Gördüm / Termin Tarihi" linkine tıklamasını takip eder.

**Ticari Sonuç:** Tamamen özel yazılımla 10 hafta ve 650.000 TL tutacak bu sistem, hibrit motorla 3 haftada ve 220.000 TL'ye kurulur; ekip %55 üzerinde brüt kâr marjı elde eder.

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Müşteriye pahalı Power Automate Premium lisansları yığmak:** Her kullanıcıya ayrı premium lisans aldırmak projeyi ticari olarak öldürür. Dış API çağrılarını n8n veya merkezi Spring Boot servisi üzerinden geçirerek lisans maliyetini minimumda tutun.
- **n8n üzerinde 60 düğümlük dev akışlar kurmak:** Tek ekrana sığmayan low-code akışlar debug edilemez. Karmaşık döngüleri ve veri dönüşümlerini alt akışlara (Sub-workflows) veya küçük bir Java endpoint'ine bölün.
- **Kişisel hesaplarla bağlantı kurmak:** Bir çalışanın e-posta hesabı ile kurulan Power Automate akışı, o kişi işten ayrıldığında çöker. Tüm bağlantılar mutlaka kurumsal bir servis hesabı (`otomasyon@sirket.com`) veya Service Principal üzerinden açılmalıdır.
- **Yük testi yapmadan canlıya almak:** Ay sonu fatura kesim gününde 2.000 kayıt aynı anda tetiklendiğinde API rate-limit hatası alınabilir. Kuyruk (Queue) ve hız sınırlama (Throttling) ayarları mutlaka yapılmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] Ekibin kendi sunucusunda (veya müşteri on-premise/cloud ortamında) Docker Compose ile standart, yedekli ve SSL korumalı bir **n8n üretim şablonu** hazırlayın.
- [ ] Spring Boot tarafında n8n ve Power Automate ile konuşacak standart Webhook güvenlik şablonunu (HMAC imza doğrulama + idempotency tablosu) geliştirin.
- [ ] D365 uzmanı ile Teams Adaptive Card onay şablonunu yeniden kullanılabilir bir Power Automate Solution paketi haline getirin.
- [ ] Analistler için "Low-Code mu, Java mı?" karar kontrol listesini (1 sayfa) standart analiz dokümanına ekleyin.
- [ ] Tüm canlı otomasyonların çalışma durumunu tek ekranda gösteren basit bir izleme (Health Dashboard) paneli kurun.
