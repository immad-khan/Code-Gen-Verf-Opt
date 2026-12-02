import type { GeneratedCodeFile } from '../types';
import type { PipelineResult } from './engineTypes';

export function isEligibleForAutomaticOptimization(overallVerdict: string): boolean {
  return overallVerdict === 'VERIFIED';
}

export function findPrimaryPythonFile(
  files: GeneratedCodeFile[],
  functionName?: string,
): GeneratedCodeFile | undefined {
  const candidates = files.filter((file) => {
    const path = (file.path || file.name).replace(/\\/g, '/');
    const name = path.split('/').pop()?.toLowerCase() ?? '';
    return (file.language ?? '').toLowerCase() === 'python'
      && name.endsWith('.py')
      && name !== 'conftest.py'
      && !name.startsWith('test_')
      && !name.endsWith('_test.py');
  });
  if (!functionName) return candidates[0];
  const declaresFunction = (content: string) => content.split(/\r?\n/).some((line) => {
    const match = line.match(/^\s*(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\(/);
    return match?.[1] === functionName;
  });
  return candidates.find(file => declaresFunction(file.content)) ?? candidates[0];
}

export function replaceOptimizedFile(
  files: GeneratedCodeFile[],
  original: GeneratedCodeFile,
  optimizedContent: string,
): GeneratedCodeFile[] {
  const originalPath = (original.path || original.name).replace(/\\/g, '/');
  return files.map(file => (file.path || file.name).replace(/\\/g, '/') === originalPath
    ? { ...file, content: optimizedContent }
    : file);
}

export function hasVerifiedPerformanceImprovement(result: PipelineResult): boolean {
  return result.ok
    && result.changed
    && !result.identical
    && result.protocol?.final_verification_ok === true
    && result.protocol.benchmark_trustworthy === true
    && (result.per_function ?? []).some(row => row.claimed && row.ratio > 1);
}
