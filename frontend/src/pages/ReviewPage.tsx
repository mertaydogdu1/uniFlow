import { useState } from "react";
import { useNavigate } from "react-router-dom";
import SourceRef from "../components/SourceRef";
import StatusBadge from "../components/StatusBadge";
import { mockAnalysis } from "../mocks/data";
import type { ExtractedItem } from "../types";

// Onay mantığı madde 6'da backend'e taşınacak. Burada yalnızca arayüzün nasıl çalışacağı gösteriliyor.
type Decision = "bekliyor" | "onaylandi" | "duzenlendi" | "reddedildi";

interface ReviewRow {
  key: string;
  category: string;
  item: ExtractedItem;
  decision: Decision;
  value: string;
}

const CATEGORY_LABELS: Record<string, string> = {
  kosul: "Koşul",
  belge: "Belge",
  tarih: "Tarih",
  adim: "Adım",
};

function buildRows(): ReviewRow[] {
  const result = mockAnalysis.result!;
  const groups: [string, ExtractedItem[]][] = [
    ["kosul", result.kosullar],
    ["belge", result.gerekli_belgeler],
    ["tarih", result.son_tarihler],
    ["adim", result.basvuru_adimlari],
  ];
  return groups.flatMap(([category, items]) =>
    items.map((item, index) => ({
      key: `${category}-${index}`,
      category,
      item,
      decision: "bekliyor" as Decision,
      value: item.deger,
    })),
  );
}

export default function ReviewPage() {
  const navigate = useNavigate();
  const [rows, setRows] = useState<ReviewRow[]>(buildRows);
  const [editingKey, setEditingKey] = useState<string | null>(null);

  function update(key: string, changes: Partial<ReviewRow>) {
    setRows((current) => current.map((row) => (row.key === key ? { ...row, ...changes } : row)));
  }

  const pending = rows.filter((row) => row.decision === "bekliyor").length;
  const accepted = rows.filter((row) => row.decision === "onaylandi" || row.decision === "duzenlendi").length;

  return (
    <div className="page">
      <p className="eyebrow">Bilgi inceleme ve onay</p>
      <h1>Bilgileri belgeyle karşılaştır</h1>
      <p className="lead">
        Her bilgiyi kaynak sayfasıyla karşılaştır. Doğruysa onayla, yanlışsa düzelt, gerekmiyorsa çıkar. Yalnızca
        onayladığın bilgiler görev listesine dönüşür.
      </p>

      <div className="review-summary">
        <span>{rows.length} bilgi</span>
        <span>{accepted} onaylı</span>
        <span>{pending} bekliyor</span>
      </div>

      {rows.map((row) => (
        <div key={row.key} className={`item review-item decision-${row.decision}`}>
          <div className="item-head">
            <span className="category">{CATEGORY_LABELS[row.category]}</span>
            <StatusBadge status={row.item.durum} />
          </div>

          {editingKey === row.key ? (
            <input
              className="edit-input"
              value={row.value}
              autoFocus
              onChange={(event) => update(row.key, { value: event.target.value })}
            />
          ) : (
            <p className="item-value">{row.value}</p>
          )}

          <SourceRef page={row.item.kaynak_sayfa} quote={row.item.kaynak_alinti} />

          {row.item.alternatifler.map((alt, index) => (
            <div key={index} className="alternatives">
              <p className="alternatives-title">Çelişen bilgi — doğru olanı seç veya düzelt:</p>
              <button className="link-button" onClick={() => update(row.key, { value: alt.deger, decision: "duzenlendi" })}>
                “{alt.deger}” değerini kullan
              </button>
              <SourceRef page={alt.kaynak_sayfa} quote={alt.kaynak_alinti} />
            </div>
          ))}

          <div className="review-actions">
            {editingKey === row.key ? (
              <button
                className="button small primary"
                onClick={() => {
                  update(row.key, { decision: "duzenlendi" });
                  setEditingKey(null);
                }}
              >
                Kaydet
              </button>
            ) : (
              <>
                <button className="button small primary" onClick={() => update(row.key, { decision: "onaylandi" })}>
                  Onayla
                </button>
                <button className="button small" onClick={() => setEditingKey(row.key)}>
                  Düzenle
                </button>
                <button className="button small danger" onClick={() => update(row.key, { decision: "reddedildi" })}>
                  Çıkar
                </button>
              </>
            )}
            <span className="decision-label">
              {row.decision === "onaylandi" && "✓ Onaylandı"}
              {row.decision === "duzenlendi" && "✓ Düzenlendi"}
              {row.decision === "reddedildi" && "✕ Çıkarıldı"}
            </span>
          </div>
        </div>
      ))}

      <div className="actions">
        <button className="button primary" disabled={pending > 0} onClick={() => navigate("/gorevler")}>
          {pending > 0 ? `Önce ${pending} bilgiyi incele` : `${accepted} bilgiyle görev listesi oluştur`}
        </button>
      </div>
    </div>
  );
}
