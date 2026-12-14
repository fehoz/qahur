"""qahur: compact text utility for entropy est (python)"""
import sys

def run(args: list[str]) -> int:
    print("qahur: entropy-est ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
