# Ders 3.1: 8 Kişilik Ekibin RACI Matrisi: 3 Java Mühendisi, 1 Dynamics 365 Uzmanı, 2 Analist, 1 PO, 1 MBA

> **Yönetici Özeti:** 8 kişilik çekirdek bir dijital dönüşüm ekibi, doğru rol mimarisi ve net hesap verebilirlik olmadan hızla darboğaza girer. Özellikle tekil kaynak olan Microsoft Dynamics 365 ERP Uzmanının korunması, 3 Java/Spring mühendisinin uzmanlık alanlarına bölünmesi ve 2 Analist + 1 PO yapısının ticari disiplinle (MBA) entegre edilmesi, karlı ve ölçeklenebilir teslimatın temelidir.

## 1. Bağlam ve Kurumsal İhtiyaç

Türkiye'deki KOBİ ve orta ölçekli işletmelerde dijital dönüşüm projeleri genellikle iki uçta başarısız olur: Ya yalnızca paket ERP kurulumu yapılıp şirketin özgün rekabet avantajı (fiyatlama motoru, saha operasyonu, pazaryeri/lojistik entegrasyonu) yok edilir ya da her şey özel yazılımla sıfırdan yazılmaya çalışılıp muhasebe, stok değerleme ve mevzuat (GİB e-Defter, e-Fatura, e-İrsaliye) altında ezilinir. 8 kişilik ekibinizin en büyük stratejik avantajı, **Microsoft Dynamics 365 ERP çekirdeği** ile **Java/Spring Boot kurumsal entegrasyon ve özelleştirme gücünü** aynı çatı altında birleştirmesidir.

Ancak 8 kişilik bir yapıda en büyük operasyonel risk **rol bulanıklığı** ve **tekil kaynak (Single Point of Failure - SPOF) tükenmişliğidir**. Ekibinizde 1 adet Dynamics 365 Uzmanı, 1 adet Product Owner (PO) ve 1 adet MBA Mezunu vardır. Eğer Analistler gereksinimi netleştirmeden Dynamics uzmanını doğrudan müşteri toplantılarına sokarsa veya Java mühendisleri PO onayı olmadan müşterinin WhatsApp'tan istediği ek ekranları kodlamaya başlarsa, proje bütçesi erir ve teslimat takvimi çöker. Bu nedenle her teslimat fazı ve kritik karar noktası için tartışmasız bir RACI (Responsible: Yapan, Accountable: Nihai Sorumlu, Consulted: Danışılan, Informed: Bilgilendirilen) disiplini şarttır.

## 2. Mimari / Süreç Çerçevesi ve Uygulama Detayları

### 2.1. 8 Kişilik Ekibin Uzmanlaşma Topolojisi

Aynı unvana sahip ekip üyelerinin (3 Java Mühendisi ve 2 İş/Sistem Analisti) birbirinin işini tekrarlamaması için ikincil odak alanları (T-shaped uzmanlık) tanımlanmalıdır:

```text
                        +-----------------------------+
                        |     1 MBA (Strateji &       |
                        |   Satış, Finans, Teşvik)    |
                        +--------------+--------------+
                                       | Ticari Kapsam & SLA
                        +--------------v--------------+
                        |    1 Product Owner (PO)     |
                        | (Backlog, Kapsam, CR Onay)  |
                        +------+---------------+------+
                               |               |
           +-------------------+               +-------------------+
           | Süreç & UAT                                           |
+----------v----------+                                 +----------v----------+
|   2 İş/Sistem       |                                 |  1 Dynamics 365     |
|   Analisti          |<--- Süreç & Veri Sözleşmesi --->|  ERP Uzmanı (SPOF)  |
| - A1: Finans/Mevz.  |                                 | (BC & F&O Çekirdek) |
| - A2: Operasyon/SCM |                                 +----------+----------+
+----------+----------+                                            |
           | API & Ekran Spesifikasyonu                            | OData / REST
           +-----------------------+-------------------------------+
                                   |
                        +----------v----------+
                        |  3 Java / Spring    |
                        |  Boot Mühendisi     |
                        | - J1: Mimari/DevSec |
                        | - J2: Entegrasyon   |
                        | - J3: API/Veri/UI   |
                        +---------------------+
```

