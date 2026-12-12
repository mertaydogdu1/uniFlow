"""AI bilgi çıkarımının JSON şeması.

Modelden dönen JSON bu sınıflarla doğrulanır. Alan adları, CLAUDE.md'deki değişmez iş kurallarıyla
birebir aynıdır (deger, kaynak_sayfa, kaynak_alinti, durum); bu yüzden Türkçe bırakıldı.
"""

from datetime import date
from enum import Enum

from pydantic import BaseModel, Field, model_validator

# Kaynak alıntısı kısa olmalı: kullanıcı onu PDF'te kolayca bulabilmeli.
MAX_QUOTE_LENGTH = 300


class ItemStatus(str, Enum):
    """Çıkarılan bir bilginin güvenilirlik durumu."""

    KESIN = "kesin"  # belgede açıkça geçiyor, kaynağı var
    BELIRSIZ = "belirsiz"  # kaynağı gösterilemiyor veya ifade net değil
    CELISKILI = "celiskili"  # belgede birbiriyle çelişen değerler var
    BELIRLENEMEDI = "belirlenemedi"  # belgede bu bilgi yok


class DocumentType(str, Enum):
    BURS = "burs"
    STAJ = "staj"
    BILINMIYOR = "bilinmiyor"


class AlternativeValue(BaseModel):
    """Çelişkili bir bilginin diğer değeri; her biri kendi kaynağıyla gösterilir."""

    deger: str = Field(min_length=1)
    kaynak_sayfa: int = Field(ge=1)
    kaynak_alinti: str = Field(min_length=1, max_length=MAX_QUOTE_LENGTH)


class ExtractedItem(BaseModel):
    """Belgeden çıkarılan tek bir bilgi."""

    deger: str = Field(min_length=1, description="Bilginin kendisi, belgedeki ifadeye sadık kalarak.")
    kaynak_sayfa: int | None = Field(default=None, ge=1, description="Bilginin geçtiği sayfa (1'den başlar).")
    kaynak_alinti: str | None = Field(
        default=None,
        max_length=MAX_QUOTE_LENGTH,
        description="Belgeden kelimesi kelimesine kısa alıntı.",
    )
    durum: ItemStatus
    alternatifler: list[AlternativeValue] = Field(
        default_factory=list,
        description="Yalnızca durum 'celiskili' ise: çelişen diğer değerler.",
    )

    @model_validator(mode="after")
    def enforce_business_rules(self):
        # Kural: kaynağı gösterilemeyen bilgi asla 'kesin' gösterilmez.
        # Modeli reddetmek yerine 'belirsiz'e düşürüyoruz; böylece bilgi kaybolmaz ama kesin de görünmez.
        has_source = self.kaynak_sayfa is not None and bool(self.kaynak_alinti and self.kaynak_alinti.strip())
        if self.durum == ItemStatus.KESIN and not has_source:
            self.durum = ItemStatus.BELIRSIZ

        # Kural: çelişkili bilgi sessizce birleştirilmez; diğer değer(ler) kaynağıyla gösterilmeli.
        if self.durum == ItemStatus.CELISKILI and not self.alternatifler:
            raise ValueError("'celiskili' durumundaki bilgi en az bir alternatif değer içermeli.")
        return self


class DeadlineItem(ExtractedItem):
    tarih: date | None = Field(default=None, description="Tarih belgede net ise YYYY-AA-GG biçiminde.")


class StepItem(ExtractedItem):
    sira: int = Field(ge=1, description="Başvuru adımının sırası.")


class ExtractionResult(BaseModel):
    """Bir başvuru yönergesinden çıkarılan tüm bilgiler."""

    belge_turu: DocumentType
    program_adi: ExtractedItem | None = None
    kosullar: list[ExtractedItem] = Field(default_factory=list, description="Başvuru koşulları.")
    gerekli_belgeler: list[ExtractedItem] = Field(default_factory=list, description="İstenen evraklar.")
    son_tarihler: list[DeadlineItem] = Field(default_factory=list, description="Son tarihler ve önemli tarihler.")
    basvuru_adimlari: list[StepItem] = Field(default_factory=list, description="Başvuru adımları, sırasıyla.")

    def all_items(self) -> list[tuple[str, ExtractedItem]]:
        """Tüm bilgileri (kategori, bilgi) çiftleri olarak döndürür; veritabanına yazarken kullanılır."""
        items: list[tuple[str, ExtractedItem]] = []
        if self.program_adi is not None:
            items.append(("program", self.program_adi))
        items += [("kosul", item) for item in self.kosullar]
        items += [("belge", item) for item in self.gerekli_belgeler]
        items += [("tarih", item) for item in self.son_tarihler]
        items += [("adim", item) for item in self.basvuru_adimlari]
        return items
