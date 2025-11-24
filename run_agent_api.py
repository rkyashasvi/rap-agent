from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import time
import json

app = FastAPI()

# Minimal agent placeholder — replace with planner + retriever + executor
class Query(BaseModel):
    query: str

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/agent")
async def agent(query: Query):
    # Very small demo: simulate retrieval + planning + execution traces
    start = time.time()
    q = query.query
    traces = []
    # Retrieval placeholder
    traces.append({"step": "retrieve", "result": "found snippet about X"})
    # Planning placeholder
    traces.append({"step": "plan", "result": ["step1", "step2"]})
    # Execution placeholder
    traces.append({"step": "execute", "result": "performed step1, step2"})
    resp = {
        "query": q,
        "answer": "(demo) final answer for: " + q,
        "traces": traces,
        "elapsed": time.time() - start
    }
    return resp

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
