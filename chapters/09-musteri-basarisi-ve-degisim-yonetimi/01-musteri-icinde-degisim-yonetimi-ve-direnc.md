# Ders 9.1: Projelerin %70'inin Batma Sebebi: Çalışan Direncini Yönetme ve Kullanım Adaptasyonu (Adoption)

> **Yönetici Özeti:** Kurumsal dijital dönüşüm projelerinin yaklaşık %70'i yazılım hatasından değil, çalışanların yeni sistemi benimsememesinden (adoption eksikliği) başarısız olur. Türkiye'deki KOBİ'lerde yıllarca Excel, WhatsApp ve sözlü talimatla iş yapmış personel, ERP ve otomasyon sistemlerini bir "denetim ve işten çıkarma aracı" olarak algılar. Bu ders, 8 kişilik teknik ve iş ekibinin, kod yazmaya başlamadan önce müşteri organizasyonundaki psikolojik ve operasyonel direnci nasıl haritalayacağını, ADKAR tabanlı dönüşüm oyun kitabını nasıl işleteceğini ve canlıya geçiş sonrası gerçek kullanım oranını %85'in üzerine nasıl taşıyacağını ortaya koyar.

## 1. Bağlam ve Stratejik Önem

Türkiye'de orta ölçekli bir üretim, dağıtım veya hizmet şirketine Microsoft Dynamics 365 ve özel Java/Spring Boot entegrasyonları kurduğunuzda, teknik teslimat işin yalnızca %40'ıdır. Kalan %60, depodaki forklift operatörünün el terminalini okutması, muhasebe uzmanının faturayı eski alışkanlıkla Excel'e değil ERP'ye işlemesi ve satış temsilcisinin CRM'e düzenli veri girmesiyle ilgilidir.

KOBİ'lerde direnç nadiren açık bir isyan şeklinde ortaya çıkar. Çoğunlukla "pasif sabotaj" biçimindedir: sisteme eksik veri girmek, eski Excel dosyasını paralel olarak gizlice tutmaya devam etmek, toplantılarda "sistem yavaş çalışıyor" bahanesiyle eski düzene dönmek veya kritik raporları yöneticinin önüne yine manuel tablolarla koymak. Eğer 8 kişilik ekibimiz bu direnci öngörüp yönetmezse, teknik olarak kusursuz bir mimari kursak bile 6 ay içinde müşteri patronu şu cümleyi kurar: "Bu kadar para verdik ama kimse kullanmıyor." Bu durum yalnızca proje iptaline değil, sonraki fazların (upsell) ve referans zincirinin tamamen kopmasına yol açar.

## 2. Çerçeve, Playbook ve Uygulama Adımları

Çalışan direncini kırmak için soyut motivasyon konuşmaları işe yaramaz. Prosci'nin ADKAR (Awareness, Desire, Knowledge, Ability, Reinforcement) modelini Türkiye KOBİ kültürüne uyarlayarak 4 aşamalı bir Adaptasyon Oyun Kitabı (Adoption Playbook) uygularız.

### Aşama 1: Paydaş ve Direnç Haritalaması (Keşif Haftası)

Analiz aşamasında yalnızca süreç akışlarını değil, kurum içi güç merkezlerini de haritalarız. Her KOBİ'de resmi unvanı düşük olsa da fiili gücü çok yüksek olan "gizli kanaat önderleri" (örneğin 15 yıllık depo sorumlusu veya kıdemli ön muhasebe şefi) vardır. Bu kişileri 4 kadranda sınıflandırırız:

| Profil Tipi | Tipik Davranış | Risk Seviyesi | Müdahale Stratejisi |
| :--- | :--- | :--- | :--- |
| Şampiyonlar | Yeni aracı hevesle dener | Düşük | Erken erişim ve liderlik rolü ver |
| Şüpheciler | "Eskisi daha hızlıydı" der | Orta | Hızlı kazanım (quick win) göster |
| Gizli Sabotajcılar | Toplantıda onaylar, sahada uymaz | Yüksek | Sponsor desteği ve sistem zorunluluğu |
| Kayıtsızlar | Sadece söyleneni yapar | Orta | Basit kontrol listesi ve mikro eğitim |

