# UniFlow AI — Sistem Akışları

Bu dosya, `docs/gereksinimler.md` bölüm 4 ve 5'teki akış diyagramlarının Mermaid hâlidir.
Orijinal diyagramlar Word dosyasında görsel olarak duruyordu; buradakiler metin açıklamalarından yeniden çizildi.
GitHub, Mermaid bloklarını doğrudan diyagram olarak gösterir.

Renk / etiket anlamları:

- **Madde 4–5** (şu an kodlanan): yükleme, metin çıkarma, AI çıkarımı.
- **Madde 6–7** (sonra kodlanacak): kaynak doğrulama, kullanıcı onayı, görev oluşturma ve takip.

## 1. Ana sistem akışı

Kullanıcının PDF yüklemesinden görevlerini takip etmesine kadar olan temel ürün akışı.
Geçersiz PDF ve metin çıkarma hataları akışa dahildir.

```mermaid
flowchart TD
    A([Kullanıcı ana sayfayı açar]) --> B[Burs/staj yönergesini PDF olarak yükler]
    B --> C{Dosya geçerli mi?<br/>PDF mi, ≤ 10 MB, ≤ 30 sayfa}
    C -- Hayır --> C1[Anlaşılır hata mesajı:<br/>tür / boyut / sayfa sınırı]
    C1 --> B
    C -- Evet --> D[Metni sayfa numarasıyla çıkar]
    D --> E{Metin çıkarılabildi mi?}
    E -- Hayır --> E1[Hata: PDF metin içermiyor<br/>taranmış olabilir, OCR desteklenmiyor]
    E1 --> B
    E -- Evet --> F[Yüklenen dosya silinir<br/>yalnızca sayfa metinleri kalır]
    F --> G[[AI analiz alt akışı<br/>bkz. bölüm 2]]
    G --> H{Analiz başarılı mı?}
    H -- Hayır --> H1[Hata mesajı, tekrar deneme seçeneği]
    H1 --> G
    H -- Evet --> I[Analiz sonuçları ekranı:<br/>koşullar, belgeler, tarihler, adımlar + kaynaklar]
    I --> J[Bilgi inceleme / onay ekranı]
    J --> K{Kullanıcı onaylıyor mu?}
    K -- Hayır --> L[Bilgiyi düzenler veya reddeder]
    L --> J
    K -- Evet --> M[Onaylanan bilgiler görev listesine dönüşür]
    M --> N[Görev takibi ekranı]
    N --> O[Kullanıcı görevleri tamamlandı olarak işaretler]
    O --> N

    classDef sonra fill:#eee,stroke:#999,stroke-dasharray: 4 3,color:#555;
    class J,K,L,M,N,O sonra;
```

Kesikli çizgili kutular madde 6–7'de kodlanacak. Bu aşamada arayüz prototipinde (madde 3) mock veriyle gösterilir.

Notlar:

- Kullanıcı bilgileri onaylamazsa düzenleme ekranına geri döner.
- AI çıktısı, kullanıcı onaylamadan **asla** görev listesine dönüşmez.
- Her ekranda "Başvurunun kabulü garanti edilmez; son karar sizindir." uyarısı bulunur.

## 2. AI analiz alt akışı

PDF metninin AI tarafından nasıl işlendiği ve sonuçların kullanıcıya sunulmadan önce hangi kontrollerden geçtiği.

```mermaid
flowchart TD
    A([Sayfa numaralı metin]) --> B[Metni sayfa etiketleriyle birleştir<br/>=== SAYFA n ===]
    B --> C[İstemi hazırla:<br/>kurallar + JSON şeması + belge metni]
    C --> D[llm.py üzerinden model çağrısı<br/>yapılandırılmış JSON çıktı]
    D --> D1[Kullanılan token sayısını logla<br/>ve analiz kaydına yaz]
    D1 --> E{Çıktı JSON şemasına<br/>uyuyor mu?}
    E -- Hayır --> E1[Analiz 'basarisiz' olarak kaydedilir<br/>kullanıcıya hata gösterilir]
    E -- Evet --> F{Her bilginin kaynak sayfası<br/>ve alıntısı var mı?}
    F -- Hayır --> F1[durum = belirsiz<br/>kesin gösterilmez]
    F -- Evet --> G{Alıntı gerçekten o sayfada geçiyor mu?<br/>madde 6}
    G -- Hayır --> F1
    G -- Evet --> H{Aynı konuda farklı değerler var mı?<br/>örn. iki farklı son tarih}
    H -- Evet --> H1[durum = celiskili<br/>tüm değerler kaynaklarıyla gösterilir]
    H -- Hayır --> I[durum = kesin]
    F1 --> J[Sonuçları kaydet ve ekrana gönder]
    H1 --> J
    I --> J
    K[Belgede hiç geçmeyen bilgi<br/>örn. son tarih yok] --> K1[durum = belirlenemedi]
    K1 --> J

    classDef sonra fill:#eee,stroke:#999,stroke-dasharray: 4 3,color:#555;
    class G sonra;
```

Kurallar (bkz. `CLAUDE.md` → Değişmez iş kuralları):

- Model yalnızca belgede geçen bilgiyi çıkarır, kendi bilgisinden ekleme yapmaz.
- Çıkarılan her bilgi `deger`, `kaynak_sayfa`, `kaynak_alinti`, `durum` alanlarını taşır.
- Kaynağı olmayan bilgi `belirsiz` olur. Bu kural şemada da zorlanır (`backend/app/schemas/extraction.py`).
- Çelişkili bilgiler birleştirilmez; `celiskili` işaretlenir ve `alternatifler` listesinde hepsi kaynağıyla gösterilir.
- Alıntının o sayfada gerçekten geçip geçmediğinin kontrolü (kutu G) madde 6'da eklenecek.
- MVP'de belge en fazla 30 sayfa olduğu için metin tek çağrıda gönderilir. Parçalama gerekirse
  `backend/app/services/extraction.py` içinde eklenir.
