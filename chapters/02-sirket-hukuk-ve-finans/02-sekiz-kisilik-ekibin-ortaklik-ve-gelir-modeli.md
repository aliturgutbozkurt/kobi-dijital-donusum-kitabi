# Ders 2.2: 8 Kişilik Ekibin Çalışma Modeli: Alt Yüklenici Faturalaşma, Gelir Paylaşımı, Hakediş ve Prim Sistemi

> **Yönetici Özeti:** Şahıs şirketi aşamasında 8 kıdemli uzmanı tek bir bordroda (SGK) istihdam etmek ağır sabit işçilik yükü ve yüksek vergi dilimi baskısı yaratır; öte yandan kuralsız bir "kardeş payı" modeli de çok çalışanla az çalışan arasında hızla çatışma çıkarır. Bu ders, 8 kişilik çekirdek ekibimiz için hukuken güvenli alt yüklenici faturalaşma yapısını, şeffaf gelir paylaşımı havuzunu, saat/efor bazlı hakediş formülünü ve satış prim sistemini kurgular.

## 1. Bağlam ve Türkiye Pazarı Gerçeği

8 kişilik bir uzman ekibin (3 Java Mühendisi, 1 Dynamics 365 Uzmanı, 2 İş Analisti, 1 Product Owner, 1 MBA) piyasadaki toplam brüt işveren maliyeti aylık yaklaşık 1,2 milyon TL - 1,8 milyon TL (yaklaşık 35.000 - 50.000 USD) bandındadır. Henüz sabit tekrarlayan geliri (MRR) oturmamış bir başlangıç evresinde bu tutarı sabit SGK maaşı olarak taahhüt etmek, iki aylık bir tahsilat gecikmesinde şirketi iflasa sürükler.

Öte yandan Türkiye'deki pek çok uzman grubunun dağılma nedeni teknik yetersizlik değil, **belirsiz para paylaşımı ve "kim ne kadar çalıştı?" tartışmasıdır**. Özellikle teknik ekip ile satış/iş geliştirme (MBA) ve analiz/ürün (Analist/PO) rolleri arasında değer paylaşımı baştan matematiksel bir kurala bağlanmazsa, ilk büyük faturada kriz çıkar.

Şahıs şirketi fazında en sağlıklı, vergi verimli ve esnek yapı **Ana Yüklenici + Uzman Alt Yüklenici (B2B Hizmet Sözleşmesi)** modelidir. Limited/A.Ş. aşamasına geçildiğinde bu yapı hisse opsiyonlu (vesting) ortaklık ve kurumsal ücretlendirme sistemine evrilir.

## 2. Stratejik Çerçeve ve Uygulanabilir Model

### Hukuki ve Mali Çalışma Mimarisi

- **Ana Şahıs Şirketi (Veya Pilot Çatı):** Müşteri ile tek muhatap olarak sözleşmeyi imzalar, e-Faturayı keser ve tahsilatı yapar.
- **Ekip Üyeleri (Alt Yüklenici Şahıs Şirketleri):** Ekip üyeleri (mevcut tam zamanlı işlerinden ayrılıp tam odaklandıklarında veya kendi şahıs şirketleri üzerinden yasal olarak fatura kesebildiklerinde) ana şirkete aylık "Yazılım Geliştirme / Sistem Analizi / ERP Danışmanlığı / İş Geliştirme Hizmeti" faturası keser.
- **Hukuki Kritik Uyarı (Muvazaa ve Örtülü İşçilik Riski):** 4857 sayılı İş Kanunu ve SGK mevzuatı gereği, bir alt yüklenicinin fiilen emir-komuta altında mesaiye zorlanan bir işçi gibi değil, **bağımsız eser/hizmet teslim eden alt yüklenici** sözleşmesiyle çalışması, kendi ekipmanını kullanması ve teslimat bazlı hakediş raporuyla fatura kesmesi gerekir. Ayrıca SGK'lı bir çalışan mevcut işyerindeki iş sözleşmesinde "rekabet yasağı" veya "ek iş yasağı" olup olmadığını mutlaka kontrol etmelidir.

### Şeffaf 4 Havuzlu Gelir Paylaşım Modeli (Net Tahsilat Bazlı)

