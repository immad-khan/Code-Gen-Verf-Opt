import { afterEach, describe, expect, it, vi } from 'vitest';
import { renderToStaticMarkup } from 'react-dom/server';
import { createInitialResultData } from '../App';
import { Step6Results } from '../components/Step6Results';
import type { OptimizationResponse } from '../types';
import type { VerificationResponse } from '../services/verificationService';
import { emptyResultStages } from './resultStages';
import { buildSessionReport, downloadSessionReport, type SessionReportInput } from './sessionReport';

const code = { name: 'solution.py', path: 'solution.py', content: 'def f(x): return x', language: 'python', description: '', category: 'solution' as const };
const verification = { overallVerdict: 'FAIL', techniques: [{ id: 3, name: 'Unit tests', status: 'FAIL', details: 'test_f FAILED: expected 1', issues: [], durationMs: 1 }], metrics: { totalTests: 2, passedTests: 1, failedTests: 1, passRate: 50 } } as unknown as VerificationResponse;
const repair = { iterations: [{ iterationNumber: 1, diagnosis: { bugs: [] }, critiquePrompt: 'repair prompt', llmCritiqueResponse: 'repair response', repairedFiles: [code], reVerification: verification, durationMs: 3 }], summary: {}, initialDiagnosis: {}, finalDiagnosis: {}, totalDurationMs: 3 } as unknown as OptimizationResponse;
const input: SessionReportInput = {
  prompt: 'Write f(x)', confirmedInterface: { name: 'f', signature: 'def f(x):', docstring: 'test' },
  lockedTestSuite: { testCode: 'def test_f(): assert f(1) == 1', hash: 'hash', testCount: 2, isLocked: true },
  benchmarkInfo: null, resultData: { ...createInitialResultData(), modelUsed: 'TEST MODEL' },
  stages: { ...emptyResultStages(), original: { files: [code], verification }, repaired: { files: [code], verification } },
  repair, compare: null, optimizer: { status: 'rejected', message: 'candidate rejected', log: [] }, exportedAt: '2026-01-01',
};

afterEach(() => vi.unstubAllGlobals());
describe('full session report', () => {
  it('includes the task, tests, code versions, failures, repair prompts and optimizer outcome', () => {
    const report = buildSessionReport(input);
    for (const text of ['Write f(x)', 'TEST MODEL', 'def test_f()', 'Generated code', 'Repaired code', 'Optimized code', '50%', 'test_f FAILED', 'def f(x): return x', 'repair prompt', 'repair response', 'candidate rejected']) expect(report).toContain(text);
    expect(report).toContain('Not available for this run');
  });
  it('labels server-side benchmark suites as a preview and safely handles nested Markdown fences', () => {
    const report = buildSessionReport({ ...input, prompt: 'A ``` code block', benchmarkInfo: { benchmark: 'humaneval', problemId: '0' }, lockedTestSuite: { ...input.lockedTestSuite!, testCode: '# preview' } });
    expect(report).toContain('not the complete tests');
    expect(report).toContain('````\nA ``` code block\n````');
    expect(report).toContain('# preview');
  });
  it('does not serialize unrelated generation data or configured credentials', () => {
    const extra = { ...input.resultData, apiKey: 'SECRET_KEY_SENTINEL' };
    expect(buildSessionReport({ ...input, resultData: extra })).not.toContain('SECRET_KEY_SENTINEL');
  });
  it('shows the export action and downloads a Markdown file', () => {
    expect(renderToStaticMarkup(<Step6Results stages={input.stages} onBack={() => {}} onExportReport={() => {}} />)).toContain('Export full report (.md)');
    const link = { href: '', download: '', click: vi.fn(), remove: vi.fn() };
    const body = { appendChild: vi.fn() };
    const revoke = vi.fn();
    vi.stubGlobal('document', { createElement: vi.fn(() => link), body });
    vi.stubGlobal('URL', { createObjectURL: vi.fn(() => 'blob:report'), revokeObjectURL: revoke });
    vi.stubGlobal('window', { setTimeout: (fn: () => void) => fn() });
    downloadSessionReport(input);
    expect(link.href).toBe('blob:report');
    expect(link.download).toMatch(/\.md$/);
    expect(link.click).toHaveBeenCalledOnce();
    expect(revoke).toHaveBeenCalledWith('blob:report');
  });
});
