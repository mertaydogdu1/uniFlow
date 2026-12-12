**UNIFLOW AI**

Gereksinim Analizi, MVP Kapsamı  
ve Sistem Akış Diyagramları

*Öğrenci Başvuru Süreçleri Asistanı*

Üniversite AI Stüdyo Kulübü  
Proje Çalışma Dokümanı

# Doküman Hakkında

Bu doküman, UniFlow AI projesinin revize proje fikir dokümanındaki kapsam esas alınarak hazırlanmıştır. Üç temel çıktıyı bir araya getirir: gereksinim analizi, ilk çalışan sürümün (MVP) kapsamı ve sistemin ana/AI analiz akış diyagramları.

İlk sürüm; Türkçe, metin tabanlı PDF başvuru yönergelerine odaklanır. Temel çıktı; kaynaklarıyla birlikte sunulan başvuru özeti, uygunluk kontrol bilgileri ve takip edilebilir görevlerdir.

# İçindekiler

- 1\. Proje Tanımı ve Kapsam

- 2\. Gereksinim Analizi

- 3\. MVP – Minimum Viable Product

- 4\. Ana Sistem Akış Diyagramı

- 5\. AI Analiz Alt Akış Diyagramı

- 6\. Teknik Bileşenler ve Veri Akışı

- 7\. MVP Başarı ve Test Ölçütleri

- 8\. Geliştirme Sırası ve Açık Kararlar

# 1. Proje Tanımı ve Kapsam

## 1.1. Projenin amacı

UniFlow AI, üniversite öğrencilerinin burs ve staj başvurularında karşılaştığı uzun ve karmaşık yönergeleri anlaşılır, kaynakları gösterilen ve takip edilebilir adımlara dönüştüren yapay zekâ destekli bir web uygulamasıdır.

## 1.2. Çözülen problem

Başvuru koşulları, gelir veya sınıf şartları, gerekli evraklar, teslim biçimi ve son tarihler aynı belgenin farklı bölümlerinde bulunabilir. Öğrencinin bu bilgileri elle bulması ve kişisel yapılacaklar listesine dönüştürmesi zaman alır; önemli bir koşulun veya tarihin gözden kaçması başvuruyu aksatabilir.

## 1.3. Hedef kullanıcılar

- Burs başvurusu yapacak üniversite öğrencileri.

- Staj başvurusu yapacak üniversite öğrencileri.

## 1.4. İlk sürüm sınırları

| **Kapsam başlığı** | **İlk sürüm kararı**                                                                       |
|--------------------|--------------------------------------------------------------------------------------------|
| Dil                | Türkçe                                                                                     |
| Belge türü         | Metin tabanlı PDF başvuru yönergeleri                                                      |
| Öncelikli senaryo  | Tercihen burs başvurusu; staj aynı akışın ikinci örneği                                    |
| Temel çıktı        | Kaynaklı başvuru özeti, kontrol listesi ve takip edilebilir görevler                       |
| Ürünün vaadi       | Başvurunun kabulünü garanti etmez; öğrencinin süreci düzenli takip etmesine yardımcı olur. |

# 2. Gereksinim Analizi

## 2.1. Fonksiyonel gereksinimler

