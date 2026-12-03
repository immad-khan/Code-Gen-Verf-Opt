import { backendBaseUrl } from '../api/client';
import type {
  AIResultData, ApiSettings, CompareRepairResponse, InterfaceDefinition,
  LockedTestSuite, OptimizationResponse, PipelineStep,
} from '../types';
import type { VerificationResponse } from './verificationService';
import type { ResultStages } from '../lib/resultStages';
import type { OptimizerWorkbenchState } from '../components/Step5Optimizer';
import type { GeneratedCodeFile } from '../types';

export interface PersistedPipelineState {
  prompt: string;
  confirmedInterface: InterfaceDefinition | null;
  lockedTestSuite: LockedTestSuite | null;
  benchmarkInfo: { benchmark: string; problemId: string } | null;
  resultData: AIResultData;
  hasGeneratedResult: boolean;
  backendVerification: VerificationResponse | null;
  optimizationResult: OptimizationResponse | null;
  compareResult: CompareRepairResponse | null;
  generationSettings: ApiSettings | null;
  currentStep: PipelineStep;
  resultStages?: ResultStages;
  preOptimizationFiles?: GeneratedCodeFile[] | null;
  preOptimizationVerification?: VerificationResponse | null;
  automaticOptimizer?: OptimizerWorkbenchState;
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
