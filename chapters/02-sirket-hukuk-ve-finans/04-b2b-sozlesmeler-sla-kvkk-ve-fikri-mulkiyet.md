# Ders 2.4: B2B Yazılım ve ERP Sözleşmeleri: Kapsam Koruma, Fikri Mülkiyet (IP), KVKK Uyumu ve Risk Yönetimi

> **Yönetici Özeti:** Türkiye B2B yazılım ve ERP projelerinde en büyük finansal kayıplar teknik hatalardan değil, zayıf ve muğlak sözleşmelerden kaynaklanır. Sınırsız revizyon talepleri, müşteri kaynaklı gecikmeler, kaynak kodu mülkiyeti tartışmaları ve KVKK ihlalleri 8 kişilik bir ekibi tek bir projede kilitleyebilir. Bu ders, ekibimizi koruyan kurumsal sözleşme mimarisini, değişiklik yönetimini (Change Request), FSEK uyumlu fikri mülkiyet (IP) ayrımını, SLA kurgusunu ve KVKK Veri İşleyen yükümlülüklerini somut maddelerle sunar.

## 1. Bağlam ve Türkiye Pazarı Gerçeği

Türkiye'deki orta ölçekli şirketlerle çalışırken sık karşılaşılan bir gerçek vardır: Satış aşamasında el sıkışılır, dostane bir ortam oluşur ve müşteri "Aramızda basit bir 2 sayfalık sözleşme yapalım, zaten anlaştık" der. Ancak projenin 3. ayında müşteri tarafındaki departman müdürleri başlangıçta konuşulmayan 40 yeni ekran ve rapor talep ettiğinde, sözleşmede net bir kapsam eki (SOW - Statement of Work) yoksa tüm risk yüklenicinin (ekibimizin) sırtına kalır.

Ayrıca kurumsal ERP ve özel yazılım projeleri, doğrudan müşterinin ticari sırlarına, finansal verilerine, müşteri/çalışan kişisel verilerine (KVKK 6698 sayılı Kanun) ve kritik iş sürekliliğine dokunur. Sözleşmede sorumluluk üst sınırı (Liability Cap) belirlenmemişse, olası bir veri kaybı veya üretim duruşu iddiasında 50.000 USD'lik bir proje nedeniyle 500.000 USD'lik tazminat davasıyla karşı karşıya kalmak mümkündür. Profesyonel bir sözleşme, müşteriye güvensizlik değil, **kurumsal olgunluk ve karşılıklı güven** sinyali verir.

## 2. Stratejik Çerçeve ve Uygulanabilir Model

### Kurumsal B2B Sözleşme Seti (4 Temel Belge)

Her Katman 2 ve üzeri projede tek bir karmaşık metin yerine 4 modüler belge kullanılır:

1. **Çerçeve Hizmet Sözleşmesi (MSA - Master Services Agreement):** Hukuki kurallar, ödeme şartları, gizlilik, IP, sorumluluk sınırı, mücbir sebep ve uyuşmazlık çözümü.
2. **İş Tanımı ve Kapsam Eki (SOW - Statement of Work):** Projenin tam kapsamı, kapsam dışı kalemler, fazlar, teslimat kriterleri, kabul (UAT) süresi ve ödeme kilometre taşları.
3. **Hizmet Seviyesi Anlaşması (SLA):** Canlıya geçiş sonrası yanıt/çözüm süreleri, çalışma saatleri ve destek kapsamı.
4. **KVKK Veri İşleme ve Gizlilik Protokolü (DPA & NDA):** 6698 sayılı Kanun kapsamında "Veri Sorumlusu" (müşteri) ile "Veri İşleyen" (ekibimiz) arasındaki teknik ve idari güvenlik sınırları.

### Sözleşmede Mutlaka Bulunması Gereken 7 Koruyucu Madde