| **ID** | **Gereksinim**            | **Açıklama**                                                                                            |
|--------|---------------------------|---------------------------------------------------------------------------------------------------------|
| FR-01  | PDF yükleme               | Kullanıcı, burs veya staj başvuru yönergesini PDF olarak yükleyebilmelidir.                             |
| FR-02  | PDF metin çıkarma         | Sistem, desteklenen PDF dosyasındaki metni sayfa bilgileriyle birlikte çıkarabilmelidir.                |
| FR-03  | Bilgi çıkarımı            | Sistem; başvuru koşullarını, gerekli belgeleri, son tarihleri ve başvuru adımlarını belirlemelidir.     |
| FR-04  | Kaynak gösterimi          | Önemli çıkarımların yanında mümkün olduğunda ilgili sayfa veya bölüm referansı gösterilmelidir.         |
| FR-05  | Belgeye dayalı soru-cevap | Kullanıcı, yüklediği belge hakkında sınırlı sorular sorabilmeli; yanıtlar belge içeriğine dayanmalıdır. |
| FR-06  | Kullanıcı incelemesi      | Kullanıcı, çıkarılan bilgileri inceleyebilmeli, düzenleyebilmeli ve onaylayabilmelidir.                 |
| FR-07  | Görev oluşturma           | Onaylanan bilgiler, başvuru sürecini takip etmeye yarayan görev listesine dönüştürülmelidir.            |
| FR-08  | Görev durumu takibi       | Kullanıcı görevleri tamamlandı olarak işaretleyebilmeli ve durumlarını görebilmelidir.                  |
| FR-09  | Belirsizlik bildirimi     | Belgede bulunmayan veya çelişkili bilgiler kesinmiş gibi sunulmamalı; kullanıcıya bildirilmelidir.      |

## 2.2. Fonksiyonel olmayan gereksinimler

| **ID**                     | **Gereksinim**                                                                                                     |
|----------------------------|--------------------------------------------------------------------------------------------------------------------|
| NFR-01 – Güvenilirlik      | Önemli bilgiler mümkün olduğunda kaynak belge ve sayfa/bölüm referansıyla ilişkilendirilmelidir.                   |
| NFR-02 – Gizlilik          | Yüklenen dosyalar yalnızca analiz için gerekli süre boyunca tutulmalı; saklama ve silme politikası açıklanmalıdır. |
| NFR-03 – Güvenlik          | API anahtarları istemci tarafında tutulmamalı, sunucu tarafında güvenli biçimde yönetilmelidir.                    |
| NFR-04 – Performans        | PDF analizi kullanıcı açısından makul bir sürede tamamlanmalıdır; işlem süresi testlerde ölçülmelidir.             |
| NFR-05 – Kullanılabilirlik | PDF yükleme, sonuçları inceleme ve görev takibi basit ve anlaşılır arayüzlerle sunulmalıdır.                       |
| NFR-06 – Ölçeklenebilirlik | İlk sürüm dar kapsamlı olsa da ileride yeni başvuru ve belge türlerinin eklenmesine uygun tasarlanmalıdır.         |
| NFR-07 – Maliyet kontrolü  | Dosya boyutu, sayfa sayısı ve AI istekleri için sınırlar belirlenmeli; belge başına maliyet izlenmelidir.          |

## 2.3. Sistem girdileri ve çıktıları

| **Girdiler**                                 | **Sistem çıktıları**                                  |
|----------------------------------------------|-------------------------------------------------------|
| Kullanıcının yüklediği PDF başvuru yönergesi | Başvuru koşulları ve gerekli belgeler                 |
| PDF içindeki tarih ve başvuru adımları       | Kaynak sayfası/bölümüyle birlikte tarihler ve adımlar |
| Kullanıcının belge hakkındaki soruları       | Belgeye dayalı, sınırlı soru-cevap yanıtları          |
| Kullanıcının düzeltme ve onayları            | Onaylanmış başvuru bilgileri ve görev listesi         |
| Görevlerin tamamlanma durumları              | Başvuru ilerleme ve tamamlanma durumu                 |

## 2.4. Temel iş kuralları

- Sistem yalnızca yüklenen belgenin desteklediği bilgileri kesin bilgi olarak sunmalıdır.

- Kaynağı gösterilemeyen önemli bir bilgi kesin sonuç olarak gösterilmemelidir.

- Çelişkili tarihler veya koşullar sessizce birleştirilmemeli; kullanıcıya inceleme uyarısı verilmelidir.

- Uygunluk konusunda yeterli bilgi yoksa sonuç “belirlenemedi” olarak belirtilmelidir.

