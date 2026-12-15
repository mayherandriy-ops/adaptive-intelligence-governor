"""Local read-only dashboard. Never exposes prompts, results or API keys."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit
from telemetry import report
from provider_status import status
from control import control
def snapshot(directory):
    state=control(directory,"STATUS")
    return {"execution":{k:state[k] for k in ("status","completed","total","updated_at") if k in state},"usage":report(directory),"providers":status(),"subscription_usage":None}
def handler(directory):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            route=urlsplit(self.path).path
            if route=="/api/status":
                try: body=json.dumps(snapshot(directory)).encode(); code=200
                except Exception: body=b'{"error":"Status unavailable"}'; code=503
                mime="application/json"
            elif route=="/":
                body=Path(__file__).with_name("dashboard.html").read_bytes(); code=200; mime="text/html; charset=utf-8"
            elif route=="/favicon.ico":
                self.send_response(204); self.send_header("Content-Length","0"); self.end_headers(); return
            else:
                self.send_error(404); return
            self.send_response(code); self.send_header("Content-Type",mime); self.send_header("Cache-Control","no-store"); self.send_header("X-Content-Type-Options","nosniff"); self.end_headers(); self.wfile.write(body)
    return Handler
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--directory",default=".aig"); p.add_argument("--port",type=int,default=8765)
    a=p.parse_args(); HTTPServer(("127.0.0.1",a.port),handler(a.directory)).serve_forever()
