import { ExtractedEvidence } from "@/app/lib/types";
import { Card } from "@/components/ui/card";

interface EvidenceCardProps {
  evidence: ExtractedEvidence[];
}

const signalEmoji = {
  positive: "✅",
  negative: "⚠️",
  neutral: "ℹ️",
};

const signalColor = {
  positive: "border-l-green-500 bg-green-50",
  negative: "border-l-red-500 bg-red-50",
  neutral: "border-l-blue-500 bg-blue-50",
};

const dimensionLabel = {
  execution: "Execution",
  systems_building: "Systems Building",
  kpi_impact: "KPI Impact",
  change_management: "Change Management",
};

export function EvidenceCard({ evidence }: EvidenceCardProps) {
  return (
    <Card>
      <div className="p-6">
        <h3 className="mb-4 font-semibold text-slate-900">Extracted Evidence</h3>
        <div className="space-y-3">
          {evidence.map((item, index) => (
            <div
              key={index}
              className={`border-l-4 rounded-md border-r border-t border-b border-slate-200 p-4 ${signalColor[item.signal as keyof typeof signalColor]}`}
            >
              <div className="mb-2 flex items-start gap-2">
                <span className="mt-0.5 text-lg">
                  {signalEmoji[item.signal as keyof typeof signalEmoji]}
                </span>
                <div className="flex-1">
                  <p className="italic text-slate-700 leading-relaxed">"{item.quote}"</p>
                </div>
              </div>
              <div className="ml-8 flex items-center gap-3">
                <span className="inline-block rounded-full bg-white px-2 py-1 text-xs font-medium text-slate-700">
                  {dimensionLabel[item.dimension as keyof typeof dimensionLabel]}
                </span>
              </div>
              <p className="ml-8 mt-2 text-sm text-slate-600">{item.interpretation}</p>
            </div>
          ))}
        </div>
      </div>
    </Card>
  );
}
