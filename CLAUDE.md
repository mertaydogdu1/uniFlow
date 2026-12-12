# UniFlow AI — Proje Talimatları

Bu dosya Claude Code için proje talimatıdır. Bir karar değişirse önce burayı güncelleyin.

## Proje özeti

UniFlow AI, üniversite öğrencilerinin burs ve staj başvuru yönergelerini (Türkçe, metin tabanlı PDF)
kaynakları gösterilen bir özete, kontrol listesine ve takip edilebilir görevlere dönüştüren bir web uygulamasıdır.
İSTÜN AI Stüdyo kulübü projesidir. Ayrıntılı gereksinimler: `docs/gereksinimler.md` (FR-01…FR-09, NFR-01…NFR-07).
Bir işe başlamadan önce ilgili gereksinimi oradan oku; gereksinimle çelişen bir şey yapman gerekiyorsa önce sor.

İlk pilot senaryo: **burs başvurusu**. Staj, aynı akışın ikinci örneği olarak sonra eklenecek.

## Şu anki aşama: Geliştirme Sırası 2–5

Sadece aşağıdaki dört madde üzerinde çalışıyoruz (sıra `docs/gereksinimler.md` bölüm 8):

2. **Akış ve veri tasarımı**
   - `docs/akis.md`: ana sistem akışı ve AI analiz alt akışı, Mermaid diyagramı olarak
     (orijinal diyagramlar Word dosyasında görsel; metin açıklamalarından yeniden çiz).
   - `docs/veri-modeli.md`: tablolar (belge, sayfa, analiz, çıkarılan bilgi, görev) ve ilişkileri.
   - AI çıktısının JSON şeması (Pydantic modeli olarak `backend/app/schemas/`).
3. **Arayüz prototipi**
   - 4 ekran: Ana sayfa (PDF yükleme), Analiz sonuçları, Bilgi inceleme/onay, Görev takibi.
   - Bu aşamada sahte (mock) veriyle çalışsın; backend'e bağlanma 4–5 bitince.
4. **PDF yükleme ve metin çıkarma**
   - `POST /api/documents`: dosya türü (yalnızca PDF), boyut ve sayfa sınırı kontrolü.
   - Metin **sayfa numarasıyla birlikte** çıkarılmalı (FR-02). Taranmış/metinsiz PDF'de anlaşılır hata ver.
5. **AI bilgi çıkarımı**
   - Koşullar, gerekli belgeler, son tarihler, başvuru adımları → yapılandırılmış JSON.
   - Her çıkarılan bilgide kaynak sayfa ve kısa kaynak alıntısı bulunmalı (FR-04).

**Kapsam dışı (şimdilik dokunma):** kaynak doğrulama katmanı ve onay mantığı (madde 6), görev oluşturma/takip
mantığı (madde 7), pilot test (madde 8). Bunlara uygun bir zemin hazırla ama kodlama.
MVP dışında kalanlar hiç yapılmayacak: mobil uygulama, e-posta/takvim entegrasyonu, otomatik başvuru gönderme,
kesin uygunluk kararı, PDF dışı formatlar, OCR, çoklu ajan mimarisi.

## Teknoloji (ekip kararı — değişirse burayı güncelleyin)

- Backend: Python 3.11+, FastAPI, Pydantic
- PDF: PyMuPDF (sayfa numarasını korumak için)
- AI: LLM API, yapılandırılmış (JSON) çıktı. Tüm model çağrıları tek bir yerden geçer: `backend/app/services/llm.py`.
  Sağlayıcı ve model adı koda gömülmez, `.env` içinden okunur.
- Veritabanı: MVP için SQLite + SQLModel; ileride PostgreSQL'e geçişe uygun tut.
- Frontend: React + Vite + TypeScript
- Test: pytest (backend)

Yeni bir kütüphane/bağımlılık eklemeden önce neden gerektiğini söyle ve onay iste.

## Klasör yapısı

```
backend/
  app/
    api/        # FastAPI router'ları
    services/   # pdf.py, llm.py, extraction.py
    schemas/    # Pydantic modelleri (AI çıktı şeması dahil)
    models/     # veritabanı modelleri
  tests/
    fixtures/   # yalnızca sentetik / kamuya açık örnek PDF'ler
frontend/
  src/
    pages/      # 4 ekran
    components/
    mocks/      # prototip için sahte veri
docs/
  gereksinimler.md
  akis.md
  veri-modeli.md
```

