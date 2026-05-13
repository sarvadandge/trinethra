import { AnalysisResponse } from "@/app/lib/types";
import { ScoreDisplay } from "./ScoreDisplay";
import { EvidenceCard } from "./EvidenceCard";
import { KPIMappingComponent } from "./KPIMapping";
import { GapAnalysis } from "./GapAnalysis";
import { FollowupQuestions } from "./FollowupQuestions";
import { Card } from "@/components/ui/card";
import { AlertTriangle } from "lucide-react";

interface AnalysisDisplayProps {
  analysis: AnalysisResponse;
}

const biasLabel = {
  helpfulness_bias: "Helpfulness Bias",
  presence_bias: "Presence Bias",
  halo_effect: "Halo Effect",
  recency_bias: "Recency Bias",
};

export function AnalysisDisplay({ analysis }: AnalysisDisplayProps) {
  const hasBiases = analysis.supervisor_bias_flags && analysis.supervisor_bias_flags.length > 0;

  return (
    <div className="space-y-6">
      <ScoreDisplay score={analysis.rubric_score} />

      {hasBiases && (
        <Card className="border-2 border-amber-200 bg-amber-50">
          <div className="p-6">
            <div className="mb-4 flex items-center gap-2">
              <AlertTriangle className="h-5 w-5 text-amber-600" />
              <h3 className="font-semibold text-slate-900">Supervisor Bias Flags</h3>
            </div>
            <div className="space-y-3">
              {analysis.supervisor_bias_flags.map((flag, index) => (
                <div key={index} className="rounded-lg bg-white p-4">
                  <div className="mb-2 font-semibold text-slate-900">
                    {biasLabel[flag.bias as keyof typeof biasLabel] || flag.bias}
                  </div>
                  <p className="mb-2 text-sm text-slate-700">{flag.description}</p>
                  <p className="text-xs italic text-slate-600">
                    Evidence: "{flag.evidence}"
                  </p>
                </div>
              ))}
            </div>
          </div>
        </Card>
      )}

      <EvidenceCard evidence={analysis.extracted_evidence} />
      <KPIMappingComponent kpis={analysis.kpi_mapping} />
      <GapAnalysis dimensions={analysis.assessment_dimensions} gaps={analysis.gaps} />
      <FollowupQuestions questions={analysis.followup_questions} />
    </div>
  );
}
