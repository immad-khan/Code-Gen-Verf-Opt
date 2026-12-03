import { ArrowLeft, BarChart3, Download, Printer } from 'lucide-react';
import type { CodeStageSnapshot, ResultStages } from '../lib/resultStages';
import { summarizePassingRate, summarizeVerificationScore } from '../lib/verificationSummary';
import { parsePytestCaseLogs } from '../lib/pytestLog';

interface Props {
  stages: ResultStages;
  repairIterations?: CodeStageSnapshot[];
  optimizerMessage?: string;
  onBack: () => void;
  onExportReport?: () => void;
  onExportPdf?: () => void;
}

function ResultColumn({ title, subtitle, snapshot, missing }: {
  title: string; subtitle: string; snapshot: CodeStageSnapshot | null; missing: string;
}) {
  const verification = snapshot?.verification;
  const score = summarizeVerificationScore(verification);
  const rate = summarizePassingRate(verification);
  const tests = verification?.techniques?.find(t => t.id === 3 || /pytest|unit test/i.test(t.name));
  const cases = parsePytestCaseLogs(tests?.details);
  const metrics = verification?.metrics;

  return (
    <article className="veriflow-card rounded-2xl p-5 min-w-0 flex flex-col gap-4" aria-label={`${title} results`}>
      <div>
        <p className="text-xs font-semibold uppercase tracking-wider text-violet-600">{subtitle}</p>
        <h2 className="text-lg font-bold text-slate-900 mt-1">{title}</h2>
        {snapshot?.note && <p className="text-xs text-slate-500 mt-1">{snapshot.note}</p>}
      </div>
      {!snapshot ? <p className="text-sm text-slate-500">{missing}</p> : <>
        <div className="grid grid-cols-2 gap-2">
          <div className="rounded-xl bg-violet-50 p-3"><div className="text-xs text-slate-600">Verification score</div><div className="text-xl font-bold text-violet-800">{score.score == null ? 'N/A' : `${score.score}%`}</div><div className="text-xs text-slate-500">{score.evaluated ? `${score.passed}/${score.evaluated} non-test checks` : 'No checks available'}</div></div>
          <div className="rounded-xl bg-sky-50 p-3"><div className="text-xs text-slate-600">Test passing rate</div><div className="text-xl font-bold text-sky-800">{rate.rate == null ? 'N/A' : `${rate.rate}%`}</div><div className="text-xs text-slate-500">{rate.total ? `${rate.passed}/${rate.total} tests passed` : 'No test results available'}</div></div>
        </div>
        {!verification ? <p className="text-sm text-amber-700">Verification is not available for this exact version.</p> : <>
          <div className="text-sm"><span className="font-semibold">Verdict:</span> {verification.overallVerdict || 'Unavailable'}</div>
          <section>
            <h3 className="text-sm font-bold text-slate-800">Test results</h3>
            {metrics && metrics.totalTests > 0 ? <p className="text-xs text-slate-600 mt-1">{metrics.passedTests} passed · {metrics.failedTests} failed · {metrics.errorTests} errors · {metrics.skippedTests} skipped · {metrics.deselectedTests} deselected</p> : <p className="text-xs text-slate-500 mt-1">No completed test count was reported.</p>}
            {cases.length > 0 ? <ul className="mt-2 space-y-1 max-h-56 overflow-auto">{cases.map((item, index) => <li key={`${item.nodeId}-${index}`} className="text-xs rounded-lg bg-slate-50 p-2 break-all"><strong className={item.outcome === 'FAILED' || item.outcome === 'ERROR' ? 'text-rose-700' : 'text-slate-700'}>{item.outcome}</strong> {item.nodeId}{(item.outcome === 'FAILED' || item.outcome === 'ERROR') && <details className="mt-1"><summary className="cursor-pointer text-violet-700">Failure details</summary><pre className="whitespace-pre-wrap break-words mt-1 text-slate-600">{item.log}</pre></details>}</li>)}</ul> : <p className="text-xs text-slate-500 mt-2">Individual test names were not reported; see the test log below.</p>}
            {tests?.details && <details className="mt-2 text-xs"><summary className="cursor-pointer font-semibold text-violet-700">Full test log</summary><pre className="mt-2 max-h-64 overflow-auto whitespace-pre-wrap break-words rounded-lg bg-slate-950 text-slate-100 p-3">{tests.details}</pre></details>}
          </section>
          {metrics && <details className="text-xs"><summary className="cursor-pointer font-semibold text-violet-700">All reported metrics</summary><pre className="mt-2 max-h-48 overflow-auto whitespace-pre-wrap break-words rounded-lg bg-slate-50 p-3">{JSON.stringify(metrics, null, 2)}</pre></details>}
          <section><h3 className="text-sm font-bold text-slate-800">Verification checks</h3><ul className="mt-2 space-y-2">{(verification.techniques ?? []).map((t, i) => <li key={`${t.id}-${i}`} className="text-xs border border-slate-100 rounded-lg p-2"><strong>{t.name}</strong> <span className="text-slate-500">· {t.status}</span>{t.issues?.map((issue, n) => <p key={n} className="mt-1 text-rose-700 break-words">{issue.file}{issue.line != null ? `:${issue.line}` : ''}{issue.file ? ' — ' : ''}{issue.message}</p>)}{t.details && <details className="mt-1"><summary className="cursor-pointer text-violet-700">Check details</summary><pre className="mt-1 whitespace-pre-wrap break-words max-h-48 overflow-auto">{t.details}</pre></details>}</li>)}</ul>{verification.verdictDiagnostics?.map((item, i) => <p key={i} className="mt-1 text-xs text-amber-700">{item}</p>)}{verification.independentChecks && <details className="mt-2 text-xs"><summary className="cursor-pointer text-violet-700 font-semibold">Independent check results</summary><pre className="mt-1 max-h-48 overflow-auto whitespace-pre-wrap break-words">{JSON.stringify(verification.independentChecks, null, 2)}</pre></details>}</section>
        </>}
        <section><h3 className="text-sm font-bold text-slate-800">Code files</h3>{snapshot.files.length ? snapshot.files.map((file, i) => <details key={`${file.path}-${i}`} className="mt-2 text-xs" open={i === 0}><summary className="cursor-pointer font-semibold text-violet-700 break-all">{file.path || file.name}</summary><pre className="mt-2 max-h-96 overflow-auto whitespace-pre-wrap break-words rounded-lg bg-slate-950 text-slate-100 p-3"><code>{file.content}</code></pre></details>) : <p className="text-xs text-slate-500">No code files available.</p>}</section>
      </>}
    </article>
  );
}

