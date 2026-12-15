"""Explicit deterministic routing; no hidden model or paid API calls."""
import hashlib
from gateway import request
def route(task, runner):
    kind=task.get("kind","generate")
    if kind=="cloud":
        return request(task["provider"],task["model"],task["prompt"],public=task.get("public") is True,enabled=task.get("enabled") is True)
    if kind=="generate":
        return runner(task["prompt"],task["model"])
    source=task["prompt"]
    if kind=="count":
        return {"response":str(len(source.split())),"quality_verified":True,"route":"local"}
    if kind=="sha256":
        return {"response":hashlib.sha256(source.encode()).hexdigest(),"quality_verified":True,"route":"local"}
    if kind=="normalize":
        return {"response":" ".join(source.split()),"quality_verified":True,"route":"local"}
    raise ValueError("Unknown task kind")