Müşteriden tahsil edilen her **KDV Hariç Net Gelir** (örneğin 100.000 TL), kuruşu kuruşuna aşağıdaki 4 havuza ayrılır:

| Havuz Adı | Oran | Kapsam ve Kullanım Amacı |
| :--- | :--- | :--- |
| 1. Şirket Kasası ve Genel Gider | Yüzde 20 | Vergi rezervi, yazılım lisansları, pazarlama, avukat, nakit pisti |
| 2. Satış ve İş Geliştirme Primi | Yüzde 10 | Projeyi getiren ve kapatan kişiye (genellikle MBA veya referans getiren) |
| 3. Doğrudan Üretim Hakediş Havuzu | Yüzde 60 | Projede fiilen çalışanların ağırlıklı saat/efor puanına göre dağıtım |
| 4. Çekirdek Ortak Kâr Havuzu | Yüzde 10 | Çeyreklik dönemlerde 8 çekirdek kurucu arasında katkı/kıdem payı |

Bu model neden kusursuz çalışır?
- **Nakit Güvenliği:** Her faturanın yüzde 20'si doğrudan şirket kasasında (Reserve) birikir; şirket 6-9 ay içinde kendi Limited/A.Ş. kuruluş ve Teknopark sermayesini dışarıdan borç almadan biriktirir.
- **Satış Motivasyonu:** MBA (veya projeyi getiren herhangi bir mühendis/analist) yüzde 10 net satış primi alır. (Tahsilat gerçekleştikçe ödenir — "tahsil edilmeyen faturadan prim ödenmez" kuralı.)
- **Adil Efor Ödüllendirmesi:** Yüzde 60'lık üretim havuzu eşit bölünmez; o projede kimin kaç saat ve hangi kıdem/rol çarpanıyla çalıştığına göre dağıtılır.

### Rol Çarpanları ve Ağırlıklı Efor Hakediş Formülü

Proje içindeki her saat Jira/Linear/Clockify üzerinden şeffaf biçimde kaydedilir ve PO tarafından haftalık onaylanır. Piyasa rayiçlerine uygun örnek rol ağırlık katsayıları:

| Rol | Kişi | Saatlik Ağırlık Katsayısı | Açıklama |
| :--- | :--- | :--- | :--- |
| Dynamics 365 Uzman Mühendis | 1 | 1,20 | Nadir bulunan ERP uzmanlığı |
| Kıdemli Java/Spring Boot Müh. | 3 | 1,10 | Kurumsal mimari ve entegrasyon |
| Product Owner | 1 | 1,00 | Kapsam, sprint ve müşteri yönetimi |
| İş / Sistem Analisti | 2 | 0,95 | Süreç analizi, BPMN, dokümantasyon, UAT |
| MBA (Proje İçi Danışmanlık) | 1 | 1,00 | ROI, teşvik ve yönetim danışmanlığı saatleri |

**Hakediş Formülü:**
`Üye Proje Puanı = (Onaylı Proje Saati x Rol Katsayısı)`
`Üye Hakediş Tutarı = (Üretim Havuzu [Yüzde 60]) x (Üye Proje Puanı / Toplam Proje Puanı)`

