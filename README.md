# Adaptive Intelligence Governor
Local experimental execution engine, not a ChatGPT plugin. Requires Python 3.10+ and a running Ollama instance with an installed model. No paid API.
Run a single prompt: python aig.py --model MODEL "prompt"
Batch manifest: [{"model":"MODEL","prompt":"task one"},{"model":"MODEL","prompt":"task two"}]
Run: python batch.py tasks.json
Pause after two new tasks: python batch.py tasks.json --limit 2
Resume: repeat the same command without --limit. Completed steps are reused from SQLite. Run one process per job database; concurrent execution is not supported.
Tests: python -m unittest discover -s tests -p 'test_*.py' and node --test tests/dashboard.test.cjs.
Limitations: response presence is checked, factual quality is not. No native ChatGPT quota control, automatic model selection, or live ChatGPT integration. The HTML dashboard is a separate text-analysis prototype.
