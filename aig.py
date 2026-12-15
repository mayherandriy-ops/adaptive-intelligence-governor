"""Local model runner; no paid API or remote endpoint."""
import argparse, hashlib, json, sqlite3, urllib.request
def run(prompt, model, db_path="aig.sqlite3"):
    payload=json.dumps({"model":model,"prompt":prompt,"stream":False},ensure_ascii=False)
    key=hashlib.sha256(payload.encode()).hexdigest()
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS results (key TEXT PRIMARY KEY, response TEXT NOT NULL)")
        hit=db.execute("SELECT response FROM results WHERE key=?",(key,)).fetchone()
        if hit: return {"cached":True,"response":hit[0],"quality_verified":False}
        req=urllib.request.Request("http://127.0.0.1:11434/api/generate",data=payload.encode(),headers={"Content-Type":"application/json"})
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(req,timeout=300) as response:
            result=json.load(response)
        answer=result.get("response")
        if result.get("done") is not True or not isinstance(answer,str) or not answer.strip():
            raise RuntimeError("Incomplete model response")
        db.execute("INSERT OR IGNORE INTO results VALUES (?,?)",(key,answer))
        return {"cached":False,"response":answer,"quality_verified":False,"eval_count":result.get("eval_count")}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--model",required=True)
    p.add_argument("prompt")
    a=p.parse_args()
    print(json.dumps(run(a.prompt,a.model),ensure_ascii=False,indent=2))
