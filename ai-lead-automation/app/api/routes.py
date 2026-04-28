from fastapi import APIRouter, HTTPException
from app.models.schemas import *
from app.worker.tasks import process_lead
from app.services.enrichment_service import enrich_lead
from app.services.classification_service import classify_intent
from app.utils.idempotency import is_duplicate
from app.utils.logger import logger

router = APIRouter()

@router.post("/enrich", response_model=EnrichResponse)
def enrich(data: LeadInput):
    try:
        return enrich_lead(data.dict())
    except Exception as e:
        logger.error(f"Enrichment failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Enrichment failed")


@router.post("/classify", response_model=ClassifyResponse)
def classify(data: ClassifyInput):
    try:
        return classify_intent(data.message)
    except Exception as e:
        logger.error(f"Classification failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Classification failed")


@router.post("/process-lead")
def process(data: LeadInput):
    try:
        if is_duplicate(data.email):
            return {"status": "duplicate skipped"}

        task = process_lead.delay(data.dict())

        return {
            "task_id": task.id,
            "status": "processing"
        }

    except Exception as e:
        logger.error(f"Processing failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Processing failed")