"""Ship the regretted one-liner: validate at the root, emit to the output dir."""
import json
import os
import pathlib
import sys

GATE_MAX = 140
HERE = pathlib.Path(__file__).resolve().parent
MARK = "fourwords-regret-12091820"


def main() -> int:
    raw = (HERE / "entry.txt").read_bytes()
    text = raw.decode("utf-8").strip()
    if not text:
        sys.exit("no speech line found in entry.txt")
    if text.count("\n"):
        sys.exit("keep the spoken line to a single row")
    if len(text) > GATE_MAX:
        sys.exit("spoken line is %d chars, gate allows %d" % (len(text), GATE_MAX))
    if '"' not in text and "'" not in text:
        sys.exit("direct speech should stay quoted")

    landing = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    )
    landing.mkdir(parents=True, exist_ok=True)
    out_path = landing / "entry.txt"
    out_path.write_bytes(text.encode("utf-8") + b"\n")
    verify = out_path.read_bytes().decode("utf-8").strip()
    if verify != text:
        sys.exit("output copy does not match the source line")

    print(json.dumps({
        "mark": MARK,
        "chars": len(text),
        "gate_max": GATE_MAX,
        "quoted": True,
        "output": str(out_path),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
