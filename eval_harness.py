import json
import requests
from pathlib import Path

TASKS_FILE = Path('data/sample_tasks.json')
AGENT_URL = 'http://127.0.0.1:8000/agent'

def load_tasks():
    return json.loads(TASKS_FILE.read_text())

def run_agent(task):
    r = requests.post(AGENT_URL, json={'query': task['prompt']}, timeout=120)
    return r.json()

def score(task, result):
    # Very simple scorer: match golden answer substring in returned answer
    gold = task.get('gold', '').lower()
    ans = result.get('answer', '').lower()
    return 1 if gold and gold in ans else 0

def main():
    tasks = load_tasks()
    scores = []
    for t in tasks:
        res = run_agent(t)
        s = score(t, res)
        print('Task:', t['id'], 'Score:', s)
        scores.append(s)
    print('Overall success rate:', sum(scores)/len(scores))

if __name__ == '__main__':
    main()
