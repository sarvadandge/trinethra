from fastapi import APIRouter, HTTPException
from models import AnalysisRequest, AnalysisResponse, AnalysisStatus
from services.analysis_service import AnalysisService
import logging

logger = logging.getLogger(__name__)

router = APIRouter()
analysis_service = AnalysisService()

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_transcript(request: AnalysisRequest):
    """
    Analyze a supervisor feedback transcript.
    
    Takes a transcript text and returns:
    - Extracted evidence with dimension tags
    - Rubric score (1-10) with justification
    - KPI mapping
    - Gap analysis
    - Follow-up questions
    """
    try:
        logger.info(f"Received analysis request (transcript length: {len(request.transcript)} chars)")
        response = analysis_service.analyze_transcript(request)
        return response
    
    except Exception as e:
        logger.error(f"Analysis failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def check_status():
    """Check if service is ready (Ollama running, model loaded)"""
    try:
        is_connected = analysis_service.ollama.check_connection()
        models = analysis_service.ollama.list_models()
        
        return {
            "ollama_connected": is_connected,
            "available_models": models,
            "configured_model": analysis_service.ollama.model
        }
    except Exception as e:
        logger.error(f"Status check failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))