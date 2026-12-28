# Ders 1.2: İdeal Müşteri Profili (ICP) Belirleme: Üretim, Toptan Dağıtım, Lojistik, Sağlık ve E-Ticaret Dikeyleri

> **Yönetici Özeti:** Her sektöre her yazılımı yapmaya çalışan küçük ve orta ölçekli teknoloji ekipleri fiyat rekabetinde ezilir ve uzmanlık biriktiremez. Bu ders, 8 kişilik ekibimizin Java/Spring Boot ve Microsoft Dynamics 365 gücünü en kârlı biçimde paraya çevireceği İdeal Müşteri Profilini (ICP) tanımlar; Türkiye'deki beş ana dikeyi objektif kriterlerle kıyaslayarak ilk 18 ayda odaklanılacak birincil ve ikincil dikeyleri belirler.

## 1. Bağlam ve Türkiye Pazarı Gerçeği

Türkiye B2B teknoloji pazarında satış döngüleri ortalama 2 ile 6 ay arasında değişir. 8 kişilik bir ekipte pazarlama ve satış bütçesi sınırlıdır; dolayısıyla yanlış müşteri adayına harcanan her analiz saati ve her teklif toplantısı doğrudan nakit kaybı anlamına gelir. Özellikle şahıs şirketi aşamasında ekibin aynı anda hem yüksek fatura kesebilirliği olan hem de tekrarlanabilir çözüm üretilebilecek dikeylere odaklanması hayati önem taşır.

Türkiye'de organize sanayi bölgeleri (OSB'ler: İstanbul İkitelli/Tuzla/Dudullu, Kocaeli Gebze/TOSB, Bursa NOSAB/DOSAB, İzmir İAOSB, Ankara OSTİM/ASO, Konya, Gaziantep, Kayseri) orta ölçekli üretim ve dağıtım şirketlerinin yoğunlaştığı yüksek alım güçlü kümelerdir. Aynı şekilde İstanbul, Ankara ve İzmir merkezli özel sağlık grupları, ulusal lojistik operatörleri ve çok kanallı e-ticaret markaları da ciddi dijital dönüşüm bütçeleri ayırmaktadır.

Ancak bu beş dikeyin her biri ekibimizin teknik profili (3 Java mühendisi, 1 Dynamics 365 uzmanı, 2 İş Analisti, 1 PO, 1 MBA) için eşit derecede kârlı değildir. Doğru ICP seçimi, "hangi müşteriye hayır diyeceğimizi" bilmekle başlar.

## 2. Stratejik Çerçeve ve Uygulanabilir Model

### 5 Dikeyin Ekibimiz Açısından Karşılaştırmalı Analizi

Aşağıdaki matris, beş dikeyi ekibimizin teknik yetkinlik uyumu, ortalama proje büyüklüğü, satış döngüsü ve ürünleşme potansiyeli açısından puanlar (1: Düşük, 5: Çok Yüksek):

| Dikey | Ortalama Proje (USD) | D365 + Java Uyumu | Satış Hızı | Tekrarlanabilirlik | Öncelik |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Üretim (OSB Sanayi) | 40.000 - 120.000 | 5 / 5 | 3 / 5 | 4 / 5 | Birincil (1) |
| Toptan Dağıtım & B2B | 30.000 - 85.000 | 5 / 5 | 4 / 5 | 5 / 5 | Birincil (1) |
| Lojistik & Depolama | 35.000 - 95.000 | 4 / 5 | 3 / 5 | 4 / 5 | İkincil (2) |
| Çok Kanallı E-Ticaret | 25.000 - 70.000 | 4 / 5 | 4 / 5 | 4 / 5 | İkincil (2) |
| Sağlık (Klinik/Hastane) | 30.000 - 90.000 | 3 / 5 | 2 / 5 | 3 / 5 | Seçici (3) |

**Stratejik Karar:** İlk 12-18 ayda ana odağımız **Üretim (kesikli üretim: makine, metal, plastik, mobilya, tekstil, gıda)** ve **Toptan Dağıtım / B2B Ticaret** olmalıdır. Neden?

