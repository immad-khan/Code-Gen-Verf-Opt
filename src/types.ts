export type PipelineStep = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8;

export interface LockedTestSuite {
  testCode: string;
  hash: string;
  testCount: number;
  isLocked: boolean;
  lockedAtUtc?: string;
  passedStubCount?: number;
  warnings?: string[];
}

export interface BenchmarkProblemSummary {
  problemId: string;
  benchmark: string;
  entryPoint: string;
  promptPreview: string;
  testCount: number;
}

export interface BenchmarkProblemDetail {
  problemId: string;
  benchmark: string;
  prompt: string;
  interface: InterfaceDefinition;
  testCount: number;
  previewTests: string[];
  fullTestCode: string;
  hash: string;
}

export type SeverityLevel = 'CRITICAL' | 'HIGH' | 'MEDIUM' | 'LOW';

export type IssueCategory = 'correct' | 'incorrect' | 'overspecified' | 'missing';

export interface PythonAuditFinding {
  id: string;
  number: number;
  title: string;
  severity: SeverityLevel;
  category: IssueCategory;
  filePath: string;
  lineRange: string;
  codeSnippet: string;
  cwe?: string; // e.g. "CWE-89"
  ruleId?: string; // e.g. "B608" (Bandit), "S608" (Ruff), "E501" (pycodestyle)
  detectionTechnique: string; // e.g. "Technique 3 — Taint & Data-Flow Analysis"
  whyItMatters: string;
  sourceSinkPath?: string;
  pythonFix: string;
  resolved?: boolean;
}

// Backwards-compat alias so older references keep compiling
export type CSharpAuditFinding = PythonAuditFinding;

export interface DependencyVerificationItem {
  packageOrApi: string;
  version: string;
  status: 'VERIFIED' | 'UNVERIFIED' | 'HALLUCINATED' | 'VULNERABLE';
  evidence: string;
  action: string;
}

// One row per audit technique (1–12). Models Core Principle #6:
// techniques with no findings report PASS; others carry their finding count.
export interface TechniqueResult {
  id: number;
  name: string;
  focus: string;
  status: 'PASS' | 'FINDINGS' | 'UNVERIFIED';
  findingCount: number;
  toolMapping: string; // e.g. "SCS0002 / CodeQL cs/sql-injection"
}

// Technique 3's 15-item verifiable security checklist
export interface SecurityChecklistItem {
  label: string;
  passed: boolean;
  note?: string;
}

// Honest coverage report of what the current verifier actually checks
export interface VerificationCoverageItem {
  id: number;
  name: string;
  automationLevel: 'AUTOMATED' | 'PARTIAL' | 'MANUAL' | 'DISPLAY_ONLY';
  verdict: 'COMPLETE' | 'PARTIAL' | 'MISSING';
  implementedChecks: string[];
  missingChecks: string[];
  evidence: string;
}

// Structured recommended-test blocks (unit / property / fuzz / mutation)
export interface RecommendedTests {
  unitPytest: string;      // pytest unit tests
  propertyBased: string;   // Hypothesis property-based tests
  fuzz: string | null;     // Atheris fuzz harness; null when no parsers/regex present
  mutationWeakSpots: string[];
  mutationTargetScore: number;
}

// Merge-gate verdict — auto-fail on any Critical finding
export interface MergeGate {
  verdict: 'BLOCKED' | 'PASS_WITH_WARNINGS' | 'APPROVED';
  reason: string;
  temperature: number; // audit determinism (0.1–0.2 recommended)
}

export interface GeneratedCodeFile {
  name: string;
  path: string; // e.g. "app/routers/library.py"
  language: string; // "python", "toml", "ini", "yaml", "text"
  content: string;
  description: string; // Plain English breakdown for non-tech users
  category: 'router' | 'service' | 'model' | 'schema' | 'data' | 'test' | 'config' | 'utils' | 'solution' | 'other';
}

export interface InterfaceDefinition {
  name: string;
  signature: string;
  docstring: string;
  isStdinStdout?: boolean;
}

