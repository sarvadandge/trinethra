import { KPIMapping } from "@/app/lib/types";
import { Card } from "@/components/ui/card";

interface KPIMappingProps {
  kpis: KPIMapping[];
}

const layerColor = {
  layer_1: "bg-blue-100 text-blue-800",
  layer_2: "bg-purple-100 text-purple-800",
};

const impactColor = {
  direct: "bg-green-100 text-green-800",
  indirect: "bg-amber-100 text-amber-800",
};

export function KPIMappingComponent({ kpis }: KPIMappingProps) {
  if (kpis.length === 0) {
    return (
      <Card>
        <div className="p-6">
          <h3 className="mb-2 font-semibold text-slate-900">KPI Impact</h3>
          <p className="text-sm text-slate-600">No specific KPI impact identified</p>
        </div>
      </Card>
    );
  }

  return (
    <Card>
      <div className="p-6">
        <h3 className="mb-4 font-semibold text-slate-900">KPI Impact</h3>
        <div className="space-y-3">
          {kpis.map((kpi, index) => (
            <div key={index} className="rounded-lg border border-slate-200 p-4">
              <div className="mb-2 flex items-center gap-2">
                <span className="font-semibold text-slate-900">{kpi.kpi}</span>
              </div>
              <p className="mb-3 text-sm text-slate-700">{kpi.evidence}</p>
              <div className="flex gap-2">
                <span className={`inline-block rounded px-2 py-1 text-xs font-medium ${layerColor[kpi.layer as keyof typeof layerColor]}`}>
                  {kpi.layer === "layer_1" ? "Layer 1: Execution" : "Layer 2: Systems"}
                </span>
                <span className={`inline-block rounded px-2 py-1 text-xs font-medium ${impactColor[kpi.impact as keyof typeof impactColor]}`}>
                  {kpi.impact === "direct" ? "Direct Impact" : "Indirect Impact"}
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </Card>
  );
}