**Somut Örnek:** 50.000 USD'lik (KDV hariç) bir projede:
- 10.000 USD -> Şirket Kasası (Yüzde 20)
- 5.000 USD -> Satış Primi (Yüzde 10; örneğin yüzde 70'i satışı kapatan MBA'ye, yüzde 30'u teknik ön satış desteğine)
- 30.000 USD -> Üretim Havuzu (Yüzde 60; projede 600 ağırlıklı saat harcandıysa saat başına 50 USD hakediş)
- 5.000 USD -> Çeyreklik Çekirdek Havuz (Yüzde 10)

### Gelecekteki Hisse Ortaklığı İçin "Dinamik Vesting" (Slicing Pie Prensibi)

Şahıs şirketi aşamasında şirket hukuken tek kişi üzerine görünse de, 8 kişinin ileride kurulacak A.Ş./Limited şirketteki ortaklık hakları **Kurucu Ortaklar Ön Protokolü (Founders' Pre-Incorporation Agreement)** ile güvence altına alınmalıdır:
- **4 Yıllık Hak Ediş (Vesting) + 1 Yıllık Eşik (Cliff):** İlk 12 ay dolmadan ekipten ayrılan kişi hisse hakkı kazanmaz; yalnızca çalıştığı dönemin nakit hakedişini alır.
- **Yönetim Kurulu ve Karar Alma:** 8 kişilik çekirdek yapıda stratejik kararlar (şirketleşme, büyük yatırım, yeni ortak alımı) nitelikli çoğunlukla (örneğin 8'de 6 oyla) alınır; günlük operasyon yetkisi MBA (Ticari/Finans) ve PO (Teslimat/Ürün) liderliğinde yürütülür.

## 3. 8 Kişilik Ekip İçin Rol Dağılımı ve Pratik Şablon

| Rol | Kişi | Hakediş ve Ortaklık Sistemindeki Sorumluluğu |
| :--- | :--- | :--- |
| MBA Mezunu | 1 | Aylık tahsilat tablosu, 4 havuz dağılımı, fatura onay ve ödeme takibi |
| Product Owner | 1 | Haftalık efor (timesheet) doğrulama ve proje bütçe/saat kontrolü |
| Tüm 8 Çekirdek Üye | 8 | Günlük zaman kaydı girişi, ay sonu fatura kesimi, ön protokol imzası |

### Pratik Şablon: Aylık Hakediş ve Faturalaşma Takvimi

- **Ayın Son İş Günü:** Tüm ekip üyeleri ilgili ayın onaylı zaman kayıtlarını (proje kodu bazlı) sisteme kilitler.
- **Ayın 2. İş Günü:** PO eforları onaylar; MBA müşterilerden o ay tahsil edilmiş faturalara göre 4 Havuz Dağıtım Tablosunu tüm ekiple şeffaf biçimde paylaşır.
- **Ayın 3-5. İş Günü:** Ekip üyeleri kendi hak ediş tutarlarına göre (+ yüzde 20 KDV) alt yüklenici e-Faturalarını ana şirkete keser.
- **Ayın 7. İş Günü:** Ana şirket, alt yüklenici ödemelerini banka üzerinden (açıklamada fatura no belirterek) gerçekleştirir.

## 4. Yaygın Hatalar ve Kritik Riskler

- **Tahsil Edilmeden Dağıtım Yapmak:** Müşteriye fatura kesildi ama para henüz hesaba gelmediyse hakediş dağıtmak ana şirketi anında nakit krizine sokar. Tüm dağıtım **nakit tahsilat bazlı** olmalıdır.
- **Zaman Kaydı (Timesheet) Tutmamak:** "Biz arkadaşız, saat tutmayalım, eşit bölelim" yaklaşımı 3. ayda kırılır. Bir kişi haftada 45 saat çalışırken diğeri 15 saat çalışıyorsa eşit paylaşım yüksek performanslı mühendisleri ekipten soğutur.
- **Yazılı Ön Protokol Olmadan Yola Çıkmak:** Şahıs şirketi tek kişinin TC kimlik numarasına kayıtlıdır. Yazılı bir "Kurucu Ekip İş Birliği ve Şirketleşme Ön Protokolü" yoksa, şirket büyüdüğünde marka, müşteri listesi ve kasadaki birikmiş para üzerinde ciddi hukuki anlaşmazlıklar çıkar.
- **Satış ve İş Geliştirme Emeğini Değersizleştirmek:** Teknik ekipler bazen sadece kod yazılan saatleri değerli görür. Oysa satış olmadan kod yazılacak proje de yoktur; yüzde 10 satış primi bu dengeyi korur.

## 5. Aksiyon Kontrol Listesi

- [ ] 8 kişilik ekip ile 4 Havuzlu Gelir Paylaşım Oranları (20/10/60/10) ve Rol Katsayıları üzerinde mutabakata var.
- [ ] Bir bilişim/ticaret hukuku avukatına "Alt Yüklenici Hizmet Sözleşmesi" ve "Şirketleşme ve Hisse Vesting Ön Protokolü" hazırlatıp 8 kişi imzala.
- [ ] Zaman takibi için tek bir araç (Clockify, Harvest veya Jira Tempo) seçip proje kodlarını tanımla.
- [ ] Aylık şeffaf "4 Havuz Dağıtım Tablosu" şablonunu Google Sheets üzerinde kur.
- [ ] "Tahsilat olmadan prim ve hakediş ödemesi yapılmaz" ilkesini yazılı mali kural haline getir.