export interface ProcessingMetrics {
  processingTimeMs: number;
  tokenCount: number;
  qualityScore: number; // 0 - 10
  coverageRate: number; // percentage 0 - 100
  agentConsensus: number; // percentage 0 - 100
  specAlignment: number; // percentage 0 - 100
  linterWarnings: number; // Ruff / flake8 warnings
  securityVulnerabilitiesCount: number;
}

export interface AgentLog {
  agentName: string;
  role: string;
  status: 'pending' | 'active' | 'completed' | 'failed';
  message: string;
  timestamp: string;
}

export interface ExecutiveSummaryData {
  overallRisk: 'CRITICAL' | 'HIGH' | 'MEDIUM' | 'LOW';
  totalFindings: number;
  criticalCount: number;
  highCount: number;
  mediumCount: number;
  lowCount: number;
  topMustFixes: string[];
  confidence: 'High' | 'Medium' | 'Low';
  confidenceReason: string;
}

export interface AIResultData {
  prompt: string;
  timestamp: string;
  modelUsed: string;
  executiveSummary: ExecutiveSummaryData;
  mergeGate: MergeGate;
  metrics: ProcessingMetrics;
  generatedCode: GeneratedCodeFile[];
  findings: PythonAuditFinding[];
  techniqueMatrix: TechniqueResult[];
  securityChecklist: SecurityChecklistItem[];
  verificationCoverage: VerificationCoverageItem[];
  dependencyTable: DependencyVerificationItem[];
  recommendedTests: RecommendedTests;
  recommendedCiCdYaml: string;
  strengthsObserved: string[];
  reviewerNotes: string[];
  agentLogs: AgentLog[];
  radarMetrics: {
    subject: string;
    score: number;
    benchmark: number;
  }[];
  specComparison: {
    category: string;
    ruppSpecCount: number;
    aiSpecCount: number;
  }[];
}

export interface ApiSettings {
  provider: 'openai' | 'anthropic' | 'gemini' | 'groq' | 'deepseek' | 'openrouter';
  apiKey: string;
  model: string;
  customEndpoint?: string;
  /** Additional saved API key/model pairs managed by the settings dialog. */
  credentials?: ApiCredential[];
}

export interface ApiCredential {
  id: string;
  apiKey: string;
  model: string;
}

// ─────────────────────────────────────────────────────────────
// Independent Checks (Advisory Warnings, Non-Gating)
// ─────────────────────────────────────────────────────────────

export interface PromptExampleResult {
  example: string;
  input: string;
  expected: string;
  actual: string;
  passed: boolean;
  error?: string;
}

export interface PromptExamplesCheckResult {
  executed: boolean;
  totalExamples: number;
  passedExamples: number;
  failedExamples: number;
  examples: PromptExampleResult[];
  warnings: string[];
}

export interface FuzzCheckResult {
  executed: boolean;
  inputsTried: number;
  successfulCalls: number;
  hasUnexpectedException: boolean;
  expectedRejections: number;
  expectedExceptionCount: number;
  expectedExceptions: string[];
  unexpectedExceptionCount: number;
  unexpectedExceptions: string[];
  hasWrongReturnType: boolean;
  wrongReturnTypeCount: number;
  returnTypeChecked: boolean;
  expectedReturnType: string | null;
  observedReturnTypes: string[];
  slowCallCount: number;
  durationThresholdMs: number;
  inputTypeSource: string | null;
  maxDurationMs: number | null;
  hasTimeout: boolean;
  timedOut: boolean;
  harnessError: string | null;
  failureDetails?: string;
  warnings: string[];
}

export interface IndependentChecksResult {
  promptExamples: PromptExamplesCheckResult;
  fuzzCheck: FuzzCheckResult;
  allWarnings: string[];
}

// ─────────────────────────────────────────────────────────────
// Optimization & Repair Pipeline (Dou et al.)
// ─────────────────────────────────────────────────────────────

