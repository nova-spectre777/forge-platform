from __future__ import annotations
import argparse, json
from .scanner import scan_repository
from .planner import Planner

def main(argv=None):
    p=argparse.ArgumentParser(prog="forge-plan")
    sub=p.add_subparsers(dest="cmd", required=True)
    scan=sub.add_parser("scan"); scan.add_argument("path")
    plan=sub.add_parser("plan"); plan.add_argument("path"); plan.add_argument("--goal", required=True)
    demo=sub.add_parser("demo"); demo.add_argument("path", nargs="?", default=".")
    args=p.parse_args(argv)
    manifest=scan_repository(args.path)
    if args.cmd=="scan": print(json.dumps(manifest.__dict__ if hasattr(manifest,'__dict__') else {k:getattr(manifest,k) for k in manifest.__slots__}, indent=2)); return 0
    goal=args.goal if args.cmd=="plan" else "Modernize this repository safely with stronger typing, CI, containers and preserved behavior"
    result=Planner().build(manifest, goal)
    print(json.dumps(result.as_dict(), indent=2))
    return 0
if __name__=="__main__": raise SystemExit(main())
