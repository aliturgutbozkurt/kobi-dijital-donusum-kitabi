# Ders 6.4: Hedefli Outbound Sistemi: Kişiselleştirilmiş E-Posta, Telefon ve LinkedIn Sekansları

> **Yönetici Özeti:** Inbound ve SEO uzun vadede sürdürülebilir büyüme sağlar, ancak yeni kurulan bir B2B şirketi ilk 90 günde nakit akışı yaratmak için müşterinin gelmesini bekleyemez. Bu ders, spam yapmadan, KVKK ve İYS kurallarına saygılı, yüksek kişiselleştirmeli çok kanallı (E-posta + LinkedIn + Telefon) B2B Outbound sistemini, hedef liste oluşturma metodunu ve kanıtlanmış mesaj sekanslarını ortaya koyar.

## 1. Bağlam ve Fırsat Alanı

Türkiye'de "soğuk e-posta ve soğuk arama artık çalışmıyor" diyenlerin tamamı aynı hatayı yapar: 5.000 rastgele firmaya *"Merhaba, şirketiniz için yazılım çözümleri sunuyoruz, ekte kataloğumuz var"* diye toplu spam atarlar. Bu yaklaşım elbette sıfır yanıt alır ve alan adınızı kara listeye düşürür.

Doğru kurgulanmış **Hesap Bazlı Outbound (Account-Based Outbound)** ise bambaşkadır. 5.000 rastgele firma yerine, ekibimizin uzmanlığına tam uyan **100 nokta atışı hedef şirket** (örneğin; Kocaeli, Bursa, İstanbul ve İzmir OSB'lerindeki 80-400 çalışanlı, ihracat yapan veya çok şubeli üretim/dağıtım şirketleri) seçilir. Her şirketin tetikleyici sinyalleri incelenir ve karar vericiye kendi operasyonel gerçekliğine dokunan, kısa ve saygılı bir çok kanallı sekans uygulanır. Bu sistemle %12-18 yanıt oranı ve her 100 hedef şirketten 4-7 nitelikli keşif toplantısı almak son derece gerçekçidir.

## 2. Metodoloji, Mimari ve Uygulama Sistemi

### Adım 1: İdeal Müşteri Profili (ICP) ve Satın Alma Sinyalleri

Rastgele şirket seçmek yerine **Satın Alma Niyeti Sinyali (Buying Trigger)** gösteren şirketlere öncelik verin:
- LinkedIn veya Kariyer.net'te "ERP Uzmanı", "Finansal Raporlama Uzmanı", "Satış Destek / Sipariş Giriş Elemanı" ilanı açan firmalar (operasyonel büyüme ve manuel yük sinyali).
- Yeni fabrika yatırımı, depo açılışı veya ihracat ödülü haberi çıkan KOBİ'ler.
- Halihazırda Microsoft 365 / Dynamics ekosistemini kullanan (DNS MX/SPF kayıtlarından veya iş ilanlarından anlaşılır) şirketler.
- Yeni atanan CFO, Genel Müdür veya BT Direktörü olan şirketler (ilk 90 günde verimlilik projesi başlatma eğilimi yüksektir).

### Adım 2: Teknik E-Posta Altyapısı (Deliverability)

Ana şirket alan adınızdan (`@sirketiniz.com`) asla soğuk e-posta kampanyası çıkmayın. Teslim edilebilirliği korumak için:
- İkincil bir alan adı alın (örneğin `@sirketiniztr.com` veya `@sirketiniztech.com`).
- SPF, DKIM ve DMARC kayıtlarını eksiksiz yapılandırın.
- Yeni gelen kutusunu 14 gün boyunca düşük hacimle ısıtın (Warm-up).
- Günlük gönderimi hesap başına maksimum 30-40 kişiselleştirilmiş e-posta ile sınırlandırın; e-postalarda resim, ağır HTML tasarımı veya PDF eki kullanmayın (düz metin gelen kutusuna düşme oranını katlar).

### Adım 3: 14 Günlük Çok Kanallı Outbound Sekansı

Tek bir kanalda yanıt alamamak "hayır" demek değildir; karar vericiler yoğundur. 14 güne yayılmış 6 temaslı profesyonel akış:

| Gün | Kanal | Aksiyon ve Mesaj Odağı |
|---|---|---|
| 1. Gün | LinkedIn | Karar vericinin profilini görüntüle + kişiselleştirilmiş kısa bağlantı isteği |
| 2. Gün | E-Posta 1 | Tetikleyici sinyal + 1 somut problem + kısa açık uçlu soru (maks. 90 kelime) |
| 5. Gün | E-Posta 2 | Aynı konu zincirine yanıt olarak kısa sektör vaka özeti (rakamlarla) |
| 8. Gün | Telefon | 45 saniyelik net telefon araması (e-postaya referans vererek randevu isteme) |
| 11. Gün | LinkedIn DM | Bağlantı kabul edildiyse 2 dakikalık canlı demo video linki paylaşımı |
| 14. Gün | E-Posta 3 | Kapanış (Break-up) e-postası: "Şu an önceliğiniz değilse sizi yormayayım" |

### KVKK ve Hukuki Uyum Çerçevesi

B2B ticari iletişimde kurumsal kamuya açık iletişim kanalları ve ticari elektronik ileti kurallarına dikkat edilmelidir. Her e-postanın altında tek tıkla veya yanıtla iletişimi durdurma (Opt-out) seçeneği açıkça yer almalı; "İlgilenmiyorum / Listeden çıkarın" diyen hiçbir kişi bir daha asla aranmamalı ve CRM'de kalıcı olarak engellenmelidir.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Senaryo

| Rol | Outbound Sistemindeki Görevi |
|---|---|
| MBA Mezunu | Hedef 100 şirket listesi, sinyal araştırması, e-posta/telefon/LinkedIn sekans yürütümü |
| 2 İş / Sistem Analisti | Sektöre özel acı noktası araştırması (Örn: Otomotiv yan sanayinde EDI/sipariş sorunları) |
| 1 D365 ERP Uzmanı | Hedef şirketin teknoloji yığınına göre teknik kanca (Hook) önerme, keşif toplantısına katılım |
| 3 Bilgisayar Mühendisi | n8n ile liste zenginleştirme (enrichment), CRM otomatik takip ve ikincil domain DNS kurulumu |
| Product Owner | Outbound yanıtlarından gelen itirazları toplayıp teklif ve ürün paketlerini iyileştirme |

### Hazır Soğuk E-Posta Şablonu (E-Posta 1 — Sinyal Odaklı)

> **Konu:** [Şirket Adı] / sipariş ve ERP veri girişi
>
> Merhaba [Ad] Bey/Hanım,
>
> [Şirket Adı]'nın [yeni ihracat pazarı / LinkedIn'deki operasyon uzmanı ilanı / yeni depo yatırımı] haberini gördüm, tebrik ederim.
>
> Benzer hacimdeki [Sektör] firmalarıyla çalışırken büyüme dönemlerinde en hızlı tıkanan noktanın; bayi/müşteri siparişlerinin ve yurt dışı faturaların ERP'ye manuel işlenmesi olduğunu görüyoruz. Geçtiğimiz ay benzer bir yapıda mevcut ERP'yi değiştirmeden kurduğumuz AI destekli belge ve sipariş otomasyonuyla aylık 160 saatlik veri giriş yükünü %85 azalttık.
>
> [Şirket Adı] tarafında bu yıl manuel operasyon yükünü azaltmak öncelikleriniz arasında mı? Uygunsanız gelecek hafta 15 dakikalık kısa bir tanışma görüşmesi yapmak isterim.
>
> Saygılarımla,
> [Ad Soyad] — [Unvan]

