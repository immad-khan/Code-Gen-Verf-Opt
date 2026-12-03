import { useState, useEffect, useRef } from 'react';
import { PipelineStep, AIResultData, ApiSettings, AgentLog, PythonAuditFinding, OptimizationResponse, GeneratedCodeFile, InterfaceDefinition, LockedTestSuite, CompareRepairResponse, ImprovedRepairSources } from './types';
import { generateCodeFromBackend } from './services/aiService';
import { analyzePythonCode } from './analyzer';
import { backendBaseUrl } from './api/client';
import { runBackendVerification, VerificationResponse } from './services/verificationService';
import { runPythonOptimizer } from './optimizer/optimizerService';
import type { LogEntry, PipelineResult } from './optimizer/engineTypes';
import { findPrimaryPythonFile, hasVerifiedPerformanceImprovement, isEligibleForAutomaticOptimization, replaceOptimizedFile } from './optimizer/verificationIntegration';
import { runBackendOptimization, runCompareOptimization } from './services/optimizationService';
import { fetchPipelineHistory, fetchPipelineSnapshot, savePipelineSnapshot, type PersistedPipelineState } from './services/pipelinePersistenceService';
import { appendRepairIteration } from './lib/repairIterations';
import { emptyResultStages, recordVerification, sameFiles, type ResultStages } from './lib/resultStages';
import { Step6Results } from './components/Step6Results';
import { downloadSessionReport } from './lib/sessionReport';
import { Header } from './components/Header';
import { PipelineNav } from './components/PipelineNav';
import { Step1Input } from './components/Step1Input';
import { Step2Interface } from './components/Step2Interface';
import { StepTestsReview } from './components/StepTestsReview';
import { Step2CodeOutput } from './components/Step2CodeOutput';
import { Step3Verification } from './components/Step3Verification';
import { Step4Optimization } from './components/Step4Optimization';
import { Step5Optimizer, type OptimizerWorkbenchState } from './components/Step5Optimizer';
import { ProcessingOverlay } from './components/ProcessingOverlay';
import { ExportModal } from './components/ExportModal';
import { ApiSettingsModal } from './components/ApiSettingsModal';
import { PrintReport } from './components/PrintReport';
import { LeftNavbar } from './components/LeftNavbar';
import { HistoryPage, type HistoryItem } from './components/HistoryPage';
import { ProfilePage } from './components/ProfilePage';
import LandingPage from '../landing_page/src/App';
import { clearSession, getSession, type SessionUser } from '../landing_page/src/auth';
import '../landing_page/src/index.css';

const DEFAULT_PROMPT = '';

type AutomaticOptimizerState = OptimizerWorkbenchState;

function refreshResultFiles(previous: AIResultData, nextFiles: GeneratedCodeFile[]): AIResultData {
  const analysis = analyzePythonCode(nextFiles);
  return {
    ...previous,
    generatedCode: nextFiles,
    findings: analysis.findings,
    techniqueMatrix: analysis.techniqueMatrix,
    securityChecklist: analysis.securityChecklist,
    executiveSummary: {
      ...previous.executiveSummary,
      totalFindings: analysis.findings.length,
      criticalCount: analysis.findings.filter(f => f.severity === 'CRITICAL').length,
      highCount: analysis.findings.filter(f => f.severity === 'HIGH').length,
      mediumCount: analysis.findings.filter(f => f.severity === 'MEDIUM').length,
      lowCount: analysis.findings.filter(f => f.severity === 'LOW').length,
      overallRisk: analysis.findings.some(f => f.severity === 'CRITICAL') ? 'CRITICAL'
        : analysis.findings.some(f => f.severity === 'HIGH') ? 'HIGH'
        : analysis.findings.some(f => f.severity === 'MEDIUM') ? 'MEDIUM' : 'LOW',
      topMustFixes: analysis.findings
        .filter(f => f.severity === 'CRITICAL' || f.severity === 'HIGH')
        .slice(0, 3)
        .map(f => f.title),
    },
    mergeGate: {
      ...previous.mergeGate,
      verdict: analysis.findings.some(f => f.severity === 'CRITICAL') ? 'BLOCKED'
        : analysis.findings.some(f => f.severity === 'HIGH') ? 'PASS_WITH_WARNINGS' : 'APPROVED',
    },
    metrics: {
      ...previous.metrics,
      linterWarnings: analysis.findings.filter(f => f.severity === 'LOW').length,
      securityVulnerabilitiesCount: analysis.findings.filter(f => f.severity === 'CRITICAL' || f.severity === 'HIGH').length,
    },
  };
}

export function createInitialResultData(): AIResultData {
  return {
    prompt: '',
    timestamp: '',
    modelUsed: '',
    executiveSummary: {
      overallRisk: 'LOW',
      totalFindings: 0,
      criticalCount: 0,
      highCount: 0,
      mediumCount: 0,
      lowCount: 0,
      topMustFixes: [],
      confidence: 'High',
      confidenceReason: ''
    },
    mergeGate: {
      verdict: 'APPROVED',
      reason: '',
      temperature: 0.1
    },
    metrics: {
      processingTimeMs: 0,
      tokenCount: 0,
      qualityScore: 0,
      coverageRate: 0,
      agentConsensus: 0,
      specAlignment: 0,
      linterWarnings: 0,
      securityVulnerabilitiesCount: 0
    },
    generatedCode: [],
    findings: [],
    techniqueMatrix: [],
    securityChecklist: [],
    verificationCoverage: [],
    dependencyTable: [],
    recommendedTests: {
      unitPytest: '',
      propertyBased: '',
      fuzz: '',
      mutationWeakSpots: [],
      mutationTargetScore: 0
    },
    recommendedCiCdYaml: '',
    strengthsObserved: [],
    reviewerNotes: [],
    agentLogs: [],
    radarMetrics: [],
    specComparison: []
  };
}

