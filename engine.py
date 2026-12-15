"""Persistent sequential task execution with explicit safe checkpoints."""
import sqlite3,json,hashlib
from aig import run
from router import route
def execute(tasks, path="jobs.sqlite3", limit=None, runner=run):
    if not isinstance(tasks,list) or any(not isinstance(t,dict) or not isinstance(t.get("prompt"),str) or (t.get("kind","generate")=="generate" and not isinstance(t.get("model"),str)) for t in tasks):
        raise ValueError("Expected list of prompt/model objects")
    key=hashlib.sha256(json.dumps(tasks,sort_keys=True).encode()).hexdigest()
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS steps(job TEXT, idx INTEGER, result TEXT, PRIMARY KEY(job,idx))")
        done=0
        for i,t in enumerate(tasks):
            if db.execute("SELECT 1 FROM steps WHERE job=? AND idx=?",(key,i)).fetchone(): continue
            if limit is not None and done>=limit: break
            result=route(t,runner)
            if not isinstance(result.get("response"),str) or (t.get("kind","generate")=="generate" and not result["response"].strip()): raise ValueError("Empty response")
            db.execute("INSERT INTO steps VALUES(?,?,?)",(key,i,json.dumps(result)))
            db.commit()
            done+=1
        rows=db.execute("SELECT result FROM steps WHERE job=? ORDER BY idx",(key,)).fetchall()
        return {"job":key,"completed":len(rows),"total":len(tasks),"status":"completed" if len(rows)==len(tasks) else "paused","results":[json.loads(x[0]) for x in rows]}