- AI tarafından çıkarılan bilgiler, görev listesine dönüşmeden önce kullanıcı tarafından kontrol edilmelidir.

- Başvuruya ilişkin nihai karar ve başvuruyu gönderme sorumluluğu kullanıcıda kalmalıdır.

# 3. MVP – Minimum Viable Product

MVP, tek bir gerçek kullanıcı problemini baştan sona çözebilen en küçük çalışan sürümdür. UniFlow AI için MVP'nin amacı, öğrencinin Türkçe bir burs başvuru PDF'sini yüklemesi, önemli bilgileri kaynaklarıyla incelemesi ve onayladığı bilgileri görev listesi olarak takip edebilmesidir.

## 3.1. MVP kapsamındaki özellikler

| **Özellik**                                    | **MVP'de?** | **Öncelik** |
|------------------------------------------------|-------------|-------------|
| PDF yükleme ve metin çıkarma                   | Evet        | Çok yüksek  |
| Başvuru koşullarını çıkarma                    | Evet        | Çok yüksek  |
| Gerekli belgeleri çıkarma                      | Evet        | Çok yüksek  |
| Son tarihleri ve başvuru adımlarını çıkarma    | Evet        | Çok yüksek  |
| Sayfa/bölüm kaynak referansı gösterme          | Evet        | Çok yüksek  |
| Belgeye dayalı sınırlı soru-cevap              | Evet        | Orta        |
| Bilgileri kullanıcıya onaylatma ve düzenletme  | Evet        | Çok yüksek  |
| Onaylanan bilgileri görev listesine dönüştürme | Evet        | Çok yüksek  |
| Görevleri tamamlandı olarak işaretleme         | Evet        | Yüksek      |
| Belgede bulunmayan bilgiyi açıkça belirtme     | Evet        | Çok yüksek  |

## 3.2. MVP dışında bırakılacak özellikler

- Mobil uygulama.

- E-posta ve takvim entegrasyonları.

- Otomatik başvuru gönderme.

- Kullanıcı profiline göre otomatik ve kesin uygunluk kararı.

- Çok sayıda dosya formatı desteği.

- Gelişmiş OCR ve taranmış PDF desteği.

- Karmaşık çoklu ajan mimarisi.

Bu özellikler ilk sürümün güvenilirliği kanıtlandıktan ve kullanıcı ihtiyacı doğrulandıktan sonra değerlendirilebilir.

## 3.3. MVP'nin temel ekranları

| **Ekran**               | **İçerik**                                                                         |
|-------------------------|------------------------------------------------------------------------------------|
| 1\. Ana sayfa           | PDF yükleme alanı, analiz başlatma ve varsa önceki başvurulara erişim.             |
| 2\. Analiz sonuçları    | Başvuru koşulları, gerekli belgeler, son tarihler, adımlar ve kaynak referansları. |
| 3\. Bilgi inceleme/onay | AI çıktısını karşılaştırma, düzenleme ve onaylama.                                 |
| 4\. Görev takibi        | Onaylanmış başvuru adımlarını listeleme ve tamamlanma durumunu güncelleme.         |

## 3.4. Örnek kullanıcı senaryosu

1.  Kullanıcı, başvurmak istediği burs programının resmi PDF yönergesini yükler.

2.  Sistem PDF metnini ve sayfa bilgilerini çıkarır.

3.  AI; başvuru tarihini, koşulları, gerekli belgeleri ve başvuru yöntemini belirler.

4.  Her önemli bilginin yanında ilgili sayfa veya bölüm referansı gösterilir.

5.  Kullanıcı sonuçları kaynak belgeyle karşılaştırır; bilgileri onaylar veya düzeltir.

6.  Onaylanan bilgiler, belge hazırlama ve başvuru formunu doldurma gibi görevlere dönüştürülür.

7.  Kullanıcı görevleri tamamladıkça işaretler ve başvuru sürecinin durumunu takip eder.

# 4. Ana Sistem Akış Diyagramı

