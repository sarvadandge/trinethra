import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";

interface TranscriptInputProps {
  transcript: string;
  onTranscriptChange: (text: string) => void;
  onAnalyze: () => void;
  isLoading: boolean;
  error?: string;
}

export function TranscriptInput({
  transcript,
  onTranscriptChange,
  onAnalyze,
  isLoading,
  error,
}: TranscriptInputProps) {
  const isValid = transcript.trim().length > 50;

  return (
    <Card className="border-2">
      <div className="p-6">
        <h2 className="mb-4 text-lg font-semibold text-slate-900">
          Supervisor Feedback Transcript
        </h2>

        <Textarea
          placeholder="Paste the supervisor's feedback transcript here..."
          value={transcript}
          onChange={(e) => onTranscriptChange(e.target.value)}
          disabled={isLoading}
          className="mb-4 min-h-40 resize-none"
        />

        <div className="mb-4 flex items-center justify-between">
          <span className="text-xs text-slate-600">
            {transcript.length} characters ({transcript.split(/\s+/).filter(Boolean).length} words)
          </span>
          {transcript.trim().length < 50 && transcript.length > 0 && (
            <span className="text-xs text-amber-600">
              Minimum 50 characters required
            </span>
          )}
        </div>

        {error && (
          <div className="mb-4 rounded-lg border-l-4 border-red-500 bg-red-50 p-4">
            <p className="text-sm font-medium text-red-900">Error</p>
            <p className="text-sm text-red-700">{error}</p>
          </div>
        )}

        <Button
          onClick={onAnalyze}
          disabled={!isValid || isLoading}
          className="w-full"
          size="lg"
        >
          {isLoading ? "Analyzing..." : "Analyze Transcript"}
        </Button>

        <p className="mt-4 text-xs text-slate-500">
          💡 Tip: The more detailed the feedback, the better the analysis.
        </p>
      </div>
    </Card>
  );
}