function loadSettings(): ApiSettings {
  // Check for API keys in environment variables (prioritize Groq first!)
  const envKeys: Record<string, string | undefined> = {
    groq: import.meta.env.VITE_GROQ_API_KEY,
    gemini: import.meta.env.VITE_GEMINI_API_KEY,
    openai: import.meta.env.VITE_OPENAI_API_KEY,
    anthropic: import.meta.env.VITE_ANTHROPIC_API_KEY,
  };

  // Try to load from localStorage
  try {
    const raw = localStorage.getItem('maci_api_settings_v2');
    if (raw) {
      const saved = JSON.parse(raw);
      // If saved settings have a valid API key, use them
      if (saved.apiKey && saved.apiKey.trim().length > 8) {
        return saved;
      }
      // If saved settings don't have a valid key, try to use the env key for that provider
      if (envKeys[saved.provider]) {
        return {
          ...saved,
          apiKey: envKeys[saved.provider]
        };
      }
    }
  } catch {}

  // Find the first provider with an API key in env vars (Groq first)
  const models: Record<string, string> = {
    groq: 'llama-3.1-8b-instant',
    gemini: 'gemini-1.5-flash',
    openai: 'gpt-4o-mini',
    anthropic: 'claude-3-5-sonnet-latest',
  };
  for (const [provider, key] of Object.entries(envKeys)) {
    if (key && key.trim().length > 8) {
      return { 
        provider: provider as any, 
        apiKey: key, 
        model: models[provider] 
      };
    }
  }

  // Default to Groq even if no key is set
  return { provider: 'groq', apiKey: '', model: 'llama-3.1-8b-instant' };
}

