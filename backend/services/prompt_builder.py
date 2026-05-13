from typing import Dict, Any

class PromptBuilder:
    """Build and refine prompts for analysis"""

    @staticmethod
    def build_evidence_extraction_prompt(transcript: str) -> str:
        """Build prompt for extracting behavioral evidence"""
        return f"""
Extract behavioral evidence from this supervisor feedback transcript.

TRANSCRIPT:
"{transcript}"

For each key statement, extract:
1. The exact quote
2. Whether it's positive, negative, or neutral
3. Which dimension it relates to (execution, systems_building, kpi_impact, change_management)
4. What it reveals about the Fellow

Return as JSON array:
[
  {{
    "quote": "...",
    "signal": "positive|negative|neutral",
    "dimension": "execution|systems_building|kpi_impact|change_management",
    "interpretation": "..."
  }}
]
"""

    @staticmethod
    def build_scoring_prompt(transcript: str, evidence: list) -> str:
        """Build prompt for determining rubric score"""
        evidence_text = "\n".join([f"- {e['quote']}" for e in evidence])
        
        return f"""
Based on this supervisor feedback and extracted evidence, determine a performance score (1-10).

RUBRIC GUIDE:
- 1-3: Not yet productive (disengaged, lacks discipline, unfocused)
- 4-6: Productive but not problem-solving (inconsistent to very reliable executor)
- 7-10: Problem identification and systems building (identifier to exceptional)

CRITICAL BOUNDARY (6 vs 7):
- 6 = "He does everything I give him" = executor of assigned tasks
- 7 = "She noticed rejection rate goes up on Mondays" = identifies problems unprompted

TRANSCRIPT:
"{transcript}"

KEY EVIDENCE:
{evidence_text}

Return JSON:
{{
  "value": 6,
  "label": "Reliable and Productive",
  "band": "Productivity",
  "justification": "one paragraph with specific evidence",
  "confidence": "high|medium|low",
  "reasoning_path": "step-by-step reasoning"
}}
"""

    @staticmethod
    def build_gap_analysis_prompt(transcript: str) -> str:
        """Build prompt for identifying assessment gaps"""
        return f"""
Identify what's MISSING from this supervisor feedback - the questions that should have been asked but weren't.

TRANSCRIPT:
"{transcript}"

Check for coverage of:
1. Driving Execution - Does it mention task completion, follow-up, self-initiation?
2. Systems Building - Does it mention trackers, processes, SOPs, tools created?
3. KPI Impact - Does it connect to measurable outcomes (speed, quality, cost, satisfaction)?
4. Change Management - Does it describe how the Fellow interacts with workers, adoption of new processes?

Return JSON:
{{
  "gaps": [
    {{
      "dimension": "systems_building",
      "detail": "No mention of tools or processes the Fellow created"
    }}
  ],
  "followup_questions": [
    {{
      "question": "If the Fellow left next week, what would stop working?",
      "target_gap": "systems_building",
      "looking_for": "Evidence that some work is self-sustaining"
    }}
  ]
}}
"""

    @staticmethod
    def build_kpi_mapping_prompt(transcript: str) -> str:
        """Build prompt for mapping work to KPIs"""
        return f"""
Map the Fellow's work to business KPIs mentioned (directly or indirectly) in this feedback.

KPIs:
1. Lead Generation - new customers identified/contacted
2. Lead Conversion - leads becoming paying customers
3. Upselling - selling more to existing customers
4. Cross-selling - selling additional products
5. NPS - customer satisfaction/complaints
6. PAT - profitability/cost reduction
7. TAT - turnaround time/speed
8. Quality - defect/rejection/complaint rates

TRANSCRIPT:
"{transcript}"

For each KPI mentioned, note:
- What evidence shows this KPI impact
- Is it Layer 1 (task execution) or Layer 2 (systems building)?
- Is the impact direct or indirect?

Return JSON:
[
  {{
    "kpi": "Quality",
    "evidence": "Cycle time study saved 10 min per batch",
    "layer": "layer_1|layer_2",
    "impact": "direct|indirect"
  }}
]
"""