| Koruyucu Madde | Ne Korur? | Olmazsa Olmaz Kural |
| :--- | :--- | :--- |
| 1. Kapsam Sınırı ve CR | Sonsuz bedava revizyonu | SOW dışındaki her talep yazılı Change Request ile ek fiyatlanır |
| 2. Müşteri Bağımlılıkları | Müşteri gecikmesini | Müşteri veri/onay geciktirirse takvim otomatik ötelenir; ek bekleme faturalanır |
| 3. Zımni Kabul (UAT) | Sonsuz onay beklemeyi | Teslim edilen faz 10 iş gününde yazılı itiraz gelmezse kabul edilmiş sayılır |
| 4. Fikri Mülkiyet (IP) Ayrımı | Çekirdek kodumuzu | Arka plan IP (hazır kütüphane/framework) bizde kalır; müşteriye süresiz kullanım lisansı verilir |
| 5. Sorumluluk Üst Sınırı | İflas ettiren tazminatı | Toplam tazminat sorumluluğu son 12 ayda tahsil edilen proje bedeliyle sınırlıdır |
| 6. Ödeme Kilometre Taşları | Nakit akışını | Yüzde 30 peşin, yüzde 30 analiz/tasarım, yüzde 30 UAT, yüzde 10 canlıya geçiş (TL ise kur farkı korumalı) |
| 7. Fikri Hak Devri Şartı | Ödenmeyen son faturayı | Müşteriye özel kodun kullanım/mülkiyet hakları tüm bedel tam ödenince geçer |

### Fikri Mülkiyet (IP) Stratejisi (5846 Sayılı FSEK Çerçevesinde)

Türk hukukunda (Fikir ve Sanat Eserleri Kanunu - FSEK) bilgisayar programları eser sayılır ve mali hakların (işleme, çoğaltma, yayma, temsil, umuma iletim) devri ancak **yazılı olarak ve her bir hak tek tek sayılarak** geçerlidir.

Ekibimizin ürünleşme vizyonunu korumak için sözleşmede şu ikili IP ayrımını kesinlikle yapmalıyız:
- **Önceden Var Olan / Çekirdek IP (Background IP):** Java/Spring Boot Integration Hub altyapımız, B2B Portal çekirdeğimiz, ortak güvenlik/loglama kütüphanelerimiz ve genel D365 entegrasyon şablonlarımızın tüm mülkiyeti ekibimizde kalır. Müşteriye bu bileşenler için kendi bünyesinde kullanmak üzere **münhasır olmayan, devredilemez kullanım lisansı** verilir.
- **Müşteriye Özel Geliştirmeler (Foreground IP):** Yalnızca o müşterinin özel iş kuralları için yazılmış spesifik modüllerin kullanım (ve talep edilirse bedeli karşılığında mali) hakları tüm ödemeler tamamlandığında müşteriye devredilir.

### KVKK (6698 Sayılı Kanun) Teknik ve Hukuki Uyum

Müşteri ERP ve veritabanlarına erişen bir ekip olarak hukuken **"Veri İşleyen"** konumundayız. Şu 5 teknik tedbir sözleşme eki (DPA) ile taahhüt edilmeli ve fiilen uygulanmalıdır:
1. Geliştirme ve test ortamlarında (DEV/QA) **gerçek müşteri kişisel verileri kullanılmaz**; anonimleştirilmiş veya maskelenmiş (pseudonymized) veri kullanılır.
2. Canlı sisteme (Production) erişim yalnızca zaman kısıtlı, VPN/Bastion üzerinden, iki faktörlü kimlik doğrulama (2FA) ve loglama (audit trail) ile yapılır.
3. Müşteri verileri ekibin kişisel bilgisayarlarında lokal olarak saklanmaz; proje bitiminde tüm geçici erişim anahtarları iptal edilir ve silme tutanağı imzalanır.
4. Olası bir veri ihlali şüphesinde müşteriye (Veri Sorumlusuna) en geç **24 saat içinde** bildirim yapılır (müşterinin KVKK Kuruluna 72 saatlik bildirim süresine uyması için).
5. Müşterinin verileri yurtdışındaki bulut sunucularında (örneğin Azure Avrupa) barındırılacaksa, KVKK md. 9 (Standart Sözleşme / Yeterlilik Kararı) uyum sorumluluğunun Veri Sorumlusu olarak müşteriye ait olduğu sözleşmede açıkça belirtilir.

### SLA (Hizmet Seviyesi Anlaşması) Katmanları

| Öncelik Seviyesi | Tanım | İlk Yanıt Süresi | Hedef Çözüm / Geçici Çözüm |
| :--- | :--- | :--- | :--- |
| P1 - Kritik | Tüm sistem veya faturalama/sevkiyat durdu | 1 saat (7/24 veya mesai) | 4 saat |
| P2 - Yüksek | Kritik modülde ciddi hata, geçici çözüm var | 4 iş saati | 1 iş günü |
| P3 - Normal | Standart işlev hatası, operasyonu durdurmuyor | 1 iş günü | 3 iş günü |
| P4 - Düşük | Kozmetik düzenleme, küçük iyileştirme talebi | 2 iş günü | Sonraki sprint / planlı bakım |

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

