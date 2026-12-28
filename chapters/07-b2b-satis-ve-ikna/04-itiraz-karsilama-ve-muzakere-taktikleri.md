# Ders 7.4: En Sık 12 Satış İtirazı ("Pahalı", "Bize Fazla", "ERP'miz Var", "Şahıs Şirketi Misiniz?") ve Müzakere Taktikleri

> **Yönetici Özeti:** Satışta itiraz, reddedilme değil; satın alma riskinin dile getirilmiş halidir. Bu ders, Türkiye KOBİ pazarında 8 kişilik Java/D365 ekibinin karşısına en sık çıkan 12 somut itirazı (şahıs şirketi sorgulaması dahil) kelime kelime karşılama scriptleriyle çözer ve marjı eritmeden değer takası (Give-Get) yapan müzakere disiplinini kurar.

## 1. Bağlam ve Türkiye B2B Satış / Kârlılık Gerçeği

Türkiye iş kültüründe pazarlık, fiyattan bağımsız bir ritüeldir. Patron teklifi çok makul bulsa bile "Bir şeyler yapın", "Çok pahalı", "Şu an bütçemiz yok" cümlesini refleks olarak kurar. Satış deneyimi zayıf teknik ekipler bu ilk refleksi gerçek bir ret sanıp anında yüzde 20 indirim yapar. Bu iki büyük felakete yol açar:
1. Projenin net kâr marjı neredeyse tamamen silinir (yüzde 50 brüt marjlı bir projede yapılan yüzde 20 indirim, net kârın yarısından fazlasını götürür).
2. Müşteride "Demek ki başta şişirilmiş fiyat vermişler" güvensizliği doğar ve ikinci tur indirim istenir.

Özellikle şahıs şirketi statüsüyle başlayan 8 kişilik bir ekipte, kurumsal müşterilerin "Şahıs şirketi misiniz, yarın bir gün ortadan kaybolursanız ne olur?" sorusu kaçınılmazdır. Bu soruya savunmacı yaklaşmak yerine, hukuki şeffaflık, kaynak kodu mülkiyeti (escrow/Git teslimi) ve kıdemli çekirdek ekip avantajıyla karşılık vermek itirazı güven unsuruna çevirir.

## 2. Sistem, Formüller ve Uygulama Çerçevesi

### İtiraz Karşılama Protokolü: DİNLE - DOĞRULA - ÇERÇEVELE - YÖNLENDİR (DDÇY)

Her itirazda 4 adım sırayla uygulanır:
1. **Dinle:** Sözünü kesmeden itirazın altındaki gerçek korkuyu (fiyat mı, risk mi, zaman mı, onay yetkisi mi?) anla.
2. **Doğrula:** Çatışmaya girmeden empati kur ("Bu soruyu sormanız çok doğal...").
3. **Çerçevele:** Tartışmayı maliyetten değere, şahıs şirketinden kıdemli sorumluluğa, fiyattan kapsam/hız denklemine taşı.
4. **Yönlendir:** Net bir sonraki adım veya seçenek sorusuyla kontrolü geri al.

### Müzakerede "Ver-Al (Give-Get)" Altın Kuralı

Fiyatta asla tek taraflı indirim yapılmaz. Müşteri bir taviz isterse karşılığında eşit veya daha yüksek değerde bir taahhüt alınır:

| Müşterinin Talebi (Verilen) | Karşılığında İstenecek Taviz (Alınan) |
| :--- | :--- |
| Yüzde 5-8 fiyat indirimi | Peşinatın yüzde 40'tan yüzde 70'e çıkması veya peşin ödeme |
| Daha düşük başlangıç bütçesi | Kapsamdan 2 modülün Faz-2'ye ötelenmesi (fiyat değil kapsam düşer) |
| Ödeme vadesi esnekliği | 12 aylık zorunlu bakım/SLA (Retainer) sözleşmesi taahhüdü |
| Ekstra rapor veya entegrasyon | Video referans ve vaka çalışması (case study) yayın izni |

### En Sık 12 Satış İtirazı ve Hazır Karşılama Scriptleri

**1. "Fiyatınız çok pahalı, başka firma yarısına yapıyor."**
> "Anlıyorum, yarı fiyata teklif görmek cezbedici. Gelin iki teklifi aynı masada kıyaslayalım: Bizim teklifimizde 8 kişilik kıdemli Java ve D365 ekibi, KVKK uyumlu şifreleme, tam kaynak kodu teslimi ve 60 günlük garantili canlıya geçiş var. Yarı fiyata yapılan projelerde genelde 6. ayda sistem kilitleniyor ve aynı para iki kez ödeniyor. Eğer bütçeyi aşağı çekmek istiyorsanız kaliteden değil, kapsamdan kısarak Seçenek A ile başlayalım."

