"""One Line: Your Wi-Fi Router Finally Confesses - entry program.

Writes one short funny line, one line, a Wi-Fi router confessing why it dies at the worst moment every night, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
The line was picked from a 24-candidate pool across six premise
clusters, prescreened with a local selector and a dual-judge
tournament; five finalists are committed as successive revisions,
champion last. This revision: 5, 40gb at 21:03.
"""

import os

LINE = 'At 21:03 you started a 40GB download and a film; I picked which one of us was going to finish.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
