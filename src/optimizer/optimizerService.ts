import type { LogEntry, PipelineResult, ProgressEvent } from './engineTypes';

type OptimizerMessage =
  | { type: 'status'; message: string }
  | { type: 'progress'; data: ProgressEvent }
  | { type: 'result'; id: number; result: PipelineResult }
  | { type: 'error'; id?: number; message: string };

export interface RunPythonOptimizerOptions {
  hints?: string;
  stdin?: string;
  timeoutMs?: number;
  signal?: AbortSignal;
  onProgress?: (message: string) => void;
  onLogEntry?: (entry: LogEntry) => void;
}

let requestId = 0;

/** Run the VeriFlow Python optimizer in a disposable Pyodide Web Worker. */
export function runPythonOptimizer(
  code: string,
  options: RunPythonOptimizerOptions = {},
): Promise<PipelineResult> {
  return new Promise((resolve, reject) => {
    if (options.signal?.aborted) {
      reject(new Error('Python optimizer run was cancelled.'));
      return;
    }

    const id = ++requestId;
    const startedAt = typeof performance !== 'undefined' ? performance.now() : Date.now();
    let logCounter = 0;
    const emitLog = (stage: string, message: string, payload?: unknown) => {
      const now = typeof performance !== 'undefined' ? performance.now() : Date.now();
      options.onLogEntry?.({
        id: ++logCounter,
        stage,
        message,
        payload,
        at: Math.max(0, now - startedAt),
      });
    };

    const worker = new Worker(new URL('./optimizer.worker.ts', import.meta.url), { type: 'module' });
    const timeoutMs = options.timeoutMs ?? 180_000;
    let settled = false;

    const onAbort = () => {
      emitLog('error', 'Cancelled by user.');
      finish(() => reject(new Error('Python optimizer run was cancelled.')));
    };

    const finish = (callback: () => void) => {
      if (settled) return;
      settled = true;
      window.clearTimeout(timer);
      options.signal?.removeEventListener('abort', onAbort);
      worker.terminate();
      callback();
    };

    options.signal?.addEventListener('abort', onAbort, { once: true });

    const timer = window.setTimeout(() => {
      const msg = `Python optimizer exceeded ${Math.round(timeoutMs / 1000)} seconds.`;
      emitLog('error', msg);
      finish(() => reject(new Error(msg)));
    }, timeoutMs);

    emitLog('start', 'Sending verified source to neural-guided AST optimizer…');

    worker.onmessage = (event: MessageEvent<OptimizerMessage>) => {
      const message = event.data;
      if (message.type === 'status') {
        options.onProgress?.(message.message);
        emitLog('start', message.message);
      } else if (message.type === 'progress') {
        options.onProgress?.(message.data.message);
        emitLog(message.data.stage, message.data.message, message.data.payload);
      } else if (message.type === 'result' && message.id === id) {
        if (message.result.ok && typeof message.result.elapsed_ms === 'number') {
          emitLog('done', `Finished in ${(message.result.elapsed_ms / 1000).toFixed(2)} s (engine time)`);
        }
        finish(() => resolve(message.result));
      } else if (message.type === 'error' && (message.id === undefined || message.id === id)) {
        emitLog('error', message.message);
        finish(() => reject(new Error(message.message)));
      }
    };
    worker.onerror = (event) => {
      const msg = event.message || 'Python optimizer worker failed.';
      emitLog('error', msg);
      finish(() => reject(new Error(msg)));
    };
    worker.postMessage({ type: 'analyze', id, code, hints: options.hints ?? '', stdin: options.stdin ?? '' });
  });
}
