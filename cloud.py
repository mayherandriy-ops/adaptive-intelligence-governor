"""Explicit standalone cloud invocation; never enabled by default."""
import argparse,json
from gateway import request
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--model",required=True);p.add_argument("--public-data",action="store_true");p.add_argument("--enable-cloud",action="store_true");p.add_argument("prompt")
    a=p.parse_args()
    print(json.dumps(request("openrouter",a.model,a.prompt,a.public_data,a.enable_cloud),ensure_ascii=False))
