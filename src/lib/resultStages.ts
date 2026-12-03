import type { GeneratedCodeFile } from '../types';
import type { VerificationResponse } from '../services/verificationService';

/** Each result is tied to the exact files that produced its verification. */
export interface CodeStageSnapshot {
  files: GeneratedCodeFile[];
  verification: VerificationResponse | null;
  note?: string;
}

export interface ResultStages {
  original: CodeStageSnapshot | null;
  repaired: CodeStageSnapshot | null;
  optimized: CodeStageSnapshot | null;
}

export const emptyResultStages = (): ResultStages => ({ original: null, repaired: null, optimized: null });

export function sameFiles(a: GeneratedCodeFile[], b: GeneratedCodeFile[]): boolean {
  if (a.length !== b.length) return false;
  const key = (f: GeneratedCodeFile) => `${f.path || f.name}\u0000${f.content}`;
  const left = a.map(key).sort();
  const right = b.map(key).sort();
  return left.every((value, index) => value === right[index]);
}

export function recordVerification(stages: ResultStages, files: GeneratedCodeFile[], verification: VerificationResponse): ResultStages {
  const next = { ...stages };
  for (const key of ['original', 'repaired', 'optimized'] as const) {
    const snapshot = next[key];
    if (snapshot && sameFiles(snapshot.files, files)) next[key] = { ...snapshot, verification };
  }
  return next;
}
