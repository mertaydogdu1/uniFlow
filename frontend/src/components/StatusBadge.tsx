import type { ItemStatus } from "../types";

const LABELS: Record<ItemStatus, string> = {
  kesin: "Kesin",
  belirsiz: "Belirsiz",
  celiskili: "Çelişkili",
  belirlenemedi: "Belgede yok",
};

const HINTS: Record<ItemStatus, string> = {
  kesin: "Belgede açıkça yazıyor; kaynağı gösteriliyor.",
  belirsiz: "Kaynağı gösterilemedi veya ifade net değil. Belgeden kontrol edin.",
  celiskili: "Belgede birbiriyle çelişen bilgiler var. Hepsi kaynağıyla gösteriliyor.",
  belirlenemedi: "Bu bilgi belgede bulunamadı.",
};

export default function StatusBadge({ status }: { status: ItemStatus }) {
  return (
    <span className={`badge badge-${status}`} title={HINTS[status]}>
      {LABELS[status]}
    </span>
  );
}
