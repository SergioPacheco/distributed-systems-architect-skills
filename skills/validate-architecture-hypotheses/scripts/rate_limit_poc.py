#!/usr/bin/env python3
"""Deterministic single-process algorithm experiment; no throughput/provider claims."""
import argparse
from collections import deque
import json
from pathlib import Path
import sys


def simulate(timestamps_ms, limit=5):
    if type(limit) is not int or limit <= 0:
        raise ValueError('limit must be a positive integer')
    times=list(timestamps_ms)
    if any(type(t) is not int or t < 0 for t in times) or times != sorted(times):
        raise ValueError('timestamps must be sorted nonnegative integer milliseconds')
    fixed=[];sliding=[];token=[];window=None;count=0;recent=deque()
    balance=limit*1000;previous=0
    for t in times:
        current=t//1000
        if current != window:window=current;count=0
        allowed=count<limit;fixed.append(allowed)
        if allowed:count+=1
        while recent and recent[0] <= t-1000:recent.popleft()
        allowed=len(recent)<limit;sliding.append(allowed)
        if allowed:recent.append(t)
        balance=min(limit*1000,balance+(t-previous)*limit);previous=t
        allowed=balance>=1000;token.append(allowed)
        if allowed:balance-=1000
    return {'fixed-window':fixed,'sliding-log':sliding,'token-bucket':token}


def run():
    workloads={'boundary-burst':[999]*5+[1000]*5,
               'evenly-spaced':[i*200 for i in range(10)],
               'instant-burst':[0]*10,
               'burst-and-refill':[0]*5+[200,400,600,800]}
    results={}
    for name,times in workloads.items():
        admission=simulate(times)
        results[name]={'timestamps_ms':times,'algorithms':{
            key:{'admitted':sum(flags),'rejected':len(flags)-sum(flags),'admission':flags}
            for key,flags in admission.items()}}
    return {'scope':'Synthetic timestamp simulation, single process, no network or throughput measurement.',
            'configuration':{'limit':5,'window_ms':1000,'token_capacity':5,'token_refill_per_second':5},
            'predefined_question':'Does each algorithm admit more than five requests in the supplied 1 ms boundary burst?',
            'criterion_scope':'Illustrative strict rolling-window policy, not an accepted production requirement. Token bucket intentionally supports a different burst envelope.',
            'results':results,'decision':'No universal winner; choose an admission policy before choosing an algorithm.',
            'limitations':['No distributed atomicity, clock skew, restart or storage-failure test.',
                           'Admission is not downstream completion; no application capacity is established.',
                           'No team operability or deployment evidence.']}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',required=True,type=Path)
    args=parser.parse_args(argv)
    try:
        result=run()
        with args.output.open('x',encoding='utf-8') as file:json.dump(result,file,indent=2);file.write('\n')
        print('Recorded local algorithm observations only: '+str(args.output));return 0
    except (OSError,ValueError) as exc:print(str(exc),file=sys.stderr);return 1

if __name__=='__main__':raise SystemExit(main())
