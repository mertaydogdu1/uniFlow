"""AI analiz uçları (FR-03, FR-04)."""

import time
from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlmodel import Session, select

from app.db import get_session
from app.models.analysis import Analysis, AnalysisStatus, ExtractedItemRecord
from app.models.document import Document, DocumentPage, DocumentStatus
from app.schemas.extraction import DeadlineItem, ExtractionResult, StepItem
from app.services.extraction import PROMPT_VERSION, ExtractionError, extract_information
from app.services.llm import LLMClient, LLMError, get_llm_client

router = APIRouter(prefix="/api", tags=["analyses"])


class AnalysisRead(BaseModel):
    id: int
    document_id: int
    status: str
    provider: str
    model: str
    prompt_version: str
    input_tokens: int
    output_tokens: int
    duration_ms: int
    result: ExtractionResult | None
    error_message: str | None


def to_analysis_read(analysis: Analysis) -> AnalysisRead:
    result = ExtractionResult.model_validate(analysis.result_json) if analysis.result_json else None
    return AnalysisRead(**analysis.model_dump(exclude={"result_json", "created_at"}), result=result)


def llm_client_dependency() -> LLMClient:
    # Testlerde bu bağımlılık sahte bir istemciyle değiştirilir.
    try:
        return get_llm_client()
    except LLMError as error:
        raise HTTPException(503, str(error))


@router.post("/documents/{document_id}/analyses", response_model=AnalysisRead, status_code=201)
def analyze_document(
    document_id: int,
    session: Session = Depends(get_session),
    llm: LLMClient = Depends(llm_client_dependency),
):
    document = session.get(Document, document_id)
    if document is None:
        raise HTTPException(404, "Belge bulunamadı.")
    pages = session.exec(
        select(DocumentPage).where(DocumentPage.document_id == document_id).order_by(DocumentPage.page_number)
    ).all()

    analysis = Analysis(
        document_id=document_id,
        status=AnalysisStatus.FAILED,
        provider=llm.provider_name,
        model=llm.model,
        prompt_version=PROMPT_VERSION,
    )
    start = time.perf_counter()
    try:
        result, llm_result = extract_information([(p.page_number, p.text) for p in pages], llm)
    except (LLMError, ExtractionError) as error:
        # Başarısız analiz de kaydedilir: pilot testte hata oranını görmek için.
        analysis.duration_ms = int((time.perf_counter() - start) * 1000)
        analysis.error_message = str(error)
        session.add(analysis)
        session.commit()
        raise HTTPException(502, "Belge analiz edilemedi. Lütfen tekrar deneyin.")

    analysis.status = AnalysisStatus.SUCCESS
    analysis.duration_ms = int((time.perf_counter() - start) * 1000)
    analysis.provider = llm_result.provider
    analysis.model = llm_result.model
    analysis.input_tokens = llm_result.input_tokens
    analysis.output_tokens = llm_result.output_tokens
    analysis.result_json = result.model_dump(mode="json")
    session.add(analysis)
    session.flush()  # analysis.id oluşsun diye

    for category, item in result.all_items():
        session.add(
            ExtractedItemRecord(
                analysis_id=analysis.id,
                category=category,
                deger=item.deger,
                kaynak_sayfa=item.kaynak_sayfa,
                kaynak_alinti=item.kaynak_alinti,
                durum=item.durum.value,
                tarih=item.tarih if isinstance(item, DeadlineItem) else None,
                sira=item.sira if isinstance(item, StepItem) else None,
                alternatifler=[alt.model_dump() for alt in item.alternatifler],
            )
        )

    document.status = DocumentStatus.ANALYZED
    session.add(document)
    session.commit()
    session.refresh(analysis)
    return to_analysis_read(analysis)


@router.get("/analyses/{analysis_id}", response_model=AnalysisRead)
def get_analysis(analysis_id: int, session: Session = Depends(get_session)):
    analysis = session.get(Analysis, analysis_id)
    if analysis is None:
        raise HTTPException(404, "Analiz bulunamadı.")
    return to_analysis_read(analysis)