- **Java Mühendisi 1 (J1 - Lead / Mimari ve DevSecOps):** Spring Boot çekirdek mimarisi, güvenlik (OAuth2, JWT, KVKK şifreleme), CI/CD boru hatları, kod inceleme (PR onayı) ve performans optimizasyonu.
- **Java Mühendisi 2 (J2 - Entegrasyon Uzmanı):** GİB e-Fatura/e-İrsaliye özel entegratör bağlantıları, banka/POS web servisleri, kargo, pazaryeri (Trendyol, Hepsiburada, N11) ve mesaj kuyruğu (Kafka/RabbitMQ) akışları.
- **Java Mühendisi 3 (J3 - İş Mantığı ve Portal/Veri):** Müşteri/bayi B2B portalları, saha satış uygulamaları API katmanı, veri göçü (ETL) araçları ve BI/raporlama veri ambarı servisleri.
- **Dynamics 365 Uzmanı (D365):** Business Central (BC) veya Finance & Operations (F&O) kurulumu, Türkiye yerelleştirmesi, AL/X++ uzantıları (extension), temel veri şeması ve standart ERP akışları.
- **Analist 1 (A1 - Finans, Mevzuat ve Uyum):** Muhasebe, cari hesap, çek/senet, e-Defter/e-Fatura kuralları, KVKK veri envanteri ve mali UAT senaryoları.
- **Analist 2 (A2 - Tedarik Zinciri, Üretim ve Satış):** Satın alma, depo (WMS), üretim (BOM/rota), B2B/B2C sipariş akışları, BPMN süreç haritaları ve saha UAT yönetimi.
- **Product Owner (PO):** Ürün yol haritası, müşteri backlog önceliklendirmesi, Change Request (CR) kapsam ve efor onayı, sprint kabulleri ve tekrar kullanılabilir (ürünleştirilebilir) modül kararları.
- **MBA Mezunu (MBA):** Satış öncesi (presales) ROI analizi, sözleşme ve fiyatlama, tahsilat ve nakit akışı, TÜBİTAK/KOSGEB/Ticaret Bakanlığı teşvik kurgusu ve üst yönetim (C-level) ilişkileri.

### 2.2. Tekil Kaynak (D365 Uzmanı) Koruma Protokolü

Tek bir Dynamics 365 uzmanı ile 3 ila 5 eşzamanlı müşteriyi yürütmenin tek yolu, uzmanın zamanını **yalnızca yüksek katma değerli ERP mimarisine** ayırmaktır:
1. Müşteri eğitimleri, temel kullanıcı destek soruları ve veri şablonu (Excel/RapidStart) temizliği **Analistler (A1/A2)** tarafından yürütülür.
2. ERP dışındaki tüm özel raporlar, entegrasyonlar ve portal ekranları **Java ekibi (J1-J3)** tarafından OData/API üzerinden dışarıda geliştirilir; ERP çekirdeği kirletilmez.
3. D365 uzmanının dokümantasyon ve konfigürasyon standartları git deposunda versiyonlanır; J2 (Entegrasyon Mühendisi) ikincil yedek olarak temel D365 API ve konfigürasyon okuma yetkinliği kazanır.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Örnek

Aşağıdaki kurumsal RACI matrisi, her teslimat aktivitesinde tam olarak **tek bir A (Accountable)** kuralını zorunlu kılar.

