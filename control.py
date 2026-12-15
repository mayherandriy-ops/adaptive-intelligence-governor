"""Local control interface for AutoRunner."""
import argparse,json,os
from pathlib import Path
def control(directory,command):
    d=Path(directory); d.mkdir(parents=True,exist_ok=True)
    if command=="STATUS":
        p=d/"status.json"
        return json.loads(p.read_text()) if p.exists() else {"status":"not_started"}
    if command not in ("AUTO","PAUSE","STOP","RESUME"): raise ValueError("Invalid command")
    tmp=d/"control.tmp"; tmp.write_text("AUTO" if command=="RESUME" else command)
    os.replace(tmp,d/"control.txt")
    return {"requested":command,"acknowledged":False}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("command",choices=["AUTO","PAUSE","STOP","RESUME","STATUS"]);p.add_argument("--directory",default=".aig")
    a=p.parse_args();print(json.dumps(control(a.directory,a.command)))
