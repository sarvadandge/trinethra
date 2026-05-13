"use client";

import { useState, useEffect } from "react";
import { analyzeTranscript, checkStatus } from "@/app/lib/api";
import { AnalysisResponse } from "@/app/lib/types";
import { TranscriptInput } from "@/app/components/TranscriptInput";
import { AnalysisDisplay } from "@/app/components/AnalysisDisplay";
import { LoadingSpinner } from "@/app/components/LoadingSpinner";

export default function Home() {
  const [transcript, setTranscript] = useState("");
  const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string>("");
  const [backendReady, setBackendReady] = useState(false);

  useEffect(() => {
    const checkBackend = async () => {
      try {
        await checkStatus();
        setBackendReady(true);
      } catch (err) {
        setError(
          "Cannot connect to backend. Make sure the Python server is running on http://localhost:8000"
        );
        setBackendReady(false);
      }
    };

    checkBackend();
  }, []);

  const handleAnalyze = async () => {
    if (!transcript.trim()) {
      setError("Please enter a transcript");
      return;
    }

    setIsLoading(true);
    setError("");
    setAnalysis(null);

    try {
      const result = await analyzeTranscript(transcript);
      setAnalysis(result);
    } catch (err) {
      const errorMessage =
        err instanceof Error ? err.message : "An unexpected error occurred";
      setError(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
      <div className="mx-auto max-w-6xl px-4 py-8">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-slate-900">Trinethra</h1>
          <p className="text-lg text-slate-600">
            AI-Assisted Fellow Performance Analysis
          </p>
          <p className="mt-2 text-sm text-slate-500">
            Analyze supervisor feedback to assess Fellow performance against the DT rubric
          </p>
        </div>

        {!backendReady && (
          <div className="mb-6 rounded-lg border-l-4 border-red-500 bg-red-50 p-4">
            <p className="font-medium text-red-900">Backend Not Connected</p>
            <p className="text-sm text-red-700">
              Make sure the Python backend is running: <code className="bg-red-100 px-2 py-1">python main.py</code>
            </p>
          </div>
        )}

        <div className="grid gap-8 lg:grid-cols-2">
          <div>
            <TranscriptInput
              transcript={transcript}
              onTranscriptChange={setTranscript}
              onAnalyze={handleAnalyze}
              isLoading={isLoading}
              error={error && !analysis ? error : ""}
            />
          </div>

          <div>
            {isLoading ? (
              <LoadingSpinner />
            ) : analysis ? (
              <AnalysisDisplay analysis={analysis} />
            ) : (
              <div className="rounded-lg border-2 border-dashed border-slate-300 p-8 text-center">
                <p className="text-slate-500">
                  Enter a supervisor transcript and click "Analyze" to see results here
                </p>
              </div>
            )}
          </div>
        </div>
      </div>
    </main>
  );
}
