"""Conservative automatic routing for explicitly recognizable operations."""
def classify(prompt,model=None):
    prefixes={"count words:":"count","normalize whitespace:":"normalize","sha256:":"sha256","порахуй слова:":"count","нормалізуй пробіли:":"normalize"}
    for prefix,kind in prefixes.items():
        if prompt.casefold().startswith(prefix):
            return {"kind":kind,"prompt":prompt[len(prefix):].strip()}
    if not model: raise ValueError("A local model must be configured for generative tasks")
    return {"kind":"generate","prompt":prompt,"model":model}
