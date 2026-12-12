// Bir bilginin kaynağını (sayfa + alıntı) gösterir. Kaynak yoksa bunu açıkça söyler.

interface Props {
  page: number | null;
  quote: string | null;
}

export default function SourceRef({ page, quote }: Props) {
  if (page === null || !quote) {
    return <p className="source source-missing">Kaynak gösterilemedi</p>;
  }
  return (
    <p className="source">
      <span className="source-page">Sayfa {page}</span>
      <q>{quote}</q>
    </p>
  );
}