### Aşama 2: "Benim İçin Ne Var?" (WIIFM) Mesajlaşması

Patron "kârlılık ve şeffaflık" ister; ancak operasyon çalışanı bu kavramlarla motive olmaz. Çalışana kendi dilinden somut fayda sunulmalıdır:
- **Muhasebe ekibine:** Ay sonu 3 gece mesaiye bırakan mutabakatın 15 dakikaya düşeceği gösterilir.
- **Depo ekibine:** Yanlış sevkiyat yüzünden yenilen azarların ve sayım farkı stresinin barkod doğrulama ile biteceği anlatılır.
- **Satış ekibine:** Teklif hazırlamak için 2 saat fiyat listesi aramak yerine 3 dakikada PDF teklif oluşturacakları kanıtlanır.

### Aşama 3: Paralel Çalışma Tuzağını Kesmek (Cutover Disiplini)

KOBİ yöneticileri risk almamak için "Bir süre hem eski Excel hem yeni ERP birlikte yürüsün" der. Bu, adaptasyonu öldüren en büyük hatadır; çünkü çalışan her zaman bildiği araca döner ve çift veri girişi yüzünden yeni sistemden nefret eder. Paralel çalışma süresi kritik finansal modüller dışında en fazla 10 iş günü ile sınırlandırılmalı, belirlenen tarihte eski tablolar ve manuel onay kanalları (örneğin WhatsApp'tan sipariş alma) yönetici imzalı bir iç genelge ile kapatılmalıdır.

### Aşama 4: Kullanım Metrikleri ile Objektif Takip

Adaptasyon hisle değil veriyle ölçülür. Java/Spring Boot tarafında kurduğumuz hafif telemetri (audit log ve kullanım istatistikleri) ile canlıya geçişten sonraki 30 gün boyunca şu 4 metrik haftalık izlenir:
1. **Aktif Kullanıcı Oranı (DAU/MAU):** Lisanslı kullanıcıların kaçı haftada en az 4 gün sisteme giriyor? (Hedef: %85+)
2. **Süreç Tamamlama Hızı:** Bir siparişin sisteme girilip onaylanma süresi eski yöntemden kısa mı?
3. **Veri Kalitesi Skoru:** Zorunlu olmayan ama kritik alanların (örneğin müşteri segmenti, iptal nedeni) doluluk oranı nedir? (Hedef: %90+)
4. **Destek Bileti Trendi:** İlk 2 haftadaki yüksek soru sayısı 4. haftada %60 azaldı mı?

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

Değişim yönetimi yalnızca MBA mezununun veya analistin işi değildir; yazılım mimarisinden ekran tasarımına kadar tüm ekibin sorumluluğudur.

| Ekip Rolü | Değişim Yönetimindeki Sorumluluğu | Somut Çıktı |
| :--- | :--- | :--- |
| MBA Mezunu | Patron ve C-level sponsorluğu yönetir | Üst yönetim iç iletişim metni |
| Product Owner | İlk sürümde hızlı kazanım özelliklerini önceliklendirir | İlk 30 gün adaptasyon hedefleri |
| 2 İş / Sistem Analisti | Direnç haritasını çıkarır, saha görüşmeleri yapar | Paydaş Etki ve Direnç Matrisi |
| D365 ERP Uzmanı | Standart karmaşık ekranları sadeleştirir | Rol bazlı sadeleştirilmiş arayüzler |
| 3 Java Mühendisi | Kullanım telemetrisi ve otomatik uyarılar yazar | Haftalık Adaptasyon Panosu (Dashboard) |

### Pratik Şablon: Üst Yönetim Sponsorluk Mesajı (Canlıya Geçişten 2 Hafta Önce)

Aşağıdaki metin müşteri patronu veya genel müdürü adına şirket içi e-posta ve duyuru panosunda paylaşılır:

> **Konu:** İşimizi Kolaylaştıran Yeni Dönem Başlıyor — [Sistem Adı] Geçiş Planı
>
> Değerli Ekip Arkadaşlarım,
>
> Son yıllarda şirketimiz hızla büyüdü; ancak kullandığımız manuel tablolar ve dağınık iletişim kanalları hepimizin üzerinde gereksiz iş yükü ve hata stresi oluşturmaya başladı. [Tarih] itibarıyla [Sistem Adı] altyapısına geçiyoruz.
>
> Bu değişimin amacı kimsenin işini zorlaştırmak değil; tekrarlı veri girişini, gece mesailerini ve yanlış bilgi kaynaklı anlaşmazlıkları ortadan kaldırmaktır. Geçiş sürecinde her departmandan belirlenen Süper Kullanıcılarımız ve proje ekibimiz yanınızda olacak. [Kesim Tarihi] itibarıyla sipariş, stok ve onay süreçleri yalnızca yeni sistem üzerinden yürütülecektir. İlk iki haftada yaşanabilecek her türlü aksaklığı çekinmeden destek kanalımıza iletmenizi rica ediyorum. Birlikte daha düzenli ve huzurlu bir çalışma ortamı kuruyoruz.

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **Hata 1: Ekranı teknik mantıkla tasarlamak.** Mühendisler veritabanı tablolarını birebir ekrana yansıtır. Kullanıcı tek işlem için 40 alan doldurmak zorunda kalınca sistemi terk eder. *Çözüm:* Rol bazlı ekran sadeleştirmesi yapın; ilk fazda kullanıcının önüne yalnızca zorunlu 6-8 alanı getirin.
- **Hata 2: Direnci yalnızca "eğitim eksikliği" sanmak.** Bir çalışan sistemi kullanmayı bilmediği için değil, sisteme geçince kurum içindeki bilgi tekelini kaybedeceği için direnir. *Çözüm:* Bilgi tekelini elinde tutan kıdemli çalışanı projenin "Süper Kullanıcısı" ve onay mercii yaparak yeni düzende statü kazanmasını sağlayın.
- **Hata 3: Yöneticiyi sürecin dışında bırakmak.** Patron kendisi hâlâ WhatsApp'tan "Bana şu raporu Excel'de at" diyorsa sistem ertesi gün ölür. *Çözüm:* Proje sözleşmesine "Yönetici Raporları Yalnızca Sistemden Sunulur" ilkesini koyun ve patronun telefonuna ilk gün canlı mobil özet ekranı kurun.
- **Hata 4: İlk ay sessiz kalmak.** Canlıya geçip fatura kestikten sonra ortadan kaybolmak, biriken küçük pürüzlerin çığ gibi büyümesine yol açar. *Çözüm:* İlk 30 gün boyunca haftalık 20 dakikalık "Adaptasyon Nabız Toplantısı" yapın.

## 5. Aksiyon Kontrol Listesi

- [ ] Keşif haftasında her departmandan gizli kanaat önderlerini belirle ve Paydaş Direnç Matrisini doldur.
- [ ] Her kullanıcı grubu (depo, muhasebe, satış, üretim) için tek cümlelik somut "Benim İçin Ne Var?" fayda mesajı yaz.
- [ ] Müşteri üst yönetimiyle eski Excel/WhatsApp kanallarının kapatılacağı kesin tarihi (cutover date) yazılı olarak netleştir.
- [ ] Java/Spring Boot ve D365 tarafında kullanıcı girişi ve işlem tamamlama oranlarını izleyen temel telemetri raporunu aktif et.
- [ ] Canlıya geçişten 14 gün önce üst yönetim sponsorluk duyurusunu yayımlat.
- [ ] Canlıya geçişin 15. ve 30. günlerinde kullanım oranı %75'in altında kalan departmanlar için hedefli saha müdahalesi planla.
