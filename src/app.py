# src/app.py
import subprocess, sys

def run(arg: str):
    # DANGEROUS PATTERN: shell=True + user-controlled data
    subprocess.run(f"echo {arg}", shell=True, check=False)

run(sys.argv[1] if len(sys.argv) > 1 else "hello")
