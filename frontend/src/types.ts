// Backend'deki şemaların TypeScript karşılığı.
// Kaynak: backend/app/schemas/extraction.py ve backend/app/api/analyses.py — orada değişirse burayı da güncelleyin.

export type ItemStatus = "kesin" | "belirsiz" | "celiskili" | "belirlenemedi";

export interface AlternativeValue {
  deger: string;
  kaynak_sayfa: number;
  kaynak_alinti: string;
}

export interface ExtractedItem {
  deger: string;
  kaynak_sayfa: number | null;
  kaynak_alinti: string | null;
  durum: ItemStatus;
  alternatifler: AlternativeValue[];
}

export interface DeadlineItem extends ExtractedItem {
  tarih: string | null; // YYYY-AA-GG
}

export interface StepItem extends ExtractedItem {
  sira: number;
}

export interface ExtractionResult {
  belge_turu: "burs" | "staj" | "bilinmiyor";
  program_adi: ExtractedItem | null;
  kosullar: ExtractedItem[];
  gerekli_belgeler: ExtractedItem[];
  son_tarihler: DeadlineItem[];
  basvuru_adimlari: StepItem[];
}

export interface Analysis {
  id: number;
  document_id: number;
  status: "basarili" | "basarisiz";
  result: ExtractionResult | null;
}

// Görevler madde 7'de backend'e eklenecek; şimdilik yalnızca prototip için.
export interface Task {
  id: number;
  title: string;
  due_date: string | null;
  kaynak_sayfa: number | null;
  done: boolean;
}

export interface ApplicationSummary {
  analysis_id: number;
  title: string;
  original_filename: string;
  created_at: string;
}
