"""Read-only reporting of persisted execution results."""
import sqlite3,json
from pathlib import Path
def cloud_usage(results):
    totals={}
    for x in results:
        if not x.get("provider"): continue
        row=totals.setdefault(x["provider"],{"completed_requests":0,"reported_prompt_tokens":0,"reported_completion_tokens":0})
        row["completed_requests"]+=1
        usage=x.get("usage") or {}
        for field in ("prompt_tokens","completion_tokens"):
            v=usage.get(field)
            if type(v) is int and v>=0: row["reported_"+field]+=v
    return totals
def report(directory):
    d=Path(directory); p=d/"jobs.sqlite3"
    if not p.exists(): return {"jobs":0,"completed_steps":0,"local_steps":0,"cached_model_steps":0,"reported_eval_tokens":0,"cloud_usage":{}}
    with sqlite3.connect(p.resolve().as_uri()+"?mode=ro",uri=True) as db:
        rows=db.execute("SELECT job,result FROM steps").fetchall()
    results=[json.loads(r[1]) for r in rows]
    return {"jobs":len(set(r[0] for r in rows)),"completed_steps":len(rows),"local_steps":sum(x.get("route")=="local" for x in results),"cached_model_steps":sum(x.get("cached") is True for x in results),"reported_eval_tokens":sum(x.get("eval_count") or 0 for x in results),"cloud_usage":cloud_usage(results)}
