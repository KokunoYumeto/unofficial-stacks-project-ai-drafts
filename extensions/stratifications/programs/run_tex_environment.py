#!/usr/bin/env python3
"""Run a command with the locally bootstrapped TeX environment.

Unlike the pdfLaTeX engine wrapper, this applies the environment to Makefile
children as well, including its literal bibtex invocation. Example:
  python3 programs/run_tex_environment.py /abs/scratch/runtime -- make ...
"""
import argparse,json,os,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('runtime',type=Path)
p.add_argument('command',nargs=argparse.REMAINDER);a=p.parse_args()
command=a.command[1:] if a.command and a.command[0]=='--' else a.command
if not command:p.error('a command is required after --')
environment=json.loads((a.runtime/'bootstrap-receipt.json').read_text())['environment']
raise SystemExit(subprocess.run(command,env=os.environ|environment).returncode)
