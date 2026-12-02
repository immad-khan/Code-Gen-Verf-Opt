# Integrated Python optimizer

This directory contains the Python optimization engine from the user's
`immad-khan/Python-Code-Optimizer` repository (integrated from upstream commit
`73a86ac`). Its five engine modules are run in a disposable Web Worker using
Pyodide/WebAssembly; user code is not executed by the backend host Python.

During verification, automatic optimization is attempted only after the current
candidate receives a `VERIFIED` result. The optimizer's own final differential
check and a trustworthy, measured per-function speedup are required before the
candidate is proposed. The updated files are then sent through the backend's
locked verification suite; they replace the baseline only if that final
verification also returns `VERIFIED`. Otherwise the original files/results are
kept. This remains randomized testing and benchmarking, not a formal proof.

The engine downloads Pyodide 0.26.4 at runtime from jsDelivr. Its implementation
and known limitations are maintained in the upstream optimizer repository.
