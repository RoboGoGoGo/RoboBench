# Leaderboard directory

`leaderboards.json` is the authoritative machine-readable directory used by [RoboGoGoGo](https://robogogogo.com/resource/robobench/leaderboards/). It is MIT licensed under the repository LICENSE; linked sites and their results retain their own terms.

Each record identifies a publisher, capability, evaluation setting, original board or results reference, protocol source, metrics and comparison constraints. `kind: reference` is reserved for paper comparisons, protocol documentation and historical results. Do not present those as active submission leaderboards. Never merge scores across incompatible benchmarks.

## Updating

1. Read the original source and protocol, confirm the exact public destination, and distinguish simulation from physical evaluation.
2. Update the record and `reviewedAt` only after reviewing the directory. The review date is not a live score refresh.
3. Run `python3 scripts/check_leaderboards.py` locally. Check changed links separately; validation is offline.
4. Commit and push RoboBench before importing the published commit into the webapp with `npm run leaderboards:sync -- <40-character-commit>`.

The website keeps an exact, checksummed snapshot pinned to a published commit. Editing webapp snapshot bytes directly is not the curation workflow. Additional records can be proposed through ordinary pull requests without running a website build.
