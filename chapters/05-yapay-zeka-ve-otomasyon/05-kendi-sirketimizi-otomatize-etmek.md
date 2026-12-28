# Ders 5.5: Önce Kendimizi Otomatize Etmek: 8 Kişilik Ekip İçin AI Destekli Kodlama, Analiz, Teklif ve Operasyon Fabrikası

> **Yönetici Özeti:** 8 kişilik bir teknoloji ve danışmanlık ekibinin 30 kişilik bir ajans kapasitesinde üretim yapabilmesinin tek yolu, müşteriye sattığı yapay zeka ve otomasyon disiplinini önce kendi iç işleyişine uygulamasıdır. Bu ders, ekibimizin satıştan analize, kodlamadan desteğe kadar tüm iç süreçlerini nasıl "AI Destekli Operasyon Fabrikası"na dönüştüreceğini somut araçlar ve iş akışlarıyla ortaya koyar.

## 1. Bağlam ve Fırsat Alanı

Yeni kurulan danışmanlık ve yazılım şirketlerinin en büyük büyüme engeli, faturalandırılamayan (non-billable) iç iş yüküdür. Toplantı notlarını temizlemek, 20 sayfalık teklif dokümanı yazmak, BPMN akışını teknik göreve (Jira/Linear/Azure DevOps) bölmek, standart CRUD servisleri ve birim testleri yazmak, müşteriye haftalık durum raporu hazırlamak — bunların toplamı bir ekibin zamanının %35 ila %45'ini yutar.

8 kişilik ekibimizde her bir kişinin saati son derece değerlidir. Eğer bu görünmez operasyon yükünü yapay zeka ve iç otomasyonlarla %60 oranında azaltabilirsek, yeni personel almadan aynı anda 2 yerine 4 kurumsal projeyi yüksek kaliteyle teslim edebiliriz. Üstelik kendi içimizde çalışan bu sistemler, müşteriye gösterebileceğimiz en güçlü canlı referanstır: *"Biz kendi şirketimizi böyle yönetiyoruz, aynısını sizin için de kurabiliriz."*

## 2. Metodoloji, Mimari ve Uygulama Sistemi

İç otomasyon fabrikamız dört ana hattan oluşur: **Satış ve Teklif Hattı**, **Analiz ve Ürün Hattı**, **Mühendislik ve ERP Üretim Hattı**, **Teslimat ve Destek Hattı**.

### 8 Kişilik Ekibin İç AI ve Otomasyon Yığını

| İş Hattı | Otomatize Edilen Süreç | Kullanılan Araç / Sistem | Haftalık Kazanım |
|---|---|---|---|
| Satış & Teklif | Keşif toplantısı kaydından taslak analiz ve teklif üretimi | Transkripsiyon + Özel Prompt + n8n + Doküman Şablonu | 8 - 12 saat |
| Analiz & PO | İş gereksiniminden User Story, kabul kriteri ve test senaryosu | Kurumsal Prompt Kütüphanesi + Jira/DevOps API | 10 - 15 saat |
| Yazılım & ERP | Boilerplate Java/Spring kodu, AL/X++ taslağı, birim test, kod inceleme | AI Kodlama Ajanları + Kurumsal Kural Dosyaları + CI/CD | 20 - 30 saat |
| Operasyon & Finans | Zaman takibi, haftalık müşteri raporu, fatura hatırlatma | n8n + Zaman Takip API + Teams / E-posta | 5 - 8 saat |

Toplamda 8 kişilik ekip genelinde **haftada 43 ila 65 saat** (yaklaşık 1,5 tam zamanlı kıdemli personel kapasitesi) doğrudan faturalandırılabilir veya ürünleştirme odaklı zamana dönüşür.

### Hat 1: Keşif Toplantısından 30 Dakikada Teklife

1. Müşteri onayıyla çevrimiçi keşif toplantısı kaydedilir ve Türkçe yüksek doğruluklu metne (transkript) çevrilir.
2. n8n akışı transkripti alır ve ekibimizin özel sistem prompt'u ile LLM'e gönderir. Çıktı 4 standart bölümden oluşur: (a) Tespit Edilen Darboğazlar, (b) Mevcut Sistemler ve Entegrasyon Noktaları, (c) Önerilen Faz 1 ve Faz 2 Kapsamı, (d) Eksik Kalan ve Sorulması Gereken Sorular.
3. Analist ve MBA mezunu bu taslağı 15 dakikada gözden geçirir, efor ve fiyat tablosunu ekler; onaylanan taslak otomatik olarak kurumsal PDF teklif şablonuna basılır ve CRM'e (HubSpot/Pipedrive/D365 Sales) kaydedilir.

### Hat 2: AI Destekli Analiz ve Ürün Yönetimi

İş analistleri ve Product Owner, her proje için sıfırdan doküman yazmak yerine **Standart Bilgi Tabanı** kullanır. Müşteriden gelen süreç notları ve ekran görüntüleri verildiğinde AI;

- BPMN 2.0 uyumlu süreç adımlarını (Mermaid diyagram kodu dahil),
- İstisna ve hata senaryolarını (Edge Cases),
- Gherkin formatında (`Given / When / Then`) kabul kriterlerini,
- API kontrat taslaklarını (OpenAPI / Swagger YAML) saniyeler içinde üretir.

### Hat 3: Mühendislik ve ERP Üretim Standardı

3 Bilgisayar Mühendisi ve 1 Dynamics 365 Uzmanı, yapay zekayı rastgele kod tamamlama aracı olarak değil, **mimari kurallara bağlı yardımcı geliştirici** olarak kullanır:

- **Proje Kural Dosyaları:** Her Git deposunda kodlama standartları, Spring Boot katman mimarisi, güvenlik kuralları (KVKK şifreleme, yetki kontrolü) ve hata yönetimi prensiplerini içeren bir bağlam dosyası tutulur. AI kodlama araçları bu kurallara uyarak kod üretir.
- **Otomatik Pull Request İncelemesi:** Her PR açıldığında CI/CD hattındaki AI inceleyici; güvenlik açıklarını (SQL injection, eksik yetki kontrolü, loga hassas veri basma), N+1 sorgu risklerini ve eksik birim testleri otomatik işaretler.
- **İç Modül Kütüphanesi:** Bir müşteride yazılan e-Fatura, banka ekstresi, WhatsApp veya D365 OData konnektörü, müşteri spesifik bilgilerinden arındırılarak şirketin ortak çekirdek (Core) deposuna alınır. İkinci müşteride aynı entegrasyon %80 daha hızlı devreye girer.

### Hat 4: Otomatik Müşteri Raporlama ve Destek

Her Cuma saat 15:00'te çalışan bir n8n akışı, o hafta Jira/Azure DevOps üzerinde tamamlanan işleri, kalan blokajları ve sonraki hafta planını toplar; yönetici dilinde özetleyip Product Owner'ın onayına sunar. Onaylanan rapor her müşteriye otomatik e-posta olarak gider. Bu basit otomasyon, kurumsal müşterilerde olağanüstü bir güven ve profesyonellik algısı yaratır.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Senaryo

| Rol | Kendi İşinde Uygulayacağı İlk 2 Otomasyon |
|---|---|
| MBA Mezunu | Toplantı transkriptinden teklif taslağı üretme + CRM takip hatırlatma botu |
| Product Owner | Analiz dokümanından otomatik backlog/story bölme + Cuma müşteri durum raporu |
| 2 İş / Sistem Analisti | Süreç notundan Mermaid diyagram ve test matrisi üretimi + keşif soru bankası |
| 1 D365 ERP Uzmanı | AL / Power Automate dokümantasyon üretimi + D365 hata logu özetleme ajanı |
| 3 Bilgisayar Mühendisi | AI PR reviewer + Ortak Spring Boot çekirdek şablonu + otomatik test üretimi |

### Hazır Sistem Prompt Şablonu: Keşif Toplantısı Analiz Çıkarıcı

Ekibin tüm keşif toplantılarında kullanabileceği standart prompt yapısı:

> **Rol:** Sen Türkiye'de KOBİ'lere ERP (Dynamics 365), Java mikroservisleri ve yapay zeka otomasyonu kuran kıdemli bir İş Analisti ve Çözüm Mimarısın.
>
> **Görev:** Aşağıdaki toplantı dökümünü analiz et ve sıfır yorum/süsleme ile şu 5 başlıkta yapılandırılmış çıktı üret:
> 1. Müşterinin Ana İş Problemleri (mümkünse toplantıda geçen rakamlarla)
> 2. Mevcut Yazılım ve Veri Kaynakları (ERP, banka, Excel, e-ticaret vb.)
> 3. İlk 30 Günde Hızlı ROI Sağlayacak Faz 1 Önerisi
> 4. Teknik Riskler, KVKK Gereksinimleri ve Varsayımlar
> 5. Bir Sonraki Toplantıda Mutlaka Netleştirilmesi Gereken 5 Kritik Soru
>
> **Kısıt:** Metinde geçmeyen hiçbir rakamı veya teknik özelliği varsayma; belirsiz noktaları "Netleştirilmeli" olarak işaretle.

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Müşteri verisini kişisel/ücretsiz AI hesaplarına yapıştırmak:** Bu hem ciddi bir KVKK ihlali hem de itibar felaketidir. Ekibin tamamı yalnızca veri eğitimi kapalı (Zero Data Retention) kurumsal API veya iş hesaplarını kullanmalıdır.
- **AI çıktısını kontrol etmeden müşteriye göndermek:** AI harika bir ilk taslak (%80) üretir, ancak son %20'lik domain hakimiyeti, fiyatlama inceliği ve hukuki hassasiyet mutlaka insan onayından geçmelidir.
- **Araç çöplüğü oluşturmak:** Her hafta yeni bir AI aracı denemek odak kaybı yaratır. Ekip 3 ayda bir tek bir "İç Araç Değerlendirme" toplantısı yapmalı, geri kalan zamanda standartlaştırılmış 4-5 ana araca derinlemesine hakim olmalıdır.
- **Bilgiyi kişilerin bilgisayarında bırakmak:** İyi çalışan prompt'lar, n8n akışları ve doküman şablonları merkezi şirket wiki'sinde (Notion / Confluence / Git) tutulmalı; bir kişi izne çıktığında fabrika durmamalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] Tüm 8 ekip üyesi için veri gizliliği garantili (eğitim kapalı) kurumsal AI geliştirme ve analiz lisanslarını tanımlayın.
- [ ] Merkezi bir "İç Prompt ve Şablon Kütüphanesi" (Teklif, Analiz, Test, Kod İnceleme, Haftalık Rapor) oluşturun.
- [ ] Keşif toplantısı transkriptinden taslak analiz ve teklif üreten ilk iç n8n akışını bu hafta devreye alın.
- [ ] Git depolarına AI kod inceleme (PR Review) ve kurumsal mimari kural dosyalarını ekleyin.
- [ ] Her ayın son Cuma günü 1 saatlik "İç Verimlilik Retrospektifi" düzenleyip haftalık kazanılan saatleri ölçün.
