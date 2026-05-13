from services.ollama_service import OllamaService
from services.json_parser import JSONParser
from utils.response_cleaner import ResponseCleaner
from prompts import get_analysis_prompt
from models import AnalysisResponse, AnalysisRequest
import logging

logger = logging.getLogger(__name__)

class AnalysisService:
    def __init__(self):
        self.ollama = OllamaService()
        self.parser = JSONParser()
        self.cleaner = ResponseCleaner()

    def analyze_transcript(self, request: AnalysisRequest) -> AnalysisResponse:
        """Main analysis workflow"""
        
        # Check Ollama connection
        if not self.ollama.check_connection():
            raise Exception("Ollama is not running. Please start Ollama and try again.")

        # Build prompt
        prompt = get_analysis_prompt(request.transcript)

        # Call Ollama
        logger.info("Sending transcript to Ollama for analysis...")
        raw_response = self.ollama.generate(prompt)

        # Parse response
        logger.info("Parsing response...")
        try:
            analysis_data = self.parser.extract_json(raw_response)
        except ValueError as e:
            logger.error(f"Failed to parse response: {e}")
            raise Exception(f"Failed to parse LLM response. Raw output:\n{raw_response[:500]}")

        # Validate required fields
        required_fields = [
            "extracted_evidence",
            "rubric_score",
            "kpi_mapping",
            "assessment_dimensions",
            "gaps",
            "followup_questions"
        ]
        
        if not self.parser.validate_structure(analysis_data, required_fields):
            raise Exception("Response missing required fields")

        # Clean response to fix malformed data
        logger.info("Cleaning response...")
        cleaned_data = self.cleaner.clean_full_response(analysis_data)

        # Convert to Pydantic model (validates schema)
        try:
            response = AnalysisResponse(**cleaned_data)
            logger.info("Analysis complete and validated")
            return response
        except Exception as e:
            logger.error(f"Schema validation failed: {e}")
            raise Exception(f"Response structure invalid: {str(e)}")