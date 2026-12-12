# UniFlow AI

Burs ve staj başvuru yönergelerini (Türkçe, metin tabanlı PDF) kaynakları gösterilen bir özete,
kontrol listesine ve takip edilebilir görevlere dönüştüren web uygulaması. İSTÜN AI Stüdyo kulübü projesi.

> Başvurunun kabulü garanti edilmez; son karar kullanıcıdadır.

- Gereksinimler: [docs/gereksinimler.md](docs/gereksinimler.md)
- Sistem akışları: [docs/akis.md](docs/akis.md)
- Veri modeli: [docs/veri-modeli.md](docs/veri-modeli.md)
- Claude Code proje talimatları: [CLAUDE.md](CLAUDE.md)

## Kurulum

### Backend (Python 3.11+)

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy ..\.env.example .env
uvicorn app.main:app --reload
```

API belgeleri: http://localhost:8000/docs

### Testler

```powershell
cd backend
.venv\Scripts\python -m pytest
```

### Frontend (Node 20+)

```powershell
cd frontend
npm install
npm run dev
```

Arayüz: http://localhost:5173

## Çalışma kuralları

- `main` dalına doğrudan commit atılmaz; her iş `feature/<kisa-ad>` dalında yapılır ve Pull Request ile birleşir.
- Commit önekleri: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`.
- Her iş bir Trello kartına karşılık gelir; PR açıklamasında kart adı anılır.
