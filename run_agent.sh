#!/usr/bin/env bash
set -euo pipefail

MODE=${1:-local}  # options: local | api | demo

if [[ "$MODE" == "local" ]]; then
  echo "Starting FastAPI agent server (uvicorn) on http://127.0.0.1:8000"
  uvicorn run_agent_api:app --host 0.0.0.0 --port 8000 --reload
elif [[ "$MODE" == "demo" ]]; then
  echo "Starting Streamlit demo"
  streamlit run demo/streamlit_app.py
else
  echo "Unknown mode: $MODE"
  echo "Usage: ./run_agent.sh [local|demo]"
  exit 1
fi