1. **Dynamics 365 + Java Sinerjisi:** Bu iki dikeyde Microsoft Dynamics 365 Business Central (BC) temel ERP omurgasını kusursuz çözerken, Türkiye'ye özgü B2B bayi portalları, üretim sahası MES veri toplama ekranları, etiket/barkod entegrasyonları ve çoklu kargo/banka köprüleri Java/Spring Boot ekibimiz için yüksek katma değerli özel yazılım alanı açar.
2. **İhracat ve Döviz Geliri:** OSB'lerdeki üreticilerin önemli bir kısmı EUR veya USD ile ihracat yapar. Bu firmalar yazılım yatırımını döviz bazlı bütçelerle değerlendirebilir ve enflasyon karşısında ücretimizi koruyabiliriz.
3. **Teşvik Erişimi:** Üretim ve ihracatçı firmalar KOSGEB, TÜBİTAK ve Ticaret Bakanlığı dijitalleşme/e-ihracat desteklerinden en yüksek oranda faydalanabilen gruptur.
4. **Sağlık Dikeyindeki Kısıt:** Sağlık sektöründe HBYS (Hastane Bilgi Yönetim Sistemi) regülasyonları, Sağlık Bakanlığı e-Nabız/USS entegrasyon şartları ve yoğun KVKK özel nitelikli veri sorumluluğu ilk yıl için yüksek uyum maliyeti yaratır. Sağlık dikeyi ancak 2. yılda özel zincir klinik veya medikal dağıtım alt segmentiyle ele alınmalıdır.

### İdeal Müşteri Profili (ICP) Tanım Kartı

Ekibimizin "Altın ICP" tanımı aşağıdaki somut kriterlere dayanır:

- **Çalışan Sayısı:** 40 ile 350 arası beyaz/mavi yaka çalışan.
- **Yıllık Ciro:** 150 milyon TL ile 2,5 milyar TL arası (yaklaşık 4 milyon USD - 70 milyon USD).
- **Coğrafi Odak:** İlk yıl Marmara Bölgesi (İstanbul Anadolu/Avrupa, Kocaeli/Gebze, Bursa, Tekirdağ/Çorlu) — yüz yüze saha analizi maliyeti düşük, yoğun sanayi kümesi.
- **Yönetim Profili:** İkinci nesil yöneticisi (üniversite/yurtdışı eğitimli) aktif olan aile şirketi veya profesyonel Genel Müdür/CFO atamış büyüyen işletme.
- **Tetikleyici Olaylar (Buying Triggers):**
  - Yeni fabrika, depo veya şube açılışı.
  - İhracat payının yüzde 30'un üzerine çıkması ve uluslararası müşteri denetimleri.
  - Mevcut yerel muhasebe yazılımının (Logo/Mikro/Netsis) artan işlem hacminde kilitlenmesi veya stok/maliyet tutarsızlığı yaratması.
  - Şirketin e-Ticaret veya B2B bayi kanalına agresif giriş yapması.
  - CFO veya BT yöneticisi değişimi.

### Müşteri Eleme (Disqualification) Kriterleri

Aşağıdaki özelliklerden ikisini birden taşıyan firmalar satış hunisine alınmaz:
- Yıllık BT ve dijital dönüşüm bütçesi 15.000 USD'nin altında olanlar.
- "Sadece birkaç ekran yaptıracağız, analize gerek yok" diyerek kapsam keşfini reddedenler.
- Karar vericinin toplantılara katılmadığı, sadece bilgi toplamak (fiyat kırdırmak) için teklif isteyenler.
- Ödeme sicili bozuk, çek/senet vadesini 120+ güne yaymak isteyen işletmeler.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

ICP belirleme ve dikey uzmanlaşma sürecinde ekibin rol paylaşımı şöyledir:

| Rol | Kişi | Dikey Odaklanma Sorumluluğu |
| :--- | :--- | :--- |
| MBA Mezunu | 1 | Marmara OSB hedef şirket listesi (100 firma), LinkedIn/OSB ağ kurma |
| Product Owner | 1 | Üretim ve B2B Dağıtım için "Hızlı Başlangıç Paketleri" tasarımı |
| İş / Sistem Analisti | 2 | İki ana dikey için referans BPMN süreç kütüphanesi oluşturma |
| Dynamics 365 Uzmanı | 1 | BC Üretim & Dağıtım demo ortamı (Türkiye lokalizasyonlu) kurulumu |
| Java/Spring Boot Müh. | 3 | Yeniden kullanılabilir B2B Portal ve Entegrasyon şablonu (boilerplate) |

