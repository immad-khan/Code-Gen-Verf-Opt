"""Trusted launcher for TIVR gates invoked by the web API in isolated mode."""
import sys

if len(sys.argv) != 3:
    raise SystemExit("usage: web_gates_runner.py TIVR_ROOT CONFIG_JSON")

repo_root, config_path = sys.argv[1:3]
sys.path.insert(0, repo_root)
from tivr.web_gates import main

sys.argv = [sys.argv[0], config_path]
raise SystemExit(main())
