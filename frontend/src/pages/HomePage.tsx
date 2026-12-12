import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { mockApplications } from "../mocks/data";

// Backend'deki sınırlarla aynı (backend/app/config.py). Asıl kontrol backend'de yapılır.
const MAX_UPLOAD_MB = 10;

export default function HomePage() {
  const navigate = useNavigate();
  const [file, setFile] = useState<File | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  function handleFile(selected: File | undefined) {
    setError(null);
    setFile(null);
    if (!selected) return;
    if (!selected.name.toLowerCase().endsWith(".pdf")) {
      setError("Yalnızca PDF dosyaları yüklenebilir.");
      return;
    }
    if (selected.size > MAX_UPLOAD_MB * 1024 * 1024) {
      setError(`Dosya çok büyük. En fazla ${MAX_UPLOAD_MB} MB yüklenebilir.`);
      return;
    }
    setFile(selected);
  }

  function startAnalysis() {
    // Prototip: gerçek yükleme yerine kısa bir bekleme sonrası örnek analize gidiyoruz.
    // Backend'e bağlanınca: POST /api/documents, ardından POST /api/documents/{id}/analyses.
    setLoading(true);
    setTimeout(() => navigate("/analiz/1"), 1200);
  }

  return (
    <div className="page">
      <h1>Başvuru yönergeni yükle</h1>
      <p className="lead">
        Burs veya staj başvuru yönergesini PDF olarak yükle. Koşulları, gerekli belgeleri, son tarihleri ve başvuru
        adımlarını kaynak sayfalarıyla birlikte çıkaralım.
      </p>

      <label
        className={`dropzone ${file ? "dropzone-ready" : ""}`}
        onDragOver={(event) => event.preventDefault()}
        onDrop={(event) => {
          event.preventDefault();
          handleFile(event.dataTransfer.files[0]);
        }}
      >
        <input type="file" accept="application/pdf,.pdf" onChange={(event) => handleFile(event.target.files?.[0])} />
        {file ? (
          <>
            <strong>{file.name}</strong>
            <span>{(file.size / 1024 / 1024).toFixed(2)} MB · değiştirmek için tıkla</span>
          </>
        ) : (
          <>
            <strong>PDF dosyasını buraya sürükle veya seçmek için tıkla</strong>
            <span>Yalnızca metin tabanlı PDF · en fazla {MAX_UPLOAD_MB} MB · en fazla 30 sayfa</span>
          </>
        )}
      </label>

      {error && <p className="error">{error}</p>}

      <button className="button primary" disabled={!file || loading} onClick={startAnalysis}>
        {loading ? "Analiz ediliyor…" : "Analizi başlat"}
      </button>

      <p className="hint">
        Yüklediğin dosya analizden sonra saklanmaz. Kişisel bilgi (kimlik, gelir, iletişim) içeren belgeler yükleme.
      </p>

      <section className="section">
        <h2>Önceki başvuruların</h2>
        {mockApplications.length === 0 ? (
          <p className="muted">Henüz başvuru yok.</p>
        ) : (
          <ul className="list">
            {mockApplications.map((application) => (
              <li key={application.analysis_id}>
                <Link to={`/analiz/${application.analysis_id}`}>{application.title}</Link>
                <span className="muted">
                  {application.original_filename} · {application.created_at}
                </span>
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}
