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
  {
    "slug": "50-hz-alternatif-akim-dogru-akim",
    "title": "50 Hz Ne Demek? Alternatif Akım ile Doğru Akım Farkı",
    "nav": "50 Hz ne demek? AC ve DC farkı",
    "desc": "Prizdeki elektrik neden saniyede 100 kez yön değiştirir? 230 V 50 Hz şebeke, Edison ile Tesla'nın akım savaşları ve doğru akımın bugün kullanıldığı yerler.",
    "date": "2026-12-02",
    "img": "akim-savaslari",
    "img_alt": "Prizdeki elektrik saniyede 100 kez yön değiştirir: 50 Hz",
    "lead": "Türkiye'de prizlerdeki elektrik 230 V ve 50 Hz'dir. 50 Hz, akımın her saniye 50 tam dalga yaptığı, yani saniyede 100 kez yön değiştirdiği anlamına gelir. Bu yüzden şebeke elektriğine alternatif akım (AC) denir.",
    "body": """
<h2>50 Hz ve 230 V ne anlama gelir?</h2>
<p>Alternatif akımda gerilim sürekli artı ile eksi arasında salınır. Bir tam dalgada akım bir yöne akar, sonra ters yöne döner; 50 Hz'de bu dalga saniyede 50 kez tekrarlanır ve akım saniyede 100 kez yön değiştirir.</p>
<p>230 V ise bu salınan gerilimin etkin (RMS) değeridir: aynı ısıyı üreten doğru akım gerilimine eşdeğerdir. Dalganın tepe noktası yaklaşık 325 V'a çıkar (230 × √2). Avrupa'nın büyük bölümü de 50 Hz kullanır; ABD gibi bazı ülkeler 60 Hz kullanır. Bu yüzden yurt dışından gelen bazı motorlu cihazlarda etiketteki frekansa bakmak gerekir.</p>

<h2>1880'ler: akım savaşları</h2>
<div class="table-wrap">
<table class="data">
  <thead><tr><th>Konu</th><th>Edison</th><th>Tesla ve Westinghouse</th></tr></thead>
  <tbody>
    <tr><td>Akım türü</td><td>Doğru akım (DC)</td><td>Alternatif akım (AC)</td></tr>
    <tr><td>Güçlü yanı</td><td>Basit, dönemin lamba ve motorlarına uygun</td><td>Trafo ile gerilim kolayca yükseltilip düşürülebilir</td></tr>
    <tr><td>Zayıf yanı</td><td>Uzak mesafeye taşımak zor, kayıplar yüksek</td><td>Dönemin teknolojisiyle ölçüm ve motor tasarımı daha karmaşık</td></tr>
  </tbody>
</table>
</div>
<p>Kazanan alternatif akım oldu. Sebebi trafo: elektrik santralden yüksek gerilimle, düşük akımla taşınır, böylece hatlardaki ısı kaybı azalır; kullanıldığı yerde trafo ile tekrar 230 V'a düşürülür. Bugün dünyadaki şebekelerin neredeyse tamamı alternatif akımla çalışır.</p>

<h2>Doğru akım bitti mi? Hayır</h2>
<ul class="ticks">
  <li><strong>Telefon ve bilgisayar:</strong> Şarj adaptörü prizdeki AC'yi cihazın kullandığı DC'ye çevirir.</li>
  <li><strong>Güneş paneli ve batarya:</strong> Panel doğru akım üretir, batarya doğru akım depolar. Evde ya da şebekede kullanmak için inverter bunu AC'ye çevirir.</li>
  <li><strong>Elektrikli araçlar:</strong> Batarya doğru akımla şarj olur. Evdeki AC şarjda çevirme işini araç yapar, hızlı şarj istasyonları ise doğrudan DC verir.</li>
  <li><strong>Pano ve otomasyon:</strong> PLC, röle bobinleri ve sensörler çoğunlukla 24 V DC ile beslenir.</li>
</ul>
<p>Doğru akımın bu kadar yaygınlaşması tesisat tarafında da yeni ihtiyaçlar doğurdu. Örneğin şarj istasyonlarında DC kaçakları algılayabilen kaçak akım rölesi gerekir; bunu <a href="/bilgi/sarj-istasyonu-kacak-akim-rolesi/">şarj istasyonu rehberimizde</a> anlattık.</p>
""",
    "faq": [
      ("50 Hz ne demek?", "Akımın her saniye 50 tam dalga yaptığı, yani saniyede 100 kez yön değiştirdiği anlamına gelir. Türkiye'de şebeke 230 V, 50 Hz'dir."),
      ("Alternatif akım ile doğru akım arasındaki fark nedir?", "Doğru akım (DC) hep aynı yönde akar; alternatif akım (AC) sürekli yön değiştirir. Şebeke AC'dir, pil, batarya ve güneş panelleri ise DC ile çalışır."),
      ("Şebekede neden alternatif akım kullanılır?", "Alternatif akımın gerilimi trafo ile kolayca yükseltilip düşürülebilir. Elektrik yüksek gerilimle taşındığında hatlardaki kayıp azalır, kullanılacağı yerde 230 V'a düşürülür."),
    ],
    "service": "proje-muhendislik",
    "cta": "Elektrik tesisatı ve proje işleriniz için bize ulaşın.",
  },
  {
    "slug": "kuslar-neden-carpilmaz",
    "title": "Kuşlar Yüksek Gerilim Hattında Neden Çarpılmaz?",
    "nav": "Kuşlar neden çarpılmaz?",
    "desc": "Kuşlar çıplak yüksek gerilim teline konduğunda neden çarpılmaz? Akımın gerilim farkı olan yolu seçmesi, iki ayak arasındaki milivoltlar ve tehlikeli durumlar.",
    "date": "2026-12-18",
    "img": "kuslar-carpilmaz",
    "img_alt": "Kuşlar yüksek gerilim hattına konduğunda neden çarpılmaz: iki ayağı arasındaki fark yaklaşık 0 V",
    "lead": "Yüksek gerilim hatlarına konan kuşlar çarpılmaz, çünkü iki ayağı da aynı iletkenin üzerindedir ve ayakları arasındaki gerilim farkı neredeyse sıfırdır. Akım, gerilim farkı olan yolu izler; kuşun vücudunda böyle bir fark olmadığı için akım iletkende yoluna devam eder.",
    "body": """
<h2>Akım, gerilim farkı olan yolu seçer</h2>
<p>Elektrik akımının bir cisimden geçmesi için o cismin iki ucu arasında gerilim farkı olması gerekir. Hattaki gerilim çok yüksek olsa da önemli olan, kuşun iki ayağı arasındaki farktır.</p>
<p>Küçük bir hesap: havai hatlarda kullanılan bir alüminyum iletkenin direnci kabaca kilometre başına 0,1 ohm civarındadır. Kuşun ayakları arasında 5 santimetre olduğunu ve hattan 400 amper geçtiğini düşünelim:</p>
<div class="table-wrap">
<table class="data">
  <thead><tr><th>Büyüklük</th><th>Değer</th></tr></thead>
  <tbody>
    <tr><td>İki ayak arasındaki iletken direnci</td><td>0,1 Ω/km × 0,00005 km = 0,000005 Ω</td></tr>
    <tr><td>İki ayak arasındaki gerilim farkı</td><td>400 A × 0,000005 Ω = 0,002 V (2 milivolt)</td></tr>
  </tbody>
</table>
</div>
<p>Hat kaç kilovolt olursa olsun, kuşun ayakları arasında kalan fark birkaç milivolttur. Bu fark kuşun vücudundan anlamlı bir akım geçirmeye yetmez; akım, direnci çok daha düşük olan iletkenin içinden akmaya devam eder.</p>

<h2>Tel çıplak olsa bile</h2>
<p>Şehirlerarası havai hatlardaki iletkenler çoğu zaman yalıtımsızdır. Yalıtımı tellerin arasındaki hava ve direklerdeki izolatörler sağlar. Kuşu koruyan şey telin kaplaması değil, yukarıdaki fiziktir.</p>

<h2>Kuş ne zaman çarpılır?</h2>
<ul class="ticks">
  <li><strong>İki farklı tele aynı anda değerse:</strong> Kanatlarını açan büyük bir kuş iki faz iletkenine birden dokunursa devre kuşun üzerinden tamamlanır.</li>
  <li><strong>Tel ile direğe aynı anda değerse:</strong> Topraklı bir direk ya da konsol ile gerilimli tel arasında köprü olmak da aynı sonucu doğurur.</li>
</ul>
<p>Bu yüzden bazı hatlarda iletkenlerin ve izolatörlerin üzerine koruma kapakları takılır, kuşların güvenle konabileceği tünekler yapılır.</p>

<h2>Aynı kural insanlar için de geçerli</h2>
<p>İnsan vücudu da tıpkı kuşunki gibi, iki noktası arasında gerilim farkı oluştuğunda akım geçirir. Yerde duran bir insan gerilimli bir iletkene dokunduğunda ayakları toprakla temas ettiği için akım vücudun üzerinden toprağa akar. Evdeki <a href="/bilgi/kacak-akim-rolesi-test-butonu/">kaçak akım rölesi</a> tam da bu durumu algılayıp devreyi keser.</p>
<p>Enerji hatlarına asla yaklaşmayın. Uçurtma, olta, uzun merdiven ya da metal çubuk gibi cisimlerle hatların yakınında çalışmayın; yüksek gerilimde ark, tele dokunmadan da oluşabilir.</p>
""",
    "faq": [
      ("Kuşlar elektrik telinde neden çarpılmaz?", "İki ayağı da aynı iletkenin üzerinde olduğu için ayakları arasındaki gerilim farkı birkaç milivolttur. Gerilim farkı olmadığından akım kuşun vücuduna sapmaz, iletkende yoluna devam eder."),
      ("Kuşlar hangi durumda çarpılır?", "Kanatları veya vücuduyla iki farklı faz iletkenine ya da gerilimli tel ile topraklı direğe aynı anda dokunduğunda devre kuşun üzerinden tamamlanır ve çarpılır."),
      ("İnsan tek tele asılırsa çarpılır mı?", "Toprakla ya da başka bir iletkenle teması varsa çarpılır. Yüksek gerilimde ark dokunmadan da oluşabildiği için enerji hatlarına hiçbir koşulda yaklaşılmamalıdır."),
    ],
    "service": "elektrik-taahhut",
    "cta": "Güvenli elektrik tesisatı için bize ulaşın.",
  },
  {
    "slug": "dunyada-kac-cesit-priz-var",
    "title": "Dünyada Kaç Çeşit Priz Var? Türkiye'de Hangisi Kullanılıyor?",
    "nav": "Dünyada kaç çeşit priz var?",
    "desc": "Dünyada A'dan O'ya 15 fiş-priz tipi var. Türkiye'de kullanılan Schuko (F) ve Europlug (C), 230 V 50 Hz şebeke ve yurt dışında adaptör ile gerilim farkı.",
    "date": "2026-12-18",
    "img": "priz-cesitleri",
    "img_alt": "Dünyada 15 farklı fiş ve priz tipi var, A'dan O'ya harflerle adlandırılıyor",
    "lead": "Dünyada 15 farklı fiş ve priz tipi kullanılıyor; bunlar A'dan O'ya harflerle adlandırılıyor. Türkiye'de topraklı Schuko (F tipi) priz ve ona takılabilen topraksız Europlug (C tipi) fiş kullanılıyor; şebeke 230 V ve 50 Hz.",
    "body": """
<h2>En yaygın fiş ve priz tipleri</h2>
<div class="table-wrap">
<table class="data">
  <thead><tr><th>Tip</th><th>Görünüş</th><th>Nerelerde kullanılıyor</th></tr></thead>
  <tbody>
    <tr><td>A</td><td>İki yassı pim, topraksız</td><td>ABD, Kanada, Japonya</td></tr>
    <tr><td>B</td><td>İki yassı pim ve yuvarlak toprak pimi</td><td>ABD, Kanada</td></tr>
    <tr><td>C (Europlug)</td><td>İki yuvarlak pim, topraksız</td><td>Türkiye ve Avrupa'nın büyük bölümü</td></tr>
    <tr><td>F (Schuko)</td><td>İki yuvarlak pim, yanlarda topraklama kontakları</td><td>Türkiye, Almanya ve Avrupa'nın büyük bölümü</td></tr>
    <tr><td>G</td><td>Üç dikdörtgen pim, sigortalı fiş</td><td>İngiltere, İrlanda</td></tr>
    <tr><td>I</td><td>Açılı iki yassı pim ve toprak pimi</td><td>Avustralya, Çin</td></tr>
  </tbody>
</table>
</div>

<h2>Türkiye'de hangisi kullanılıyor?</h2>
<ul class="ticks">
  <li><strong>Schuko (F tipi):</strong> İki yuvarlak pimi ve yanlarda topraklama kontakları var. Evlerde ve iş yerlerinde kullanılan topraklı prizler bu tiptir.</li>
  <li><strong>Europlug (C tipi):</strong> Topraksız, iki pimli ince fiş. Şarj adaptörü gibi küçük cihazlarda kullanılır ve F tipi prize de takılabilir.</li>
  <li><strong>230 V, 50 Hz:</strong> Avrupa'nın büyük bölümüyle aynı şebeke değerleri. 50 Hz'in ne anlama geldiğini <a href="/bilgi/50-hz-alternatif-akim-dogru-akim/">ayrı bir yazıda</a> anlattık.</li>
</ul>

<h2>Yurt dışına giderken dikkat</h2>
<ul class="ticks">
  <li><strong>Farklı priz:</strong> İngiltere G tipi, ABD A ve B tipi priz kullanıyor. Cihazınızı takabilmek için bir adaptör gerekir.</li>
  <li><strong>Farklı gerilim:</strong> Bazı ülkelerde şebeke 100–127 V. Adaptör yalnızca fişin şeklini uydurur, gerilimi değiştirmez. Cihazınızın etiketinde "100–240 V" yazıyorsa her yerde çalışır; yalnızca 230 V yazıyorsa düşük gerilimli ülkelerde düzgün çalışmayabilir. Tersine, 110–120 V için yapılmış bir cihazı Türkiye'de doğrudan prize takmak cihaza zarar verir.</li>
</ul>

<h2>Evde topraklı priz neden önemli?</h2>
<p>Schuko prizin yanlardaki topraklama kontakları, metal gövdeli bir cihazda kaçak oluştuğunda akımı toprağa ileterek kaçak akım rölesinin devreyi kesmesini sağlar. Topraklaması yapılmamış ya da eski tip topraksız prizler bu korumayı sağlamaz. Viko ve Schneider Electric'in topraklı priz serileri <a href="/elektrik-malzemesi/">mağazamızda</a> stokta; prizlerin topraklamasını kontrol ettirmek ve tesisatı yenilemek için de bize ulaşabilirsiniz.</p>
""",
    "faq": [
      ("Dünyada kaç çeşit priz var?", "Uluslararası sınıflandırmada A'dan O'ya harflerle adlandırılan 15 farklı fiş-priz tipi bulunuyor."),
      ("Türkiye'de hangi priz tipi kullanılıyor?", "Türkiye'de topraklı Schuko (F tipi) priz kullanılıyor. Topraksız Europlug (C tipi) fişler de bu prizlere takılabiliyor. Şebeke 230 V ve 50 Hz."),
      ("Yurt dışında adaptör yeterli mi?", "Adaptör yalnızca fişin şeklini uydurur. Cihazın etiketinde 100–240 V yazıyorsa adaptör yeterlidir; yalnızca 230 V yazıyorsa 100–127 V kullanılan ülkelerde gerilim dönüştürücü gerekebilir."),
    ],
    "service": "elektrik-malzemesi",
    "cta": "Topraklı ve güvenli priz tesisatı için bize ulaşın.",
  },
]