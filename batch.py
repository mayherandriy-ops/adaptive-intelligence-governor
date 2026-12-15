"""CLI for persistent batch jobs."""
import argparse,json
from engine import execute
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("manifest")
    p.add_argument("--limit",type=int)
    p.add_argument("--db",default="jobs.sqlite3")
    a=p.parse_args()
    if a.limit is not None and a.limit<0: p.error("limit must be nonnegative")
    with open(a.manifest,encoding="utf-8") as f: tasks=json.load(f)
    print(json.dumps(execute(tasks,a.db,a.limit),ensure_ascii=False,indent=2))
