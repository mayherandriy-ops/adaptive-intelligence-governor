"""Inspect provider configuration without exposing secrets or making requests."""
import os,json
def status():
    return [{"provider":p,"key_present":bool(os.environ.get(k)),"adapter_available":p=="openrouter","live_verified":False} for p,k in [("openrouter","OPENROUTER_API_KEY"),("gemini","GEMINI_API_KEY"),("groq","GROQ_API_KEY"),("deepseek","DEEPSEEK_API_KEY")]]
if __name__=="__main__": print(json.dumps(status(),indent=2))