### Pratik Şablon: ICP Puanlama Kartı (100 Puan Sistemi)

Her yeni müşteri adayı CRM'e girilirken MBA ve PO tarafından şu 5 kriter üzerinden puanlanır:

| Kriter | 20 Puan (İdeal) | 10 Puan (Orta) | 0 Puan (Zayıf) |
| :--- | :--- | :--- | :--- |
| Ciro ve Bütçe Gücü | 200M+ TL ciro, hazır bütçe | 100-200M TL, teşvikle bütçe | 100M TL altı |
| Dikey Uyumu | Üretim veya Toptan B2B | Lojistik veya E-Ticaret | Alakasız/regülasyon yüklü |
| Teknik İhtiyaç | D365 + Özel Java entegrasyonu | Sadece ERP veya sadece Java | Basit web/mobil iş |
| Karar Verici Erişimi | Patron / GM / CFO masada | IT Müdürü / Operasyon Müd. | Alt kademe çalışan |
| Aciliyet / Tetikleyici | 90 gün içinde başlama hedefi | 6 ay içinde planlanıyor | Belirsiz / "bir bakalım" |

**Karar Kuralı:** 75-100 puan arası adaylar için ücretsiz 1 saatlik teknik keşif + özel demo yapılır. 55-74 puan arası adaylara standart paket teklifi sunulur. 55 puan altı adaylar kibarca yönlendirilir ve satış eforu harcanmaz.

## 4. Yaygın Hatalar ve Kritik Riskler

- **"Nakit Gelsin Diye Her İşi Alma" Tuzağı:** İlk 6 ayda şahıs şirketi nakit akışını döndürmek için alakasız bir mobil uygulama veya basit kurumsal web projesi almak, 8 kişilik ağır top kurumsal ekibin kapasitesini kilitler ve referans portföyünü kirletir.
- **Tek Dikeyde Aşırı Yoğunlaşma Riski:** Tek bir alt sektöre (örneğin yalnızca tekstil) yüzde 100 bağlanmak, o sektördeki makroekonomik daralmada tüm satış hattının durmasına neden olur. Üretim + Toptan Dağıtım ikilisi bu riski dengeler.
- **Yanlış Kişiye Satış Yapmaya Çalışmak:** Üretim müdürüne finansal ROI anlatmak, CFO'ya ise ekran tasarımı anlatmak sonuç vermez. Her paydaşa kendi dilinden (CFO: nakit/maliyet, Üretim Müdürü: fire/duruş süresi, Patron: kontrol/büyüme) konuşulmalıdır.
- **Coğrafi Dağınıklık:** İlk yıl Gaziantep'te bir, İzmir'de bir, İstanbul'da bir saha projesi yürütmek 2 İş Analistinin zamanının yüzde 30'unu yollarda tüketir. İlk 12 ayda Marmara ekseninde derinleşmek operasyonel kârlılığı korur.

## 5. Aksiyon Kontrol Listesi

- [ ] İstanbul (Tuzla, İkitelli, Dudullu), Gebze ve Bursa OSB'lerinden ICP kriterlerine uyan 100 hedef şirketlik bir liste çıkar.
- [ ] Üretim ve Toptan Dağıtım dikeyleri için 1'er sayfalık "Sektörel Sorun ve Çözüm Özeti" dokümanı hazırla.
- [ ] Dynamics 365 Business Central üzerinde Türkiye KDV, e-Fatura ve üretim reçetesi içeren canlı bir demo senaryosu kur.
- [ ] CRM sisteminde (örneğin HubSpot veya Pipedrive) 100 puanlık ICP skorlama alanlarını zorunlu tut.
- [ ] Ekip olarak "Hayır Diyeceğimiz Projeler Listesi"ni yazılı hale getirip tüm 8 kişiyle mutabakata var.