| Aktivite / Karar Alanı | MBA | PO | Analistler (A1/A2) | D365 Uzmanı | Java Ekibi (J1-J3) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Teklif, Fiyatlama ve Sözleşme | A / R | C | C | C | I |
| Devlet Teşvik ve Hibe Kurgusu | A / R | C | C | I | I |
| Discovery ve BPMN Süreç Analizi | I | A | R | C | C |
| Mimari Karar (ERP içi vs Java) | I | C | C | R (ERP) | A (J1) / R |
| D365 Kurulum ve TR Yerelleştirme | I | I | C | A / R | I |
| Java/Spring Entegrasyon Geliştirme | I | C | C | C | A (J1) / R |
| Backlog Öncelik ve CR Kapsam Onayı | C (Fiyat) | A / R | R (Analiz) | C | C |
| UAT Senaryo ve Müşteri Kabulü | I | A | R | C | C |
| Go-Live Kararı ve Canlıya Geçiş | C | A | R | R | R |
| Hakediş ve Fatura Tahsilatı | A / R | C | I | I | I |

### Pratik Şablon: Karar Yetki Devri (Escalation) Kuralı

Bir müşteri toplantısında sözleşme dışı yeni bir özellik (örneğin "Trendyol iade faturalarının otomatik parçalanması") talep edildiğinde izlenecek standart protokol:
1. **Analist (A1/A2):** Talebi dinler, teknik söz vermez, `CR-YYYY-NNN` kaydı açar ve iş etkisini dokümante eder.
2. **D365 + Java (J1/J2):** En geç 24 saat içinde adam/gün eforunu ve mimari etkisini tahminler.
3. **PO:** Talebin mevcut sprinti bozup bozmadığına ve ürüne genel değer katıp katmadığına karar verir.
4. **MBA:** Sözleşme ek protokolü (TL/EUR bedeli ve yeni teslim tarihi) ile müşteriye sunar; yazılı onay gelmeden tek satır kod yazılmaz.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Birden Fazla "Accountable" Atamak:** Hem PO'nun hem MBA'nın kapsam onayı verdiği projelerde müşteri iki kanalı birbirine karşı kullanır. Kapsamın tek sahibi PO, ticari bedelin tek sahibi MBA'dır.
- **Analistleri "Toplantı Sekreteri" Olarak Kullanmak:** Analistler yalnızca not tutarsa, Java ve D365 geliştiricileri eksik gereksinimle boğuşur. Analistler kabul kriterlerini (Given-When-Then) ve veri sözleşmelerini (JSON/field mapping) yazmakla yükümlüdür.
- **D365 Uzmanını Destek Masasına Dönüştürmek:** Canlıya geçen müşterilerin şifre sıfırlama veya basit fatura iptali soruları D365 uzmanına düşerse yeni proje teslimatı durur. 1. seviye destek (L1) Analist havuzunda karşılanmalıdır.
- **Java Ekibinde Bilgi Adacıkları:** GİB e-Fatura entegrasyonunu sadece J2 biliyorsa ve izinliyse operasyon kilitlenir. Her kritik entegrasyon modülünde zorunlu PR incelemesi (J1 + J3) ile bilgi paylaşımı sağlanmalıdır.

## 5. Aksiyon Kontrol Listesi

- [ ] 8 kişilik ekip için J1/J2/J3 ve A1/A2 ikincil uzmanlık atamalarını yazılı olarak yayınlayın.
- [ ] Yukarıdaki RACI matrisini tüm aktif projelerin başlangıç (Kick-off) sunumuna ve proje yönetim aracına (Jira/Azure DevOps) işleyin.
- [ ] Müşteri iletişim kanallarında "yazılı CR olmadan geliştirme yapılmaz" kuralını tüm ekiple mutabakata bağlayın.
- [ ] D365 uzmanı için haftalık maksimum müşteri toplantısı kotası (örneğin haftada en fazla 6 saat) belirleyin.
- [ ] Her kritik bileşen (D365 konfigürasyonları, GİB/Banka entegrasyonları, DevOps pipeline) için birincil ve ikincil yedek sorumluları atayın.
