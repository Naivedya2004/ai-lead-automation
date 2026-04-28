from app.utils.logger import logger

def enrich_lead(data):
    logger.info(f"Enriching lead: {data['email']}")

    domain = data["email"].split("@")[-1]

    industry = "Technology" if "tech" in domain else "General Business"
    company_size = "50-200" if "tech" in domain else "200-500"

    return {
        "linkedin_url": f"https://linkedin.com/in/{data['name'].replace(' ', '').lower()}",
        "company_size": company_size,
        "industry": industry
    }