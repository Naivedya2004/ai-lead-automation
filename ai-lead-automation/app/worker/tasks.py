from app.worker.celery_app import celery
from app.services.enrichment_service import enrich_lead
from app.services.classification_service import classify_intent
from app.utils.logger import logger

@celery.task(bind=True, max_retries=3)
def process_lead(self, data):
    try:
        logger.info("Starting async lead processing")

        enriched = enrich_lead(data)

        message = data.get("message", "")
        classification = classify_intent(message)

        result = {
            "input": data,
            "enriched": enriched,
            "classification": classification
        }

        logger.info("Processing completed")
        return result

    except Exception as e:
        logger.error("Task failed, retrying...")
        raise self.retry(exc=e, countdown=5)