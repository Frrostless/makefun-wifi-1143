"""Wi-Fi router confession entry program.

Writes one line, a Wi-Fi router confessing why it dies at the
worst moment every night, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it. Picked from a 24-candidate pool
across six premise clusters, prescreened by a local selector and
a dual-judge tournament. Five finalists are committed as
successive revisions, champion last. This revision: 3, count.
"""

import os

LINE = "I kept count: 212 nights you cursed me, 0 nights you updated my firmware; this is my performance review."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
