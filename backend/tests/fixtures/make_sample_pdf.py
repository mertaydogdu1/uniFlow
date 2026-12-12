"""Elle deneme için tamamen sentetik (uydurma) bir burs yönergesi PDF'i üretir.

Gerçek kişi, kurum veya iletişim bilgisi içermez. Bilerek iki farklı son tarih içerir (çelişki örneği).
Çalıştırma (backend klasöründe): .venv\\Scripts\\python tests\\fixtures\\make_sample_pdf.py
"""

from pathlib import Path

import pymupdf

PAGES = [
    """<h2>Örnek Vakfı 2027 Lisans Bursu</h2>
    <p>Bu yönerge, Örnek Vakfı tarafından verilecek karşılıksız lisans bursunun başvuru koşullarını açıklar.</p>
    <h3>1. Başvuru Koşulları</h3>
    <ul>
      <li>Türkiye'deki bir üniversitede örgün lisans öğrencisi olmak.</li>
      <li>Genel not ortalaması 4 üzerinden en az 2,50 olmak.</li>
      <li>Başka bir kurumdan karşılıksız burs almıyor olmak.</li>
    </ul>""",
    """<h3>2. Gerekli Belgeler</h3>
    <ul>
      <li>Güncel tarihli öğrenci belgesi (e-Devlet çıktısı kabul edilir).</li>
      <li>Not dökümü (transkript).</li>
      <li>Bir sayfalık niyet mektubu.</li>
    </ul>
    <h3>3. Başvuru Adımları</h3>
    <ol>
      <li>Vakfın başvuru sistemine kayıt olunur.</li>
      <li>Çevrim içi başvuru formu doldurulur.</li>
      <li>Gerekli belgeler PDF olarak sisteme yüklenir.</li>
    </ol>""",
    """<h3>4. Önemli Tarihler</h3>
    <p>Başvurular 1 Şubat 2027 tarihinde başlar ve 15 Mart 2027 tarihinde sona erer.</p>
    <p>Mülakat sonuçları Nisan ayında açıklanır.</p>
    <p>Not: Belge yükleme için son gün 20 Mart 2027'dir.</p>""",
]


def main():
    document = pymupdf.open()
    for html in PAGES:
        page = document.new_page()
        page.insert_htmlbox(pymupdf.Rect(50, 50, 550, 800), html)
    output = Path(__file__).parent / "ornek_burs_yonergesi.pdf"
    document.save(output)
    print(f"Oluşturuldu: {output}")


if __name__ == "__main__":
    main()
