import argparse, csv, json
from dataclasses import asdict
from pathlib import Path
from .scanner import parse_targets, scan

def main(argv=None):
    parser = argparse.ArgumentParser(description="Authorized TCP inventory scanner")
    parser.add_argument("target", help="Single IP address or CIDR (max 256 addresses)")
    parser.add_argument("--ports", default="22,80,443", help="Comma-separated TCP ports")
    parser.add_argument("--timeout", type=float, default=0.5)
    parser.add_argument("--workers", type=int, default=16)
    parser.add_argument("--json")
    parser.add_argument("--csv")
    args = parser.parse_args(argv)
    try:
        targets = parse_targets(args.target)
        ports = sorted(set(int(p.strip()) for p in args.ports.split(",")))
        if not ports or any(p < 1 or p > 65535 for p in ports):
            raise ValueError("ports must be between 1 and 65535")
        results = [asdict(r) for r in scan(targets, ports, args.timeout, args.workers)]
    except ValueError as exc:
        parser.error(str(exc))
    for row in results:
        print(f"{row['host']:>39}  {row['port']:>5}  {row['state']:<18} {row['service']}")
    if args.json:
        Path(args.json).write_text(json.dumps(results, indent=2), encoding="utf-8")
    if args.csv:
        with Path(args.csv).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["host", "port", "state", "service"])
            writer.writeheader(); writer.writerows(results)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
