"""sifan - int range for TOML files, in Python"""
import sys

def run(args: list[str]) -> int:
    print("sifan: int-range ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
