# SPDX-License-Identifier: MIT
"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Writes one short recipe (<=800 characters) to /output/entry.txt when that
directory exists, and always prints it to stdout. Paths resolve from this
file, never from the process working directory.
"""

import os
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent

RECIPE = """La Vie Est Belle, inspired-by kitchen blend (makes 50.0 g)
Top: blackcurrant accord 0.5 g, pear accord 1.0 g.
Heart: iris accord 1.5 g, jasmine accord 1.0 g, orange blossom accord 1.0 g.
Base: praline accord 2.0 g, vanilla accord 1.5 g, patchouli oil 0.5 g, tonka bean accord 1.0 g.
Perfumer's alcohol 40.0 g. Total 50.0 g, 20% parfum strength.
1. On a 0.1 g scale, weigh base and heart into a clean glass jar; stir 30 seconds.
2. Add blackcurrant and pear; stir 30 seconds.
3. Pour in the alcohol slowly, stirring 2 minutes until clear.
4. Seal, label, macerate 14 days in a dark cupboard; shake 10 seconds daily for 7 days.
5. Rest 48 hours, then funnel into a 50 ml spray bottle.
Patch test first: spray once on the inner elbow, wait 24 hours, and do not wear it if the skin reacts.
"""


def output_dir() -> Path:
    """Grader output dir from the environment, else /output, else repo-local."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return REPO_DIR / "output"


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(text, end="")


if __name__ == "__main__":
    main()