Aşağıdaki diyagram, kullanıcının PDF yüklemesinden başvuru görevlerini takip etmesine kadar olan temel ürün akışını gösterir. Geçersiz PDF ve metin çıkarma hatası gibi durumlar da akışa dahil edilmiştir.

> _Ana akış diyagramı orijinal Word dosyasında görsel olarak duruyor; Mermaid hâli docs/akis.md içinde hazırlanacak (Geliştirme Sırası madde 2)._

Not: Kullanıcı bilgileri onaylamazsa düzenleme ekranına geri döner. Onaylanan bilgiler görev listesine dönüştürülür. Görevlerin tamamlanma durumu kullanıcı tarafından takip edilir.

# 5. AI Analiz Alt Akış Diyagramı

Bu alt akış, PDF metninin AI tarafından nasıl işleneceğini ve sonuçların kullanıcıya sunulmadan önce hangi kontrollerden geçeceğini açıklar.

> _AI analiz alt akış diyagramı orijinal Word dosyasında görsel olarak duruyor; Mermaid hâli docs/akis.md içinde hazırlanacak (Geliştirme Sırası madde 2)._

AI çıktısında kaynak referansı bulunmayan veya belgeyle ilişkilendirilemeyen bilgiler belirsiz olarak işaretlenmelidir. Çelişkili bilgiler kullanıcıya uyarı olarak gösterilmelidir.

# 6. Teknik Bileşenler ve Veri Akışı

| **Katman**     | **Öneri**                             | **Görev**                                                                                  |
|----------------|---------------------------------------|--------------------------------------------------------------------------------------------|
| Frontend       | React veya Next.js                    | PDF yükleme, analiz sonuçları, onay ekranı ve görev listesi.                               |
| Backend        | Python ve FastAPI                     | API uçları, dosya işleme, kullanıcı akışı ve veri yönetimi.                                |
| PDF işleme     | PDF metin çıkarma kütüphanesi         | Metni ve sayfa numaralarını koruyarak çıkarma.                                             |
| AI             | LLM API                               | Koşul, tarih, evrak ve adımları yapılandırılmış biçimde çıkarma.                           |
| Belge arama    | İlk aşamada metin parçalama ve arama  | Kullanıcı sorusuyla ilgili belge bölümlerini bulma; ihtiyaç doğrulanırsa RAG/vektör arama. |
| Veritabanı     | PostgreSQL veya daha basit MVP çözümü | Kullanıcı onayları, analiz kayıtları ve görev durumlarını saklama.                         |
| Sürüm kontrolü | Git ve GitHub                         | Kodun ekip içinde yönetilmesi ve sürümlenmesi.                                             |

## 6.1. Önerilen veri akışı

1.  Frontend, PDF dosyasını backend'e gönderir.

9.  Backend dosyanın türünü, boyutunu ve desteklenen sınırlar içinde olup olmadığını kontrol eder.

10. PDF işleme katmanı metni sayfa bilgileriyle birlikte çıkarır.

11. Metin uygun parçalara ayrılır ve gerekli bölümler AI modeline gönderilir.

12. AI, önceden belirlenmiş alanlarda yapılandırılmış çıktı üretir.

13. Doğrulama katmanı alanları ve kaynak referanslarını kontrol eder; eksik veya çelişkili bilgileri işaretler.

14. Frontend analiz sonuçlarını kullanıcıya sunar.

15. Kullanıcı onayladıktan sonra bilgiler görev listesine kaydedilir.

# 7. MVP Başarı ve Test Ölçütleri

İlk değerlendirme için 5–10 farklı resmi, kamuya açık veya sentetik başvuru yönergesiyle küçük bir test seti hazırlanabilir. Her belge için beklenen koşullar, tarihler, evraklar ve kaynak sayfaları ekip tarafından önceden işaretlenmelidir.

