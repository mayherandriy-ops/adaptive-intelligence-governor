"""Opt-in cloud adapters. Only explicitly free OpenRouter models are callable.
Other providers require account-specific billing enforcement before activation."""
import os,json,urllib.request,urllib.error
def request(provider,model,prompt,public=False,enabled=False,transport=None):
    if not enabled or not public: raise PermissionError("External processing not authorized")
    if provider!="openrouter" or not model.endswith(":free"):
        raise PermissionError("Zero-cost route not established")
    key=os.environ.get("OPENROUTER_API_KEY")
    if not key: raise PermissionError("Missing API key")
    body={"model":model,"messages":[{"role":"user","content":prompt}],"max_tokens":1024,"provider":{"allow_fallbacks":False,"max_price":{"prompt":0,"completion":0}}}
    req=urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",data=json.dumps(body).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
    try:
        if transport is None:
            with urllib.request.urlopen(req,timeout=60) as res: data=json.load(res)
        else: data=transport(req)
        answer=data["choices"][0]["message"]["content"]
        if not isinstance(answer,str) or not answer.strip(): raise ValueError()
        return {"response":answer,"provider":provider,"model":model,"usage":data.get("usage",{}),"quality_verified":False}
    except Exception:
        raise RuntimeError("Provider request failed; no paid fallback") from None
