/// <reference lib="webworker" />
import enginePart1 from "./python_engine/engine_01_foundation.py?raw";
import enginePart2 from "./python_engine/engine_02_runtime.py?raw";
import enginePart3 from "./python_engine/engine_03_rules.py?raw";
import enginePart4 from "./python_engine/engine_04_optimize.py?raw";
import enginePart5 from "./python_engine/engine_05_pipeline.py?raw";
import type { PipelineResult } from "./engineTypes";

const ENGINE_PARTS = [enginePart1, enginePart2, enginePart3, enginePart4, enginePart5];
const PYODIDE_VERSION = "0.26.4";
const PYODIDE_BASE = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

// Pyodide's globals are intentionally worker-local; candidate execution stays in WASM.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
let pyodide: any = null;
// eslint-disable-next-line @typescript-eslint/no-explicit-any
let loading: Promise<any> | null = null;

function post(message: unknown) {
  (self as unknown as Worker).postMessage(message);
}

async function ensurePyodide() {
  if (pyodide) return pyodide;
  if (!loading) {
    loading = (async () => {
      post({ type: "status", message: "Downloading Python optimizer runtime…" });
      const dynamicImport = new Function("url", "return import(url)") as (url: string) => Promise<{
        // eslint-disable-next-line @typescript-eslint/no-explicit-any
        loadPyodide: (options: { indexURL: string }) => Promise<any>;
      }>;
      const module = await dynamicImport(`${PYODIDE_BASE}pyodide.mjs`);
      const runtime = await module.loadPyodide({ indexURL: PYODIDE_BASE });
      runtime.globals.set("js_progress", (json: string) => {
        try {
          post({ type: "progress", data: JSON.parse(json) });
        } catch {
          // Progress messages are informational only.
        }
      });
      for (const part of ENGINE_PARTS) runtime.runPython(part);
      pyodide = runtime;
      return runtime;
    })();
  }
  return loading;
}

self.onmessage = async (event: MessageEvent<{ type: "analyze"; id: number; code: string; hints?: string; stdin?: string }>) => {
  const message = event.data;
  if (message.type !== "analyze") return;
  try {
    const runtime = await ensurePyodide();
    const run = runtime.globals.get("run_pipeline");
    const encoded: string = run(message.code, message.stdin ?? "", message.hints ?? "");
    run.destroy?.();
    const result = JSON.parse(encoded) as PipelineResult;
    if (!result || typeof result.ok !== "boolean") throw new Error("Optimizer returned an invalid result payload.");
    post({ type: "result", id: message.id, result });
  } catch (error) {
    post({ type: "error", id: message.id, message: error instanceof Error ? error.message : String(error) });
  }
};
