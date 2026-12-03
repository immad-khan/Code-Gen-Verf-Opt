import { backendBaseUrl } from '../api/client';
import type {
  AIResultData, AgentLog, ApiSettings, CompareRepairResponse, GeneratedCodeFile,
  InterfaceDefinition, LockedTestSuite, OptimizationResponse, PipelineStep,
} from '../types';
import type { VerificationResponse } from './verificationService';
import type { LogEntry, PipelineResult } from '../optimizer/engineTypes';
import type { ResultStages } from '../lib/resultStages';

export interface PersistedOptimizerState {
  status: 'idle' | 'checking' | 'running' | 'applied' | 'unchanged' | 'skipped' | 'rejected' | 'unavailable';
  message: string;
  result?: PipelineResult;
  log?: LogEntry[];
}

export interface PersistedPipelineState {
  prompt: string;
  confirmedInterface: InterfaceDefinition | null;
  lockedTestSuite: LockedTestSuite | null;
  benchmarkInfo: { benchmark: string; problemId: string } | null;
  resultData: AIResultData;
  hasGeneratedResult: boolean;
  backendVerification: VerificationResponse | null;
  optimizationResult: OptimizationResponse | null;
  repairBaseFiles?: GeneratedCodeFile[] | null;
  compareResult: CompareRepairResponse | null;
  generationSettings: ApiSettings | null;
  currentStep: PipelineStep;
  automaticOptimizer?: PersistedOptimizerState;
  preOptimizationFiles?: GeneratedCodeFile[] | null;
  preOptimizationVerification?: VerificationResponse | null;
  allLogs?: AgentLog[];
  currentLog?: AgentLog | null;
  errorMessage?: string | null;
  rawErrorResponse?: string | null;
  verificationError?: string | null;
  repairError?: string | null;
  resultStages?: ResultStages;
  reportRepairResult?: OptimizationResponse | null;
  reportCompareResult?: CompareRepairResponse | null;
}

export interface PipelineHistoryRecord {
  id: string;
  prompt: string;
  provider: string;
  model: string;
  stage: string;
  createdAt: string;
}

export async function savePipelineSnapshot(id: string | null, state: PersistedPipelineState): Promise<string> {
  const response = await fetch(`${backendBaseUrl()}/api/pipeline/snapshot`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      id: id || undefined,
      prompt: state.prompt,
      provider: state.generationSettings?.provider ?? '',
      model: state.generationSettings?.model ?? '',
      stage: `step-${state.currentStep}`,
      generatedFiles: state.resultData.generatedCode,
      state,
    }),
  });
  if (!response.ok) throw new Error(`Pipeline snapshot save failed: HTTP ${response.status}`);
  return (await response.json() as { id: string }).id;
}

export async function fetchPipelineHistory(): Promise<PipelineHistoryRecord[]> {
  const response = await fetch(`${backendBaseUrl()}/api/pipeline/history`);
  if (!response.ok) throw new Error(`Pipeline history failed: HTTP ${response.status}`);
  return await response.json();
}

export async function fetchPipelineSnapshot(id: string): Promise<{ id: string; state: PersistedPipelineState }> {
  const response = await fetch(`${backendBaseUrl()}/api/pipeline/snapshot/${encodeURIComponent(id)}`);
  if (!response.ok) throw new Error(`Pipeline snapshot failed: HTTP ${response.status}`);
  return await response.json();
}
