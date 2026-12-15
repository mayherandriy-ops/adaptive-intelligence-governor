"""Unattended local execution with durable status and cooperative pause."""
import argparse,json,os,time
from pathlib import Path
from engine import execute
def write(path,value):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value,ensure_ascii=False),encoding="utf-8")
    os.replace(tmp,path)
def auto(tasks, directory, budget=3600, executor=execute):
    d=Path(directory); d.mkdir(parents=True,exist_ok=True)
    status=d/"status.json"; control=d/"control.txt"
    start=time.monotonic()
    while True:
        command=control.read_text().strip().upper() if control.exists() else "AUTO"
        if command in ("PAUSE","STOP") or time.monotonic()-start>=budget:
            result={"status":command.lower() if command in ("PAUSE","STOP") else "budget_exhausted"}
            write(status,result); return result
        try:
            result=executor(tasks,str(d/"jobs.sqlite3"),limit=1)
        except Exception as e:
            result={"status":"error","error":str(e)}
            write(status,result); return result
        result["updated_at"]=time.time()
        write(status,result)
        if result["status"]=="completed": return result
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("manifest"); p.add_argument("--directory",default=".aig")
    p.add_argument("--budget",type=int,default=3600)
    a=p.parse_args()
    with open(a.manifest,encoding="utf-8") as f: tasks=json.load(f)
    result=auto(tasks,a.directory,a.budget)
    print(json.dumps(result,ensure_ascii=False))
    raise SystemExit(0 if result["status"]=="completed" else 1)
