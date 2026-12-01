import type { OptimizationResponse } from '../types';

const categoryRepairRate = (before: number, after: number): number | null =>
  before > 0 ? Math.round((Math.max(0, before - after) / before) * 1000) / 10 : null;

/** Merge a separately requested R2 response into the R0/R1 repair history. */
export function appendRepairIteration(
  first: OptimizationResponse,
  next: OptimizationResponse,
): OptimizationResponse {
  const newIteration = next.iterations[0];
  if (!newIteration) return first;

  const iteration2 = { ...newIteration, iterationNumber: 2 };
  const iterations = [...first.iterations, iteration2];
  const finalDiagnosis = next.finalDiagnosis;
  const initial = first.initialDiagnosis;
  const finalVerdict = next.summary.finalVerdict;
  const initialVerdict = first.summary.initialVerdict;
  const repairSuccessRate = initialVerdict === 'FAIL'
    ? finalVerdict === 'VERIFIED' ? 100 : finalVerdict === 'FAIL' ? 0 : null
    : null;
  const runRounds = first.runResult?.rounds ?? [];
  const nextRounds = (next.runResult?.rounds ?? []).filter((round) => round.roundIndex > 0);
  const rounds = [
    ...runRounds,
    ...nextRounds.map((round, index) => ({ ...round, roundIndex: iterations.length - nextRounds.length + index + 1 })),
  ];

  const summary = {
    ...next.summary,
    totalBugsBefore: initial.totalBugs,
    totalBugsAfter: finalDiagnosis.totalBugs,
    totalBugsFixed: Math.max(0, initial.totalBugs - finalDiagnosis.totalBugs),
    repairSuccessRate,
    iterationsPerformed: iterations.length,
    bugsFixedIteration1: iterations.find((it) => it.iterationNumber === 1)?.bugsFixedThisIteration ?? 0,
    bugsFixedIteration2: iteration2.bugsFixedThisIteration,
    syntaxRepairRate: categoryRepairRate(initial.syntaxBugs, finalDiagnosis.syntaxBugs),
    runtimeRepairRate: categoryRepairRate(initial.runtimeBugs, finalDiagnosis.runtimeBugs),
    functionalRepairRate: categoryRepairRate(initial.functionalBugs, finalDiagnosis.functionalBugs),
    initialVerdict,
    finalVerdict,
    initialPassRate: first.summary.initialPassRate,
    finalPassRate: next.summary.finalPassRate,
    bugEvolutions: [
      ...first.summary.bugEvolutions,
      ...next.summary.bugEvolutions.map((evolution) => ({ ...evolution, iteration: 2 })),
    ],
  };

  const runResult = next.runResult || first.runResult;
  return {
    ...next,
    initialDiagnosis: initial,
    finalDiagnosis,
    iterations,
    summary,
    totalDurationMs: first.totalDurationMs + next.totalDurationMs,
    runResult: runResult
      ? {
          ...runResult,
          initialFailingBugs: initial.totalBugs,
          fixedBugs: summary.totalBugsFixed,
          repairSuccessRate,
          overallVerdict: finalVerdict,
          rounds,
          totalDurationMs: first.totalDurationMs + next.totalDurationMs,
        }
      : undefined,
  };
}
