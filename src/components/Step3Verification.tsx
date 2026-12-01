import React, { useState } from 'react';
import { AIResultData, ApiSettings, InterfaceDefinition } from '../types';
import { VerificationResponse } from '../services/verificationService';
import { PROVIDERS } from './ApiSettingsModal';
import { parsePytestCaseLogs } from '../lib/pytestLog';
import { summarizeVerificationScore } from '../lib/verificationSummary';
import {
  ArrowLeft, AlertTriangle, Info,
  Terminal, BarChart2, ChevronDown, ChevronUp, Sparkles, CheckCircle2, HelpCircle, RefreshCw, XCircle,
  Sliders
} from 'lucide-react';

function formatTechniqueDetails(details: string | null | undefined): string {
  if (!details) return '';
  try {
    const parsed: unknown = JSON.parse(details);
    if (parsed && typeof parsed === 'object') {
      const pretty = JSON.stringify(parsed, null, 2);
      const summary = 'summary' in parsed && typeof parsed.summary === 'string' ? `${parsed.summary}\n\n` : '';
      return `${summary}${pretty}`;
    }
  } catch {
    // Most checks return console text rather than JSON; preserve it verbatim.
  }
  return details;
}

interface Step3VerificationProps {
  result: AIResultData;
  onUpdateFindings?: (newFindings: any[]) => void;
  onBackToCode: () => void;
  onBackToPrompt?: () => void;
  onExport?: () => void;
  onProceedToOptimization?: () => void;
  backendVerification: VerificationResponse | null;
  verificationError?: string | null;
  isVerifying: boolean;
  onRetryVerification?: (overrideSecondarySettings?: ApiSettings | null) => void;
  title?: string;
  stepBadge?: string;
  backButtonLabel?: string;
  nextButtonLabel?: string;
  apiSettings?: ApiSettings;
  prompt?: string;
  interfaceDef?: InterfaceDefinition;
  secondaryApiSettings?: ApiSettings | null;
  onUpdateSecondaryApiSettings?: (settings: ApiSettings | null) => void;
}