**2. "Şahıs şirketi misiniz? Kurumsal değil misiniz?"**
> "Çok yerinde bir soru. Bilinçli olarak butik ve yalın bir şahıs şirketi yapısıyla başladık çünkü büyük danışmanlık firmalarının plazalarına, satış ordularına ve yönetici katmanlarına ödenen yüzde 40 genel gideri müşterilerimize fatura etmiyoruz. Hukuki güvenliğiniz için üç garanti veriyoruz: Birincisi, ticari sözleşmemizde şahıs şirketinde sınırsız şahsi sorumluluk vardır — yani anonim şirket gibi kağıt arkasında saklanmıyoruz. İkincisi, tüm kaynak kodları her hafta sizin kendi Git deponuza aktarılır; bize bağımlı kalmazsınız. Üçüncüsü, bütçeniz ve tercihiniz doğrultusunda Limited/A.Ş. geçiş planımız zaten yol haritamızda; ama bugün aldığınız mühendislik kalitesi 100 kişilik ajansların en üst kıdem ekibidir."

**3. "Bizim zaten bir ERP'miz / muhasebe programımız var."**
> "Harika, zaten mevcut sisteminizi çöpe atmak gibi bir derdimiz yok. Gözlemlediğimiz kadarıyla ERP'niz muhasebeyi tutuyor ama üretim sahası, saha satış veya yönetim kârlılık takibi hâlâ Excel'de yürüyor. Biz mevcut ERP'nizi koruyup Java/Spring Boot entegrasyon katmanıyla kör noktaları kapatıyoruz."

**4. "Bu sistem bize fazla gelir, biz o kadar büyük değiliz."**
> "Haklısınız, devasa ve karmaşık bir sistem kurmak hata olur. Bu yüzden 3 seçenek hazırladık. Seçenek A sadece en acil darboğazınızı çözen, 60 günde devreye giren yalın pakettir. Şirketiniz büyüdükçe yeni modülleri ekleyebileceğiniz esnek bir temel kuruyoruz."

**5. "Şu an nakit akışımız sıkışık, seneye bakalım."**
> "Nakit akışını korumak şu dönem en doğru karar. Tam da bu yüzden keşifte bulduğumuz aylık 180.000 TL'lik fire ve tahsilat kaçağını durdurmak istiyoruz. Projeyi bekletmek 6 ayda 1 milyon TL kaybetmek demek. Gelin büyük bütçe yerine 90.000 TL'lik Keşif veya taksitli Faz-1 modeliyle nakdinizi yormadan başlayalım."

**6. "Ekibimiz bu yeni sisteme alışamaz, isyan eder."**
> "Bu endişede çok haklısınız; projelerin çoğu yazılımdan değil adaptasyondan batar. Bizim 2 iş analistimiz ekranları kullanıcılarla birlikte tasarlıyor ve canlıya geçişte ilk 2 hafta sahada birebir eğitim veriyor. Ekibinizin mevcut 10 tıkla yaptığı işi 3 tıka indirince direnç ilk haftada yerini rahatlamaya bırakıyor."

**7. "İçeride kendi yazılımcımızı işe alsak daha ucuza gelmez mi?"**
> "Tek bir kıdemli Java ve D365 uzmanı bulmak, işe almak ve SGK/yan haklarıyla maliyeti yıllık 1,8 – 2,4 milyon TL'yi geçer; üstelik tek kişinin işten ayrılma riski ve iş analisti/PO eksikliği cabası. Bizimle aynı bütçenin altında 8 farklı uzmanlık alanına, sıfır işe alım süresiyle ve kesintisiz SLA garantisiyle erişiyorsunuz."

**8. "Yarın bir gün size ulaşamazsak, desteği keserseniz ne olur?"**
> "Bunu baştan sözleşmeyle kilitliyoruz: Tüm kod, mimari dokümantasyon ve veritabanı şeması sizin mülkiyetinizde. Standart Java/Spring Boot ve Microsoft D365 kullandığımız için piyasada binlerce mühendisin okuyabileceği bir yapı kuruyoruz. Ayrıca yıllık SLA sözleşmemizle yanıt sürelerini taahhüt altına alıyoruz."

