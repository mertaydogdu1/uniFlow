import type { ExtractedItem } from "../types";
import SourceRef from "./SourceRef";
import StatusBadge from "./StatusBadge";

// Çıkarılan tek bir bilgiyi; durumu, kaynağı ve (varsa) çelişen değerleriyle gösterir.
export default function ItemCard({ item, prefix }: { item: ExtractedItem; prefix?: string }) {
  return (
    <div className={`item item-${item.durum}`}>
      <div className="item-head">
        <span className="item-value">
          {prefix && <span className="item-prefix">{prefix}</span>}
          {item.deger}
        </span>
        <StatusBadge status={item.durum} />
      </div>
      <SourceRef page={item.kaynak_sayfa} quote={item.kaynak_alinti} />
      {item.alternatifler.length > 0 && (
        <div className="alternatives">
          <p className="alternatives-title">Belgede çelişen diğer bilgi:</p>
          {item.alternatifler.map((alt, index) => (
            <div key={index} className="alternative">
              <span className="item-value">{alt.deger}</span>
              <SourceRef page={alt.kaynak_sayfa} quote={alt.kaynak_alinti} />
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
