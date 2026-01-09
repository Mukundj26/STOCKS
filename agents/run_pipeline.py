"""Simple orchestrator to run the project's agents in sequence.

This script is intentionally simple: it runs each agent as a subprocess
so each agent keeps its own process/state and we capture stdout/stderr
to per-agent log files. It supports retries and a basic timeout per step.

Usage:
    python -m agents.run_pipeline

This is suitable to be invoked from a scheduler (Windows Task Scheduler,
cron, or CI runners like GitHub Actions).
"""
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
LOG_DIR = BASE / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Define the agent module names in the order they should run.
AGENTS = [
    "agents.universe_init",
    "agents.news_fetcher",
    "agents.news_ai_processor",
    "agents.price_data_agent",
    "agents.signal_builder",
    "agents.reasoning_agent",
]

# Per-step configuration
RETRIES = 2
RETRY_DELAY = 10  # seconds
TIMEOUT = 60 * 10  # 10 minutes per agent (can be adjusted)


def now_str():
    return datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")


def run_agent(module_name: str) -> bool:
    """Run a module with `python -m <module_name>` and log outputs.

    Returns True on success (exit code 0), False otherwise.
    """
    log_file = LOG_DIR / f"{module_name.replace('.', '_')}_{now_str()}.log"
    cmd = [sys.executable, "-m", module_name]

    attempt = 0
    while attempt <= RETRIES:
        attempt += 1
        with log_file.open("ab") as fh:
            fh.write(f"\n--- RUN {module_name} attempt={attempt} started {datetime.utcnow()} ---\n".encode())
            start = time.time()
            try:
                proc = subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT, timeout=TIMEOUT)
                rc = proc.returncode
            except subprocess.TimeoutExpired:
                fh.write(f"\nTIMEOUT after {TIMEOUT} seconds\n".encode())
                rc = 1
            elapsed = time.time() - start
            fh.write(f"\n--- EXIT rc={rc} elapsed={elapsed:.1f}s ---\n".encode())

        if rc == 0:
            return True

        if attempt <= RETRIES:
            time.sleep(RETRY_DELAY)

    return False


def main():
    print("Starting pipeline at", datetime.utcnow())

    for agent in AGENTS:
        print(f"Running {agent} ...")
        ok = run_agent(agent)
        if not ok:
            print(f"Agent failed: {agent}. See logs in {LOG_DIR}")
            # choose to stop on failure — safer for dependent pipelines
            sys.exit(1)

    print("Pipeline completed successfully at", datetime.utcnow())


if __name__ == "__main__":
    main()
