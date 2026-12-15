# Unified CLI
Python 3.10+, no external Python packages.
- python cli.py doctor — check local Ollama and installed models.
- Create tasks.json containing ["count words: one two","sha256: abc"].
- python cli.py run tasks.json — run all tasks automatically.
- python cli.py status — last persisted state.
- python cli.py report — persisted step counts and reported model evaluation tokens (not ChatGPT usage).
- python cli.py pause — request pause at checkpoint.
- python cli.py resume — clear pause; restart run command if process exited.
- python cli.py stop — request stop.
Use --model MODEL after run for generative tasks. Use --directory before subcommand for separate jobs. Keep only one writer per directory. No native ChatGPT integration. No model download or installation is performed.
