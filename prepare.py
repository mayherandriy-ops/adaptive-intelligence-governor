"""Convert a JSON array of plain task strings into a routed manifest."""
import argparse,json
from policy import classify
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("source");p.add_argument("--model")
    a=p.parse_args()
    with open(a.source,encoding="utf-8") as f: items=json.load(f)
    if not isinstance(items,list) or not all(isinstance(x,str) for x in items): p.error("Expected JSON array of strings")
    print(json.dumps([classify(x,a.model) for x in items],ensure_ascii=False,indent=2))