export function App() {
  const [showLanding, setShowLanding] = useState<boolean>(() => {
    return window.location.hash !== '#app' && window.location.hash !== '#pipeline';
  });
  const [currentUser, setCurrentUser] = useState<SessionUser | null>(() => getSession());

  useEffect(() => {
    setCurrentUser(getSession());
  }, [showLanding]);

  const [currentStep, setCurrentStep] = useState<PipelineStep>(1);
  const [prompt, setPrompt] = useState<string>(DEFAULT_PROMPT);
  const [isProcessing, setIsProcessing] = useState(false);
  const [progress, setProgress] = useState(0);
  const [currentLog, setCurrentLog] = useState<AgentLog | null>(null);
  const [allLogs, setAllLogs] = useState<AgentLog[]>([]);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [rawErrorResponse, setRawErrorResponse] = useState<string | null>(null);

  const [isExportModalOpen, setIsExportModalOpen] = useState(false);
  const [isSettingsOpen, setIsSettingsOpen] = useState(false);
  type ActiveView = 'pipeline' | 'history' | 'profile';
  const [activeView, setActiveView] = useState<ActiveView>('pipeline');
  const [historyItems, setHistoryItems] = useState<HistoryItem[]>(() => {
    try {
      const raw = localStorage.getItem('veriflow_history');
      return raw ? JSON.parse(raw) : [];
    } catch {
      return [];
    }
  });
  const pipelineIdRef = useRef<string | null>(null);
  const snapshotTimerRef = useRef<number | null>(null);

  useEffect(() => {
    void fetchPipelineHistory().then(items => {
      const persisted: HistoryItem[] = items.map(item => ({
        id: item.id,
        pipelineId: item.id,
        prompt: item.prompt,
        timestamp: new Date(item.createdAt).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' }),
        provider: item.provider,
        model: item.model,
        verdict: item.stage,
      }));
      setHistoryItems(current => [...persisted, ...current.filter(item => !item.pipelineId)].slice(0, 30));
    }).catch(() => {
      // Local history remains available when the database is temporarily offline.
    });
  }, []);

  const handleSelectHistoryPrompt = (selectedPrompt: string) => {
    clearEvidence();
    setConfirmedInterface(null);
    setLockedTestSuite(null);
    setBenchmarkInfo(null);
    setPrompt(selectedPrompt);
    setCurrentStep(1);
    setActiveView('pipeline');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleSelectHistoryPipeline = async (item: HistoryItem) => {
    if (!item.pipelineId) return handleSelectHistoryPrompt(item.prompt);
    try {
      const snapshot = await fetchPipelineSnapshot(item.pipelineId);
      const state = snapshot.state as PersistedPipelineState;
      pipelineIdRef.current = item.pipelineId;
      clearEvidence();
      setPrompt(state.prompt);
      setConfirmedInterface(state.confirmedInterface);
      setLockedTestSuite(state.lockedTestSuite);
      setBenchmarkInfo(state.benchmarkInfo);
      setResultData(state.resultData);
      setHasGeneratedResult(state.hasGeneratedResult);
      setBackendVerification(state.backendVerification);
      setResultStages(state.resultStages ?? emptyResultStages());
      setPreOptimizationFiles(state.preOptimizationFiles ?? null);
      setPreOptimizationVerification(state.preOptimizationVerification ?? null);
      setAutomaticOptimizer(state.automaticOptimizer ?? { status: 'idle', message: '', log: [] });
      setOptimizationResult(state.optimizationResult);
      setCompareResult(state.compareResult);
      setReportRepairResult(state.reportRepairResult ?? state.optimizationResult ?? null);
      setReportCompareResult(state.reportCompareResult ?? state.compareResult ?? null);
      setGenerationSettings(state.generationSettings);
      setCurrentStep(state.currentStep);
      setActiveView('pipeline');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } catch {
      handleSelectHistoryPrompt(item.prompt);
    }
  };

  const handleClearHistory = () => {
    setHistoryItems([]);
    try {
      localStorage.removeItem('veriflow_history');
    } catch {}
  };

  const handleDeleteHistoryItem = (id: string) => {
    setHistoryItems(prev => {
      const next = prev.filter(item => item.id !== id);
      try {
        localStorage.setItem('veriflow_history', JSON.stringify(next));
      } catch {}
      return next;
    });
  };

  const handleUserUpdated = (updatedUser: SessionUser) => {
    setCurrentUser(updatedUser);
  };

  const [resultData, setResultData] = useState<AIResultData>(createInitialResultData());
  const [resultStages, setResultStages] = useState<ResultStages>(emptyResultStages);
  const [hasGeneratedResult, setHasGeneratedResult] = useState(false);
  const [apiSettings, setApiSettings] = useState<ApiSettings>(loadSettings);
  const [backendVerification, setBackendVerification] = useState<VerificationResponse | null>(null);
  const [verificationError, setVerificationError] = useState<string | null>(null);
  const [isVerifying, setIsVerifying] = useState(false);
  const [automaticOptimizer, setAutomaticOptimizer] = useState<AutomaticOptimizerState>({ status: 'idle', message: '', log: [] });
  const [preOptimizationFiles, setPreOptimizationFiles] = useState<GeneratedCodeFile[] | null>(null);
  const [preOptimizationVerification, setPreOptimizationVerification] = useState<VerificationResponse | null>(null);
  const optimizerAbortRef = useRef<AbortController | null>(null);
  const [optimizationResult, setOptimizationResult] = useState<OptimizationResponse | null>(null);
  const [compareResult, setCompareResult] = useState<CompareRepairResponse | null>(null);
  // Applying a repair clears the interactive controls, but not the export history.
  const [reportRepairResult, setReportRepairResult] = useState<OptimizationResponse | null>(null);
  const [reportCompareResult, setReportCompareResult] = useState<CompareRepairResponse | null>(null);
  const [repairError, setRepairError] = useState<string | null>(null);
  const [isOptimizing, setIsOptimizing] = useState(false);
  const [confirmedInterface, setConfirmedInterface] = useState<InterfaceDefinition | null>(null);
  const [lockedTestSuite, setLockedTestSuite] = useState<LockedTestSuite | null>(null);
  const [benchmarkInfo, setBenchmarkInfo] = useState<{ benchmark: string; problemId: string } | null>(null);

  // Intercept navigation to the app from the landing page
  const handleLandingClick = (e: React.MouseEvent) => {
    const target = (e.target as HTMLElement).closest('a, button');
    if (target) {
      const href = target.getAttribute('href') || '';
      const text = target.textContent?.toLowerCase() || '';
      if (
        href === '#app' ||
        text.includes('open veriflow') ||
        text.includes('continue to veriflow')
      ) {
        e.preventDefault();
        setShowLanding(false);
        window.location.hash = '#app';
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }
  };

  useEffect(() => {
    const onHashChange = () => {
      if (window.location.hash === '#app' || window.location.hash === '#pipeline') {
        setShowLanding(false);
        window.scrollTo({ top: 0, behavior: 'smooth' });
      } else if (
        window.location.hash === '#landing' ||
        window.location.hash === '#auth' ||
        window.location.hash === '#verified' ||
        !window.location.hash
      ) {
        setShowLanding(true);
      }
    };
    window.addEventListener('hashchange', onHashChange);
    return () => window.removeEventListener('hashchange', onHashChange);
  }, []);

  const hasApiKey = apiSettings.apiKey.trim().length > 8;

  const handleSaveSettings = async (s: ApiSettings) => {
    setApiSettings(s);
    try {
      localStorage.setItem('maci_api_settings_v2', JSON.stringify(s));
    } catch {}

    if (currentUser?.email || currentUser?.id) {
      try {
        await fetch(`${backendBaseUrl()}/api/auth/api-settings`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            userId: currentUser.id,
            email: currentUser.email,
            llmProvider: s.provider,
            llmApiKey: s.apiKey,
            llmModel: s.model,
            apiSettingsJson: JSON.stringify(s),
          }),
        });
      } catch {}
    }
  };

  const [generationSettings, setGenerationSettings] = useState<ApiSettings | null>(null);

  useEffect(() => {
    if (!prompt.trim()) return;
    if (snapshotTimerRef.current != null) window.clearTimeout(snapshotTimerRef.current);
    snapshotTimerRef.current = window.setTimeout(() => {
      const state: PersistedPipelineState = {
        prompt,
        confirmedInterface,
        lockedTestSuite,
        benchmarkInfo,
        resultData,
        hasGeneratedResult,
        backendVerification,
        optimizationResult,
        compareResult,
        generationSettings,
        currentStep,
        resultStages, preOptimizationFiles, preOptimizationVerification, automaticOptimizer,
        reportRepairResult, reportCompareResult,
      };
      void savePipelineSnapshot(pipelineIdRef.current, state).then(id => {
        pipelineIdRef.current = id;
        setHistoryItems(items => items.map(item =>
          item.prompt === prompt.trim() ? { ...item, id, pipelineId: id } : item,
        ));
      }).catch(() => {});
    }, 500);
    return () => {
      if (snapshotTimerRef.current != null) window.clearTimeout(snapshotTimerRef.current);
    };
  }, [prompt, confirmedInterface, lockedTestSuite, benchmarkInfo, resultData, hasGeneratedResult,
    backendVerification, optimizationResult, compareResult, generationSettings, currentStep, resultStages,
    preOptimizationFiles, preOptimizationVerification, automaticOptimizer, reportRepairResult, reportCompareResult]);

  // In-flight results belong to one input, test lock, and code snapshot.
  const runVersion = useRef(0);
  const clearEvidence = () => {
    runVersion.current++;
    optimizerAbortRef.current?.abort();
    optimizerAbortRef.current = null;
    setResultData(createInitialResultData());
    setResultStages(emptyResultStages());
    setHasGeneratedResult(false);
    setBackendVerification(null);
    setPreOptimizationFiles(null);
    setPreOptimizationVerification(null);
    setOptimizationResult(null);
    setCompareResult(null);
    setReportRepairResult(null);
    setReportCompareResult(null);
    setRepairError(null);
    setVerificationError(null);
    setIsProcessing(false);
    setIsVerifying(false);
    setIsOptimizing(false);
    setAutomaticOptimizer({ status: 'idle', message: '', log: [] });
  };

  const verifyAndAutomaticallyOptimize = async (
    files: GeneratedCodeFile[],
    version: number,
    options?: { stdin?: string; hints?: string; targetFile?: GeneratedCodeFile },
  ): Promise<VerificationResponse> => {
    optimizerAbortRef.current?.abort();
    const abortController = new AbortController();
    optimizerAbortRef.current = abortController;
    const logEntries: LogEntry[] = [];

    setAutomaticOptimizer({
      status: 'checking',
      message: 'Running locked verification before considering performance rewrites…',
      log: [],
    });
    const baseline = await runBackendVerification(
      files,
      lockedTestSuite?.hash,
      prompt,
      confirmedInterface || undefined,
    );
    if (version !== runVersion.current) return baseline;
    setBackendVerification(baseline);
    setResultStages(prev => recordVerification(prev, files, baseline));

    if (!isEligibleForAutomaticOptimization(baseline.overallVerdict)) {
      setAutomaticOptimizer({
        status: 'skipped',
        message: `Automatic optimization skipped because baseline verification is ${baseline.overallVerdict}. Resolve correctness or incomplete checks first; optimization will not mask a failing baseline.`,
        log: logEntries,
      });
      return baseline;
    }

    const mainFile = options?.targetFile ?? findPrimaryPythonFile(files, confirmedInterface?.name);
    if (!mainFile) {
      setAutomaticOptimizer({
        status: 'skipped',
        message: 'Automatic optimization skipped: no eligible Python solution file was found.',
        log: logEntries,
      });
      return baseline;
    }

    setAutomaticOptimizer({
      status: 'running',
      message: 'Baseline is verified. Analyzing the Python source in an isolated Pyodide worker…',
      log: [...logEntries],
    });
    let optimized: PipelineResult;
    try {
      optimized = await runPythonOptimizer(mainFile.content, {
        hints: options?.hints ?? prompt,
        stdin: options?.stdin ?? '',
        signal: abortController.signal,
        onProgress: message => {
          if (version === runVersion.current) {
            setAutomaticOptimizer(prev => ({ ...prev, status: 'running', message, log: [...logEntries] }));
          }
        },
        onLogEntry: entry => {
          logEntries.push(entry);
          if (version === runVersion.current) {
            setAutomaticOptimizer(prev => ({ ...prev, log: [...logEntries] }));
          }
        },
      });
    } catch (error) {
      const message = error instanceof Error ? error.message : String(error);
      if (version === runVersion.current) {
        setAutomaticOptimizer({
          status: 'unavailable',
          message: `Optimizer could not complete; original verified code is retained. ${message}`,
          log: [...logEntries],
        });
      }
      return baseline;
    }
    if (version !== runVersion.current) return baseline;

    if (!optimized.ok) {
      setAutomaticOptimizer({
        status: 'unavailable',
        message: `Optimizer analysis failed; original verified code is retained. ${optimized.error || 'Unknown optimizer error.'}`,
        result: optimized,
        log: [...logEntries],
      });
      return baseline;
    }
    if (!hasVerifiedPerformanceImprovement(optimized)) {
      const changed = optimized.changed && optimized.optimized?.code !== mainFile.content;
      setAutomaticOptimizer({
        status: changed ? 'rejected' : 'unchanged',
        message: changed
          ? 'Optimizer proposed rewrites, but could not establish both safe final verification and a trustworthy per-function speedup. The original verified code is retained.'
          : 'Optimizer found no safely verified, benchmark-supported performance improvement; the original code is already at the best supported result for these rules.',
        result: optimized,
        log: [...logEntries],
      });
      return baseline;
    }

    const candidateFiles = replaceOptimizedFile(files, mainFile, optimized.optimized.code);
    setAutomaticOptimizer({
      status: 'running',
      message: 'A measured rewrite is available. Rechecking the candidate against the locked backend test suite…',
      result: optimized,
      log: [...logEntries],
    });
    let candidateVerification: VerificationResponse;
    try {
      candidateVerification = await runBackendVerification(
        candidateFiles,
        lockedTestSuite?.hash,
        prompt,
        confirmedInterface || undefined,
      );
    } catch (error) {
      if (version !== runVersion.current) return baseline;
      const message = error instanceof Error ? error.message : String(error);
      setAutomaticOptimizer({
        status: 'rejected',
        message: `Locked-suite re-verification failed; original verified code is retained. ${message}`,
        result: optimized,
        log: [...logEntries],
      });
      return baseline;
    }
    if (version !== runVersion.current) return baseline;

    if (candidateVerification.overallVerdict !== 'VERIFIED') {
      setAutomaticOptimizer({
        status: 'rejected',
        message: `Locked-suite re-verification returned ${candidateVerification.overallVerdict}; the optimization was rejected and the original files remain active.`,
        result: optimized,
        log: [...logEntries],
      });
      return baseline;
    }

    setResultStages(prev => ({ ...prev, optimized: { files: candidateFiles, verification: candidateVerification, note: 'Applied after locked re-verification.' } }));
    setPreOptimizationFiles(files);
    setPreOptimizationVerification(baseline);
    setResultData(previous => refreshResultFiles(previous, candidateFiles));
    setBackendVerification(candidateVerification);
    const claimed = optimized.per_function?.filter(row => row.claimed) ?? [];
    const best = claimed.sort((a, b) => b.ratio - a.ratio)[0];
    setAutomaticOptimizer({
      status: 'applied',
      message: `Applied ${optimized.verification?.applied ?? 0} optimizer rewrite(s); locked verification still passes. ${best ? `Measured ${best.ratio.toFixed(2)}× speedup for ${best.name} (${best.orig_ms.toFixed(3)} ms → ${best.opt_ms.toFixed(3)} ms).` : 'Performance measurement passed the engine thresholds.'}`,
      result: optimized,
      log: [...logEntries],
    });
    return candidateVerification;
  };

  const handleProcessQuery = async (confirmedInterface?: InterfaceDefinition) => {
    if (!prompt.trim()) return;
    clearEvidence();
    const version = runVersion.current;
    setIsProcessing(true);
    setProgress(5);
    setAllLogs([]);
    setCurrentLog(null);
    setErrorMessage(null);
    setRawErrorResponse(null);
    setOptimizationResult(null);
    setCompareResult(null);

    try {
      const codeFiles = await generateCodeFromBackend(prompt, apiSettings, confirmedInterface);

      if (version !== runVersion.current) return;

      // Check if LLM returned an error (non-code request)
      if (!codeFiles || codeFiles.length === 0) {
        setErrorMessage('I can only generate Python code. Please describe a Python project or program you would like me to create.');
        setIsProcessing(false);
        return;
      }

      // Run client-side code quality analysis (patterns, style, security hints)
      const analysis = analyzePythonCode(codeFiles);

      const baseResult = createInitialResultData();
      const enriched: AIResultData = {
        ...baseResult,
        prompt,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        modelUsed: `${apiSettings.provider.toUpperCase()} · ${apiSettings.model}`,
        generatedCode: codeFiles,
        findings: analysis.findings,
        techniqueMatrix: analysis.techniqueMatrix,
        securityChecklist: analysis.securityChecklist,
        executiveSummary: {
          ...baseResult.executiveSummary,
          totalFindings: analysis.findings.length,
          criticalCount: analysis.findings.filter(f => f.severity === 'CRITICAL').length,
          highCount: analysis.findings.filter(f => f.severity === 'HIGH').length,
          mediumCount: analysis.findings.filter(f => f.severity === 'MEDIUM').length,
          lowCount: analysis.findings.filter(f => f.severity === 'LOW').length,
          overallRisk: analysis.findings.some(f => f.severity === 'CRITICAL') ? 'CRITICAL'
            : analysis.findings.some(f => f.severity === 'HIGH') ? 'HIGH'
            : analysis.findings.some(f => f.severity === 'MEDIUM') ? 'MEDIUM' : 'LOW',
          topMustFixes: analysis.findings
            .filter(f => f.severity === 'CRITICAL' || f.severity === 'HIGH')
            .slice(0, 3)
            .map(f => f.title),
          confidence: 'High',
          confidenceReason: `Live code from ${apiSettings.provider.toUpperCase()} ; static findings only.`,
        },
        mergeGate: {
          verdict: analysis.findings.some(f => f.severity === 'CRITICAL') ? 'BLOCKED'
            : analysis.findings.some(f => f.severity === 'HIGH') ? 'PASS_WITH_WARNINGS' : 'APPROVED',
          reason: analysis.findings.some(f => f.severity === 'CRITICAL')
            ? `Analyzer found ${analysis.findings.filter(f => f.severity === 'CRITICAL').length} CRITICAL issue(s).`
            : analysis.findings.some(f => f.severity === 'HIGH')
            ? `Analyzer found HIGH-severity issues — address before merge.`
            : `No critical or high static findings. Runtime verification is separate.`,
          temperature: 0.1,
        },
        metrics: {
          ...baseResult.metrics,
          linterWarnings: analysis.findings.filter(f => f.severity === 'LOW').length,
          securityVulnerabilitiesCount: analysis.findings.filter(f => f.severity === 'CRITICAL' || f.severity === 'HIGH').length,
        },
      };

      const fileNames = codeFiles.map(f => f.name).join(', ');
      setProgress(100);
      const completionLog: AgentLog = {
        agentName: 'Pipeline',
        role: 'Complete',
        status: 'active',
        message: `Successfully synthesized and parsed: ${fileNames}`,
        timestamp: new Date().toLocaleTimeString(),
      };
      setCurrentLog(completionLog);
      setAllLogs(prev => [...prev, completionLog]);

      setGenerationSettings(apiSettings);
      setResultData(enriched);
      setResultStages({ ...emptyResultStages(), original: { files: codeFiles, verification: null } });
      setHasGeneratedResult(true);

      // Record to history
      const newHistoryItem: HistoryItem = {
        id: Date.now().toString(),
        prompt: prompt.trim(),
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', month: 'short', day: 'numeric' }),
        provider: apiSettings.provider,
        model: apiSettings.model,
        verdict: 'Analyzed',
      };
      setHistoryItems(prev => {
        const next = [newHistoryItem, ...prev.filter(p => p.prompt !== prompt.trim())].slice(0, 30);
        try { localStorage.setItem('veriflow_history', JSON.stringify(next)); } catch {}
        return next;
      });

      setCurrentStep(4);
      setIsProcessing(false);

      // Run the locked web verification first; only an already-verified baseline
      // may enter the imported performance optimizer, and its output is re-verified.
      setIsVerifying(true);
      setBackendVerification(null);
      setVerificationError(null);
      void verifyAndAutomaticallyOptimize(codeFiles, version)
        .then(verification => {
          if (version === runVersion.current) console.log('Verification + automatic optimizer completed:', verification);
        })
        .catch(verifyErr => {
          if (version !== runVersion.current) return;
          const msg = verifyErr instanceof Error ? verifyErr.message : String(verifyErr);
          console.warn('Backend verification failed:', verifyErr);
          setVerificationError(msg);
          setAutomaticOptimizer({ status: 'unavailable', message: `Verification could not complete; automatic optimization was not run. ${msg}` });
        })
        .finally(() => {
          if (version === runVersion.current) setIsVerifying(false);
        });
    } catch (err) {
      if (version !== runVersion.current) return;
      setCurrentStep(1);
      if (err && typeof err === 'object' && 'rawResponse' in err) setRawErrorResponse(String(err.rawResponse));
      setErrorMessage(err instanceof Error ? err.message : 'An unknown error occurred');
      setIsProcessing(false);
    }
  };

  const handleRetryVerification = async () => {
    if (!resultData?.generatedCode || resultData.generatedCode.length === 0) return;
    const version = runVersion.current;
    setIsVerifying(true);
    setBackendVerification(null);
    setVerificationError(null);
    try {
      const verification = await verifyAndAutomaticallyOptimize(resultData.generatedCode, version);
      if (version !== runVersion.current) return;
      console.log('Verification retry + automatic optimizer completed:', verification);
    } catch (verifyErr) {
      if (version !== runVersion.current) return;
      const msg = verifyErr instanceof Error ? verifyErr.message : String(verifyErr);
      console.warn('Backend verification retry failed:', verifyErr);
      setVerificationError(msg);
      setAutomaticOptimizer({ status: 'unavailable', message: `Verification could not complete; automatic optimization was not run. ${msg}` });
    } finally {
      if (version === runVersion.current) setIsVerifying(false);
    }
  };

  const handleRunOptimization = async (
    mode: 'dou' | 'improved' | 'compare' = 'dou',
    sources?: ImprovedRepairSources,
    continuation?: { iteration: 2; files: GeneratedCodeFile[] }
  ) => {
    if (!resultData?.generatedCode || resultData.generatedCode.length === 0) return;
    const version = ++runVersion.current;
    optimizerAbortRef.current?.abort();
    optimizerAbortRef.current = null;
    setIsVerifying(false);
    setRepairError(null);
    if (!continuation) {
      setOptimizationResult(null);
      setReportRepairResult(null);
      setReportCompareResult(null);
      setResultStages(prev => ({ ...prev, repaired: null, optimized: null }));
    }
    setCompareResult(null);
    setIsOptimizing(true);
    try {
      if (mode === 'compare') {
        const compRes = await runCompareOptimization({
          files: resultData.generatedCode,
          originalPrompt: prompt,
          confirmedInterface: confirmedInterface ? `${confirmedInterface.signature}\n${confirmedInterface.docstring}` : undefined,
          interface: confirmedInterface ?? undefined,
          apiSettings: generationSettings || apiSettings,
          maxIterations: 2,
          lockedTestHash: lockedTestSuite?.hash,
          improvedSources: sources,
        });
        if (version !== runVersion.current) return;
        setCompareResult(compRes);
        setOptimizationResult(compRes.improvedResult);
        setReportCompareResult(compRes);
        setReportRepairResult(compRes.improvedResult);
        const latest = compRes.improvedResult.iterations.at(-1);
        if (latest?.repairedFiles?.length) setResultStages(prev => ({ ...prev, repaired: { files: latest.repairedFiles, verification: latest.reVerification ?? null, note: 'Improved repair candidate; apply it to use it in the optimizer.' } }));
      } else {
        setCompareResult(null);
        const res = await runBackendOptimization({
          files: continuation?.files || resultData.generatedCode,
          originalPrompt: prompt,
          confirmedInterface: confirmedInterface ? `${confirmedInterface.signature}\n${confirmedInterface.docstring}` : undefined,
          interface: confirmedInterface ?? undefined,
          apiSettings: generationSettings || apiSettings,
          maxIterations: continuation ? 1 : 2,
          startIteration: continuation?.iteration ?? 1,
          lockedTestHash: lockedTestSuite?.hash,
          mode,
          improvedSources: sources,
        });
        if (version !== runVersion.current) return;
        const combined = continuation && optimizationResult
          ? appendRepairIteration(optimizationResult, res)
          : res;
        setOptimizationResult(combined);
        setReportRepairResult(combined);
        const latest = res.iterations.at(-1);
        if (latest?.repairedFiles?.length) setResultStages(prev => ({ ...prev, repaired: { files: latest.repairedFiles, verification: latest.reVerification ?? null, note: 'Latest repair candidate; apply it to use it in the optimizer.' }, optimized: null }));
      }
    } catch (err) {
      if (version !== runVersion.current) return;
      setRepairError(err instanceof Error ? err.message : 'Repair failed');
    } finally {
      if (version === runVersion.current) setIsOptimizing(false);
    }
  };

  const handleApplyRepairedCode = (repairedFiles: GeneratedCodeFile[]) => {
    const version = ++runVersion.current;
    const repairIterations = [
      ...(compareResult?.improvedResult?.iterations ?? []),
      ...(compareResult?.douResult?.iterations ?? []),
      ...(optimizationResult?.iterations ?? []),
    ];
    const matchingIteration = repairIterations.find(it => sameFiles(it.repairedFiles ?? [], repairedFiles));
    const latestRepairVerdict = matchingIteration?.reVerification?.overallVerdict;
    setResultStages(prev => ({ ...prev, repaired: { files: repairedFiles, verification: matchingIteration?.reVerification ?? null, note: 'Applied repair.' }, optimized: null }));
    setResultData(prev => refreshResultFiles(prev, repairedFiles));
    setPreOptimizationFiles(null);
    setPreOptimizationVerification(null);
    setBackendVerification(null);
    setVerificationError(null);
    setOptimizationResult(null);
    setCompareResult(null);
    // Route verified repairs directly into Step 7 (Performance Optimizer);
    // unverified drafts route to Step 5 (Verification) to surface remaining failures.
    setCurrentStep(latestRepairVerdict === 'VERIFIED' ? 7 : 5);
    setIsVerifying(true);
    void verifyAndAutomaticallyOptimize(repairedFiles, version)
      .catch(verifyErr => {
        if (version !== runVersion.current) return;
        const msg = verifyErr instanceof Error ? verifyErr.message : String(verifyErr);
        setVerificationError(msg);
        setAutomaticOptimizer({
          status: 'unavailable',
          message: `Verification could not complete on repaired code; automatic optimization was not run. ${msg}`,
          log: [],
        });
      })
      .finally(() => {
        if (version === runVersion.current) setIsVerifying(false);
      });
  };

  const handleRunManualOptimizer = async ({
    targetFile,
    code,
    stdin,
    hints,
  }: {
    targetFile: GeneratedCodeFile;
    code: string;
    stdin: string;
    hints: string;
  }) => {
    const baseFiles = preOptimizationFiles ?? resultData.generatedCode;
    const updatedFiles = replaceOptimizedFile(baseFiles, targetFile, code);
    const updatedTarget = { ...targetFile, content: code };
    const version = ++runVersion.current;
    setResultStages(prev => ({ ...prev, optimized: null }));
    setPreOptimizationFiles(null);
    setPreOptimizationVerification(null);
    setResultData(prev => refreshResultFiles(prev, updatedFiles));
    setBackendVerification(null);
    setIsVerifying(true);
    setVerificationError(null);
    try {
      await verifyAndAutomaticallyOptimize(updatedFiles, version, {
        stdin,
        hints,
        targetFile: updatedTarget,
      });
    } catch (verifyErr) {
      if (version !== runVersion.current) return;
      const msg = verifyErr instanceof Error ? verifyErr.message : String(verifyErr);
      setVerificationError(msg);
      setAutomaticOptimizer({
        status: 'unavailable',
        message: `Verification could not complete; optimization was not run. ${msg}`,
        log: [],
      });
    } finally {
      if (version === runVersion.current) setIsVerifying(false);
    }
  };

  const handleCancelOptimizer = () => {
    optimizerAbortRef.current?.abort();
    optimizerAbortRef.current = null;
  };

  const handleRevertOptimization = () => {
    if (!preOptimizationFiles) return;
    const restoredFiles = preOptimizationFiles;
    const restoredVerification = preOptimizationVerification;
    setResultData(prev => refreshResultFiles(prev, restoredFiles));
    if (restoredVerification) setBackendVerification(restoredVerification);
    setPreOptimizationFiles(null);
    setPreOptimizationVerification(null);
    setResultStages(prev => ({ ...prev, optimized: null }));
    setAutomaticOptimizer(prev => ({
      ...prev,
      status: 'unchanged',
      message: 'Reverted to the verified pre-optimization baseline code.',
    }));
  };

  const handleUpdateFindings = (updatedFindings: PythonAuditFinding[]) => {
    setResultData(prev => ({ ...prev, findings: updatedFindings }));
  };

  const maxUnlockedStep: PipelineStep = optimizationResult
    ? 8
    : backendVerification
    ? 8
    : hasGeneratedResult
    ? 5
    : lockedTestSuite?.isLocked
    ? 4
    : confirmedInterface
    ? 3
    : 2;

  const handleSignOut = () => {
    clearSession();
    setCurrentUser(null);
    setShowLanding(true);
    window.location.hash = '';
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  if (showLanding) {
    return (
      <div onClickCapture={handleLandingClick}>
        <LandingPage />
      </div>
    );
  }

  return (
    <div className="app-shell min-h-screen text-[color:var(--color-ink)] font-sans flex flex-col antialiased selection:bg-[#7c3aed] selection:text-white">
      {/* Sticky Top Navigation: Header at top, Pipeline Nav directly after it (no collision) */}
      <div className="sticky top-0 z-30 bg-white/95 backdrop-blur-xl shadow-xs">
        <Header
          hasApiKey={hasApiKey}
          user={currentUser}
          apiSettings={apiSettings}
          onOpenSettings={() => setIsSettingsOpen(true)}
          onSignOut={handleSignOut}
          className="backdrop-blur-xl bg-white/90 border-b border-[color:var(--color-hairline)]"
          onGoToLanding={() => {
            if (activeView !== 'pipeline') {
              setActiveView('pipeline');
            } else {
              setShowLanding(true);
              window.location.hash = '';
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }
          }}
        />
        {activeView === 'pipeline' && (
          <PipelineNav
            currentStep={currentStep}
            onSelectStep={(step) => setCurrentStep(step)}
            hasResult={hasGeneratedResult}
            maxUnlockedStep={maxUnlockedStep}
            className="border-b border-[color:var(--color-hairline)] bg-[color:var(--color-surface-1)]"
          />
        )}
      </div>

      {activeView === 'pipeline' && (
        <main className="flex-1 flex flex-col justify-start">
        {/* Step 1: Prompt / Benchmark Picker */}
        {currentStep === 1 && (
          <Step1Input
            prompt={prompt}
            onPromptChange={(newPrompt) => {
              clearEvidence();
              setPrompt(newPrompt);
              setBenchmarkInfo(null);
              setConfirmedInterface(null);
              setLockedTestSuite(null);
            }}
            onProceedToInterface={(iface) => {
              setConfirmedInterface(iface);
              setCurrentStep(2);
            }}
            onSelectBenchmarkProblem={(payload) => {
              clearEvidence();
              setPrompt(payload.prompt);
              setConfirmedInterface(payload.interface);
              setLockedTestSuite(payload.lockedTestSuite);
              setBenchmarkInfo({ benchmark: payload.benchmark, problemId: payload.problemId });
              setCurrentStep(3);
            }}
            isProcessing={isProcessing}
            apiSettings={apiSettings}
            errorMessage={errorMessage}
            rawErrorResponse={rawErrorResponse}
          />
        )}

        {/* Step 2: Interface Contract Review (NAME, SIGNATURE, DOC, or stdin/stdout) */}
        {currentStep === 2 && (
          <Step2Interface
            prompt={prompt}
            initialInterface={confirmedInterface || undefined}
            apiSettings={apiSettings}
            isBenchmarkProblem={Boolean(benchmarkInfo)}
            benchmarkId={benchmarkInfo?.problemId}
            onConfirmInterface={(iface) => {
              clearEvidence();
              if (!benchmarkInfo) setLockedTestSuite(null);
              setConfirmedInterface(iface);
              setCurrentStep(3);
            }}
            onBackToPrompt={() => setCurrentStep(1)}
          />
        )}

        {/* Step 3: Pytest Tests Review & Lock (SHA-256 integrity, Docker sanity checks) */}
        {currentStep === 3 && (
          <StepTestsReview
            prompt={prompt}
            interfaceDef={confirmedInterface || { name: 'solution', signature: 'def solution(*args, **kwargs):', docstring: '', isStdinStdout: false }}
            apiSettings={apiSettings}
            lockedTestSuite={lockedTestSuite}
            isBenchmarkProblem={Boolean(benchmarkInfo)}
            benchmarkId={benchmarkInfo?.problemId}
            onLockTests={(suite) => {
              setLockedTestSuite(suite);
            }}
            onUnlockTests={() => {
              clearEvidence();
              setLockedTestSuite(null);
            }}
            onProceedToCode={async () => {
              setCurrentStep(4);
              if (!hasGeneratedResult && !isProcessing) {
                await handleProcessQuery(confirmedInterface || undefined);
              }
            }}
            onBackToInterface={() => setCurrentStep(2)}
          />
        )}

        {/* Step 4: Code Synthesis (Prompt + Interface only, never tests; fenced code blocks) */}
        {currentStep === 4 && (
          <Step2CodeOutput
            result={resultData}
            onProceedToVerification={() => {
              if (!backendVerification && !isVerifying && resultData.generatedCode.length > 0) {
                handleRetryVerification();
              }
              setCurrentStep(5);
            }}
            onBackToPrompt={() => setCurrentStep(3)}
            onRegenerate={() => handleProcessQuery(confirmedInterface || undefined)}
          />
        )}

        {/* Step 5: Verification (Round 0 Diagnostics against locked tests) */}
        {currentStep === 5 && (
          <Step3Verification
            result={resultData}
            title="Verification (Round 0 Diagnostics)"
            stepBadge="Step 5 · Multi-Check Verification"
            backButtonLabel="Back to Code"
            nextButtonLabel={
              backendVerification?.overallVerdict === 'VERIFIED'
                ? 'Proceed to Step 7 (Optimize) →'
                : 'Proceed to Step 6 (Repair) →'
            }
            onUpdateFindings={handleUpdateFindings}
            onBackToCode={() => setCurrentStep(4)}
            onBackToPrompt={() => setCurrentStep(1)}
            onExport={() => setIsExportModalOpen(true)}
            onProceedToOptimization={() => {
              setCurrentStep(backendVerification?.overallVerdict === 'VERIFIED' ? 7 : 6);
            }}
            onOpenOptimizer={() => setCurrentStep(7)}
            backendVerification={backendVerification}
            verificationError={verificationError}
            isVerifying={isVerifying}
            onRetryVerification={handleRetryVerification}
            prompt={prompt}
            automaticOptimizer={automaticOptimizer}
          />
        )}

        {/* Step 6: Repair & Comparison Pipeline (Dou / Improved / Compare modes, R1 & R2) */}
        {currentStep === 6 && repairError && <p role="alert">Repair not verified: {repairError}</p>}
        {currentStep === 6 && (
          <Step4Optimization
            result={resultData}
            backendVerification={backendVerification}
            optimizationResult={optimizationResult}
            compareResult={compareResult}
            isOptimizing={isOptimizing}
            onRunOptimization={handleRunOptimization}
            onBackToVerification={() => setCurrentStep(5)}
            onApplyRepairedCode={handleApplyRepairedCode}
            onProceedToOptimizer={() => setCurrentStep(7)}
            title="Repair & Comparison Pipeline"
            stepBadge="Step 6 · Automated Synthesis Repair"
            apiSettings={generationSettings || apiSettings}
            originalPrompt={prompt}
          />
        )}

        {/* Step 7: Verified Complexity & Performance Optimizer (Neural + 40-Rule AST Engine) */}
        {currentStep === 7 && (
          <Step5Optimizer
            files={resultData.generatedCode}
            preOptimizationFiles={preOptimizationFiles}
            confirmedInterface={confirmedInterface}
            lockedTestSuite={lockedTestSuite}
            prompt={prompt}
            backendVerification={backendVerification}
            optimizerState={automaticOptimizer}
            onRunOptimizer={handleRunManualOptimizer}
            onCancelOptimizer={handleCancelOptimizer}
            onRevertOptimization={handleRevertOptimization}
            onGoToVerification={() => setCurrentStep(5)}
            onGoToRepair={() => setCurrentStep(6)}
            onExport={() => setIsExportModalOpen(true)}
            onViewResults={() => setCurrentStep(8)}
          />
        )}
        {currentStep === 8 && <Step6Results
          stages={resultStages}
          optimizerMessage={automaticOptimizer.message}
          onBack={() => setCurrentStep(7)}
          onExportReport={() => downloadSessionReport({
            prompt, confirmedInterface, lockedTestSuite, benchmarkInfo, resultData,
            stages: resultStages, repair: reportRepairResult, compare: reportCompareResult,
            optimizer: automaticOptimizer, verificationError, repairError,
          })}
        />}
      </main>
      )}

      {activeView === 'history' && (
        <HistoryPage
          history={historyItems}
          onSelectPrompt={handleSelectHistoryPrompt}
          onSelectPipeline={handleSelectHistoryPipeline}
          onClearHistory={handleClearHistory}
          onDeleteHistoryItem={handleDeleteHistoryItem}
          onBackToPipeline={() => setActiveView('pipeline')}
        />
      )}

      {activeView === 'profile' && (
        <ProfilePage
          user={currentUser}
          apiSettings={apiSettings}
          onOpenSettings={() => setIsSettingsOpen(true)}
          onSignOut={handleSignOut}
          onBackToPipeline={() => setActiveView('pipeline')}
          onUserUpdated={handleUserUpdated}
        />
      )}

      <footer className="py-5 px-6 border-t border-[color:var(--color-hairline)] mt-8">
        <div className="max-w-6xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-[color:var(--color-ink-faint)]">
          <span>© {new Date().getFullYear()} Veriflow — Multi-Agent Code Intelligence</span>
          <span className="font-mono">
            {hasApiKey ? `Using ${apiSettings.provider.toUpperCase()} · ${apiSettings.model}` : 'Please configure an API key to generate code'}
          </span>
        </div>
      </footer>

      {/* Floating Left Navbar */}
      <LeftNavbar
        activeView={activeView}
        onNavigate={setActiveView}
      />

      {isProcessing && <ProcessingOverlay progress={progress} currentLog={currentLog} allLogs={allLogs} />}
      {hasGeneratedResult && (
        <ExportModal 
          isOpen={isExportModalOpen} 
          onClose={() => setIsExportModalOpen(false)} 
          result={resultData} 
          backendVerification={backendVerification}
        />
      )}
      <ApiSettingsModal isOpen={isSettingsOpen} onClose={() => setIsSettingsOpen(false)} settings={apiSettings} onSave={handleSaveSettings} />
      {hasGeneratedResult && (
        <PrintReport result={resultData} backendVerification={backendVerification} />
      )}
    </div>
  );
}

export default App;
