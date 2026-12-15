# Unattended local mode
Run python autorun.py tasks.json --directory .aig --budget 3600.
It advances one durable checkpoint at a time until completion, error, pause, stop or elapsed budget. Write PAUSE or STOP to .aig/control.txt to stop at the next checkpoint. Write AUTO and restart the same command to resume. Read .aig/status.json for actual execution status. The budget is checked between tasks, not during an in-flight model call. Run only one process per directory. Keep the directory private: it contains model outputs. This is a local process, not a native ChatGPT chat controller.
