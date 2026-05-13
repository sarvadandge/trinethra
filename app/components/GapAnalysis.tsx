import { AssessmentDimensions, Gap } from "@/app/lib/types";
import { Card } from "@/components/ui/card";
import { AlertCircle, CheckCircle } from "lucide-react";

interface GapAnalysisProps {
  dimensions: AssessmentDimensions;
  gaps: Gap[];
}

const dimensionLabel = {
  execution: "Driving Execution",
  systems_building: "Systems Building",
  kpi_impact: "KPI Impact",
  change_management: "Change Management",
};

const dimensionDescription = {
  execution: "Getting things done on time, following up without reminders, initiating work",
  systems_building: "Creating tools, processes, trackers, SOPs that persist after Fellow leaves",
  kpi_impact: "Work connecting to measurable business outcomes",
  change_management: "Getting people to adopt new processes, handling resistance, building rapport",
};

export function GapAnalysis({ dimensions, gaps }: GapAnalysisProps) {
  const dimensionKeys = Object.keys(dimensions) as Array<keyof typeof dimensions>;

  return (
    <Card>
      <div className="p-6">
        <h3 className="mb-4 font-semibold text-slate-900">Assessment Dimensions</h3>
        
        <div className="space-y-3">
          {dimensionKeys.map((key) => {
            const dim = dimensions[key];
            const isDimGap = gaps.some((g) => g.dimension === key);
            
            return (
              <div
                key={key}
                className={`rounded-lg border-2 p-4 ${
                  dim.covered
                    ? "border-green-200 bg-green-50"
                    : "border-amber-200 bg-amber-50"
                }`}
              >
                <div className="mb-2 flex items-start gap-3">
                  {dim.covered ? (
                    <CheckCircle className="h-5 w-5 text-green-600 flex-shrink-0 mt-0.5" />
                  ) : (
                    <AlertCircle className="h-5 w-5 text-amber-600 flex-shrink-0 mt-0.5" />
                  )}
                  <div className="flex-1">
                    <h4 className="font-semibold text-slate-900">
                      {dimensionLabel[key]}
                    </h4>
                    <p className="text-xs text-slate-600 mt-1">
                      {dimensionDescription[key]}
                    </p>
                  </div>
                </div>

                {dim.covered && dim.evidence && (
                  <p className="ml-8 text-sm text-slate-700">
                    <strong>Evidence:</strong> {dim.evidence}
                  </p>
                )}

                {isDimGap && dim.gap && (
                  <div className="ml-8 mt-2 rounded bg-white/50 p-2">
                    <p className="text-sm font-medium text-amber-900">
                      ⚠️ Gap: {dim.gap}
                    </p>
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </div>
    </Card>
  );
}
