#!/usr/bin/env python3
"""Run the portable architecture-hypothesis algorithm fixture."""
from pathlib import Path
import runpy
if __name__=='__main__':
    runpy.run_path(str(Path(__file__).resolve().parents[1]/'skills/validate-architecture-hypotheses/scripts/rate_limit_poc.py'),run_name='__main__')
