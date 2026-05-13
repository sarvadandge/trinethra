import json
import re
import logging

logger = logging.getLogger(__name__)

class JSONParser:
    @staticmethod
    def extract_json(text: str) -> dict:
        """
        Extract valid JSON from LLM response.
        Handles cases where model returns text before/after JSON.
        """
        # Try direct parsing first
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        # Try to find JSON block with regex
        json_pattern = r'\{(?:[^{}]|(?:\{[^{}]*\}))*\}'
        matches = re.finditer(json_pattern, text, re.DOTALL)

        for match in matches:
            try:
                candidate = match.group(0)
                # Validate by parsing
                parsed = json.loads(candidate)
                return parsed
            except json.JSONDecodeError:
                continue

        # If still no valid JSON, raise
        raise ValueError("No valid JSON found in response")

    @staticmethod
    def validate_structure(data: dict, required_fields: list) -> bool:
        """Check if data has required top-level fields"""
        return all(field in data for field in required_fields)