export function Step6Results({ stages, repairIterations = [], optimizerMessage, onBack, onExportReport, onExportPdf }: Props) {
  return <div className="flex-1 max-w-[1600px] w-full mx-auto px-4 md:px-8 py-6 flex flex-col gap-5 animate-fade-up">
    <div><button onClick={onBack} className="inline-flex items-center gap-1 text-xs text-slate-500 hover:text-slate-900 mb-2"><ArrowLeft className="w-3.5 h-3.5" /> Back to optimizer</button><div className="flex items-center gap-2"><BarChart3 className="w-6 h-6 text-violet-600" /><h1 className="text-2xl font-bold text-slate-900">Results comparison</h1></div><p className="text-sm text-slate-500 mt-1">Compare the original code with repair iteration 1 and repair iteration 2. Scores use the verification recorded for each exact version; missing results are never assumed to pass.</p></div>
    {(onExportReport || onExportPdf) && <div><div className="flex flex-wrap gap-2">{onExportReport && <button type="button" onClick={onExportReport} className="btn-primary inline-flex items-center gap-2 px-4 py-2 text-sm font-semibold cursor-pointer"><Download className="w-4 h-4" /> Export full report (.md)</button>}{onExportPdf && <button type="button" title="Opens the print dialog; choose Save as PDF" onClick={onExportPdf} className="inline-flex items-center gap-2 rounded-xl border border-violet-200 bg-white px-4 py-2 text-sm font-semibold text-violet-800 hover:bg-violet-50 cursor-pointer"><Printer className="w-4 h-4" /> Export PDF</button>}</div><p className="text-xs text-slate-500 mt-1">Includes available prompts, code, test details, and repair and optimizer logs. Review before sharing.</p></div>}
    {optimizerMessage && <p className="text-xs rounded-xl bg-slate-50 border border-slate-200 p-3 text-slate-600">Optimizer: {optimizerMessage}</p>}
    <div className="grid grid-cols-1 xl:grid-cols-3 gap-4 items-start">
      <ResultColumn title="Generated code" subtitle="Original" snapshot={stages.original} missing="No original code snapshot is available." />
      <ResultColumn title="Repair 1" subtitle="First repair" snapshot={repairIterations[0] ?? stages.repaired} missing="Repair iteration 1 has not been produced." />
      <ResultColumn title="Repair 2" subtitle="Second repair" snapshot={repairIterations[1] ?? null} missing="Repair iteration 2 has not been produced." />
    </div>
  </div>;
}
