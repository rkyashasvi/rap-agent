# Quickstart

1. Create a virtualenv and install packages.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Start local API

```bash
./run_agent.sh local
# in another terminal
streamlit run demo/streamlit_app.py
```

3. Run evaluation

```bash
python eval_harness.py
```

4. Run a small LoRA experiment (after confirming Lambda/CDK if remote training)

```bash
./train_lora.sh 'tiiuae/falcon-1.3b' data/lora_data.jsonl outputs/lora_run 1 4
```
