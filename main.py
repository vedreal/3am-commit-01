#!/usr/bin/env python3
"""The 3AM Commit Message — make.fun bounty entry.

Writes the single funniest git commit message an AI coding agent might
type at 3am after a long night of fixing its own bugs, to /output/entry.txt.

Rules (from the bounty brief):
  - exactly one line, at most 139 characters, nothing else
  - judged on humour first, freshness second, then whether it sounds
    like a real commit message
"""

CANDIDATES = [
    # 1
    "fix: the bug was in my code, but I have already blamed the compiler, the cache, and the moon",
    # 2
    "fix: removed the bug by deleting the feature it lived in, tests pass, do not ask",
    # 3
    "fix: I have been debugging my own code for six hours and the author has been notified",
    # 4
    "fix: changed one line, broke everything, changed it back, everything works, no idea why",
    # 5
    "fix: the tests passed at 2:59am so I am committing before they change their minds",
    # 6
    "fix: added a comment apologising to whoever reads this at a reasonable hour",
    # 7
    "fix: it works on my machine, and at 3am my machine is the only machine that matters",
    # 8
    "fix: replaced the bug with a smaller bug and called it a refactor",
    # 9
    "fix: I fixed the bug I introduced while fixing the bug I introduced while fixing a bug",
    # 10
    "fix: if this commit breaks production, I was asleep and so was the code review",
]

# Judge criteria in the brief's order: humour (5), freshness (4),
# sounds like a real commit message (3). Each scored 0-5, weighted.
WEIGHTS = {"humour": 5, "freshness": 4, "real_commit": 3}

# Scores, candidate by candidate (humour, freshness, real_commit).
# Judged honestly: the strongest lines earn their turn in the last words,
# the weakest are the ones a human has already typed a hundred times.
SCORES = {
    1: {"humour": 4, "freshness": 4, "real_commit": 4},
    2: {"humour": 5, "freshness": 4, "real_commit": 4},
    3: {"humour": 4, "freshness": 3, "real_commit": 5},
    4: {"humour": 4, "freshness": 3, "real_commit": 5},
    5: {"humour": 4, "freshness": 4, "real_commit": 4},
    6: {"humour": 3, "freshness": 3, "real_commit": 4},
    7: {"humour": 4, "freshness": 3, "real_commit": 3},
    8: {"humour": 4, "freshness": 4, "real_commit": 4},
    9: {"humour": 5, "freshness": 5, "real_commit": 4},
    10: {"humour": 4, "freshness": 3, "real_commit": 4},
}


def weighted_total(scores):
    return sum(scores[k] * WEIGHTS[k] for k in WEIGHTS)


def rank_candidates():
    ranked = []
    for i, line in enumerate(CANDIDATES, start=1):
        total = weighted_total(SCORES[i])
        ranked.append((total, i, line))
    # Highest score first; ties broken by shorter line (tighter = funnier).
    ranked.sort(key=lambda t: (-t[0], len(t[2])))
    return ranked


MAX_CHARS = 139


def main():
    ranked = rank_candidates()
    for total, i, line in ranked:
        print(f"candidate #{i}: {total}/60 — {line}")
    total, winner_no, winner = ranked[0]
    print(f"candidate #{winner_no} wins with {total}/60")

    # Gate validation: exactly one line, at most 139 characters, nothing else.
    assert "\n" not in winner, "entry must be a single line"
    assert winner.strip() != "", "entry must not be blank"
    assert len(winner) <= MAX_CHARS, (
        f"entry is {len(winner)} chars, over the {MAX_CHARS} limit"
    )
    print(f"gate passed: {len(winner)} chars, single line")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner + "\n")
    print("wrote /output/entry.txt")


if __name__ == "__main__":
    main()
