import os

_FRAGMENTS = (
    "$48,750 on Friday, Dec 18: ",
    "$238M of two-day ETF outflows ",
    "after nine weekly losses marks seller exhaustion, ",
    "and covering shorts carry the bounce.",
)

CALL = "".join(_FRAGMENTS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
