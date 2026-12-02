import type { PipelineResult, ProgressEvent } from './engineTypes';

type OptimizerMessage =
  | { type: 'status'; message: string }
  | { type: 'progress'; data: ProgressEvent }
  | { type: 'result'; id: number; result: PipelineResult }
  | { type: 'error'; id?: number; message: string };

let requestId = 0;

/** Run the user's Python optimizer in a disposable Pyodide worker. */
export function runPythonOptimizer(
  code: string,
  options: { hints?: string; stdin?: string; timeoutMs?: number; onProgress?: (message: string) => void } = {},
): Promise<PipelineResult> {
  return new Promise((resolve, reject) => {
    const id = ++requestId;
    const worker = new Worker(new URL('./optimizer.worker.ts', import.meta.url), { type: 'module' });
    const timeoutMs = options.timeoutMs ?? 180_000;
    let settled = false;
    const finish = (callback: () => void) => {
      if (settled) return;
      settled = true;
      window.clearTimeout(timer);
      worker.terminate();
      callback();
    };
    const timer = window.setTimeout(() => {
      finish(() => reject(new Error(`Python optimizer exceeded ${Math.round(timeoutMs / 1000)} seconds.`)));
    }, timeoutMs);

    worker.onmessage = (event: MessageEvent<OptimizerMessage>) => {
      const message = event.data;
      if (message.type === 'status') {
        options.onProgress?.(message.message);
      } else if (message.type === 'progress') {
        options.onProgress?.(message.data.message);
      } else if (message.type === 'result' && message.id === id) {
        finish(() => resolve(message.result));
      } else if (message.type === 'error' && (message.id === undefined || message.id === id)) {
        finish(() => reject(new Error(message.message)));
      }
    };
    worker.onerror = (event) => finish(() => reject(new Error(event.message || 'Python optimizer worker failed.')));
    worker.postMessage({ type: 'analyze', id, code, hints: options.hints ?? '', stdin: options.stdin ?? '' });
  });
}
