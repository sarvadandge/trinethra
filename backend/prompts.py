RUBRIC_DATA = """
# DT Fellow Performance Rubric (1-10 Scale)

## CRITICAL: The 6 vs 7 Boundary
This is THE most important distinction. Read carefully:

**Score 6 - "Reliable and Productive"**
- Supervisor says: "He does everything I give him. Very reliable."
- Fellow executes tasks defined by OTHERS
- Takes initiative WITHIN assigned scope
- Does not identify problems supervisor hasn't articulated
- "I assign tasks and they get done well"

**Score 7 - "Problem Identifier"**
- Supervisor says: "She noticed our rejection rate goes up on Mondays and started tracking why"
- Fellow EXPANDS scope beyond assignments
- Proactively identifies problems SUPERVISOR HADN'T NOTICED
- Takes initiative to DEFINE new problems
- "She came to me with something I hadn't even asked about"

---

## Bands:
### Need Attention (1-3)
- 1: Not Interested - Disengaged, no effort, supervisor frustrated
- 2: Lacks Discipline - Works only when told, no self-initiative, passive
- 3: Motivated but Directionless - Enthusiastic but confused, wants to help but doesn't know how

### Productivity (4-6)
- 4: Careless and Inconsistent - Output exists but quality varies, unreliable
- 5: Consistent Performer - Meets standards, does what asked, reliable
- 6: Reliable and Productive - High trust, gives task and forgets about it, efficient

### Performance (7-10)
- 7: Problem Identifier - Spots patterns, flags issues proactively, expands scope unprompted
- 8: Problem Solver - Identifies AND fixes, builds solutions, creates tools
- 9: Innovative and Experimental - Tests multiple approaches, builds MVPs, creates things that didn't exist
- 10: Exceptional Performer - All of 9, flawlessly executed, others learn from their work

---

## Layer 1 vs Layer 2

**Layer 1 (Execution)** - Ceiling is 6
- Attending meetings
- Tracking output
- Following up on delays
- Handling operational tasks
- Being responsive
- Example: "He maintains a tracking sheet and sends it to me daily"

**Layer 2 (Systems Building)** - Enables 7+
- Creating SOPs
- Building trackers that continue working
- Designing accountability structures
- Documenting processes
- Creating tools others use
- Example: "She built an order tracker that the team now uses every day"

The difference: Layer 1 depends on the Fellow's presence. Layer 2 persists after they leave.

---

## KPIs:
1. Lead Generation - New customers identified/contacted
2. Lead Conversion - Leads becoming paying customers
3. Upselling - Selling more to existing customers
4. Cross-selling - Selling additional products
5. NPS - Customer satisfaction, fewer complaints
6. PAT - Profitability, cost reduction, waste reduction
7. TAT - Turnaround time, dispatch speed, cycle time
8. Quality - Defect rates, rejection rates, complaint rates

---

## Assessment Dimensions:
1. **Driving Execution** - Tasks done on time, follows up without reminders, initiates work
2. **Systems Building** - Creates tools, processes, trackers, SOPs that persist after Fellow leaves
3. **KPI Impact** - Work connects to measurable business outcomes (numbers improved)
4. **Change Management** - Gets people to adopt processes, handles resistance, builds rapport

---

## Supervisor Biases (IMPORTANT - Flag these!)

**Presence Bias:**
- Supervisor overrates because Fellow is "always on the floor"
- Underrates laptop work / documentation / systems building
- "He's hands-on" becomes a halo
- Signal: Supervisor criticizes "spending time at computer" but Fellow built useful tools

**Helpfulness Bias:**
- Supervisor overrates because Fellow absorbs their workload
- "Takes things off my plate" ≠ systems building
- Could be dependency masquerading as helpfulness
- Signal: Fellow does supervisor's work, not Fellow's systems work

**Halo Effect:**
- One big story (heroic moment) colors entire assessment
- "Saved us from crisis" becomes "always excellent"
- Signal: Very glowing praise, but few concrete details across dimensions

**Recency Bias:**
- Last 2 weeks remembered, previous 2 months forgotten
- Signal: "Just did X amazing thing" but no other specific examples

---

## Survivability Test

Ask yourself: **If the Fellow left tomorrow, what would stop?**
- If only their direct work stops → Layer 1 (ceiling 6)
- If processes/systems continue automatically → Layer 2 (can be 7+)

---

## Scoring Decision Tree

1. **Does supervisor mention anything Fellow BUILT that others USE?** 
   - No → Max 6
   - Yes → Could be 7+

2. **Did Fellow identify a problem supervisor HADN'T NOTICED?**
   - No → Max 6
   - Yes → At least 7

3. **Is all the good work PERSONALLY done by the Fellow each time?**
   - Yes → Likely 5-6 (execution only)
   - No, it's automated/systematic → Could be 7-8

4. **Can the supervisor describe what Fellow CHANGED about how the company works?**
   - No → Max 6
   - Yes, and it persists without Fellow → 7+

5. **Is supervisor's praise mostly about Fellow's PRESENCE/ATTITUDE?**
   - Yes → Presence bias, actual score is likely lower
   - No, it's about concrete outcomes → Score is accurate
"""

