import { Link } from "react-router-dom";
import ItemCard from "../components/ItemCard";
import { mockAnalysis } from "../mocks/data";
import type { ExtractedItem } from "../types";

function Section({ title, items, numbered }: { title: string; items: ExtractedItem[]; numbered?: boolean }) {
  return (
    <section className="section">
      <h2>
        {title} <span className="count">{items.length}</span>
      </h2>
      {items.length === 0 ? (
        <p className="muted">Belgede bu başlıkta bilgi bulunamadı.</p>
      ) : (
        items.map((item, index) => <ItemCard key={index} item={item} prefix={numbered ? `${index + 1}.` : undefined} />)
      )}
    </section>
  );
}

export default function AnalysisPage() {
  // Prototip: URL'deki id'den bağımsız olarak örnek analiz gösterilir.
  const result = mockAnalysis.result;
  if (!result) return <p className="error">Analiz sonucu bulunamadı.</p>;

  const allItems = [
    ...(result.program_adi ? [result.program_adi] : []),
    ...result.kosullar,
    ...result.gerekli_belgeler,
    ...result.son_tarihler,
    ...result.basvuru_adimlari,
  ];
  const needsAttention = allItems.filter((item) => item.durum !== "kesin").length;

  return (
    <div className="page">
      <p className="eyebrow">Analiz sonuçları · {result.belge_turu === "burs" ? "Burs" : "Staj"} başvurusu</p>
      <h1>{result.program_adi?.deger ?? "Program adı belgede bulunamadı"}</h1>

      {needsAttention > 0 && (
        <div className="callout warning">
          <strong>{needsAttention} bilgi dikkat istiyor.</strong> Belirsiz, çelişkili veya belgede bulunamayan bilgiler
          kesin kabul edilmedi. Bunları resmi belgeden kontrol et.
        </div>
      )}

      <Section title="Başvuru koşulları" items={result.kosullar} />
      <Section title="Gerekli belgeler" items={result.gerekli_belgeler} />
      <Section title="Önemli tarihler" items={result.son_tarihler} />
      <Section title="Başvuru adımları" items={result.basvuru_adimlari} numbered />

      <div className="actions">
        <Link className="button primary" to={`/analiz/${mockAnalysis.id}/inceleme`}>
          Bilgileri incele ve onayla
        </Link>
      </div>
    </div>
  );
}
