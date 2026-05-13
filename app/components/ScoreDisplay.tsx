import { RubricScore } from "@/app/lib/types";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

interface ScoreDisplayProps {
  score: RubricScore;
}

const bandColors = {
  "Need Attention": "bg-red-50 border-red-200",
  "Productivity": "bg-yellow-50 border-yellow-200",
  "Performance": "bg-green-50 border-green-200",
};

const scoreColors = {
  1: "text-red-900",
  2: "text-red-800",
  3: "text-red-700",
  4: "text-yellow-800",
  5: "text-yellow-700",
  6: "text-yellow-600",
  7: "text-blue-700",
  8: "text-blue-600",
  9: "text-green-700",
  10: "text-green-600",
};

const confidenceIcons = {
  high: "🎯",
  medium: "⚠️",
  low: "❓",
};

export function ScoreDisplay({ score }: ScoreDisplayProps) {
  const colorClass = bandColors[score.band as keyof typeof bandColors] || "bg-slate-50";

  return (
    <Card className={`border-2 ${colorClass}`}>
      <CardHeader className="pb-3">
        <CardTitle className="text-sm font-semibold text-slate-600">
          Performance Score
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="flex items-baseline gap-4">
          <div className="flex items-baseline gap-1">
            <span className={`text-5xl font-bold ${scoreColors[score.value as keyof typeof scoreColors]}`}>
              {score.value}
            </span>
            <span className="text-lg text-slate-600">/10</span>
          </div>
          <div>
            <div className="font-semibold text-slate-900">{score.label}</div>
            <div className="text-xs text-slate-600">{score.band}</div>
          </div>
        </div>

        <div className="space-y-2">
          <div className="flex items-center gap-2">
            <span className="text-sm font-medium text-slate-700">Confidence:</span>
            <span className="text-xl">{confidenceIcons[score.confidence as keyof typeof confidenceIcons]}</span>
            <span className="capitalize text-sm text-slate-600">{score.confidence}</span>
          </div>
        </div>

        <div className="rounded-lg bg-white/50 p-3">
          <p className="text-sm leading-relaxed text-slate-700">{score.justification}</p>
        </div>

        {score.reasoning_path && (
          <details className="text-xs text-slate-600">
            <summary className="cursor-pointer font-medium">Show reasoning</summary>
            <p className="mt-2 whitespace-pre-wrap rounded-md bg-slate-100 p-2">
              {score.reasoning_path}
            </p>
          </details>
        )}
      </CardContent>
    </Card>
  );
}
