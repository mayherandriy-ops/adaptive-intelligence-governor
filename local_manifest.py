"""Strict offline manifest runner. No cloud or model routes."""
import argparse,json
from autorun import auto

def validate(items):
    if not isinstance(items,list) or not items:
        raise ValueError("Expected nonempty task list")
    for item in items:
        if not isinstance(item,dict) or set(item)!={"kind","prompt"} or item["kind"] not in {"count","normalize","sha256"} or not isinstance(item["prompt"],str):
            raise ValueError("Only deterministic local tasks allowed")
    return items

def main():
    p=argparse.ArgumentParser();p.add_argument("source");p.add_argument("--directory",default=".aig");a=p.parse_args()
    with open(a.source,encoding="utf-8") as f: items=validate(json.load(f))
    result=auto(items,a.directory,3600)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return int(result["status"]!="completed")
if __name__=="__main__": raise SystemExit(main())
