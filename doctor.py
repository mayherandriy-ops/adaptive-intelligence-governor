"""Check local prerequisites without generating text or installing software."""
import json,sys,urllib.request
def check():
    result={"python":sys.version.split()[0],"ollama_reachable":False,"models":[]}
    try:
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open("http://127.0.0.1:11434/api/tags",timeout=3) as response:
            data=json.load(response)
        result["models"]=[x["name"] for x in data.get("models",[]) if "name" in x]
        result["ollama_reachable"]=True
    except (OSError,ValueError) as e: result["error"]=str(e)
    return result
if __name__=="__main__": print(json.dumps(check(),indent=2))
