export type PytestOutcome = 'PASSED' | 'FAILED' | 'ERROR' | 'SKIPPED' | 'XFAIL' | 'XPASS';

export interface PytestCaseLog {
  nodeId: string;
  outcome: PytestOutcome;
  summaryLine: string;
  log: string;
}

const RESULT_LINE = /^\s*(.+?)\s+(PASSED|FAILED|ERROR|SKIPPED|XFAIL|XPASS)(?:\s+\[[^\]]+\])?\s*$/i;
const FAILURE_HEADING = /^_{3,}\s*(.*?)\s*_{3,}$/;

/** Parse verbose pytest output and associate short failure tracebacks with each test item. */
export function parsePytestCaseLogs(output: string | null | undefined): PytestCaseLog[] {
  if (!output) return [];
  const lines = output.split(/\r?\n/);
  const results: Array<Omit<PytestCaseLog, 'log'>> = [];

  for (const line of lines) {
    const match = line.match(RESULT_LINE);
    if (!match || !match[1].includes('::')) continue; // Ignore the aggregate summary line.
    results.push({
      nodeId: match[1].trim(),
      outcome: match[2].toUpperCase() as PytestOutcome,
      summaryLine: line.trim(),
    });
  }

  const sections: Array<{ heading: string; lines: string[] }> = [];
  let inFailures = false;
  let current: { heading: string; lines: string[] } | null = null;
  for (const line of lines) {
    if (/=+\s*FAILURES\s*=+/.test(line)) {
      inFailures = true;
      continue;
    }
    if (inFailures && /short test summary info/i.test(line)) break;
    const heading = line.match(FAILURE_HEADING);
    if (inFailures && heading) {
      if (current) sections.push(current);
      current = { heading: heading[1].trim(), lines: [line] };
      continue;
    }
    if (current) current.lines.push(line);
  }
  if (current) sections.push(current);

  return results.map((result) => {
    if (result.outcome !== 'FAILED' && result.outcome !== 'ERROR') {
      return { ...result, log: result.summaryLine };
    }
    const shortName = result.nodeId.split('::').at(-1)?.toLowerCase() ?? result.nodeId.toLowerCase();
    const section = sections.find(({ heading }) => {
      const normalized = heading.toLowerCase();
      return normalized.includes(shortName) || shortName.endsWith(normalized);
    });
    return { ...result, log: section?.lines.join('\n').trim() || output };
  });
}
