"""One Line: Your Wi-Fi Router Finally Confesses - entry program.

Writes one short funny line, one line, a Wi-Fi router confessing why it dies at the worst moment every night, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
The line was picked from a 24-candidate pool across six premise
clusters, prescreened with a local selector and a dual-judge
tournament; five finalists are committed as successive revisions,
champion last. This revision: 4, neighbour seasons.
"""

import os

LINE = 'Your neighbour has streamed 3 seasons off me since March; I die nightly so at least one of you goes to bed.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