export interface BugClassification {
  taxonomyId: string;
  primaryType: string;
  secondaryType: string;
  file: string;
  line?: number;
  message: string;
  compilerFeedback: string;
  severity: string;
  codeSnippet?: string;
}

export interface BugTaxonomyReport {
  bugs: BugClassification[];
  totalBugs: number;
  syntaxBugs: number;
  runtimeBugs: number;
  functionalBugs: number;
  secondaryDistribution: Record<string, number>;
}

export interface OptimizationIteration {
  iterationNumber: number;
  diagnosis: BugTaxonomyReport;
  critiquePrompt: string;
  llmCritiqueResponse: string;
  repairedFiles: GeneratedCodeFile[];
  reVerification?: any;
  bugsFixedThisIteration: number;
  bugsRemainingAfter: number;
  durationMs: number;
}

export interface BugEvolution {
  fromType: string;
  toType: string;
  count: number;
  iteration: number;
}

export interface OptimizationSummary {
  totalBugsBefore: number;
  totalBugsAfter: number;
  totalBugsFixed: number;
  repairSuccessRate: number | null;
  iterationsPerformed: number;
  bugsFixedIteration1: number;
  bugsFixedIteration2: number;
  syntaxRepairRate: number | null;
  runtimeRepairRate: number | null;
  functionalRepairRate: number | null;
  bugEvolutions: BugEvolution[];
  initialVerdict: string;
  finalVerdict: string;
  initialPassRate: number;
  finalPassRate: number;
}

export interface OptimizationResponse {
  iterations: OptimizationIteration[];
  initialDiagnosis: BugTaxonomyReport;
  finalDiagnosis: BugTaxonomyReport;
  summary: OptimizationSummary;
  totalDurationMs: number;
  runResult?: RunResult;
  repairSkipped?: boolean;
}

export interface CheckStatusRecord {
  checkName: string;
  status: 'PASS' | 'FAIL' | 'SKIPPED' | 'ERROR' | 'PENDING';
  reason?: string;
  details?: string;
}

export interface DiagnosedBugRecord {
  taxonomyId: string;
  primaryType: string;
  secondaryType: string;
  file: string;
  line?: number;
  message: string;
  compilerFeedback: string;
}

export interface RunRoundResult {
  roundIndex: number;
  verdict: string;
  techniqueStatuses: import('./services/verificationService').VerificationTechnique[];
  diagnosedBugs: BugClassification[];
  testsSummary: { total: number; passed: number; failed: number; skipped: number; passRate: number };
  codeSnapshot: GeneratedCodeFile[];
  promptSent: string;
  llmResponse: string;
  tokenMetrics: { inputTokens: number; outputTokens: number; reasoningTokens: number; totalTokens: number };
  durationMs: number;
}

export interface RunResult {
  runId: string;
  model: string;
  timestamp: string;
  originalPrompt: string;
  parameters: Record<string, unknown>;
  initialFailingBugs: number;
  fixedBugs: number;
  overallVerdict: string;
  repairSkipped: boolean;
  repairSuccessRate: number | null;
  baselineComparator: number;
  baselineLabel: string;
  rounds: RunRoundResult[];
  totalDurationMs: number;
  repairMode: string;
  enabledSources: string[];
}

export interface ImprovedRepairSources {
  visibleTestDetail: boolean;
  promptOnly: boolean;
  staticAnalysis: boolean;
  history: boolean;
}

export interface ComparisonSummary {
  douFixedInRound1: boolean;
  douFixedInRound2: boolean;
  douUnresolved: boolean;
  douTotalTokens: number;
  improvedFixedInRound1: boolean;
  improvedFixedInRound2: boolean;
  improvedUnresolved: boolean;
  improvedTotalTokens: number;
  winner: 'improved' | 'dou' | 'tie';
  description: string;
}

export interface CompareRepairResponse {
  douResult: OptimizationResponse;
  improvedResult: OptimizationResponse;
  summary: ComparisonSummary;
  totalDurationMs: number;
}
