"""Analyze paired first-audio and complete-body timestamps (milliseconds)."""
import argparse
import csv
import json
import math
import statistics
import sys

def describe(values):
    values=sorted(values)
    return {"mean_ms":round(statistics.mean(values),3),"p50_ms":round(statistics.median(values),3),
            "p95_nearest_rank_ms":values[math.ceil(.95*len(values))-1]}

def analyze(rows):
    first=[]; complete=[]; seen=set()
    for row in rows:
        name=row["scenario"]
        if not name.strip() or name in seen: raise ValueError("scenario IDs must be unique and nonempty")
        seen.add(name)
        a=float(row["first_audio_ms"]); b=float(row["complete_body_ms"])
        if not all(map(math.isfinite,(a,b))) or a<0 or b<=0 or a>b: raise ValueError(f"invalid timestamps for {name}")
        first.append(a); complete.append(b)
    if not first: raise ValueError("no samples")
    savings=[b-a for a,b in zip(first,complete)]
    return {"sample_count":len(first),"first_audio":describe(first),"complete_body":describe(complete),
            "paired_savings":describe(savings),"reduction_ratio_of_means_pct":round(100*(1-statistics.mean(first)/statistics.mean(complete)),3),
            "earlier_first_audio_count":sum(s>0 for s in savings),
            "note":"Audio-data readiness only; not physical playback, booking success, or full conversational latency."}

def demo():
    return [{"scenario":"synthetic-1","first_audio_ms":100,"complete_body_ms":400},
            {"scenario":"synthetic-2","first_audio_ms":250,"complete_body_ms":500}]

def self_test():
    r=analyze(demo())
    assert r["sample_count"]==2 and r["reduction_ratio_of_means_pct"]==61.111
    assert r["first_audio"]["p95_nearest_rank_ms"]==250
    for bad in [[],[{"scenario":"x","first_audio_ms":2,"complete_body_ms":1}],[{"scenario":"x","first_audio_ms":"nan","complete_body_ms":10}],demo()+[demo()[0]]]:
        try: analyze(bad)
        except ValueError: continue
        raise AssertionError("invalid input accepted")
    print("6 checks passed (synthetic samples)")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv",nargs="?")
    p.add_argument("--demo",action="store_true")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test: self_test();return 0
    if not a.csv and not a.demo: p.error("provide CSV or --demo")
    try:
        if a.demo: rows=demo()
        else:
            with open(a.csv,newline="",encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
        print(json.dumps(analyze(rows),indent=2))
    except (OSError,ValueError,TypeError,KeyError) as e: print(f"Invalid input: {e}",file=sys.stderr);return 2
    return 0
if __name__=="__main__":sys.exit(main())
