"""Unified AIG command line."""
import argparse,json
from autorun import auto
from control import control
from telemetry import report
from policy import classify
from doctor import check
def main():
    p=argparse.ArgumentParser();p.add_argument("--directory",default=".aig")
    s=p.add_subparsers(dest="command",required=True)
    a=s.add_parser("run");a.add_argument("source");a.add_argument("--model");a.add_argument("--budget",type=int,default=3600)
    for name in ("pause","resume","stop","status","report","doctor"): s.add_parser(name)
    args=p.parse_args()
    if args.command=="run":
        with open(args.source,encoding="utf-8") as f: tasks=json.load(f)
        if not isinstance(tasks,list) or not all(isinstance(x,str) for x in tasks): p.error("Expected array of strings")
        result=auto([classify(x,args.model) for x in tasks],args.directory,args.budget)
    elif args.command=="report": result=report(args.directory)
    elif args.command=="doctor": result=check()
    else: result=control(args.directory,args.command.upper())
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return int(args.command=="run" and result["status"]!="completed")
if __name__=="__main__": raise SystemExit(main())
