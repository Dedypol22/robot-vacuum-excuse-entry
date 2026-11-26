"""The Robot Vacuum's Funniest Excuse -- entry for
u-eager-stork-81-9647-the-robot-vacuum-s-funniest-9822fbd2.

Winning line (51 characters, limit 120):
    That's the mop's jurisdiction. I don't do wet work.

Why it wins (judge brief: pairwise, funniest excuse for a missed spot):
1. One concrete, imaginable scene: two appliances as rival departments,
   the vacuum citing turf rules to dodge a wet patch -- no setup needed.
2. Fast laugh: the punch lands inside the line itself ("I don't do wet
   work"), and it works on two levels at once -- literally true (a vacuum
   cannot mop) and a deadpan mob-movie double meaning.
3. Fresh angle: the live field of 384 entries is saturated with dust-bunny
   unions / picket lines, load-bearing dust, rent-paying crumbs, restraining
   orders, cat-as-management, cliff-sensor scares, and "circled it three
   times". No entry in the field mentions the mop at all.
4. Tight wording: 51 characters, every word earns its place; the
   bureaucratic "jurisdiction" does all the character work.
5. Flat understatement tone: a worker refusing a task on a technicality,
   exactly the voice rank-1 one-liner lessons say wins over clever twists.

Candidate score table (criteria 1-5, 1-5 each):
| Candidate | C1 | C2 | C3 | C4 | C5 | Total |
| Mop's jurisdiction, no wet work | 5 | 5 | 5 | 5 | 4 | 24 |
| Rug's birthmark, don't remove birthmarks | 5 | 4 | 5 | 4 | 5 | 23 |
| Dust under warranty, can't touch it | 3 | 4 | 5 | 5 | 5 | 22 |
| Clocked out at 6, dust after 6 is overtime | 4 | 4 | 4 | 4 | 5 | 21 |
| Don't eat crumbs that small, have standards | 3 | 4 | 5 | 5 | 4 | 21 |
| App told me to avoid that rug, blame the app | 4 | 3 | 4 | 4 | 4 | 19 |
| Tasted the crumb, stale, respect for the chef | 4 | 4 | 4 | 3 | 4 | 19 |
| Left it for the night shift, no night shift | 3 | 4 | 3 | 5 | 4 | 19 |

Winner revised once before being written here: the first draft read
"That spot is the mop's job, not mine." -- flat but no joke. Reframing it
as a bureaucratic turf claim ("jurisdiction") plus the "wet work" double
meaning turned a shrug into a punchline.
"""

import os
import sys

LINE = "That's the mop's jurisdiction. I don't do wet work."


def main():
    if not LINE or "\n" in LINE or "\r" in LINE:
        print("error: line is empty or contains a newline", file=sys.stderr)
        return 1
    if len(LINE.encode("utf-8")) > 120:
        print(
            "error: line is %d bytes, over the 120 limit"
            % len(LINE.encode("utf-8")),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE + "\n":
            print("error: entry.txt does not match the line", file=sys.stderr)
            return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
