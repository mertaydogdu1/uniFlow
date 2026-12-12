# UniFlow AI — Veri Modeli

MVP'de SQLite ve SQLModel kullanılıyor. Tablolar PostgreSQL'e geçişe uygun tutuldu: yalnızca standart tipler
(int, text, datetime, date, json) kullanılıyor ve SQLite'a özgü bir özelliğe dayanılmıyor.

Kod karşılığı: `backend/app/models/` (veritabanı) ve `backend/app/schemas/extraction.py` (AI çıktı şeması).

## İlişki diyagramı

```mermaid
erDiagram
    documents ||--o{ document_pages : "sayfaları"
    documents ||--o{ analyses : "analizleri"
    analyses ||--o{ extracted_items : "çıkarılan bilgiler"
    documents ||--o{ tasks : "görevleri"
    extracted_items |o--o{ tasks : "kaynağı olduğu görevler"

    documents {
        int id PK
        string original_filename
        int size_bytes
        int page_count
        string status "metin_cikarildi | analiz_edildi | hata"
        datetime created_at
    }
    document_pages {
        int id PK
        int document_id FK
        int page_number "1'den başlar"
        text text
        int char_count
    }
    analyses {
        int id PK
        int document_id FK
        string status "basarili | basarisiz"
        string provider
        string model
        string prompt_version
        int input_tokens
        int output_tokens
        int duration_ms
        json result_json "şemaya uyan ham çıktı"
        string error_message
        datetime created_at
    }
    extracted_items {
        int id PK
        int analysis_id FK
        string category "program | kosul | belge | tarih | adim"
        text deger
        int kaynak_sayfa "boş olabilir"
        text kaynak_alinti "boş olabilir"
        string durum "kesin | belirsiz | celiskili | belirlenemedi"
        date tarih "yalnızca tarih kategorisi"
        int sira "yalnızca adim kategorisi"
        json alternatifler "celiskili ise diğer değerler"
        string review_status "bekliyor | onaylandi | duzenlendi | reddedildi"
        text user_value "kullanıcının düzelttiği değer"
        datetime reviewed_at
    }
    tasks {
        int id PK
        int document_id FK
        int extracted_item_id FK "boş olabilir"
        string title
        date due_date
        string status "yapilacak | tamamlandi"
        datetime created_at
        datetime completed_at
    }
```

## Tablolar

### `documents` — yüklenen belge

Yüklenen PDF dosyasının kendisi **saklanmaz**: dosya bellekte açılır, metni çıkarılır ve atılır (NFR-02).
Bu tabloda yalnızca dosyanın üst bilgisi durur.

| Alan | Açıklama |
|---|---|
| `original_filename` | Kullanıcının yüklediği dosyanın adı (yalnızca gösterim için) |
| `size_bytes`, `page_count` | Sınır kontrolü ve maliyet takibi için (NFR-07) |
| `status` | `metin_cikarildi` → `analiz_edildi`; hata durumunda `hata` |

### `document_pages` — sayfa metinleri (FR-02)

Her sayfa ayrı satırdır; böylece her bilginin kaynağı sayfa numarasıyla gösterilebilir (FR-04).
`(document_id, page_number)` ikilisi tekildir.

### `analyses` — bir AI çalıştırması

Bir belge birden fazla kez analiz edilebilir (ör. istem değişince). Maliyet takibi için her çağrının
token sayıları, sağlayıcı/model adı ve süresi burada tutulur (NFR-07).
`prompt_version`, sonuçların hangi istemle üretildiğini karşılaştırmak için (pilot test, madde 8).

### `extracted_items` — çıkarılan tek bir bilgi (FR-03, FR-04, FR-09)

AI çıktısındaki her öğe bir satırdır. Değişmez kurallar:

- `durum = kesin` ise `kaynak_sayfa` ve `kaynak_alinti` dolu olmak zorundadır.
- `durum = celiskili` ise `alternatifler` en az bir değer içerir; her alternatifin kendi kaynağı vardır.
- `review_status`, `user_value`, `reviewed_at` alanları **madde 6** (kullanıcı onayı) içindir.
  Şimdilik tabloda var ama her zaman `bekliyor` değerindedir.

### `tasks` — görev (FR-07, FR-08) — **madde 7, henüz kodlanmadı**

Yalnızca `review_status` değeri `onaylandi` veya `duzenlendi` olan bilgilerden oluşturulur.
`extracted_item_id`, görevin hangi bilgiden geldiğini gösterir. Kullanıcının elle eklediği görevlerde boş kalır.

## AI çıktı şeması

AI modelinden beklenen JSON, Pydantic modeli olarak `backend/app/schemas/extraction.py` dosyasında tanımlı
(`ExtractionResult`). Özet:

```json
{
  "belge_turu": "burs",
  "program_adi": { "deger": "...", "kaynak_sayfa": 1, "kaynak_alinti": "...", "durum": "kesin", "alternatifler": [] },
  "kosullar":         [ { "deger": "...", "kaynak_sayfa": 2, "kaynak_alinti": "...", "durum": "kesin", "alternatifler": [] } ],
  "gerekli_belgeler": [ { "...": "aynı yapı" } ],
  "son_tarihler":     [ { "...": "aynı yapı", "tarih": "2027-03-15" } ],
  "basvuru_adimlari": [ { "...": "aynı yapı", "sira": 1 } ]
}
```

## Açık kararlar (ekip)

- Sayfa metinleri ve analiz sonuçları ne kadar süre tutulacak? (NFR-02 — şu an süresiz; dosyanın kendisi hiç saklanmıyor.)
- Kullanıcı hesabı / oturum: MVP'de tek kullanıcı varsayılıyor; `documents` tablosuna ileride `user_id` eklenebilir.
