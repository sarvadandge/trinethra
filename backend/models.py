from pydantic import BaseModel, Field
from typing import List, Optional

class ExtractedEvidence(BaseModel):
    quote: str
    signal: str = Field(..., description="positive|negative|neutral")
    dimension: str = Field(..., description="execution|systems_building|kpi_impact|change_management")
    interpretation: str

class RubricScore(BaseModel):
    value: int = Field(..., ge=1, le=10)
    label: str
    band: str
    justification: str
    confidence: str = Field(..., description="high|medium|low")
    reasoning_path: Optional[str] = None

class KPIMapping(BaseModel):
    kpi: str
    evidence: str
    layer: str = Field(..., description="layer_1|layer_2")
    impact: str = Field(..., description="direct|indirect")

class DimensionCoverage(BaseModel):
    covered: bool
    evidence: Optional[str] = None
    gap: Optional[str] = None

class AssessmentDimensions(BaseModel):
    execution: DimensionCoverage
    systems_building: DimensionCoverage
    kpi_impact: DimensionCoverage
    change_management: DimensionCoverage

class Gap(BaseModel):
    dimension: str
    detail: str

class FollowupQuestion(BaseModel):
    question: str
    target_gap: str
    looking_for: str

class SupervisorBiasFlag(BaseModel):
    bias: str
    description: str
    evidence: str

class AnalysisResponse(BaseModel):
    extracted_evidence: List[ExtractedEvidence]
    rubric_score: RubricScore
    kpi_mapping: List[KPIMapping]
    assessment_dimensions: AssessmentDimensions
    gaps: List[Gap]
    followup_questions: List[FollowupQuestion]
    supervisor_bias_flags: List[SupervisorBiasFlag] = []

class AnalysisRequest(BaseModel):
    transcript: str = Field(..., min_length=10, max_length=10000)

class AnalysisStatus(BaseModel):
    status: str
    message: str