export interface ExtractedEvidence {
  quote: string;
  signal: "positive" | "negative" | "neutral";
  dimension: "execution" | "systems_building" | "kpi_impact" | "change_management";
  interpretation: string;
}

export interface RubricScore {
  value: number;
  label: string;
  band: "Need Attention" | "Productivity" | "Performance";
  justification: string;
  confidence: "high" | "medium" | "low";
  reasoning_path?: string;
}

export interface KPIMapping {
  kpi: string;
  evidence: string;
  layer: "layer_1" | "layer_2";
  impact: "direct" | "indirect";
}

export interface DimensionCoverage {
  covered: boolean;
  evidence?: string | null;
  gap?: string | null;
}

export interface AssessmentDimensions {
  execution: DimensionCoverage;
  systems_building: DimensionCoverage;
  kpi_impact: DimensionCoverage;
  change_management: DimensionCoverage;
}

export interface Gap {
  dimension: string;
  detail: string;
}

export interface FollowupQuestion {
  question: string;
  target_gap: string;
  looking_for: string;
}

export interface SupervisorBiasFlag {
  bias: string;
  description: string;
  evidence: string;
}

export interface AnalysisResponse {
  extracted_evidence: ExtractedEvidence[];
  rubric_score: RubricScore;
  kpi_mapping: KPIMapping[];
  assessment_dimensions: AssessmentDimensions;
  gaps: Gap[];
  followup_questions: FollowupQuestion[];
  supervisor_bias_flags: SupervisorBiasFlag[];
}

export interface AnalysisError {
  detail: string;
}