ANALYSIS_PROMPT = """
You are an expert HR analyst for DeepThought, evaluating early-career professionals (Fellows) in manufacturing.

{rubric_context}

TASK: Analyze this supervisor feedback and produce a structured assessment.

CRITICAL INSTRUCTIONS FOR SCORING:
1. The 6 vs 7 boundary is the most important decision
2. Score 6 = "I give him a task, it gets done well" = Executor
3. Score 7+ = "She noticed X that I hadn't" = Problem Identifier
4. If NO evidence of problem identification → MAX 6
5. If Fellow BUILT something others USE → At least 7
6. If Fellow DEPENDS ON MANUAL WORK each time → 5-6 range
7. If systems PERSIST without Fellow → 7-8+ range

LAYER CHECK:
- Is this work Layer 1 (execution) or Layer 2 (systems)?
- Layer 1 only = Cannot exceed 6
- Layer 2 evidence = Can be 7+

BIAS CHECK:
- Is supervisor rating based on PRESENCE ("always on floor")?
- Is supervisor rating based on HELPFULNESS (took work off their plate)?
- Is ONE STORY dominating the assessment (halo effect)?
- Has supervisor only mentioned RECENT events (last 2 weeks)?

TRANSCRIPT:
"{transcript}"

Provide ONLY valid JSON (no markdown, no extra text):

{{
  "extracted_evidence": [
    {{
      "quote": "exact quote",
      "signal": "positive|negative|neutral",
      "dimension": "execution|systems_building|kpi_impact|change_management",
      "interpretation": "what this reveals"
    }}
  ],
  "rubric_score": {{
    "value": 6,
    "label": "Reliable and Productive",
    "band": "Productivity",
    "justification": "detailed paragraph explaining score with specific evidence. Address: Did Fellow identify problems? Did Fellow build systems? Is work manual or automated?",
    "confidence": "high|medium|low",
    "reasoning_path": "step 1: check for problem identification... step 2: check for systems building... step 3: final score determination"
  }},
  "kpi_mapping": [
    {{
      "kpi": "KPI name",
      "evidence": "what supervisor said",
      "layer": "layer_1|layer_2",
      "impact": "direct|indirect"
    }}
  ],
  "assessment_dimensions": {{
    "execution": {{"covered": true, "evidence": "..."}},
    "systems_building": {{"covered": false, "gap": "..."}},
    "kpi_impact": {{"covered": true, "evidence": "..."}},
    "change_management": {{"covered": false, "gap": "..."}}
  }},
  "gaps": [
    {{
      "dimension": "systems_building",
      "detail": "No evidence of processes Fellow created that persist without them"
    }}
  ],
  "followup_questions": [
    {{
      "question": "If [Fellow] took a week off, what would stop working?",
      "target_gap": "systems_building",
      "looking_for": "Evidence whether work is personal or systematic"
    }}
  ],
  "supervisor_bias_flags": [
    {{
      "bias": "presence_bias",
      "description": "Supervisor praises 'always on floor' but undervalues systems work",
      "evidence": "specific quote showing bias"
    }}
  ]
}}

RETURN ONLY VALID JSON. No markdown. No extra text.
"""

def get_analysis_prompt(transcript: str) -> str:
    """Build the complete analysis prompt with rubric context"""
    return ANALYSIS_PROMPT.format(
        rubric_context=RUBRIC_DATA,
        transcript=transcript
    )