**9. "Daha önce bir yazılımcıyla çalıştık, paramız yandı."**
> "Bunu Türkiye'de çok sık duyuyoruz ve temkinli olmanız çok haklı. O yüzden büyük parayı peşin istemiyoruz. Önce 10 günlük ücretli keşifle çalışma disiplinimizi görün; ana projede ise her 2 haftada bir çalışan yazılım teslimatı (sprint demosu) yaparak ilerleyelim. Ödemeleri çalışan teslimatlara bağlayalım."

**10. "Ortağımla / yönetim kuruluyla konuşmam lazım."**
> "Elbette, bu büyüklükte bir karar ortak mutabakat gerektirir. Ortağınızın en çok hangi konuda sorusu olacağını düşünüyorsunuz? İsterseniz onun finansal sorularına özel 1 sayfalık yönetici özeti hazırlayalım ve Perşembe 15 dakika birlikte bağlanıp netleştirelim."

**11. "Sadece fiyat listesi / kaba bir tahmin verin yeter."**
> "Size ezbere bir rakam söylesem ya çok yüksek çıkar ve boşa vazgeçersiniz ya da düşük çıkar ve proje ortasında güvenimiz sarsılır. Sektörünüzde bu ölçekteki entegrasyonlar kapsamına göre 600 bin TL ile 1,8 milyon TL arasında değişiyor. Sizin net rakamınızı ve geri dönüş sürenizi çıkarmak için 30 dakikalık teşhis görüşmesi yapalım."

**12. "Süre çok uzun, bize 1 ayda lazım."**
> "Hız ihtiyacınızı anlıyorum. Tüm sistemi 1 ayda bitirmek teknik olarak kaliteyi bozar; ancak 1. ayın sonunda en acil raporlama veya sipariş modülünü canlıya alıp geri kalanını 2. ve 3. ayda devreye alabiliriz. Öncelik sıralamasını bugün birlikte belirleyelim."

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon / Script

| Rol | Müzakere ve İtiraz Sürecindeki Görevi | Yetki Sınırı |
| :--- | :--- | :--- |
| MBA Mezunu (Satış Lideri) | Müzakere masasını yönetme, fiyat ve vade pazarlığı | Maksimum yüzde 8 Give-Get indirimi |
| 1 Product Owner | Kapsam daraltma / fazlandırma alternatifleri üretme | Fiyata değil kapsama dokunma yetkisi |
| 1 D365 Uzmanı + 1 Java Mimar | Teknik risk, güvenlik ve süre itirazlarını yanıtlama | Fiyat konuşmaz, teknik gerçeklik sunar |
| 2 İş Analisti | Adaptasyon ve eğitim itirazlarına saha planı sunma | Eğitim ve geçiş saatlerini belirler |

## 4. Yaygın Hatalar ve Kritik Riskler

- **Teknik Ekibin Fiyat Pazarlığına Girmesi:** Mühendisler iyi niyetle "O modülü 2 günde hallederiz, ücretsiz ekleyelim" dediğinde hem marj hem otorite erir. Fiyat ve kapsam müzakeresi yalnızca MBA lideri ve PO üzerinden yürür.
- **İtirazı Kişisel Algılayıp Savunmaya Geçmek:** Özellikle şahıs şirketi veya fiyat sorularında ses tonunu sertleştirmek güveni zedeler. Sakin, veriye dayalı ve alternatif sunan üslup profesyonel güç göstergesidir.
- **İlk İtirazda En Dip Fiyatı Vermek:** Müzakerede en az 2 kademeli esneme alanı (örneğin ilk teklifte yüzde 10 müzakere payı) baştan kurgulanmalıdır.
- **Sözlü Taahhütlerle Projeye Başlamak:** Müzakerede verilen her ek özellik veya vade sözü mutlaka yazılı sözleşmeye ve kabul kriterlerine işlenmelidir.

## 5. Aksiyon Kontrol Listesi

- [ ] Bu dersteki 12 itiraz kartını ekibin ortak bilgi tabanına (Notion/Confluence) koy ve ayda bir 30 dakikalık rol yapma (role-play) provası yap.
- [ ] Şahıs şirketi güven paketini hazırla: Standart Git kod teslim maddesi, KVKK gizlilik sözleşmesi ve 8 kişilik kıdemli ekip özgeçmiş dosyası.
- [ ] Şirket içi "İndirim ve Give-Get Yetki Matrisi"ni yaz; karşılıksız indirimi kesin kural olarak yasakla.
- [ ] Kaybedilen her satış fırsatında gerçek kayıp nedenini (fiyat, güven, zamanlama, rakip) CRM'e kaydet ve çeyreklik analiz yap.
