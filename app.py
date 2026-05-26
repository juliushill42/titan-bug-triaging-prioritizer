from fastapi import FastAPI
from agent import Agent47
app = FastAPI(title="Bug-Triaging-Prioritizer")
agent = Agent47()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
