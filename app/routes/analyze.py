from fastapi import APIRouter, Depends, Request
from app.core.auth import verify_token
from app.core.rate_limiter import limiter
from app.services.search_service import fetch_market_data
from app.services.ai_service import analyze_data
from app.services.report_service import generate_report

router = APIRouter()

@router.get("/analyze/{sector}")
@limiter.limit("5/minute")
def analyze_sector(request: Request, sector: str, token: str = Depends(verify_token)):
    
    data = fetch_market_data(sector)
    analysis = analyze_data(sector, data)
    report = generate_report(sector, analysis)

    return {
        "sector": sector,
        "report": report
    }