export const Step3Verification: React.FC<Step3VerificationProps> = ({
  result: _result,
  onBackToCode,
  onProceedToOptimization,
  backendVerification,
  verificationError,
  isVerifying,
  onRetryVerification,
  title = 'Verification Results',
  stepBadge,
  backButtonLabel = 'Back to code',
  nextButtonLabel = 'Proceed to Optimization →',
  apiSettings,
  prompt: _prompt,
  interfaceDef: _interfaceDef,
  secondaryApiSettings,
  onUpdateSecondaryApiSettings,
}) => {
  const [showDetailedLogs, setShowDetailedLogs] = useState(false);
  const [expandedTechniqueId, setExpandedTechniqueId] = useState<number | null>(null);
  const [expandedTestId, setExpandedTestId] = useState<string | null>(null);
  const [showSecondarySettings, setShowSecondarySettings] = useState(false);

  const [secProvider, setSecProvider] = useState<ApiSettings['provider']>(
    secondaryApiSettings?.provider || (apiSettings?.provider === 'groq' ? 'openrouter' : 'groq')
  );
  const [secModel, setSecModel] = useState<string>(
    secondaryApiSettings?.model || ''
  );
  const [secApiKey, setSecApiKey] = useState<string>(
    secondaryApiSettings?.apiKey || ''
  );

  const handleRunDifferentialCheck = () => {
    const secSettings: ApiSettings = {
      provider: secProvider,
      model: secModel.trim() || 'default',
      apiKey: secApiKey.trim() || (secProvider === apiSettings?.provider ? (apiSettings?.apiKey || '') : ''),
    };
    if (onUpdateSecondaryApiSettings) {
      onUpdateSecondaryApiSettings(secSettings);
    }
    if (onRetryVerification) {
      onRetryVerification(secSettings);
    }
  };

  const independentChecks = backendVerification?.independentChecks;
  const promptCheck = independentChecks?.promptExamples || {
    executed: false,
    totalExamples: 0,
    passedExamples: 0,
    failedExamples: 0,
    examples: [],
    warnings: [],
  };
  const fuzzCheck = independentChecks?.fuzzCheck || {
    executed: false,
    inputsTried: 0,
    hasUnexpectedException: false,
    hasWrongReturnType: false,
    hasTimeout: false,
    failureDetails: undefined,
    warnings: [],
  };
  const secondSolCheck = independentChecks?.secondSolution || {
    enabled: Boolean(secondaryApiSettings),
    executed: false,
    secondaryModel: secondaryApiSettings?.model,
    totalInputsTested: 0,
    disagreementCount: 0,
    disagreements: [],
    warnings: [],
  };

  const fuzzHasAnomaly = fuzzCheck.hasUnexpectedException || fuzzCheck.hasWrongReturnType || fuzzCheck.hasTimeout;
  const expectedRejectionCount = fuzzCheck.expectedRejections || 0;
  const fuzzStatus = !fuzzCheck.executed
    ? 'Not executed'
    : fuzzHasAnomaly
      ? 'Anomaly flagged'
      : expectedRejectionCount > 0
        ? 'Input rejected'
        : fuzzCheck.warnings.length > 0
          ? 'Review notes'
          : 'Clean';

  const structuredWarningCount =
    (promptCheck.warnings?.length || 0) +
    (fuzzCheck.warnings?.length || 0) +
    (secondSolCheck.warnings?.length || 0);
  // allWarnings is the aggregate of the three arrays, so use it only as a
  // compatibility fallback instead of double-counting the same warnings.
  const totalIndependentWarnings = structuredWarningCount || (independentChecks?.allWarnings?.length || 0);

  const m = backendVerification?.metrics;
  const hasResult = Boolean(backendVerification);
  const hasSkippedOrError = Boolean(
    backendVerification?.techniques?.some(t => t.status === 'SKIP' || t.status === 'ERROR')
  );
  const isFullyVerified = backendVerification?.overallVerdict === 'VERIFIED';
  const showNotVerified = !isFullyVerified;
  
  // Real metrics calculated directly from backend verification results
  const passRate = m?.totalTests ? Math.round(m.passRate) : null;
  const passedTests = m?.passedTests ?? null;
  const totalTests = m?.totalTests ?? null;
  const verificationScore = summarizeVerificationScore(backendVerification);
  const score = verificationScore.score;
  const pytestTechnique = backendVerification?.techniques.find(t => t.id === 3);
  const pytestCaseLogs = parsePytestCaseLogs(pytestTechnique?.details);

  // Helper to explain why any issue is a problem
  const getWhyItIsAnIssue = (msg: string, tech: string) => {
    const text = (msg || '').toLowerCase();
    if (text.includes('syntaxerror') || text.includes('syntax')) {
      return 'Invalid Python syntax prevents the interpreter from parsing or compiling the code into bytecode. The program crashes immediately upon load.';
    }
    if (text.includes('indentationerror') || text.includes('taberror')) {
      return 'Python enforces whitespace indentation for code blocks. Misaligned indentation corrupts block scope and halts the interpreter before execution.';
    }
    if (text.includes('modulenotfounderror') || text.includes('importerror')) {
      return 'The required library or module does not exist in the environment or cannot be resolved, causing an unhandled startup crash.';
    }
    if (text.includes('assertionerror') || text.includes('assert')) {
      return 'The computed output does not match expected test assertions, indicating a functional algorithm defect or missing edge-case handling.';
    }
    if (text.includes('indexerror')) {
      return 'Attempted to access a sequence item outside its valid bounds, causing an unhandled runtime crash.';
    }
    if (text.includes('keyerror')) {
      return 'A dictionary key was accessed that does not exist in the collection, crashing execution without defensive .get() or membership guards.';
    }
    if (text.includes('zerodivisionerror')) {
      return 'Dividing or taking modulo by zero results in a fatal arithmetic crash when denominator inputs evaluate to zero.';
    }
    if (text.includes('nameerror') || text.includes('unboundlocalerror')) {
      return 'A variable, parameter, or helper is referenced before declaration or is misspelled, triggering an immediate crash at runtime.';
    }
    if (text.includes('typeerror')) {
      return 'An operation or function was invoked with incompatible types or wrong parameter count, violating the function signature contract.';
    }
    if (text.includes('attributeerror')) {
      return 'Calling a non-existent method or property on an object halts execution.';
    }
    if (text.includes('timeout') || text.includes('recursionerror')) {
      return 'Unbounded loops or missing recursion base cases prevent execution from terminating, causing process hang or stack overflow.';
    }
    if (tech.includes('Radon')) {
      return 'High cyclomatic complexity and low maintainability make the logic fragile, defect-prone, and difficult to test.';
    }
    if (tech.includes('Semgrep') || tech.includes('Security')) {
      return 'Identified security or correctness flaw that violates safe production standards.';
    }
    return 'Violates correctness, security, or runtime constraints, preventing this check from passing automated quality verification.';
  };

  // Compile real issues from backend verification techniques
  const allVerificationIssues = React.useMemo(() => {
    const list: Array<{
      id: string;
      title: string;
      source: string;
      severity: string;
      file: string;
      line?: number | string;
      message: string;
      whyIsThisAnIssue: string;
      snippet?: string;
      fix?: string;
    }> = [];

    if (backendVerification) {
      backendVerification.techniques.forEach(t => {
        t.issues.forEach((iss, iIdx) => {
          list.push({
            id: `backend-${t.id}-${iIdx}`,
            title: `${t.name}: ${iss.message.slice(0, 75)}`,
            source: t.name,
            severity: iss.severity || (t.status === 'FAIL' ? 'HIGH' : 'MEDIUM'),
            file: iss.file || 'project',
            line: iss.line,
            message: iss.message,
            whyIsThisAnIssue: getWhyItIsAnIssue(iss.message, t.name),
            snippet: iss.codeSnippet
              ? iss.codeSnippet.split('\n').find((l: string) => l.trim().startsWith('→') || l.includes('def ') || l.includes('class ') || l.trim().length > 0)?.replace(/^\s*→?\s*\d+:\s*/, '').trim().slice(0, 120) ?? undefined
              : undefined,
          });
        });
      });
    }

    return list;
  }, [backendVerification]);

  // Real issues extracted per technique
  const syntaxTechnique = backendVerification?.techniques.find(t => t.id === 1 || t.name.includes('Syntax'));
  const syntaxIssues = syntaxTechnique?.issues || [];

  const importTechnique = backendVerification?.techniques.find(t => t.id === 2 || t.name.includes('Import'));
  const importIssues = importTechnique?.issues || [];

  const runtimeTechnique = backendVerification?.techniques.find(t => t.id === 4 || t.name.includes('Runtime'));
  const runtimeIssues = runtimeTechnique?.issues || [];

  const typeTechnique = backendVerification?.techniques.find(t => t.id === 5 || t.name.includes('Type'));
  const typeIssues = typeTechnique?.issues || [];

  const scoreColor = score == null
    ? 'text-slate-500'
    : score === 100 && isFullyVerified
      ? 'text-emerald-700'
      : score >= 80
        ? 'text-amber-800'
        : 'text-rose-700';

  const arcStroke = score == null
    ? '#64748b'
    : score === 100 && isFullyVerified
      ? '#047857'
      : score >= 80
        ? '#92400e'
        : '#be123c';

  return (
    <div className="flex-1 max-w-6xl w-full mx-auto px-4 md:px-8 py-6 flex flex-col gap-6 animate-fade-up">
      {/* Header Bar */}
      <div className="flex flex-wrap items-center justify-between gap-4 pb-2 border-b border-[color:var(--color-hairline)]">
        <div>
          <button
            onClick={onBackToCode}
            className="inline-flex items-center gap-1.5 text-xs text-[color:var(--color-ink-muted)] hover:text-[color:var(--color-ink)] font-medium transition mb-1 cursor-pointer"
          >
            <ArrowLeft className="w-3.5 h-3.5" /> {backButtonLabel}
          </button>
          <div className="flex items-center gap-2.5">
            <h1 className="text-2xl font-bold text-[color:var(--color-ink)] tracking-tight">{title}</h1>
            {stepBadge && (
              <span className="text-[11px] font-semibold px-2.5 py-0.5 rounded-full bg-[#7c3aed]/15 text-[color:var(--color-brand-soft)] border border-[#7c3aed]/30">
                {stepBadge}
              </span>
            )}
          </div>
        </div>
        <div className="flex items-center gap-3">
          {onProceedToOptimization && (
            <button
              onClick={onProceedToOptimization}
              className="btn-primary px-4 py-2 text-sm font-medium transition flex items-center gap-2 cursor-pointer shadow-[0_4px_14px_rgba(124,58,237,0.4)]"
            >
              <Sparkles className="w-4 h-4" /> {nextButtonLabel}
            </button>
          )}
        </div>
      </div>

      {/* Loading Banner */}
      {isVerifying && (
        <div className="p-4 bg-[color:var(--color-surface-2)] border border-[color:var(--color-hairline)] text-[color:var(--color-ink)] rounded-xl flex items-center gap-3 text-sm animate-pulse">
          <div className="w-4 h-4 border-2 border-[color:var(--color-brand-soft)] border-t-transparent rounded-full animate-spin"></div>
          Running unit tests...
        </div>
      )}

      {/* Real Error Banner: Shown when backend verification fails */}
      {verificationError && !isVerifying && (
        <div className="p-4 bg-red-500/10 border border-red-500/30 rounded-xl flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-sm text-red-200">
          <div className="flex items-start gap-3">
            <XCircle className="w-5 h-5 text-red-400 shrink-0 mt-0.5" />
            <div>
              <div className="font-bold text-red-300">Backend Execution Verification Failed</div>
              <div className="text-xs text-red-300/80 mt-1 font-mono break-all">{verificationError}</div>
              <div className="text-xs text-[color:var(--color-ink-muted)] mt-1.5">
                Ensure the backend on Render is awake and healthy.
              </div>
            </div>
          </div>
          {onRetryVerification && (
            <button
              onClick={() => onRetryVerification()}
              className="btn-primary bg-red-600 hover:bg-red-500 text-white px-4 py-2 text-xs font-semibold rounded-lg shrink-0 flex items-center gap-1.5 transition self-start sm:self-center cursor-pointer"
            >
              <RefreshCw className="w-3.5 h-3.5" />
              Retry Verification
            </button>
          )}
        </div>
      )}

      {/* Top Row: 4 Metric Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-5">
        
        {/* Card 1: Verification Score */}
        <div className="card p-5 flex flex-col items-center justify-between text-center min-h-[220px]">
          <h3 className="text-sm font-semibold text-[color:var(--color-ink)]">Verification Score</h3>
          
          <div className="relative flex flex-col items-center justify-center my-2">
            <svg className="w-36 h-20 overflow-visible" viewBox="0 0 160 90">
              <path
                d="M 15,80 A 65,65 0 0,1 145,80"
                fill="none"
                stroke="var(--color-surface-3)"
                strokeWidth="12"
                strokeLinecap="round"
              />
              <path
                d="M 15,80 A 65,65 0 0,1 145,80"
                fill="none"
                stroke={arcStroke}
                strokeWidth="12"
                strokeLinecap="round"
                strokeDasharray="204"
                strokeDashoffset={204 - (204 * (score ?? 0)) / 100}
                className="transition-all duration-1000 ease-out"
              />
            </svg>
            <div className="absolute bottom-0 flex flex-col items-center">
              <span className={`text-2xl font-extrabold ${scoreColor}`}>
                {score != null ? `${score}%` : (isVerifying ? '...' : '--%')}
              </span>
            </div>
          </div>

          <div>
            <p className="text-xs font-semibold">
              {backendVerification ? (
                <span className={isFullyVerified ? 'text-emerald-800' : 'text-rose-800'}>
                  {backendVerification.overallVerdict} · {verificationScore.passed}/{verificationScore.evaluated} checks passed
                </span>
              ) : (
                <span className="text-[color:var(--color-ink-muted)]">
                  {verificationError ? 'Verification unavailable' : 'Awaiting verification'}
                </span>
              )}
            </p>
            <p className="mt-1 text-[10px] leading-tight text-[color:var(--color-ink-muted)]">Includes executed independent checks; pytest rate is shown separately.</p>
          </div>
        </div>

        {/* Card 2: Coverage / Tests Statistics */}
        <div className="card p-5 flex flex-col items-center justify-between text-center min-h-[220px]">
          <h3 className="text-sm font-semibold text-[color:var(--color-ink)]">Test & Execution Rate</h3>
          
          <div className="my-auto">
            <div className={`text-4xl font-extrabold tracking-tight ${hasResult ? 'text-blue-500' : 'text-gray-500'}`}>
              {passRate != null ? `${passRate}%` : '--%'}
            </div>
            <div className="text-xs font-medium text-[color:var(--color-ink-muted)] mt-2">
              {hasResult ? 'Pytest Pass Rate' : 'Execution Status'}
            </div>
            <div className="text-xs text-[color:var(--color-ink-faint)] mt-0.5">
              {passedTests != null && totalTests != null
                ? `${passedTests}/${totalTests} pytest tests passed`
                : (isVerifying ? 'Running test runner...' : 'No test results')}
            </div>
          </div>

          <div className="w-full text-[11px] text-[color:var(--color-ink-faint)]">
            {backendVerification ? `${backendVerification.totalDurationMs} ms execution time` : ''}
            {backendVerification && (
              <button
                type="button"
                onClick={() => {
                  setShowDetailedLogs(true);
                  setExpandedTechniqueId(3);
                }}
                className="block mx-auto mt-2 font-semibold text-violet-800 hover:text-violet-950 underline underline-offset-2 cursor-pointer"
              >
                View pytest cases and logs
              </button>
            )}
          </div>
        </div>

        {/* Card 3: Syntax & AST Parsing */}
        <div className="card p-5 flex flex-col justify-between min-h-[220px]">
          <div>
            <div className="flex items-center gap-2 mb-3">
              {syntaxIssues.length > 0 ? (
                <AlertTriangle className="w-4 h-4 text-amber-800 fill-amber-500/20" />
              ) : (
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
              )}
              <h3 className="text-sm font-semibold text-[color:var(--color-ink)]">
                Syntax &amp; AST ({syntaxIssues.length})
              </h3>
            </div>
            {syntaxIssues.length === 0 ? (
              <div className="py-4 text-xs text-emerald-400/90 flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
                <span>{hasResult ? 'All Python files parsed cleanly without syntax errors.' : 'Waiting for syntax verification...'}</span>
              </div>
            ) : (
              <ul className="space-y-2">
                {syntaxIssues.slice(0, 4).map((item, idx) => (
                  <li key={idx} className="flex items-start gap-2 text-xs font-medium text-[color:var(--color-ink-muted)]">
                    <span className="w-3.5 h-3.5 rounded-full bg-red-500/20 text-red-400 border border-red-500/30 flex items-center justify-center text-[9px] font-bold shrink-0 mt-0.5">!</span>
                    <span className="truncate">{item.file ? `${item.file}: ` : ''}{item.message}</span>
                  </li>
                ))}
              </ul>
            )}
          </div>
          <div className="mt-3 pt-2 border-t border-[color:var(--color-hairline)] text-[10px] text-[color:var(--color-ink-muted)]">
            <strong className="text-amber-800">Technique 1:</strong> Python AST compilation verification.
          </div>
        </div>

        {/* Card 4: Import Hallucinations */}
        <div className="card p-5 flex flex-col justify-between min-h-[220px]">
          <div>
            <div className="flex items-center gap-2 mb-3">
              {importIssues.length > 0 ? (
                <Info className="w-4 h-4 text-blue-500 fill-blue-500/20" />
              ) : (
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
              )}
              <h3 className="text-sm font-semibold text-[color:var(--color-ink)]">
                Import Resolution ({importIssues.length})
              </h3>
            </div>
            {importIssues.length === 0 ? (
              <div className="py-4 text-xs text-emerald-400/90 flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
                <span>{hasResult ? 'All imported modules and stdlib packages resolved.' : 'Waiting for import resolution...'}</span>
              </div>
            ) : (
              <ul className="space-y-2">
                {importIssues.slice(0, 4).map((iss, idx) => (
                  <li key={idx} className="flex items-start gap-2 text-xs font-medium text-[color:var(--color-ink-muted)]">
                    <span className="w-3.5 h-3.5 rounded-full bg-blue-500/20 text-blue-400 border border-blue-500/30 flex items-center justify-center text-[9px] font-bold shrink-0 mt-0.5">i</span>
                    <span className="truncate">{iss.message}</span>
                  </li>
                ))}
              </ul>
            )}
          </div>
          <div className="mt-3 pt-2 border-t border-[color:var(--color-hairline)] text-[10px] text-[color:var(--color-ink-muted)]">
            <strong className="text-blue-400">Technique 2:</strong> Detects non-existent or hallucinated module imports.
          </div>
        </div>

      </div>

      {/* Bottom Row: 2 Detail Cards (Runtime + Types) */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        
        {/* Card 5: Runtime Errors */}
        <div className="card p-5 min-h-[160px] flex flex-col justify-between">
          <div>
            <div className="flex items-center gap-2 mb-3">
              <span className="w-4 h-4 rounded-full bg-red-500/20 text-red-400 border border-red-500/30 flex items-center justify-center text-[10px] font-bold">!</span>
              <h3 className="text-sm font-semibold text-[color:var(--color-ink)]">Runtime Errors ({runtimeIssues.length})</h3>
            </div>
            {runtimeIssues.length === 0 ? (
              <div className="text-xs text-emerald-400/90 flex items-center gap-2 py-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
                <span>{hasResult ? 'No runtime crashes (NameError, TypeError, IndexError) observed.' : 'No runtime check data.'}</span>
              </div>
            ) : (
              <div className="space-y-2.5">
                {runtimeIssues.map((item, idx) => (
                  <div key={idx} className="flex items-start gap-2.5">
                    <span className="w-4 h-4 rounded-full bg-red-500/20 text-red-400 border border-red-500/30 shrink-0 mt-0.5 flex items-center justify-center text-[10px] font-bold">!</span>
                    <div>
                      <div className="text-xs font-bold text-[color:var(--color-ink)]">{item.message}</div>
                      {item.file && <div className="text-[11px] text-[color:var(--color-ink-faint)] mt-0.5">{item.file}</div>}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
          <div className="mt-3 pt-2 border-t border-[color:var(--color-hairline)] text-[10px] text-[color:var(--color-ink-muted)]">
            <strong className="text-red-400">Technique 4:</strong> Isolated runtime execution crash diagnostics.
          </div>
        </div>

        {/* Card 6: Type Checking & Static Contracts */}
        <div className="card p-5 min-h-[160px] flex flex-col justify-between">
          <div>
            <div className="flex items-center gap-2 mb-3">
              <AlertTriangle className="w-4 h-4 text-amber-800 fill-amber-500/20" />
              <h3 className="text-sm font-semibold text-[color:var(--color-ink)]">Type Checking (mypy) ({typeIssues.length})</h3>
            </div>
            {typeIssues.length === 0 ? (
              <div className="text-xs text-emerald-400/90 flex items-center gap-2 py-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
                <span>{hasResult ? 'All functions and type annotations satisfy static type contracts.' : 'No type check data.'}</span>
              </div>
            ) : (
              <div className="space-y-2.5">
                {typeIssues.slice(0, 4).map((item, idx) => (
                  <div key={idx} className="flex items-start gap-2.5">
                    <AlertTriangle className="w-4 h-4 text-amber-800 shrink-0 mt-0.5" />
                    <div>
                      <div className="text-xs font-bold text-[color:var(--color-ink)]">{item.message}</div>
                      {item.file && <div className="text-[11px] text-[color:var(--color-ink-faint)] mt-0.5">{item.file}</div>}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
          <div className="mt-3 pt-2 border-t border-[color:var(--color-hairline)] text-[10px] text-[color:var(--color-ink-muted)]">
            <strong className="text-amber-800">Technique 5:</strong> Static type validation with mypy.
          </div>
        </div>

      </div>

      {/* ───────────────────────────────────────────────────────────── */}
      {/* Dedicated Section: Independent Checks (Advisory Warnings)      */}
      {/* ───────────────────────────────────────────────────────────── */}
      <div className="card p-6 space-y-5 border border-purple-500/20 bg-[color:var(--color-surface-1)]">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-[color:var(--color-hairline)] pb-4">
          <div>
            <div className="flex items-center gap-2.5">
              <h3 className="text-base font-bold text-[color:var(--color-ink)] flex items-center gap-2">
                <Sliders className="w-4 h-4 text-purple-400" />
                Independent checks
              </h3>
              <span className={`px-2.5 py-0.5 rounded-full text-xs font-bold border ${
                totalIndependentWarnings > 0
                  ? 'bg-amber-50 text-amber-900 border-amber-300'
                  : 'bg-emerald-500/10 text-emerald-400 border-emerald-500/25'
              }`}>
                {totalIndependentWarnings > 0
                  ? `${totalIndependentWarnings} Advisory Warning(s)`
                  : (promptCheck.executed || fuzzCheck.executed ? 'All Independent Checks Clean' : 'Ready / Advisory')}
              </span>
            </div>
            <p className="text-xs text-[color:var(--color-ink-muted)] mt-1">
              3 empirical sanity checks evaluated outside the locked test suite. Mismatches are surfaced strictly as advisory warnings and never alter locked tests or change the primary verdict.
            </p>
          </div>
        </div>

        {/* 3 Cards for the 3 Independent Checks */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">

          {/* Check 1: Prompt Examples */}
          <div className="p-4 rounded-xl bg-[color:var(--color-surface-2)] border border-[color:var(--color-hairline)] flex flex-col justify-between space-y-3">
            <div>
              <div className="flex items-center justify-between gap-2 mb-2">
                <div className="flex items-center gap-2">
                  <span className="text-xs font-bold text-[color:var(--color-ink)]">Prompt Examples</span>
                  <span className="px-2 py-0.5 rounded bg-purple-500/20 text-purple-300 border border-purple-500/30 text-[10px] font-bold">
                    from prompt
                  </span>
                </div>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded border ${
                  !promptCheck.executed || promptCheck.totalExamples === 0
                    ? 'bg-slate-500/15 text-slate-400 border-slate-500/30'
                    : promptCheck.failedExamples > 0
                    ? 'bg-amber-100 text-amber-900 border-amber-400'
                    : 'bg-emerald-500/15 text-emerald-400 border-emerald-500/30'
                }`}>
                  {!promptCheck.executed || promptCheck.totalExamples === 0
                    ? 'No examples'
                    : promptCheck.failedExamples > 0
                    ? `${promptCheck.failedExamples} warning(s)`
                    : `${promptCheck.passedExamples}/${promptCheck.totalExamples} passed`}
                </span>
              </div>

              <p className="text-[11px] text-[color:var(--color-ink-muted)] mb-3">
                Extracts input/output examples written in your prompt, running them as extra test cases labeled <span className="font-semibold text-purple-300">from prompt</span>.
              </p>

              {promptCheck.totalExamples === 0 ? (
                <div className="p-3 rounded-lg bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)] text-xs text-[color:var(--color-ink-faint)] italic">
                  No input/output examples detected in the prompt (e.g. doctests or Input/Output specifications).
                </div>
              ) : (
                <div className="space-y-2 max-h-56 overflow-y-auto pr-1">
                  {promptCheck.examples.map((ex, idx) => (
                    <div
                      key={idx}
                      className={`p-2.5 rounded-lg border text-xs font-mono space-y-1 ${
                        ex.passed
                          ? 'bg-emerald-500/5 border-emerald-500/20 text-emerald-300'
                          : 'bg-amber-50 border-amber-400 text-amber-950'
                      }`}
                    >
                      <div className="flex items-center justify-between text-[11px]">
                        <span className="font-semibold text-[color:var(--color-ink)] truncate max-w-[170px]" title={ex.input || ex.example}>
                          {ex.input || ex.example}
                        </span>
                        <span className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                          ex.passed
                            ? 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30'
                            : 'bg-amber-100 text-amber-900 border border-amber-400'
                        }`}>
                          {ex.passed ? '✓ from prompt' : '⚠️ from prompt'}
                        </span>
                      </div>
                      <div className="text-[10px] text-[color:var(--color-ink-muted)] flex items-center justify-between">
                        <span>Exp: <code className="text-blue-300">{ex.expected}</code></span>
                        <span>Act: <code className={ex.passed ? 'text-emerald-300' : 'text-amber-900 font-bold'}>{ex.actual}</code></span>
                      </div>
                      {ex.error && (
                        <div className="text-[10px] text-red-300 truncate" title={ex.error}>
                          {ex.error}
                        </div>
                      )}
                    </div>
                  ))}
                </div>
              )}
            </div>

            {promptCheck.warnings.length > 0 && (
              <div className="p-2.5 rounded-lg bg-amber-50 border border-amber-300 text-[11px] text-amber-900 space-y-1">
                <div className="font-bold flex items-center gap-1.5 text-xs text-amber-800">
                  <AlertTriangle className="w-3.5 h-3.5 shrink-0" />
                  <span>Prompt Example Warnings</span>
                </div>
                {promptCheck.warnings.map((w, i) => (
                  <p key={i} className="text-[10px] leading-tight text-amber-950 pl-5">
                    {w}
                  </p>
                ))}
              </div>
            )}
          </div>

          {/* Check 2: Fuzz Check (Hypothesis) */}
          <div className="p-4 rounded-xl bg-[color:var(--color-surface-2)] border border-[color:var(--color-hairline)] flex flex-col justify-between space-y-3">
            <div>
              <div className="flex items-center justify-between gap-2 mb-2">
                <div className="flex items-center gap-2">
                  <span className="text-xs font-bold text-[color:var(--color-ink)]">Fuzz Check</span>
                  <span className="px-2 py-0.5 rounded bg-blue-500/20 text-blue-300 border border-blue-500/30 text-[10px] font-bold">
                    Hypothesis
                  </span>
                </div>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded border ${
                  !fuzzCheck.executed
                    ? 'bg-slate-100 text-slate-800 border-slate-400'
                    : fuzzHasAnomaly || expectedRejectionCount > 0
                      ? 'bg-amber-100 text-amber-950 border-amber-500'
                      : fuzzCheck.warnings.length > 0
                        ? 'bg-sky-100 text-sky-950 border-sky-400'
                        : 'bg-emerald-100 text-emerald-900 border-emerald-400'
                }`}>
                  {fuzzStatus}
                </span>
              </div>

              <p className="text-[11px] text-[color:var(--color-ink-muted)] mb-3">
                Hypothesis randomized fuzzing inside sandbox from signature type hints. Unsupported types skipped.
              </p>

              {/* Fuzz Metrics Grid */}
              <div className="grid grid-cols-2 gap-2 text-xs mb-3">
                <div className="p-2 rounded-lg bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)]">
                  <div className="text-[10px] text-[color:var(--color-ink-muted)]">Inputs Tried</div>
                  <div className="text-sm font-bold text-blue-400 font-mono mt-0.5">
                    {fuzzCheck.inputsTried}
                  </div>
                </div>

                <div className="p-2 rounded-lg bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)]">
                  <div className="text-[10px] text-[color:var(--color-ink-muted)]">Return Type</div>
                  <div className={`text-xs font-bold mt-0.5 ${fuzzCheck.hasWrongReturnType ? 'text-amber-800' : 'text-emerald-400'}`}>
                    {fuzzCheck.hasWrongReturnType ? '⚠️ Wrong Type' : '✓ Valid'}
                  </div>
                </div>

                <div className="p-2 rounded-lg bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)]">
                  <div className="text-[10px] text-[color:var(--color-ink-muted)]">Exception Types</div>
                  <div className={`text-xs font-bold mt-0.5 ${fuzzCheck.hasUnexpectedException ? 'text-rose-800' : expectedRejectionCount > 0 ? 'text-amber-800' : 'text-emerald-800'}`}>
                    {fuzzCheck.hasUnexpectedException
                      ? 'Unexpected exception'
                      : expectedRejectionCount > 0
                        ? `${expectedRejectionCount} invalid input(s) rejected`
                        : 'Expected only'}
                  </div>
                </div>

                <div className="p-2 rounded-lg bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)]">
                  <div className="text-[10px] text-[color:var(--color-ink-muted)]">Timeout (&gt;500ms)</div>
                  <div className={`text-xs font-bold mt-0.5 ${fuzzCheck.hasTimeout ? 'text-amber-800' : 'text-emerald-400'}`}>
                    {fuzzCheck.hasTimeout ? '⚠️ Timeout' : '✓ Clean (<500ms)'}
                  </div>
                </div>
              </div>

              {fuzzCheck.failureDetails && (
                <div className="p-2.5 rounded-lg bg-amber-50 border border-amber-300 font-mono text-[10px] text-amber-950 overflow-x-auto max-h-24">
                  {fuzzCheck.failureDetails}
                </div>
              )}
            </div>

            {fuzzCheck.warnings.length > 0 && (
              <div className="p-2.5 rounded-lg bg-amber-50 border border-amber-300 text-[11px] text-amber-900 space-y-1">
                <div className="font-bold flex items-center gap-1.5 text-xs text-amber-800">
                  <AlertTriangle className="w-3.5 h-3.5 shrink-0" />
                  <span>Fuzz Warnings</span>
                </div>
                {fuzzCheck.warnings.map((w, i) => (
                  <p key={i} className="text-[10px] leading-tight text-amber-950 pl-5">
                    {w}
                  </p>
                ))}
              </div>
            )}
          </div>

          {/* Check 3: Optional Second Solution */}
          <div className="p-4 rounded-xl bg-[color:var(--color-surface-2)] border border-[color:var(--color-hairline)] flex flex-col justify-between space-y-3">
            <div>
              <div className="flex items-center justify-between gap-2 mb-2">
                <div className="flex items-center gap-2">
                  <span className="text-xs font-bold text-[color:var(--color-ink)]">Second Solution</span>
                  <span className="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 text-[10px] font-bold">
                    Differential
                  </span>
                </div>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded border ${
                  !secondSolCheck.enabled || !secondSolCheck.executed
                    ? 'bg-slate-500/15 text-slate-400 border-slate-500/30'
                    : secondSolCheck.disagreementCount > 0
                    ? 'bg-amber-100 text-amber-900 border-amber-400'
                    : 'bg-emerald-500/15 text-emerald-400 border-emerald-500/30'
                }`}>
                  {!secondSolCheck.enabled || !secondSolCheck.executed
                    ? 'Optional'
                    : secondSolCheck.disagreementCount > 0
                    ? `${secondSolCheck.disagreementCount} disagreement(s)`
                    : '0 disagreements'}
                </span>
              </div>

              <p className="text-[11px] text-[color:var(--color-ink-muted)] mb-3">
                Compares primary code with an independent secondary model solution across all test and fuzz inputs.
              </p>

              {secondSolCheck.executed ? (
                <div className="space-y-2">
                  <div className="flex items-center justify-between text-xs p-2 rounded-lg bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)]">
                    <span className="text-[11px] text-[color:var(--color-ink-muted)]">Secondary Model:</span>
                    <span className="font-semibold text-emerald-300 font-mono text-[11px] truncate max-w-[150px]" title={secondSolCheck.secondaryModel}>
                      {secondSolCheck.secondaryModel || 'Custom Model'}
                    </span>
                  </div>
                  <div className="flex items-center justify-between text-xs p-2 rounded-lg bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)]">
                    <span className="text-[11px] text-[color:var(--color-ink-muted)]">Inputs Compared:</span>
                    <span className="font-semibold text-blue-400 font-mono text-[11px]">
                      {secondSolCheck.totalInputsTested} inputs
                    </span>
                  </div>

                  {secondSolCheck.disagreementCount > 0 ? (
                    <div className="space-y-1.5 max-h-40 overflow-y-auto pr-1">
                      {secondSolCheck.disagreements.map((d, idx) => (
                        <div key={idx} className="p-2 rounded bg-amber-50 border border-amber-300 text-[10px] font-mono space-y-1 text-amber-950">
                          <div className="font-bold text-[color:var(--color-ink)] truncate" title={d.input}>
                            Input: {d.input}
                          </div>
                          <div className="flex items-center justify-between text-[10px]">
                            <span className="text-blue-300">Sol 1: {d.solution1Output}</span>
                            <span className="text-amber-900 font-bold">Sol 2: {d.solution2Output}</span>
                          </div>
                        </div>
                      ))}
                    </div>
                  ) : (
                    <div className="p-2.5 rounded-lg bg-emerald-500/10 border border-emerald-500/20 text-xs text-emerald-300 flex items-center gap-2">
                      <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
                      <span>Zero disagreements between both solutions across all inputs.</span>
                    </div>
                  )}
                </div>
              ) : (
                <div className="p-3 rounded-lg bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)] text-xs text-[color:var(--color-ink-muted)] leading-relaxed">
                  Configure an independent second model to run both solutions on all test &amp; fuzz inputs and flag disagreements.
                </div>
              )}
            </div>

            {/* Toggle / Secondary Model Setting Controls */}
            <div className="pt-2 border-t border-[color:var(--color-hairline)]">
              <button
                type="button"
                onClick={() => setShowSecondarySettings(!showSecondarySettings)}
                className="w-full text-xs font-semibold py-1.5 px-2.5 rounded bg-[color:var(--color-surface-3)] hover:bg-[color:var(--color-surface-4)] text-[color:var(--color-ink)] transition flex items-center justify-between cursor-pointer"
              >
                <span>{secondSolCheck.executed ? 'Configure Secondary Model' : 'Enable Second Solution Check'}</span>
                {showSecondarySettings ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
              </button>

              {showSecondarySettings && (
                <div className="mt-2.5 p-3 rounded-lg bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)] space-y-2 text-xs">
                  <div>
                    <label className="text-[10px] font-bold text-[color:var(--color-ink-muted)] uppercase tracking-wider block mb-1">
                      Secondary Provider
                    </label>
                    <select
                      value={secProvider}
                      onChange={(e) => {
                        const p = e.target.value as ApiSettings['provider'];
                        setSecProvider(p);
                        const match = PROVIDERS.find(x => x.id === p);
                        if (match && match.models.length > 0) {
                          setSecModel(match.models[0]);
                        }
                      }}
                      className="w-full text-xs bg-[color:var(--color-surface-2)] border border-[color:var(--color-hairline)] rounded px-2 py-1 text-[color:var(--color-ink)]"
                    >
                      {PROVIDERS.map(p => (
                        <option key={p.id} value={p.id}>{p.name}</option>
                      ))}
                    </select>
                  </div>

                  <div>
                    <label className="text-[10px] font-bold text-[color:var(--color-ink-muted)] uppercase tracking-wider block mb-1">
                      Secondary Model
                    </label>
                    <input
                      type="text"
                      value={secModel}
                      onChange={(e) => setSecModel(e.target.value)}
                      placeholder="Enter any model identifier"
                      className="w-full text-xs bg-[color:var(--color-surface-2)] border border-[color:var(--color-hairline)] rounded px-2 py-1 text-[color:var(--color-ink)]"
                    />
                  </div>

                  <div>
                    <label className="text-[10px] font-bold text-[color:var(--color-ink-muted)] uppercase tracking-wider block mb-1">
                      API Key (optional if pre-configured)
                    </label>
                    <input
                      type="password"
                      value={secApiKey}
                      onChange={(e) => setSecApiKey(e.target.value)}
                      placeholder="API key for secondary provider..."
                      className="w-full text-xs bg-[color:var(--color-surface-2)] border border-[color:var(--color-hairline)] rounded px-2 py-1 text-[color:var(--color-ink)] font-mono"
                    />
                  </div>

                  <button
                    type="button"
                    onClick={handleRunDifferentialCheck}
                    disabled={isVerifying}
                    className="w-full btn-primary py-1.5 text-xs font-semibold flex items-center justify-center gap-1.5 mt-2 cursor-pointer disabled:opacity-50"
                  >
                    {isVerifying ? (
                      <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                    ) : (
                      <RefreshCw className="w-3.5 h-3.5" />
                    )}
                    <span>Run Differential Check</span>
                  </button>
                </div>
              )}
            </div>
          </div>

        </div>
      </div>

      {/* Dedicated Section: Detected Verification Issues & Why They Matter */}
      <div className="card p-6 space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-[color:var(--color-hairline)] pb-4">
          <div>
            <div className="flex items-center gap-2.5">
              <h3 className="text-base font-bold text-[color:var(--color-ink)]">
                Detected Issues &amp; Root Cause Diagnostics
              </h3>
              <span className={`px-2.5 py-0.5 rounded-full text-xs font-bold border ${
                allVerificationIssues.length > 0
                  ? 'bg-rose-500/10 text-rose-400 border-rose-500/20'
                  : hasSkippedOrError || showNotVerified
                  ? 'bg-amber-50 text-amber-800 border-amber-300'
                  : 'bg-emerald-500/10 text-emerald-400 border-emerald-500/20'
              }`}>
                {allVerificationIssues.length > 0
                  ? `${allVerificationIssues.length} Issue(s) Diagnosed`
                  : hasSkippedOrError
                  ? 'Checks Incomplete (SKIPPED / ERROR)'
                  : showNotVerified
                  ? 'Not verified'
                  : 'All Checks Clean'}
              </span>
            </div>
            <p className="text-xs text-[color:var(--color-ink-muted)] mt-1">
              Every identified issue is detailed below with an explanation of why it is an issue and how it threatens program execution.
            </p>
          </div>
        </div>

        {allVerificationIssues.length === 0 ? (
          <div className={`p-5 rounded-xl border flex items-center gap-3 text-xs ${
            hasSkippedOrError || showNotVerified
              ? 'bg-amber-50 border-amber-300 text-amber-900'
              : 'bg-emerald-500/5 border-emerald-500/20 text-emerald-300'
          }`}>
            {hasSkippedOrError || showNotVerified ? (
              <AlertTriangle className="w-5 h-5 text-amber-800 shrink-0" />
            ) : (
              <CheckCircle2 className="w-5 h-5 text-emerald-400 shrink-0" />
            )}
            <div>
              <div className={`font-semibold ${hasSkippedOrError || showNotVerified ? 'text-amber-950' : 'text-emerald-200'}`}>
                {hasResult
                  ? hasSkippedOrError
                    ? 'Some Verification Checks Were Skipped or Returned Errors'
                    : showNotVerified
                    ? 'Not Verified (Pytest must execute with 0 failures or skips)'
                    : (passedTests != null && totalTests != null && passedTests === totalTests
                        ? `PASSED ${passedTests}/${totalTests} locked tests`
                        : 'All Checks Clean')
                  : 'No Verification Data Yet'}
              </div>
              <div className="text-[11px] text-[color:var(--color-ink-muted)] mt-0.5">
                {hasResult
                  ? hasSkippedOrError
                    ? 'SKIPPED and ERROR checks are never treated as clean or resolved. Review logs to ensure full environment verification.'
                    : showNotVerified
                    ? 'Automated tests must fully execute and pass with zero failures or skips for verified status.'
                    : 'The synthesized Python codebase satisfies AST parsing, imports, runtime checks, and unit tests cleanly.'
                  : (verificationError ? 'Backend verification encountered an error. Click Retry Verification above.' : 'Run verification to test the generated Python code.')}
              </div>
            </div>
          </div>
        ) : (
          <div className="space-y-3.5">
            {allVerificationIssues.map((issue) => (
              <div
                key={issue.id}
                className="p-4 rounded-xl bg-[color:var(--color-surface-1)] border border-[color:var(--color-hairline)] space-y-3 hover:border-[#7c3aed]/40 transition"
              >
                {/* Issue Header */}
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                  <div className="flex items-center gap-2">
                    <span className={`px-2 py-0.5 rounded text-[10px] font-bold uppercase tracking-wider border ${
                      issue.severity === 'CRITICAL'
                        ? 'bg-red-500/15 text-red-400 border-red-500/30'
                        : issue.severity === 'HIGH'
                        ? 'bg-orange-500/15 text-orange-400 border-orange-500/30'
                        : issue.severity === 'MEDIUM'
                        ? 'bg-amber-100 text-amber-900 border-amber-400'
                        : 'bg-blue-500/15 text-blue-300 border-blue-500/30'
                    }`}>
                      {issue.severity}
                    </span>
                    <span className="font-bold text-xs text-[color:var(--color-ink)]">
                      {issue.title}
                    </span>
                  </div>

                  <div className="flex items-center gap-2 text-[11px] text-[color:var(--color-ink-muted)] font-mono">
                    <span className="px-2 py-0.5 rounded bg-[color:var(--color-surface-2)] border border-[color:var(--color-hairline)]">
                      {issue.source}
                    </span>
                    {issue.file && (
                      <span className="text-[color:var(--color-brand-soft)]">
                        {issue.file}{issue.line ? `:${issue.line}` : ''}
                      </span>
                    )}
                  </div>
                </div>

                {/* What Happened / Message */}
                <div className="text-xs text-[color:var(--color-ink)] font-mono bg-[#090a10] p-2.5 rounded-lg border border-[color:var(--color-hairline)] text-rose-300/90 overflow-x-auto">
                  {issue.message}
                </div>

                {/* WHY IS THIS AN ISSUE Box */}
                <div className="p-3 rounded-lg bg-amber-50 border border-amber-300 space-y-1">
                  <div className="flex items-center gap-1.5 text-xs font-bold text-amber-800">
                    <HelpCircle className="w-3.5 h-3.5" />
                    <span>Why is this an issue?</span>
                  </div>
                  <p className="text-xs text-[color:var(--color-ink)] leading-relaxed pl-5">
                    {issue.whyIsThisAnIssue}
                  </p>
                </div>

                {/* Snippet */}
                {issue.snippet && (
                  <div className="flex items-center gap-2 mt-1">
                    <span className="text-[10px] text-[color:var(--color-ink-muted)] uppercase font-semibold tracking-wide">Offending:</span>
                    <code className="text-[11px] text-rose-300 font-mono bg-[color:var(--color-surface-2)] border border-[color:var(--color-hairline)] rounded px-2 py-0.5 truncate max-w-xs">{issue.snippet}</code>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Expandable Technical Details Section */}
      <div className="card overflow-hidden mt-2">
        <button
          onClick={() => setShowDetailedLogs(!showDetailedLogs)}
          className="w-full px-5 py-4 flex items-center justify-between text-left hover:bg-[color:var(--color-surface-2)] transition cursor-pointer"
        >
          <div className="flex items-center gap-2">
            <BarChart2 className="w-4 h-4 text-[color:var(--color-ink-muted)]" />
            <span className="text-sm font-semibold text-[color:var(--color-ink)]">Detailed Backend Analysis &amp; Compiler Logs</span>
          </div>
          {showDetailedLogs ? (
            <ChevronUp className="w-4 h-4 text-[color:var(--color-ink-muted)]" />
          ) : (
            <ChevronDown className="w-4 h-4 text-[color:var(--color-ink-muted)]" />
          )}
        </button>

        {showDetailedLogs && (
          <div className="p-5 border-t border-[color:var(--color-hairline)] bg-[color:var(--color-surface-1)] space-y-5">
            {backendVerification && (
              <div>
                <h4 className="text-xs font-bold text-[color:var(--color-ink-muted)] uppercase tracking-wider mb-1">Verification Pipeline Checks</h4>
                <p className="text-xs text-[color:var(--color-ink-muted)] mb-3">Select any check to see its result, tool output, and findings. Expand individual pytest items for their logs.</p>
                <div className="space-y-2">
                  {backendVerification.techniques.map(t => {
                    const expanded = expandedTechniqueId === t.id;
                    const status = t.status.toUpperCase();
                    const badgeClass = status === 'PASS'
                      ? 'bg-emerald-100 text-emerald-900 border-emerald-400'
                      : status === 'SKIP' || status === 'ERROR'
                        ? 'bg-amber-100 text-amber-950 border-amber-500'
                        : 'bg-rose-100 text-rose-900 border-rose-400';
                    return (
                      <div key={t.id} className="rounded-lg border border-[color:var(--color-hairline)] bg-white overflow-hidden">
                        <button
                          type="button"
                          aria-expanded={expanded}
                          aria-controls={`technique-log-${t.id}`}
                          onClick={() => setExpandedTechniqueId(expanded ? null : t.id)}
                          className="w-full px-3 py-3 flex items-center justify-between gap-3 text-left hover:bg-slate-50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-violet-600 cursor-pointer"
                        >
                          <span className="min-w-0">
                            <span className="block text-xs font-semibold text-slate-900">{t.name}</span>
                            <span className="block mt-1 text-[11px] text-slate-600">{t.durationMs} ms · {expanded ? 'Hide details' : 'Click to inspect logs and findings'}</span>
                          </span>
                          <span className={`shrink-0 text-[10px] font-bold px-2 py-1 rounded border ${badgeClass}`}>{status}</span>
                        </button>
                        {expanded && (
                          <div id={`technique-log-${t.id}`} className="border-t border-slate-200 p-3 space-y-3 bg-slate-50">
                            <div>
                              <div className="text-[11px] font-semibold text-slate-800 mb-1">Result / reason</div>
                              <pre className="p-3 rounded-lg bg-slate-950 text-slate-100 font-mono text-xs overflow-x-auto max-h-52 whitespace-pre-wrap">{formatTechniqueDetails(t.details) || 'No tool output was returned.'}</pre>
                            </div>
                            {t.issues.length > 0 && (
                              <div className="space-y-2">
                                <div className="text-[11px] font-semibold text-slate-800">Findings ({t.issues.length})</div>
                                {t.issues.map((issue, index) => (
                                  <div key={`${t.id}-${index}`} className="rounded-md border border-rose-300 bg-rose-50 p-2.5 text-xs text-slate-900">
                                    <div className="font-semibold">{issue.file ? `${issue.file}${issue.line ? `:${issue.line}` : ''} — ` : ''}{issue.message}</div>
                                    {issue.codeSnippet && <pre className="mt-2 whitespace-pre-wrap font-mono text-[11px] text-slate-800">{issue.codeSnippet}</pre>}
                                  </div>
                                ))}
                              </div>
                            )}
                            {t.id === 3 && (
                              <div className="space-y-2">
                                <div className="text-[11px] font-semibold text-slate-800">Executed pytest items ({pytestCaseLogs.length})</div>
                                {pytestCaseLogs.length === 0 ? (
                                  <p className="text-xs text-slate-700">This run did not return verbose per-test names. See the raw pytest output below.</p>
                                ) : pytestCaseLogs.map((testCase) => {
                                  const testExpanded = expandedTestId === testCase.nodeId;
                                  const passed = testCase.outcome === 'PASSED' || testCase.outcome === 'XFAIL';
                                  const testBadge = passed
                                    ? 'bg-emerald-100 text-emerald-900 border-emerald-400'
                                    : testCase.outcome === 'SKIPPED'
                                      ? 'bg-amber-100 text-amber-950 border-amber-500'
                                      : 'bg-rose-100 text-rose-900 border-rose-400';
                                  return (
                                    <div key={testCase.nodeId} className="rounded-md border border-slate-200 bg-white overflow-hidden">
                                      <button
                                        type="button"
                                        aria-expanded={testExpanded}
                                        onClick={() => setExpandedTestId(testExpanded ? null : testCase.nodeId)}
                                        className="w-full px-3 py-2 flex items-center justify-between gap-3 text-left hover:bg-slate-50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-violet-600 cursor-pointer"
                                      >
                                        <code className="min-w-0 truncate text-xs text-slate-900" title={testCase.nodeId}>{testCase.nodeId}</code>
                                        <span className={`shrink-0 rounded border px-2 py-0.5 text-[10px] font-bold ${testBadge}`}>{testCase.outcome}</span>
                                      </button>
                                      {testExpanded && <pre className="border-t border-slate-200 bg-slate-950 p-3 text-xs font-mono text-slate-100 whitespace-pre-wrap overflow-x-auto">{testCase.log}</pre>}
                                    </div>
                                  );
                                })}
                              </div>
                            )}
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>
              </div>
            )}

            <div>
              <div className="flex items-center gap-2 mb-2">
                <Terminal className="w-4 h-4 text-[color:var(--color-ink-muted)]" />
                <h4 className="text-xs font-bold text-[color:var(--color-ink-muted)] uppercase tracking-wider">Full Pytest Runner Output</h4>
              </div>
              <pre className="p-4 rounded-lg bg-slate-950 font-mono text-xs text-slate-100 overflow-x-auto max-h-72 whitespace-pre-wrap border border-slate-700">
                {pytestTechnique?.details || (verificationError ? `Verification error: ${verificationError}` : 'No execution logs available.')}
              </pre>
            </div>
          </div>
        )}
      </div>

    </div>
  );
};
