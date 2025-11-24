# RAP Agent (Retrieval-Augmented Planning)
    
**Quick purpose:** A reproducible RAP agent: retrieval (RAG) + planner (ToT) + tool execution (Playwright / code-run) + optional PEFT baselines.

## Quickstart

1. Clone repo
2. Create virtualenv and install requirements: `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`
3. Run local API: `./run_agent.sh local`
4. Open demo: `streamlit run demo/streamlit_app.py`

## Files
- `run_agent.sh` - start local API or demo
- `train_lora.sh` - example launcher for LoRA/QLoRA runs (uses `train_lora.py`)
- `train_lora.py` - simple PEFT training skeleton
- `run_agent_api.py` - minimal FastAPI agent server (replacer for production)
- `eval_harness.py` - harness to run tasks and compute basic metrics
- `demo/streamlit_app.py` - minimal UI
- `data/sample_tasks.json` - sample tasks for quick demo
- `COST_ESTIMATE.md` - conservative GPU-hour estimates and $ usage
- `48_HOUR_CHECKLIST.md` - actionable first-48-hour plan

## Goals for AgentX / AgentBeats
- Build a robust planner + retrieval pipeline
- Provide 2 PEFT baselines (1.3B LoRA and 3B QLoRA) and ablation
- Publish reproducible eval harness + demo

