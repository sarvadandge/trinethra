import re
import json
import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class ResponseCleaner:
    """Clean and fix malformed LLM responses"""

    VALID_SIGNALS = {"positive", "negative", "neutral"}
    VALID_DIMENSIONS = {"execution", "systems_building", "kpi_impact", "change_management"}
    VALID_LAYERS = {"layer_1", "layer_2"}
    VALID_IMPACTS = {"direct", "indirect"}
    VALID_CONFIDENCES = {"high", "medium", "low"}
    VALID_BIASES = {
        "helpfulness_bias",
        "presence_bias",
        "halo_effect",
        "recency_bias"
    }

    @staticmethod
    def clean_evidence(evidence_list: List[Dict]) -> List[Dict]:
        """Clean evidence items"""
        cleaned = []
        
        for item in evidence_list:
            if not isinstance(item, dict):
                continue
            
            cleaned_item = {
                "quote": str(item.get("quote", "")).strip(),
                "signal": ResponseCleaner._fix_signal(item.get("signal", "neutral")),
                "dimension": ResponseCleaner._fix_dimension(item.get("dimension", "execution")),
                "interpretation": str(item.get("interpretation", "")).strip()
            }
            
            # Only add if quote and interpretation are non-empty
            if cleaned_item["quote"] and cleaned_item["interpretation"]:
                cleaned.append(cleaned_item)
        
        return cleaned

    @staticmethod
    def clean_score(score: Dict) -> Dict:
        """Clean rubric score"""
        try:
            value = int(score.get("value", 5))
            value = max(1, min(10, value))  # Clamp to 1-10
        except (ValueError, TypeError):
            value = 5

        return {
            "value": value,
            "label": str(score.get("label", "Consistent Performer")).strip(),
            "band": str(score.get("band", "Productivity")).strip(),
            "justification": str(score.get("justification", "")).strip(),
            "confidence": ResponseCleaner._fix_confidence(score.get("confidence", "medium")),
            "reasoning_path": str(score.get("reasoning_path", "")).strip() or None
        }

    @staticmethod
    def clean_kpi_mapping(kpi_list: List[Dict]) -> List[Dict]:
        """Clean KPI mappings"""
        cleaned = []
        
        for item in kpi_list:
            if not isinstance(item, dict):
                continue
            
            kpi_name = str(item.get("kpi", "")).strip()
            if not kpi_name:
                continue
            
            cleaned_item = {
                "kpi": kpi_name,
                "evidence": str(item.get("evidence", "")).strip(),
                "layer": ResponseCleaner._fix_layer(item.get("layer", "layer_1")),
                "impact": ResponseCleaner._fix_impact(item.get("impact", "indirect"))
            }
            
            if cleaned_item["evidence"]:
                cleaned.append(cleaned_item)
        
        return cleaned

    @staticmethod
    def clean_dimensions(dimensions: Dict) -> Dict:
        """Clean assessment dimensions"""
        valid_keys = {"execution", "systems_building", "kpi_impact", "change_management"}
        
        cleaned = {}
        for key in valid_keys:
            item = dimensions.get(key, {})
            
            if isinstance(item, dict):
                cleaned[key] = {
                    "covered": bool(item.get("covered", False)),
                    "evidence": str(item.get("evidence", "")).strip() or None,
                    "gap": str(item.get("gap", "")).strip() or None
                }
            else:
                cleaned[key] = {
                    "covered": False,
                    "evidence": None,
                    "gap": "No information provided"
                }
        
        return cleaned

    @staticmethod
    def clean_gaps(gaps: List[Dict]) -> List[Dict]:
        """Clean gaps - split combined dimensions"""
        cleaned = []
        
        for gap in gaps:
            if not isinstance(gap, dict):
                continue
            
            dimension = str(gap.get("dimension", "")).strip()
            detail = str(gap.get("detail", "")).strip()
            
            if not dimension or not detail:
                continue
            
            # Handle combined dimensions (e.g., "systems_building|change_management")
            if "|" in dimension:
                for dim in dimension.split("|"):
                    dim = dim.strip()
                    if dim in ResponseCleaner.VALID_DIMENSIONS:
                        cleaned.append({
                            "dimension": dim,
                            "detail": detail
                        })
            elif dimension in ResponseCleaner.VALID_DIMENSIONS:
                cleaned.append({
                    "dimension": dimension,
                    "detail": detail
                })
        
        return cleaned

    @staticmethod
    def clean_followup_questions(questions: List[Dict]) -> List[Dict]:
        """Clean follow-up questions"""
        cleaned = []
        
        for q in questions:
            if not isinstance(q, dict):
                continue
            
            question = str(q.get("question", "")).strip()
            target_gap = str(q.get("target_gap", "")).strip()
            looking_for = str(q.get("looking_for", "")).strip()
            
            if question and target_gap:
                cleaned_q = {
                    "question": question,
                    "target_gap": ResponseCleaner._fix_dimension(target_gap),
                    "looking_for": looking_for or "Evidence"
                }
                cleaned.append(cleaned_q)
        
        return cleaned

    @staticmethod
    def clean_bias_flags(flags: List[Dict]) -> List[Dict]:
        """Clean bias flags"""
        cleaned = []
        
        if not isinstance(flags, list):
            return cleaned
        
        for flag in flags:
            if not isinstance(flag, dict):
                continue
            
            bias = str(flag.get("bias", "")).strip().lower()
            description = str(flag.get("description", "")).strip()
            evidence = str(flag.get("evidence", "")).strip()
            
            if description and evidence:
                cleaned_flag = {
                    "bias": ResponseCleaner._fix_bias(bias),
                    "description": description,
                    "evidence": evidence
                }
                cleaned.append(cleaned_flag)
        
        return cleaned

    # Helper methods for fixing enum values
    
    @staticmethod
    def _fix_signal(value: str) -> str:
        """Convert signal to valid enum"""
        value = str(value).strip().lower()
        
        # Handle compound values like "positive|negative"
        if "|" in value:
            value = value.split("|")[0].strip()
        
        # Map common misspellings
        if "pos" in value or "good" in value or "strong" in value:
            return "positive"
        elif "neg" in value or "bad" in value or "weak" in value:
            return "negative"
        else:
            return "neutral"

    @staticmethod
    def _fix_dimension(value: str) -> str:
        """Convert dimension to valid enum"""
        value = str(value).strip().lower()
        
        # Handle compound values
        if "|" in value:
            value = value.split("|")[0].strip()
        
        # Map common variations
        if "exec" in value or "task" in value or "drive" in value:
            return "execution"
        elif "system" in value or "build" in value or "process" in value or "tool" in value:
            return "systems_building"
        elif "kpi" in value or "business" in value or "outcome" in value or "impact" in value:
            return "kpi_impact"
        elif "change" in value or "manage" in value or "adoption" in value or "rapport" in value:
            return "change_management"
        else:
            return "execution"  # Default

    @staticmethod
    def _fix_layer(value: str) -> str:
        """Convert layer to valid enum"""
        value = str(value).strip().lower()
        return "layer_2" if "2" in value or "system" in value else "layer_1"

    @staticmethod
    def _fix_impact(value: str) -> str:
        """Convert impact to valid enum"""
        value = str(value).strip().lower()
        return "direct" if "direct" in value else "indirect"

    @staticmethod
    def _fix_confidence(value: str) -> str:
        """Convert confidence to valid enum"""
        value = str(value).strip().lower()
        if "high" in value or "certain" in value or "sure" in value:
            return "high"
        elif "low" in value or "uncertain" in value or "unsure" in value:
            return "low"
        else:
            return "medium"

    @staticmethod
    def _fix_bias(value: str) -> str:
        """Convert bias to valid enum"""
        value = str(value).strip().lower()
        
        if "presence" in value or "floor" in value or "visible" in value:
            return "presence_bias"
        elif "helpful" in value or "absorb" in value or "relief" in value:
            return "helpfulness_bias"
        elif "halo" in value or "glowing" in value or "hero" in value or "right hand" in value:
            return "halo_effect"
        elif "recency" in value or "recent" in value or "last week" in value or "lately" in value:
            return "recency_bias"
        else:
            return "presence_bias"  # Default

    @staticmethod
    def clean_full_response(data: Dict[str, Any]) -> Dict[str, Any]:
        """Clean entire response"""
        return {
            "extracted_evidence": ResponseCleaner.clean_evidence(
                data.get("extracted_evidence", [])
            ),
            "rubric_score": ResponseCleaner.clean_score(
                data.get("rubric_score", {})
            ),
            "kpi_mapping": ResponseCleaner.clean_kpi_mapping(
                data.get("kpi_mapping", [])
            ),
            "assessment_dimensions": ResponseCleaner.clean_dimensions(
                data.get("assessment_dimensions", {})
            ),
            "gaps": ResponseCleaner.clean_gaps(
                data.get("gaps", [])
            ),
            "followup_questions": ResponseCleaner.clean_followup_questions(
                data.get("followup_questions", [])
            ),
            "supervisor_bias_flags": ResponseCleaner.clean_bias_flags(
                data.get("supervisor_bias_flags", [])
            )
        }