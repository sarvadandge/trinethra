import { FollowupQuestion } from "@/app/lib/types";
import { Card } from "@/components/ui/card";
import { MessageCircle } from "lucide-react";

interface FollowupQuestionsProps {
  questions: FollowupQuestion[];
}

export function FollowupQuestions({ questions }: FollowupQuestionsProps) {
  return (
    <Card>
      <div className="p-6">
        <div className="mb-4 flex items-center gap-2">
          <MessageCircle className="h-5 w-5 text-blue-600" />
          <h3 className="font-semibold text-slate-900">Suggested Follow-up Questions</h3>
        </div>
        
        <div className="space-y-3">
          {questions.map((q, index) => (
            <div key={index} className="rounded-lg border border-blue-200 bg-blue-50 p-4">
              <div className="mb-2 flex items-start gap-3">
                <span className="flex h-6 w-6 items-center justify-center rounded-full bg-blue-600 text-xs font-bold text-white flex-shrink-0">
                  {index + 1}
                </span>
                <p className="font-medium text-slate-900">{q.question}</p>
              </div>
              <div className="ml-9 space-y-1 text-xs text-slate-600">
                <p>
                  <strong>Closes gap:</strong> {q.target_gap}
                </p>
                <p>
                  <strong>Looking for:</strong> {q.looking_for}
                </p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </Card>
  );
}
