from app.utils.logger import logger

def classify_intent(message: str):
    logger.info(f"Classifying message: {message}")

    message = message.lower()

    if not message.strip():
        return {"intent": "unknown", "confidence": 0.5}

    if any(word in message for word in ["price", "cost", "pricing"]):
        return {"intent": "pricing_query", "confidence": 0.91}

    elif any(word in message for word in ["interested", "demo", "buy"]):
        return {"intent": "sales_enquiry", "confidence": 0.94}

    elif any(word in message for word in ["issue", "problem", "support"]):
        return {"intent": "support_request", "confidence": 0.89}

    return {"intent": "unknown", "confidence": 0.6}