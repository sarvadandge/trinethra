export function LoadingSpinner() {
  return (
    <div className="flex flex-col items-center justify-center gap-4 py-12">
      <div className="h-12 w-12 animate-spin rounded-full border-4 border-slate-200 border-t-blue-600"></div>
      <p className="text-sm text-slate-600">Analyzing transcript with AI...</p>
      <p className="text-xs text-slate-500">This may take 30-60 seconds</p>
    </div>
  );
}
