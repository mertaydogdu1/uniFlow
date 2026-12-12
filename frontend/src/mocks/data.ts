// Prototip için sahte veri. backend/tests/fixtures/ornek_burs_yonergesi.pdf (sentetik) belgesine göre hazırlandı.
// Bilerek her durumdan örnek içerir: kesin, belirsiz, celiskili, belirlenemedi.

import type { Analysis, ApplicationSummary, Task } from "../types";

export const mockAnalysis: Analysis = {
  id: 1,
  document_id: 1,
  status: "basarili",
  result: {
    belge_turu: "burs",
    program_adi: {
      deger: "Örnek Vakfı 2027 Lisans Bursu",
      kaynak_sayfa: 1,
      kaynak_alinti: "Örnek Vakfı 2027 Lisans Bursu",
      durum: "kesin",
      alternatifler: [],
    },
    kosullar: [
      {
        deger: "Türkiye'deki bir üniversitede örgün lisans öğrencisi olmak",
        kaynak_sayfa: 1,
        kaynak_alinti: "Türkiye'deki bir üniversitede örgün lisans öğrencisi olmak.",
        durum: "kesin",
        alternatifler: [],
      },
      {
        deger: "Genel not ortalaması 4 üzerinden en az 2,50 olmak",
        kaynak_sayfa: 1,
        kaynak_alinti: "Genel not ortalaması 4 üzerinden en az 2,50 olmak.",
        durum: "kesin",
        alternatifler: [],
      },
      {
        deger: "Başka bir kurumdan karşılıksız burs almıyor olmak",
        kaynak_sayfa: 1,
        kaynak_alinti: "Başka bir kurumdan karşılıksız burs almıyor olmak.",
        durum: "kesin",
        alternatifler: [],
      },
      {
        deger: "Gelir şartı",
        kaynak_sayfa: null,
        kaynak_alinti: null,
        durum: "belirlenemedi",
        alternatifler: [],
      },
    ],
    gerekli_belgeler: [
      {
        deger: "Güncel tarihli öğrenci belgesi (e-Devlet çıktısı kabul edilir)",
        kaynak_sayfa: 2,
        kaynak_alinti: "Güncel tarihli öğrenci belgesi (e-Devlet çıktısı kabul edilir).",
        durum: "kesin",
        alternatifler: [],
      },
      {
        deger: "Not dökümü (transkript)",
        kaynak_sayfa: 2,
        kaynak_alinti: "Not dökümü (transkript).",
        durum: "kesin",
        alternatifler: [],
      },
      {
        deger: "Bir sayfalık niyet mektubu",
        kaynak_sayfa: 2,
        kaynak_alinti: "Bir sayfalık niyet mektubu.",
        durum: "kesin",
        alternatifler: [],
      },
    ],
    son_tarihler: [
      {
        deger: "Başvuru başlangıcı: 1 Şubat 2027",
        kaynak_sayfa: 3,
        kaynak_alinti: "Başvurular 1 Şubat 2027 tarihinde başlar",
        durum: "kesin",
        alternatifler: [],
        tarih: "2027-02-01",
      },
      {
        deger: "Son başvuru: 15 Mart 2027",
        kaynak_sayfa: 3,
        kaynak_alinti: "15 Mart 2027 tarihinde sona erer.",
        durum: "celiskili",
        alternatifler: [
          {
            deger: "Belge yükleme son günü: 20 Mart 2027",
            kaynak_sayfa: 3,
            kaynak_alinti: "Belge yükleme için son gün 20 Mart 2027'dir.",
          },
        ],
        tarih: "2027-03-15",
      },
      {
        deger: "Mülakat sonuçları Nisan ayında açıklanır",
        kaynak_sayfa: 3,
        kaynak_alinti: "Mülakat sonuçları Nisan ayında açıklanır.",
        durum: "belirsiz",
        alternatifler: [],
        tarih: null,
      },
    ],
    basvuru_adimlari: [
      {
        deger: "Vakfın başvuru sistemine kayıt ol",
        kaynak_sayfa: 2,
        kaynak_alinti: "Vakfın başvuru sistemine kayıt olunur.",
        durum: "kesin",
        alternatifler: [],
        sira: 1,
      },
      {
        deger: "Çevrim içi başvuru formunu doldur",
        kaynak_sayfa: 2,
        kaynak_alinti: "Çevrim içi başvuru formu doldurulur.",
        durum: "kesin",
        alternatifler: [],
        sira: 2,
      },
      {
        deger: "Gerekli belgeleri PDF olarak sisteme yükle",
        kaynak_sayfa: 2,
        kaynak_alinti: "Gerekli belgeler PDF olarak sisteme yüklenir.",
        durum: "kesin",
        alternatifler: [],
        sira: 3,
      },
    ],
  },
};

export const mockApplications: ApplicationSummary[] = [
  {
    analysis_id: 1,
    title: "Örnek Vakfı 2027 Lisans Bursu",
    original_filename: "ornek_burs_yonergesi.pdf",
    created_at: "2026-12-10",
  },
];

export const mockTasks: Task[] = [
  { id: 1, title: "Vakfın başvuru sistemine kayıt ol", due_date: "2027-03-15", kaynak_sayfa: 2, done: true },
  { id: 2, title: "Öğrenci belgesini e-Devlet'ten al", due_date: "2027-03-15", kaynak_sayfa: 2, done: false },
  { id: 3, title: "Not dökümünü (transkript) hazırla", due_date: "2027-03-15", kaynak_sayfa: 2, done: false },
  { id: 4, title: "Bir sayfalık niyet mektubunu yaz", due_date: "2027-03-15", kaynak_sayfa: 2, done: false },
  { id: 5, title: "Çevrim içi başvuru formunu doldur", due_date: "2027-03-15", kaynak_sayfa: 2, done: false },
  { id: 6, title: "Belgeleri PDF olarak sisteme yükle", due_date: "2027-03-20", kaynak_sayfa: 3, done: false },
];
