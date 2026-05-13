import re
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class TranscriptValidator:
    """Validate and clean transcript input"""

    @staticmethod
    def validate_transcript(transcript: str) -> bool:
        """Check if transcript meets minimum requirements"""
        if not transcript:
            raise ValueError("Transcript cannot be empty")
        
        if len(transcript.strip()) < 50:
            raise ValueError("Transcript too short - minimum 50 characters")
        
        if len(transcript) > 10000:
            raise ValueError("Transcript too long - maximum 10000 characters")
        
        return True

    @staticmethod
    def clean_transcript(transcript: str) -> str:
        """Clean and normalize transcript text"""
        # Remove extra whitespace
        cleaned = " ".join(transcript.split())
        # Remove control characters
        cleaned = "".join(char for char in cleaned if ord(char) >= 32 or char in '\n\t')
        return cleaned.strip()

    @staticmethod
    def estimate_word_count(transcript: str) -> int:
        """Estimate word count for logging"""
        return len(transcript.split())


class ResponseValidator:
    """Validate LLM response structure"""

    @staticmethod
    def validate_evidence_structure(evidence_list: List[Dict]) -> bool:
        """Validate extracted evidence structure"""
        required_fields = {"quote", "signal", "dimension", "interpretation"}
        valid_signals = {"positive", "negative", "neutral"}
        valid_dimensions = {"execution", "systems_building", "kpi_impact", "change_management"}

        for item in evidence_list:
            if not isinstance(item, dict):
                raise ValueError("Evidence item must be a dictionary")
            
            if not required_fields.issubset(item.keys()):
                raise ValueError(f"Evidence missing fields: {required_fields - item.keys()}")
            
            if item["signal"] not in valid_signals:
                raise ValueError(f"Invalid signal: {item['signal']}")
            
            if item["dimension"] not in valid_dimensions:
                raise ValueError(f"Invalid dimension: {item['dimension']}")

        return True

    @staticmethod
    def validate_score_structure(score: Dict) -> bool:
        """Validate rubric score structure"""
        required_fields = {"value", "label", "band", "justification", "confidence"}
        
        if not required_fields.issubset(score.keys()):
            raise ValueError(f"Score missing fields: {required_fields - score.keys()}")
        
        if not isinstance(score["value"], int) or not 1 <= score["value"] <= 10:
            raise ValueError("Score value must be integer between 1-10")
        
        valid_confidences = {"high", "medium", "low"}
        if score["confidence"] not in valid_confidences:
            raise ValueError(f"Invalid confidence level: {score['confidence']}")

        return True

    @staticmethod
    def validate_kpi_mapping(kpi_list: List[Dict]) -> bool:
        """Validate KPI mapping structure"""
        valid_kpis = {
            "lead_generation", "lead_conversion", "upselling", "cross_selling",
            "nps", "pat", "tat", "quality"
        }
        valid_layers = {"layer_1", "layer_2"}
        valid_impacts = {"direct", "indirect"}

        for item in kpi_list:
            if "kpi" in item:
                # Handle both exact match and fuzzy match
                if item["kpi"].lower() not in valid_kpis:
                    logger.warning(f"Unknown KPI: {item['kpi']}")
            
            if "layer" in item and item["layer"] not in valid_layers:
                raise ValueError(f"Invalid layer: {item['layer']}")
            
            if "impact" in item and item["impact"] not in valid_impacts:
                raise ValueError(f"Invalid impact: {item['impact']}")

        return True

    @staticmethod
    def validate_gaps_structure(gaps: List[Dict]) -> bool:
        """Validate gaps structure"""
        valid_dimensions = {
            "execution", "systems_building", "kpi_impact", "change_management"
        }

        for gap in gaps:
            if "dimension" in gap and gap["dimension"] not in valid_dimensions:
                raise ValueError(f"Invalid gap dimension: {gap['dimension']}")

        return True


class BiasDetector:
    """Detect common supervisor biases in feedback"""

    @staticmethod
    def detect_presence_bias(transcript: str) -> Dict[str, Any]:
        """Detect if supervisor overrates based on physical presence"""
        presence_signals = [
            "always on the floor",
            "never in the office",
            "doesn't sit at desk",
            "hands-on",
            "never at the computer",
            "always visible",
            "never misses"
        ]

        found = [signal for signal in presence_signals if signal in transcript.lower()]
        
        if found:
            return {
                "detected": True,
                "signals": found,
                "risk": "Supervisor may be overrating task execution while underrating systems work"
            }
        
        return {"detected": False}

    @staticmethod
    def detect_helpfulness_bias(transcript: str) -> Dict[str, Any]:
        """Detect if supervisor overrates because Fellow handles admin work"""
        helpfulness_signals = [
            "handles all my calls",
            "takes all my emails",
            "handles all",
            "takes off my plate",
            "managing my schedule",
            "organizing my",
            "handling all the coordination"
        ]

        found = [signal for signal in helpfulness_signals if signal in transcript.lower()]
        
        if found:
            return {
                "detected": True,
                "signals": found,
                "risk": "Supervisor conflating 'helpful' with 'high performer'. May be task absorption, not systems building."
            }
        
        return {"detected": False}

    @staticmethod
    def detect_halo_effect(transcript: str) -> Dict[str, Any]:
        """Detect if one story dominates the entire assessment"""
        superlative_phrases = [
            "my right hand",
            "don't know how we managed",
            "wouldn't survive without",
            "saved us",
            "hero",
            "exceptional",
            "literally perfect"
        ]

        found = [phrase for phrase in superlative_phrases if phrase in transcript.lower()]
        
        if found:
            return {
                "detected": True,
                "signals": found,
                "risk": "One big story may be coloring entire assessment. Dig deeper on specific dimensions."
            }
        
        return {"detected": False}

    @staticmethod
    def detect_recency_bias(transcript: str) -> Dict[str, Any]:
        """Detect if only recent performance is mentioned"""
        recency_signals = [
            "this week",
            "last week",
            "recently",
            "the other day",
            "just happened",
            "couple days ago"
        ]

        found = [signal for signal in recency_signals if signal in transcript.lower()]
        
        if found:
            return {
                "detected": True,
                "signals": found,
                "risk": "Assessment may be skewed by recent events. Ask about full tenure performance."
            }
        
        return {"detected": False}

    @staticmethod
    def detect_all_biases(transcript: str) -> List[Dict[str, Any]]:
        """Run all bias detections and return non-empty results"""
        detections = [
            BiasDetector.detect_presence_bias(transcript),
            BiasDetector.detect_helpfulness_bias(transcript),
            BiasDetector.detect_halo_effect(transcript),
            BiasDetector.detect_recency_bias(transcript)
        ]
        
        return [d for d in detections if d.get("detected")]