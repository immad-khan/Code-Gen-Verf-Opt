import { describe, expect, it } from 'vitest';
import { renderToStaticMarkup } from 'react-dom/server';
import { Step6Results } from '../components/Step6Results';
import { emptyResultStages, recordVerification, sameFiles } from './resultStages';
import type { GeneratedCodeFile } from '../types';
import type { VerificationResponse } from '../services/verificationService';

const file = (content: string, path = 'solution.py'): GeneratedCodeFile => ({ name: path, path, content, category: 'solution', description: '', language: 'python' });
const verification = (passed: boolean): VerificationResponse => ({
  overallVerdict: passed ? 'VERIFIED' : 'FAIL', totalPassed: passed ? 2 : 1, totalFailed: passed ? 0 : 1, totalSkipped: 0, totalDurationMs: 10,
  techniques: [
    { id: 1, name: 'Syntax', status: 'PASS', details: '', issues: [], durationMs: 1 },
    { id: 3, name: 'Unit tests', status: passed ? 'PASS' : 'FAIL', details: passed ? 'test_code.py::test_one PASSED' : 'test_code.py::test_one FAILED\n=== FAILURES ===\n___ test_one ___\nAssertionError: expected 2', issues: [], durationMs: 1 },
  ],
  metrics: { totalTests: 2, passedTests: passed ? 2 : 1, failedTests: passed ? 0 : 1, passRate: passed ? 100 : 50, skippedTests: 0, errorTests: 0, deselectedTests: 0 } as VerificationResponse['metrics'],
});

describe('result snapshots', () => {
  it('updates verification only for matching file contents, regardless of file order', () => {
    const original = [file('original'), file('helper', 'helper.py')];
    const repaired = [file('repaired'), file('helper', 'helper.py')];
    const stages = { ...emptyResultStages(), original: { files: original, verification: null }, repaired: { files: repaired, verification: null } };
    expect(sameFiles(original, [...original].reverse())).toBe(true);
    expect(sameFiles(original, repaired)).toBe(false);
    const next = recordVerification(stages, [...repaired].reverse(), verification(true));
    expect(next.original?.verification).toBeNull();
    expect(next.repaired?.verification?.overallVerdict).toBe('VERIFIED');
  });

  it('shows three separate versions, scores, named failures and the actual code', () => {
    const markup = renderToStaticMarkup(<Step6Results onBack={() => {}} stages={{
      original: { files: [file('original code')], verification: verification(false) },
      repaired: { files: [file('repaired code')], verification: verification(true) },
      optimized: { files: [file('optimized code')], verification: verification(true) },
    }} />);
    for (const text of ['Generated code', 'Repaired code', 'Optimized code', '50%', '100%', 'test_code.py::test_one', 'AssertionError: expected 2', 'original code', 'repaired code', 'optimized code']) expect(markup).toContain(text);
  });

  it('labels unavailable results rather than showing a passing score', () => {
    const markup = renderToStaticMarkup(<Step6Results onBack={() => {}} stages={{ ...emptyResultStages(), original: { files: [file('code')], verification: null } }} />);
    expect(markup).toContain('Verification is not available for this exact version');
    expect(markup).toContain('No repair has been produced');
    expect(markup).toContain('No optimized version was applied');
    expect(markup).not.toContain('100%');
  });
});