### Hazır 45 Saniyelik Soğuk Arama (Telefon) Senaryosu

> *"Merhaba [Ad] Bey, ben [Adınız], [Şirket Adı]'ndan arıyorum. Sizi hazırlıksız yakaladım, 30 saniyenizi alabilir miyim?*
>
> *(Evet yanıtı sonrası)*
>
> *Teşekkürler. Salı günü size [sipariş ve fatura verilerinin ERP'ye otomatik aktarımı] hakkında kısa bir e-posta göndermiştim. Özellikle [Sektör] firmalarında büyümeyle birlikte finans ve satış destek ekiplerinin manuel veri girişi çok artıyor. Mevcut ERP yapınızı bozmadan 30 günde devreye aldığımız otomasyonlarla aylık 100 saatin üzerinde zaman kazandırıyoruz. Şu an telefonda detayla vaktinizi almayayım; Perşembe sabah 10:00 veya Cuma öğleden sonra 14:30 gibi 15 dakikalık bir online değerlendirme için uygun musunuz?"*

### Yaygın İtirazlara Hazır Yanıtlar

- **"Bizim zaten ERP'miz / yazılım ekibimiz var."** -> *"Harika, zaten biz mevcut ERP'nizi değiştirmek için aramıyoruz. İç ekibinizin ana projelerine odaklanabilmesi için fatura/sipariş OCR ve banka otomasyonu gibi yan yükleri mevcut sisteminize entegre ederek çözüyoruz."*
- **"Bana mail atın inceleyelim."** -> *"Memnuniyetle gönderiyorum. Size 20 sayfalık genel katalog yerine doğrudan işinize yarayacak tek bir örnek atabilmem için sorayım: Şu an ekibinizi en çok yoran kısım finans/mutabakat mı yoksa sipariş/stok tarafı mı?"*

## 4. Yaygın Hatalar ve Kaçınma Stratejileri

- **İlk e-postada tüm hizmetleri saymak:** "ERP, web, mobil, AI, veri analitiği yapıyoruz" demek odak yoksunluğu gösterir. Her outbound kampanyası **tek bir net probleme** (örneğin sadece Banka & Mutabakat Otomasyonu veya sadece Yurt Dışı Fatura OCR) odaklanmalıdır.
- **Takip (Follow-up) yapmamak:** B2B satış toplantılarının %70'i 2. ile 5. temas arasında alınır. İlk e-postaya yanıt gelmeyince vazgeçmek emeğin %80'ini çöpe atmaktır.
- **Doğrulanmamış e-posta listeleri kullanmak:** %5'in üzerinde geri dönen (bounce) e-posta oranı alan adınızı spam kutusuna gömer. Gönderim öncesi her adres mutlaka e-posta doğrulama aracından geçirilmelidir.
- **Metrikleri haftalık ölçmemek:** Her 100 kişilik kampanya sonunda şu 4 rakam analiz edilmelidir: Teslim Oranı (>%97), Açılma Oranı (>%50), Pozitif Yanıt Oranı (>%8), Toplantıya Dönüşüm (>%4). Hangi adımda düşüş varsa sadece o halka (konu başlığı, teklif veya hedef liste) düzeltilir.

## 5. Aksiyon Kontrol Listesi

- [ ] İkincil outbound alan adını satın alın; SPF, DKIM, DMARC ayarlarını yapıp 14 günlük ısıtma (warm-up) sürecini başlatın.
- [ ] İlk 100 hedef şirketi (tek bir dikey sektör, örn. makine imalatı veya toptan gıda dağıtımı) karar verici bilgileri ve satın alma sinyalleriyle CRM'e yükleyin.
- [ ] 14 günlük 6 temaslı sekansı (3 e-posta, 2 LinkedIn, 1 telefon) CRM/otomasyon aracına kurun.
- [ ] MBA mezunu için haftada her Salı, Çarşamba ve Perşembe 10:00-11:30 arası "Kutsal Outbound Bloğu" takvime sabitleyin.
- [ ] İlk 100 hedef şirket tamamlandığında A/B test sonuçlarını ekipçe inceleyip en yüksek yanıt alan mesajla sonraki 200 şirkete ölçekleyin.
