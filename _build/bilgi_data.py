# Bilgi köşesi yazıları (Instagram "Biliyor muydunuz?" serisinden genişletildi).
# Her yazı: slug, başlık, açıklama, giriş, gövde (HTML), SSS, ilgili hizmet, görsel.
YAZILAR = [
  {
    "slug": "kacak-akim-rolesi-test-butonu",
    "title": "Kaçak Akım Rölesi Nasıl Test Edilir? Test Butonu Rehberi",
    "nav": "Kaçak akım rölesi nasıl test edilir?",
    "desc": "Kaçak akım rölesindeki test butonu ne işe yarar, ne sıklıkla basılmalı, röle atmazsa ne yapılmalı? Üç adımda kaçak akım rölesi testi.",
    "date": "2026-12-02",
    "img": "kacak-akim-test",
    "img_alt": "Siemens kaçak akım rölesi üzerindeki test butonu",
    "lead": "Evinizdeki ya da iş yerinizdeki kaçak akım rölesi, elektrik çarpmasına karşı en önemli koruma elemanıdır. Ama yıllarca hiç çalışmadan bekleyen bir röle, gerektiği an açmayabilir. Bunu anlamanın yolu rölenin önündeki küçük test butonudur.",
    "body": """
<h2>Kaçak akım rölesi ne yapar?</h2>
<p>Kaçak akım rölesi, hattan giden ve geri dönen akımı sürekli karşılaştırır. Arada fark varsa, yani akımın bir kısmı bir insanın vücudu ya da hasarlı bir kablo üzerinden toprağa kaçıyorsa, devreyi milisaniyeler içinde keser. Konutlarda genellikle 30 mA hassasiyetli röleler kullanılır; bu değer insan hayatını korumaya yönelik sınırdır.</p>

<h2>Test butonu ne işe yarar?</h2>
<p>Rölenin önünde "T" ya da "Test" yazan buton, içeride yapay bir kaçak oluşturur. Röle sağlamsa bu kaçağı algılayıp hemen açar. Mekanik parçalar uzun süre hareket etmeden kaldığında sıkışabildiği için düzenli test, rölenin gerçekten çalıştığını gösterir.</p>

<h2>Üç adımda test</h2>
<ol class="steps">
  <li><strong>Test butonuna basın.</strong><span>Rölenin önünde "T" veya "Test" yazan butondur.</span></li>
  <li><strong>Röle hemen atmalı.</strong><span>Kol aşağı iner, o hattaki elektrik kesilir.</span></li>
  <li><strong>Kolu tekrar kaldırın.</strong><span>Elektrik geri gelir, test tamamlanır.</span></li>
</ol>
<p>Testten önce bilgisayar gibi ani kesintiden etkilenebilecek cihazları kapatmanız iyi olur.</p>

<h2>Ne sıklıkla test edilmeli?</h2>
<p>Üreticiler genellikle rölenin <strong>en az 6 ayda bir</strong> test edilmesini önerir. Takvime iki tarih yazmak (örneğin saatlerin değiştiği dönemler) bunu unutmamak için pratik bir yoldur.</p>

<h2>Röle atmadıysa ne yapmalı?</h2>
<p>Test butonuna bastığınız hâlde röle açmıyorsa, röle sizi korumuyor olabilir. Bu durumda röleyi kullanmaya devam etmeyin; bir elektrikçiye kontrol ettirip gerekiyorsa yenisiyle değiştirin. Röle sık sık kendiliğinden atıyorsa da hatta bir kaçak ya da arızalı bir cihaz olabilir; bunun nedeni de ölçümle bulunmalıdır.</p>
""",
    "faq": [
      ("Kaçak akım rölesi ne sıklıkla test edilmeli?", "Üreticilerin genel önerisi en az 6 ayda bir test butonuna basılmasıdır."),
      ("Test butonuna basınca röle atmazsa ne olur?", "Röle kaçak akımı algılamıyor ve sizi korumuyor olabilir. Bir elektrikçiye kontrol ettirip gerekirse röleyi değiştirin."),
      ("Konutta kaç mA kaçak akım rölesi kullanılır?", "Can güvenliği için konutlarda genellikle 30 mA hassasiyetli kaçak akım röleleri kullanılır."),
    ],
    "service": "elektrik-malzemesi",
    "cta": "Kaçak akım rölesi ve sigorta ihtiyacınız ya da kontrol ve montaj için bize ulaşın.",
  },
  {
    "slug": "reaktif-enerji-bedeli-kompanzasyon",
    "title": "Faturada Reaktif Enerji Bedeli Neden Çıkar? Kompanzasyon",
    "nav": "Faturada reaktif bedel neden çıkar?",
    "desc": "Reaktif enerji nedir, faturaya neden ceza olarak yansır, sınırlar ne kadar? Kompanzasyon panosuyla reaktif bedelden kurtulmanın yolu.",
    "date": "2026-12-02",
    "img": "reaktif-bedel",
    "img_alt": "Elektrik faturasında işaretlenmiş reaktif enerji bedeli satırı",
    "lead": "İşletmenizin elektrik faturasında \"reaktif enerji bedeli\" diye bir kalem görüyorsanız, tesisiniz şebekeden izin verilen sınırın üzerinde reaktif enerji çekiyor demektir. Bu bedel çoğu zaman doğru boyutlandırılmış ve bakımlı bir kompanzasyon sistemiyle sıfırlanabilir.",
    "body": """
<h2>Reaktif enerji nedir?</h2>
<p>Motor, kompresör, trafo ve balastlı aydınlatma gibi bobin içeren yükler, çalışırken iş yapan aktif enerjinin yanında bir de manyetik alan oluşturmak için reaktif enerji çeker. Bu enerji iş yapmaz ama şebekeyi ve kabloları gereksiz yere yükler. Bu yüzden dağıtım şirketleri belirli bir oranın üzerindeki reaktif tüketimi faturaya yansıtır.</p>

<h2>Sınırlar ne kadar?</h2>
<p>Sınırlar, aynı dönemdeki aktif tüketime oranla hesaplanır ve kurulu güce göre değişir:</p>
<div class="table-wrap">
<table class="data">
  <thead><tr><th>Kurulu güç</th><th>Endüktif sınır</th><th>Kapasitif sınır</th></tr></thead>
  <tbody>
    <tr><td>50 kVA ve üzeri</td><td>%20</td><td>%15</td></tr>
    <tr><td>50 kVA altı</td><td>%33</td><td>%20</td></tr>
  </tbody>
</table>
</div>
<p>Bu sınırlar kurulu gücü 15 kVA'nın üzerindeki aboneler için geçerlidir; mesken ve aydınlatma aboneleri kapsam dışındadır. Sınır aşıldığında ölçülen reaktif enerjinin tamamı faturaya yansır. Oranlar mevzuatla değişebileceği için güncel değerleri dağıtım şirketinizin faturasından ya da sitesinden de kontrol edin.</p>

<h2>Kompanzasyon nasıl çözer?</h2>
<p>Kompanzasyon panosundaki kondansatörler, yüklerin ihtiyaç duyduğu reaktif enerjiyi tesisin içinde karşılar. Reaktif güç rölesi, tüketime göre kondansatör kademelerini devreye alıp çıkararak oranı sınırların altında tutar. Böylece şebekeden çekilen reaktif enerji azalır ve fatura bedeli ortadan kalkar.</p>

<h2>Neden yine de ceza gelebilir?</h2>
<ul class="ticks">
  <li>Kondansatörler zamanla kapasite kaybeder.</li>
  <li>Tesise yeni makine eklenmiştir, pano yetersiz kalmıştır.</li>
  <li>Reaktif güç rölesinin ayarları yanlıştır.</li>
  <li>Gece ya da hafta sonu az yükte fazla kondansatör devrede kalır ve kapasitif sınır aşılır.</li>
</ul>
<p>Bu yüzden kompanzasyon panosu kurulduktan sonra da periyodik olarak kontrol edilmelidir.</p>
""",
    "faq": [
      ("Reaktif enerji bedeli kimlere yansır?", "Kurulu gücü 15 kVA'nın üzerindeki abonelere yansır; mesken ve aydınlatma aboneleri kapsam dışındadır."),
      ("50 kVA ve üzeri tesislerde reaktif sınırlar nedir?", "Aktif tüketime oranla endüktif %20, kapasitif %15'tir. 50 kVA altında bu oranlar %33 ve %20'dir."),
      ("Kompanzasyon panosu varken neden reaktif ceza gelir?", "Kondansatörlerin kapasite kaybetmesi, yeni yük eklenmesi, rölenin yanlış ayarlanması ya da az yükte fazla kondansatörün devrede kalması nedeniyle sınır aşılabilir."),
    ],
    "service": "pano-tasarim-montaj",
    "cta": "Kompanzasyon panosu kurulumu, kontrolü ya da kondansatör ve reaktif güç rölesi ihtiyacınız için bize ulaşın.",
  },
  {
    "slug": "led-armatur-donusumu-tasarruf",
    "title": "Metal Halide'den LED'e Geçiş: Depoda Tasarruf Hesabı",
    "nav": "LED dönüşümü ne kadar kazandırır?",
    "desc": "400 W metal halide yerine 150 W LED yüksek tavan armatürü: 20 armatürlü bir depoda yıllık kWh farkı, ömür ve bakım avantajları.",
    "date": "2026-12-02",
    "img": "led-donusum",
    "img_alt": "LED dönüşümüyle yüzde 67'ye varan enerji tasarrufu",
    "lead": "Depo, atölye ve fabrikalarda yüksek tavan aydınlatması için uzun yıllar metal halide armatürler kullanıldı. Bunları LED yüksek tavan armatürlerle değiştirmek, aynı aydınlatma ihtiyacı için tüketimi kabaca üçte bire indirebiliyor.",
    "body": """
<h2>Bir depo için hesaplayalım</h2>
<p>Örnek: 20 armatürlü bir depo, günde 12 saat, yılda 300 gün çalışıyor.</p>
<div class="table-wrap">
<table class="data">
  <thead><tr><th>Armatür</th><th>Güç (armatür başına)</th><th>Yıllık tüketim</th></tr></thead>
  <tbody>
    <tr><td>Metal halide</td><td>400 W lamba, balastla yaklaşık 460 W</td><td>33.120 kWh</td></tr>
    <tr><td>LED yüksek tavan</td><td>150 W</td><td>10.800 kWh</td></tr>
  </tbody>
</table>
</div>
<p>Yıllık fark <strong>22.320 kWh</strong>, yani yaklaşık <strong>%67</strong> tasarruf. Kendi tesisiniz için hesap aynı: armatür sayısı × armatür gücü × günlük çalışma saati × yıllık çalışma günü. Bulduğunuz kWh farkını birim elektrik fiyatınızla çarparak yıllık parasal kazancı görebilirsiniz.</p>
<p>Gerçek tasarruf; seçilen armatürün verimine, istenen aydınlık seviyesine ve tavan yüksekliğine göre değişir. Bu yüzden dönüşümden önce mevcut armatürlerin ve ihtiyaç duyulan ışık seviyesinin keşifte belirlenmesi gerekir.</p>

<h2>Kazanç sadece faturada değil</h2>
<ul class="ticks">
  <li><strong>Daha uzun ömür:</strong> LED armatürlerde 50.000 saat ve üzeri ömür verilirken metal halide lambalar yaklaşık 15.000 saattir.</li>
  <li><strong>Anında tam ışık:</strong> Metal halide gibi dakikalarca ısınmayı beklemez; kapatıp açınca hemen tam ışık verir.</li>
  <li><strong>Daha az bakım:</strong> Yüksek tavanda lamba değiştirme ve platform kiralama ihtiyacı azalır.</li>
</ul>
""",
    "faq": [
      ("Metal halide yerine LED kullanınca ne kadar tasarruf edilir?", "400 W metal halide (balastla yaklaşık 460 W) yerine 150 W LED kullanıldığında tüketim yaklaşık %67 azalır; 20 armatürlü, günde 12 saat çalışan bir depoda bu yılda 22.320 kWh demektir."),
      ("LED armatürün ömrü ne kadardır?", "LED yüksek tavan armatürlerinde 50.000 saat ve üzeri ömür verilir; metal halide lambalar yaklaşık 15.000 saattir."),
    ],
    "service": "elektrik-taahhut",
    "cta": "Deponuz ya da fabrikanız için keşif ve LED dönüşüm teklifi almak için bize ulaşın.",
  },
  {
    "slug": "sarj-istasyonu-kacak-akim-rolesi",
    "title": "Şarj İstasyonunda Hangi Kaçak Akım Rölesi Kullanılmalı?",
    "nav": "Şarj istasyonunda hangi kaçak akım rölesi?",
    "desc": "Elektrikli araç şarj istasyonunda Tip AC röle neden yetmez? Tip A + 6 mA DC, Tip B ve Tip B-EV farkı ve güvenli kurulumun üç adımı.",
    "date": "2026-12-02",
    "img": "sarj-kacak-akim",
    "img_alt": "6 mA üzeri DC kaçak akım sıradan röleyi kör edebilir",
    "lead": "Elektrikli araç şarj ederken doğru akım (DC) kaçakları oluşabilir. 6 mA'yı aşan bir DC kaçak, sıradan kaçak akım rölesinin algılama yeteneğini bozabilir; röle, asıl tehlike anında açmayabilir. Bu yüzden şarj hattında röle seçimi sıradan bir prizden farklıdır.",
    "body": """
<h2>Şarj hattında hangi koruma?</h2>
<div class="table-wrap">
<table class="data">
  <thead><tr><th>Röle tipi</th><th>Ne algılar?</th><th>Şarj için</th></tr></thead>
  <tbody>
    <tr><td>Tip AC</td><td>Yalnızca AC kaçak akımı</td><td>Uygun değil</td></tr>
    <tr><td>Tip A + 6 mA DC algılama</td><td>AC ve darbeli DC; düz DC kaçakları ayrı bir modül algılar</td><td>Uygun</td></tr>
    <tr><td>Tip B / Tip B-EV</td><td>AC ve DC kaçakları birlikte</td><td>Uygun</td></tr>
  </tbody>
</table>
</div>
<p>Birçok şarj cihazının (wallbox) içinde 6 mA DC kaçak algılama modülü bulunur; bu durumda hatta Tip A röle kullanılabilir. Cihazda bu modül yoksa Tip B röle gerekir. Hangisinin gerektiği, şarj cihazının teknik belgesinden kontrol edilmelidir. Her şarj noktası kendi 30 mA kaçak akım korumasıyla beslenmelidir.</p>

<h2>Güvenli kurulum üç adımda</h2>
<ol class="steps">
  <li><strong>Ayrı hat ve sigorta.</strong><span>Her şarj noktası kendi devresinden beslenir, başka yüklerle paylaşılmaz.</span></li>
  <li><strong>Doğru kablo kesiti.</strong><span>Şarj saatlerce tam yükte sürdüğü için kesit bu süreye göre hesaplanır.</span></li>
  <li><strong>Topraklama ölçümü.</strong><span>Kurulumdan sonra topraklama ölçülür ve raporlanır.</span></li>
</ol>
""",
    "faq": [
      ("Elektrikli araç şarjında Tip AC kaçak akım rölesi yeterli mi?", "Hayır. Tip AC röle DC kaçakları algılamaz ve 6 mA üzeri DC kaçak rölenin çalışmasını bozabilir. Tip A + 6 mA DC algılama ya da Tip B röle kullanılmalıdır."),
      ("Şarj cihazında 6 mA DC algılama varsa hangi röle kullanılır?", "Şarj cihazının içinde 6 mA DC kaçak algılama modülü varsa hatta Tip A kaçak akım rölesi kullanılabilir; yoksa Tip B gerekir."),
      ("Şarj istasyonu ayrı hattan mı beslenmeli?", "Evet. Her şarj noktası kendi sigortası ve 30 mA kaçak akım korumasıyla ayrı bir devreden beslenmelidir."),
    ],
    "service": "elektrik-taahhut",
    "cta": "Şarj istasyonu keşfi, kurulumu ya da Tip A / Tip B kaçak akım rölesi için bize ulaşın.",
  },
]