## Değişmez iş kuralları

Bunlar ürünün temel vaadidir; hiçbir kod bunları çiğnememeli:

- Sistem yalnızca yüklenen belgede geçen bilgiyi kesin bilgi olarak sunar. Model kendi bilgisinden ekleme yapmaz.
- Çıkarılan her bilgi şu alanları taşır: `deger`, `kaynak_sayfa`, `kaynak_alinti`, `durum`
  (`kesin` | `belirsiz` | `celiskili` | `belirlenemedi`).
- Kaynağı gösterilemeyen bilgi `belirsiz` olarak işaretlenir, kesin gösterilmez.
- Çelişkili tarih veya koşullar sessizce birleştirilmez; ikisi de kaynağıyla gösterilir ve `celiskili` işaretlenir.
- Uygunluk için yeterli bilgi yoksa sonuç `belirlenemedi` olur.
- AI çıktısı, kullanıcı onaylamadan görev listesine dönüşmez.
- Arayüzde "başvurunun kabulü garanti edilmez" mesajı bulunur; son karar kullanıcıdadır.

## Güvenlik ve gizlilik

- API anahtarları yalnızca backend'de, `.env` dosyasında. `.env` asla commit edilmez; `.env.example` güncel tutulur.
- Frontend hiçbir zaman AI API'sine doğrudan istek atmaz.
- Testlerde gerçek kimlik, gelir veya iletişim bilgisi içeren belge kullanılmaz.
- Yüklenen dosyalar analizden sonra silinir; dosya boyutu ve sayfa sayısı için üst sınır sabitleri tanımlanır
  (başlangıç değeri: 10 MB, 30 sayfa — ekip değiştirebilir).
- Her AI çağrısında kullanılan token sayısı loglanır (belge başına maliyet takibi, NFR-07).

## Kod yazma tarzı

- Ekibin çoğu başlangıç seviyesinde: kodu basit ve okunur tut, "zekice" kısa yollardan kaçın.
- Değişken, fonksiyon ve dosya adları İngilizce; kod yorumları ve kullanıcıya görünen metinler Türkçe.
- Karmaşık bir yer yazdığında neden öyle yaptığını bir-iki satır yorumla açıkla.
- Büyük bir işe başlamadan önce kısa bir plan yaz ve onay bekle; sonra küçük adımlarla ilerle.
- Yazdığın backend kodu için test ekle ve çalıştır.

## Ekip çalışması: GitHub ve Trello

- `main` dalına doğrudan commit atılmaz. Her iş için `feature/<kisa-ad>` dalı açılır, Pull Request ile birleşir.
- Commit mesajları: `feat:`, `fix:`, `docs:`, `test:`, `refactor:` önekleriyle, kısa ve Türkçe olabilir.
- Her iş bir Trello kartına karşılık gelir. Kart adı belli değilse sor. Commit/PR açıklamasında kart adını an.
- Bir iş bitince şunları ver:
  1. Ne yapıldı (2–3 madde)
  2. Nasıl çalıştırılır / test edilir
  3. Trello kartına yapıştırılacak 1–2 satırlık özet
- Projede birden fazla kişi çalışıyor: başkasının alanındaki dosyaları gereksiz yere değiştirme,
  büyük yeniden düzenlemeler yapmadan önce sor.

## Komutlar

- Backend kurulumu: `cd backend; python -m venv .venv; .venv\Scripts\pip install -r requirements.txt; copy ..\.env.example .env`
- Backend'i çalıştırma: `cd backend; .venv\Scripts\uvicorn app.main:app --reload` (API belgeleri: http://localhost:8000/docs)
- Testler: `cd backend; .venv\Scripts\python -m pytest`
- Frontend: `cd frontend; npm install; npm run dev` (http://localhost:5173), derleme kontrolü: `npm run build`
- Sentetik örnek PDF'i yeniden üretme: `cd backend; .venv\Scripts\python tests\fixtures\make_sample_pdf.py`
- LLM sağlayıcısı henüz seçilmedi: `.env` içinde `LLM_PROVIDER=fake` (gerçek API çağırmaz, boş sonuç döner).
