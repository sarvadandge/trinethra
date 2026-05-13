RUBRIC_DATA = """
# DT Fellow Performance Rubric (1-10 Scale)

## Bands:
### Need Attention (1-3)
- 1: Not Interested - Shows no interest, disengaged, no visible effort
- 2: Lacks Discipline - Works only when instructed, no self-initiative
- 3: Motivated but Directionless - Enthusiastic but doesn't know how to focus

### Productivity (4-6)
- 4: Careless and Inconsistent - Produces output but unreliable quality
- 5: Consistent Performer - Meets standards, does what's asked
- 6: Reliable and Productive - High trust, efficient execution, no follow-up needed

### Performance (7-10)
- 7: Problem Identifier - Spots patterns, flags issues proactively, expands scope
- 8: Problem Solver - Identifies AND fixes, builds solutions
- 9: Innovative and Experimental - Tests approaches, builds MVPs, creates new tools
- 10: Exceptional Performer - Flawless execution, others learn from work, organizational impact

## Critical Boundary: 6 vs 7
- Score 6: "He does everything I give him. Very reliable." = executor of tasks defined by others
- Score 7: "She noticed rejection rate goes up on Mondays" = identifies problems supervisor hadn't articulated

## KPIs:
1. Lead Generation - New customers identified/contacted
2. Lead Conversion - Leads becoming paying customers
3. Upselling - Selling more to existing customers
4. Cross-selling - Selling additional products to existing customers
5. NPS - Customer satisfaction
6. PAT - Profitability/cost reduction
7. TAT - Turnaround time/speed
8. Quality - Defect/rejection/complaint rates

## Assessment Dimensions:
1. Driving Execution - Tasks done on time, follows up without reminders, initiates work
2. Systems Building - Creates tools, processes, trackers, SOPs that persist after Fellow leaves
3. KPI Impact - Work connects to measurable business outcomes
4. Change Management - Gets people to adopt processes, handles resistance, builds rapport

## Two Layers:
- Layer 1 (Execution): Attending meetings, tracking, following up, coordination, operational tasks
- Layer 2 (Systems Building): Creating SOPs, building trackers, designing accountability, documenting processes
"""

ANALYSIS_PROMPT = """
You are an expert HR analyst specializing in evaluating early-career professionals (Fellows) in manufacturing environments.

{rubric_context}

TASK: Analyze this supervisor feedback transcript and produce a structured assessment.

TRANSCRIPT:
"{transcript}"

Provide a JSON response with this exact structure (no additional text, pure JSON):

{{
  "extracted_evidence": [
    {{
      "quote": "exact quote from transcript",
      "signal": "positive|negative|neutral",
      "dimension": "execution|systems_building|kpi_impact|change_management",
      "interpretation": "what this reveals about the Fellow"
    }}
  ],
  "rubric_score": {{
    "value": 6,
    "label": "Reliable and Productive",
    "band": "Productivity",
    "justification": "one paragraph citing extracted evidence",
    "confidence": "high|medium|low",
    "reasoning_path": "step by step how you arrived at this score"
  }},
  "kpi_mapping": [
    {{
      "kpi": "KPI name from the 8 KPIs",
      "evidence": "what the supervisor said that maps to this KPI",
      "layer": "layer_1|layer_2",
      "impact": "direct|indirect"
    }}
  ],
  "assessment_dimensions": {{
    "execution": {{"covered": true, "evidence": "..."}},
    "systems_building": {{"covered": false, "gap": "No mention of tools or processes created"}},
    "kpi_impact": {{"covered": true, "evidence": "..."}},
    "change_management": {{"covered": false, "gap": "No mention of how team responds to Fellow"}}
  }},
  "gaps": [
    {{
      "dimension": "systems_building|change_management|execution|kpi_impact",
      "detail": "Specific gap description"
    }}
  ],
  "followup_questions": [
    {{
      "question": "Specific question to ask in next call",
      "target_gap": "which gap this addresses",
      "looking_for": "what answer would close the gap"
    }}
  ],
  "supervisor_bias_flags": [
    {{
      "bias": "helpfulness_bias|presence_bias|halo_effect|recency_bias",
      "description": "how this bias might be affecting the assessment",
      "evidence": "what triggered this flag"
    }}
  ]
}}

CRITICAL INSTRUCTIONS:
1. Look for LAYER 2 (systems building) signals - these distinguish scores 6-7
2. Map evidence to the 4 assessment dimensions - identify gaps
3. Detect supervisor biases - presence bias often masks systems work
4. Score boundary: 6 = executor of assigned tasks, 7 = identifies problems unprompted
5. If transcript lacks evidence for a dimension, report it as a gap
6. Return ONLY valid JSON, no additional text or markdown
"""

def get_analysis_prompt(transcript: str) -> str:
    """Build the complete analysis prompt with rubric context"""
    return ANALYSIS_PROMPT.format(
        rubric_context=RUBRIC_DATA,
        transcript=transcript
    )