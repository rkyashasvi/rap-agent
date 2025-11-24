# 48-hour checklist (bootstrap RAP agent project)

**Hour 0-3**
- Clone repo and create venv. Install `requirements.txt`.
- Start local FastAPI server: `./run_agent.sh local` and confirm `/health` endpoint.
- Run Streamlit demo: `./run_agent.sh demo`.

**Hour 4-12**
- Implement a real retriever: ingest `data/` into Chroma using LangChain or LlamaIndex.
- Replace the demo retrieve placeholder in `run_agent_api.py` with a call to the retriever.
- Test a simple retrieval query and inspect chunks.

**Day 2, Hour 13-24**
- Implement a basic planner: create `planner.py` that runs a ToT-style search (depth=2 beam=3)
- Hook planner into API pipeline (planner consumes retrieval results and emits actions)
- Stub a simple `execute_action(action)` function that returns canned responses
- Run `eval_harness.py` on `data/sample_tasks.json` to ensure pipeline runs end-to-end

**Day 2, Hour 25-48**
- Prepare small PEFT dataset: synthesize 50-200 plan->action examples
- Run one tiny LoRA training (use `train_lora.sh` with model=1.3B, epochs=1)
- Load PEFTed model in API and run eval_harness to compare scores
- Record results, create short demo GIF, push repo, and prepare a 2-minute demo script

**Post-48hr**
- Run additional ablation experiments: retrieval on/off, planner depth, reflection on/off
- Prepare short writeup and tweet thread for dissemination