| Rol | Kişi | Sözleşme ve Risk Yönetimindeki Görevi |
| :--- | :--- | :--- |
| MBA Mezunu | 1 | MSA, ödeme şartları, kur koruması, avukat koordinasyonu ve ticari müzakere |
| Product Owner | 1 | SOW kapsam sınırları, kabul kriterleri ve Change Request (CR) yönetimi |
| İş / Sistem Analisti | 2 | Kapsam eki (fonksiyonel liste), UAT test senaryoları ve onay tutanakları |
| Java/Spring Boot Müh. | 3 | Background IP envanteri, KVKK veri maskeleme, loglama ve güvenlik mimarisi |
| Dynamics 365 Uzmanı | 1 | Microsoft lisans sorumluluk sınırı (lisans hatası/kesintisi hariç tutma) |

### Pratik Şablon: Değişiklik Talebi (Change Request - CR) Onay Kutusu

Kapsam dışı bir talep geldiğinde PO, tek sayfalık şu formu müşteriye iletir ve yazılı onay almadan tek satır kod yazılmaz:
- **CR Numarası ve Tarihi:** CR-2026-04
- **Talep Eden ve Özet:** Bayi portalına döviz bazlı vadeli kredi limiti blokajı eklenmesi.
- **SOW Referansı:** SOW Bölüm 4.2 kapsam dışıdır.
- **Efor ve Maliyet Etkisi:** 4 adam/gün Analiz + 8 adam/gün Java/D365 Geliştirme = 7.200 USD + KDV.
- **Takvim Etkisi:** Canlıya geçiş tarihini +7 iş günü öteler.
- **Onay:** Müşteri Proje Sponsoru Adı / İmza / Tarih.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Ücretsiz "Ufak Bir Şey" Eklemek:** Sözleşmesiz yapılan her "ufak ekran" 10 kez tekrarlandığında 2 haftalık ücretsiz efor ve proje zararına dönüşür. Küçük jestler bile "bedelsiz CR" olarak yazılı kaydedilmelidir ki müşteri bunun bir değeri olduğunu görsün.
- **Sabit TL Fiyatla 6 Aylık Sözleşme İmzalamak:** Türkiye enflasyon ortamında 6 ay sabit TL fiyat vermek kâr marjını eritir. Sözleşmeler USD/EUR cinsinden (fatura günündeki TCMB döviz satış kuru üzerinden TL olarak faturalanacak şekilde; 32 sayılı Karar istisnaları dikkate alınarak bilişim/yazılım sözleşmelerinde dövizle fiyatlama serbestisi çerçevesinde) yapılmalıdır.
- **Microsoft / Bulut Kesintilerinin Sorumluluğunu Üstlenmek:** SLA sözleşmesinde Microsoft Azure, Dynamics 365 veya GİB entegratör kaynaklı kesintilerin ekibimizin SLA taahhüdü dışında olduğu açıkça yazılmalıdır.
- **UAT ve Canlıya Geçiş Tutanağı Almadan Fatura Kesmek:** Müşteriyle yazılı "Faz Kabul Tutanağı" imzalanmadan kesilen faturalar, ileride itiraz ve tahsilat gecikmesine yol açar.

## 5. Aksiyon Kontrol Listesi

- [ ] Bilişim hukukunda uzman bir avukata standart 4'lü sözleşme setini (MSA, SOW, SLA, KVKK DPA) hazırlat.
- [ ] Döviz bazlı sözleşme ve faturalaşma maddesinin (Türk Parası Kıymetini Koruma 32 Sayılı Karar — yazılım/bilişim istisnası) hukuki geçerliliğini teyit ettir.
- [ ] Background IP (çekirdek kod) ile Foreground IP (müşteriye özel kod) ayrımını standart MSA'nın değiştirilemez maddesi yap.
- [ ] DEV/QA ortamlarında gerçek veri kullanmama ve 2FA/loglama kurallarını teknik ekip güvenlik standardı olarak zorunlu kıl.
- [ ] Standart "Faz Kabul (UAT) Tutanağı" ve "Change Request (CR)" şablonlarını PO yönetiminde kullanıma al.
