#!/usr/bin/env python3
"""Assemble all fictional artifact examples into a fresh output directory."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', required=True, type=Path)
    args = parser.parse_args()
    workflows = json.loads((ROOT / 'catalog/artifact-workflows.json').read_text())['workflows']
    with tempfile.TemporaryDirectory() as temp:
        inputs = Path(temp)
        for item in workflows:
            shutil.copyfile(ROOT / 'skills' / item['skill'] / 'assets/example.json', inputs / (item['skill'] + '.json'))
        return subprocess.run([sys.executable, str(ROOT / 'scripts/build_architecture_case.py'),
                               '--input-dir', str(inputs), '--output-dir', str(args.output_dir), '--require-all']).returncode

if __name__ == '__main__':
    raise SystemExit(main())
