"""Read-only reporting of persisted execution results."""
import sqlite3,json
from pathlib import Path
def report(directory):
    d=Path(directory); p=d/"jobs.sqlite3"
    if not p.exists(): return {"jobs":0,"completed_steps":0,"local_steps":0,"cached_model_steps":0,"reported_eval_tokens":0}
    with sqlite3.connect(p.resolve().as_uri()+"?mode=ro",uri=True) as db:
        rows=db.execute("SELECT job,result FROM steps").fetchall()
    results=[json.loads(r[1]) for r in rows]
    return {"jobs":len(set(r[0] for r in rows)),"completed_steps":len(rows),"local_steps":sum(x.get("route")=="local" for x in results),"cached_model_steps":sum(x.get("cached") is True for x in results),"reported_eval_tokens":sum(x.get("eval_count") or 0 for x in results)}