| **Ölçüt**               | **Değerlendirme yöntemi**                                                   |
|-------------------------|-----------------------------------------------------------------------------|
| Koşul çıkarım doğruluğu | Belgede bulunan önemli başvuru koşullarının ne kadarının doğru çıkarıldığı. |
| Belge/evrak çıkarımı    | Gerekli belgelerin doğru ve eksiksiz listelenme oranı.                      |
| Tarih doğruluğu         | Çıkarılan tarihin belge metni ve bağlamıyla eşleşmesi.                      |
| Kaynak doğruluğu        | Gösterilen sayfa veya bölümün ilgili bilgiyi gerçekten desteklemesi.        |
| Desteksiz yanıt oranı   | Belgede karşılığı olmayan bilgilerin yanıt olarak sunulma sıklığı.          |
| Görev listesi faydası   | Test kullanıcısının başvuru adımlarını daha kolay takip edip edemediği.     |
| Maliyet ve hız          | Belge başına ortalama API maliyeti ve işlem süresi.                         |

## 7.1. Test yaklaşımı

- İlk testlerde gerçek kimlik, gelir veya iletişim bilgisi içeren kişisel belgeler kullanılmamalıdır.

- Her test PDF'si için ekip tarafından hazırlanmış referans cevaplar bulunmalıdır.

- AI çıktıları yalnızca genel izlenimle değil, bu referans cevaplarla karşılaştırılmalıdır.

- Yanlış çıkarımlar, eksik kaynaklar, işlem süresi ve maliyet kayıt altına alınmalıdır.

# 8. Geliştirme Sırası ve Açık Kararlar

| **Sıra** | **Çalışma**                                       | **Teslimat**                                              |
|----------|---------------------------------------------------|-----------------------------------------------------------|
| 1        | Gereksinim analizi ve MVP kapsamını kesinleştirme | Onaylanmış gereksinim listesi ve ilk senaryo              |
| 2        | Akış ve veri tasarımı                             | Sistem akışı, AI alt akışı ve veritabanı taslağı          |
| 3        | Arayüz prototipi                                  | Ana sayfa, analiz, onay ve görev ekranları                |
| 4        | PDF yükleme ve metin çıkarma                      | Sayfa bilgisini koruyan çalışan PDF işleme                |
| 5        | AI bilgi çıkarımı                                 | Koşul, evrak, tarih ve adımların yapılandırılmış çıktısı  |
| 6        | Kaynak doğrulama ve kullanıcı onayı               | Kaynak referansları, belirsizlik uyarıları ve düzenleme   |
| 7        | Görev listesi ve takip                            | Onaylanan bilgilerden görev oluşturma ve durum güncelleme |
| 8        | Pilot test ve iyileştirme                         | 5–10 belgeyle test, hata ve maliyet değerlendirmesi       |

## 8.1. İlk ekip toplantısında netleştirilecek kararlar

- İlk pilot senaryo burs başvurusu mu, staj başvurusu mu olacak? Öneri: burs başvurusu.

- Testte kullanılacak ilk 5–10 resmi veya sentetik PDF hangileri olacak?

- Ekip üyeleri hangi teknik alanlardan sorumlu olacak?

- API ve barındırma için ayrılabilecek üst bütçe nedir?

- Yüklenen dosyalar nerede ve ne kadar süre tutulacak; silme işlemi nasıl yapılacak?

- İlk pilotta başarı sayılacak ölçülebilir hedefler neler olacak?

# Sonuç

UniFlow AI MVP'sinin başarısı, çok sayıda özellik sunmasından ziyade tek bir öğrenci problemini güvenilir biçimde çözmesine bağlıdır. Bu nedenle ilk sürüm; Türkçe metin tabanlı PDF işleme, kaynaklı bilgi çıkarımı, kullanıcı onayı ve görev takibi üzerine kurulmalıdır. Otomatik başvuru gönderimi ve dış servis entegrasyonları gibi özellikler, temel akış test edildikten sonraki aşamalara bırakılmalıdır.

**UniFlow AI • AI Stüdyo Kulübü**
