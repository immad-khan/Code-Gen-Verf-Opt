import type { AIResultData, CompareRepairResponse, InterfaceDefinition, LockedTestSuite, OptimizationResponse } from '../types';
import type { OptimizerWorkbenchState } from '../components/Step5Optimizer';
import type { ResultStages, CodeStageSnapshot } from './resultStages';
import { summarizePassingRate, summarizeVerificationScore } from './verificationSummary';

export interface SessionReportInput {
  prompt: string;
  confirmedInterface: InterfaceDefinition | null;
  lockedTestSuite: LockedTestSuite | null;
  benchmarkInfo: { benchmark: string; problemId: string } | null;
  resultData: AIResultData;
  stages: ResultStages;
  repair: OptimizationResponse | null;
  compare: CompareRepairResponse | null;
  optimizer: OptimizerWorkbenchState;
  verificationError?: string | null;
  repairError?: string | null;
  exportedAt?: string;
}

// Use a longer fence than any backtick sequence in the content, so a prompt or
// generated file cannot accidentally break the report's Markdown formatting.
function block(value: unknown, language = ''): string {
  const text = typeof value === 'string' ? value : JSON.stringify(value, null, 2) ?? 'Not available.';
  let longest = 0;
  for (const match of text.matchAll(/`+/g)) longest = Math.max(longest, match[0].length);
  const fence = '`'.repeat(Math.max(3, longest + 1));
  return `${fence}${language}\n${text}\n${fence}`;
}

function stageReport(title: string, stage: CodeStageSnapshot | null): string {
  if (!stage) return `## ${title}\n\nNot available for this run.\n`;
  const result = stage.verification;
  const score = summarizeVerificationScore(result);
  const rate = summarizePassingRate(result);
  const files = stage.files.length ? stage.files.map(file => `### File: ${file.path || file.name}\n\n${block(file.content, file.language === 'python' ? 'python' : '')}`).join('\n\n') : 'No files recorded.';
  return [
    `## ${title}`,
    stage.note ?? '',
    `Verdict: ${result?.overallVerdict ?? 'Not available'}`,
    `Verification score: ${score.score == null ? 'N/A' : `${score.score}% (${score.passed}/${score.evaluated} non-unit checks)`}`,
    `Unit-test passing rate: ${rate.rate == null ? 'N/A' : `${rate.rate}% (${rate.passed}/${rate.total})`}`,
    '### Verification results and test logs',
    result ? block(result, 'json') : 'Verification was not recorded for this exact code version.',
    '### Code', files,
  ].filter(Boolean).join('\n\n') + '\n';
}

export function buildSessionReport(input: SessionReportInput): string {
  const { lockedTestSuite: suite, benchmarkInfo: benchmark } = input;
  const tests = !suite ? 'No locked test suite was recorded.' : [
    `Locked: ${suite.isLocked ? 'yes' : 'no'}`,
    `Suite hash: ${suite.hash || 'not available'}`,
    `Recorded test count: ${suite.testCount}`,
    `Locked at: ${suite.lockedAtUtc || 'not available'}`,
    ...(suite.warnings?.length ? [`Warnings: ${suite.warnings.join('; ')}`] : []),
    benchmark
      ? 'The full benchmark suite and expected outputs are server-side. The following is the available preview, not the complete tests.'
      : 'The following test source is the locked suite available in this session.',
    suite.testCode ? block(suite.testCode, 'python') : 'Test source is not available in this session.',
  ].join('\n\n');
  const repair = input.repair;
  const iterations = repair?.iterations?.length ? repair.iterations.map(iteration => [
    `### Repair iteration ${iteration.iterationNumber}`,
    `Duration: ${iteration.durationMs} ms`,
    'Diagnosis before this attempt:', block(iteration.diagnosis, 'json'),
    'Prompt sent to the model:', block(iteration.critiquePrompt || 'Not available.'),
    'Model response:', block(iteration.llmCritiqueResponse || 'Not available.'),
    'Re-verification after this attempt:', iteration.reVerification ? block(iteration.reVerification, 'json') : 'Not available.',
    ...iteration.repairedFiles.map(file => `Repaired file: ${file.path || file.name}\n\n${block(file.content, file.language === 'python' ? 'python' : '')}`),
  ].join('\n\n')).join('\n\n') : 'No repair iterations were recorded.';
  return [
    '# VeriFlow session report',
    `Exported: ${input.exportedAt ?? new Date().toISOString()}`,
    'This report may contain private prompts, source code, test inputs, expected outputs, and model responses. Share it carefully. Configured API keys are not added to the report.',
    '## Original task prompt', block(input.prompt || 'Not available.'),
    '## Generation details', `Model: ${input.resultData.modelUsed || 'Not recorded'}\n\nGenerated at: ${input.resultData.timestamp || 'Not recorded'}`,
    '## Confirmed interface', input.confirmedInterface ? block(input.confirmedInterface, 'json') : 'Not available.',
    '## Unit tests', benchmark ? `Benchmark: ${benchmark.benchmark} / ${benchmark.problemId}` : 'User-generated or manually entered tests.', tests,
    stageReport('Generated code', input.stages.original),
    stageReport('Repaired code', input.stages.repaired),
    stageReport('Optimized code', input.stages.optimized),
    '## Repair history', input.repairError ? `Repair error: ${input.repairError}` : '',
    repair ? `Summary and diagnoses:\n\n${block({ repairSkipped: repair.repairSkipped, initialDiagnosis: repair.initialDiagnosis, finalDiagnosis: repair.finalDiagnosis, summary: repair.summary, totalDurationMs: repair.totalDurationMs, runResult: repair.runResult }, 'json')}` : 'Repair was not run or its history is unavailable.',
    iterations,
    input.compare ? `## Repair comparison\n\n${block(input.compare, 'json')}` : '',
    '## Performance optimizer history', `Status: ${input.optimizer.status}\n\n${input.optimizer.message || 'No optimizer message was recorded.'}`,
    input.optimizer.log?.length ? `Optimizer log:\n\n${block(input.optimizer.log, 'json')}` : 'No optimizer log was recorded.',
    input.optimizer.result ? `Optimizer measurements and details:\n\n${block(input.optimizer.result, 'json')}` : 'No optimizer measurements were recorded.',
    input.verificationError ? `## Verification error\n\n${block(input.verificationError)}` : '',
  ].filter(Boolean).join('\n\n') + '\n';
}

export function downloadSessionReport(input: SessionReportInput): void {
  const url = URL.createObjectURL(new Blob([buildSessionReport(input)], { type: 'text/markdown;charset=utf-8' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = `veriflow-session-report-${Date.now()}.md`;
  document.body.appendChild(link);
  link.click();
  link.remove();
  // Allow the browser to start the download before releasing the Blob URL.
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function escapeHtml(value: string): string {
  return value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

/** Opens a print-ready report; the browser's print dialog can save it as a PDF. */
export function exportSessionReportAsPdf(input: SessionReportInput): void {
  const printWindow = window.open('', '_blank');
  if (!printWindow) return;

  const report = escapeHtml(buildSessionReport(input));
  printWindow.document.open();
  printWindow.document.write(`<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>VeriFlow session report</title>
  <style>
    @page { margin: 18mm; }
    body { color: #172033; font: 10pt/1.5 Arial, sans-serif; margin: 0; }
    h1 { color: #6d28d9; font-size: 20pt; }
    pre { font: 8pt/1.4 Consolas, monospace; white-space: pre-wrap; overflow-wrap: anywhere; }
    @media screen { body { margin: 24px auto; max-width: 900px; padding: 0 24px; } }
  </style>
</head>
<body><pre>${report}</pre></body>
</html>`);
  printWindow.document.close();
  printWindow.focus();
  printWindow.setTimeout(() => printWindow.print(), 250);
}
