#!/usr/bin/env python3
"""Print the CI shards of the Comparator check as a JSON list, the largest proofs spread evenly.

Usage: scripts/comparator-plan.py [--changed-since <git ref>]

With no arguments every comparator/*.json is in exactly one shard. With --changed-since, only the
configurations whose result the commits since <git ref> can change are: the configuration itself,
its Challenge or Solution module, or any file of this repository those import, directly or not.
A changed file that is in none of the three libraries and not in UNRELATED selects every one.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

MAX_SHARDS = 12
PER_SHARD = 3  # fewer configurations than this per runner is mostly set-up time

LIBRARIES = {"Challenge", "Solution", "LeanResearchProofs"}
# Files Comparator never reads. Anything new is checked in full until it is added here.
UNRELATED = re.compile(
    r"(formalization|sources|third_party|tools)/.*"
    r"|Audit\.lean|README\.md|LICENSE|catalog\.toml|Gemfile(\.lock)?|\.gitignore"
    r"|scripts/(check-lean-sources\.py|validate-formalization\.rb|test_comparator_plan\.py)"
)
# Files that count only through the configurations that reach them. Not every .lean file: a
# lakefile.lean would control the whole build.
TRACED = re.compile(r"(Challenge|Solution|LeanResearchProofs)(/.+)?\.lean|comparator/[^/]+\.json")
# Matches in comments too, which can only select more.
IMPORT = re.compile(r"\bimport\s+(?:all\s+)?([^\s]+)")


def module_path(module: str) -> str:
    return module.replace(".", "/") + ".lean"


def sources(root: pathlib.Path, config: str) -> set[str]:
    """The configuration and every Lean file of this repository that it depends on."""
    data = json.loads((root / config).read_text(encoding="utf-8"))
    found, todo = {config}, [module_path(data["challenge_module"]), module_path(data["solution_module"])]
    while todo:
        path = todo.pop()
        if path in found:
            continue
        found.add(path)  # also when the file is gone, so deleting an imported file selects its users
        if (root / path).is_file():
            modules = IMPORT.findall((root / path).read_text(encoding="utf-8"))
            todo += [module_path(m) for m in modules if m.split(".")[0] in LIBRARIES]
    return found


def affected(root: pathlib.Path, configs: list[str], changed: set[str]) -> list[str]:
    unknown = sorted(p for p in changed if not TRACED.fullmatch(p) and not UNRELATED.fullmatch(p))
    if unknown:
        print("checking everything, because of", *unknown, file=sys.stderr)
        return configs
    return [c for c in configs if sources(root, c) & changed]


def proof_size(root: pathlib.Path, config: str) -> int:
    module = json.loads((root / config).read_text(encoding="utf-8"))["solution_module"]
    return (root / module_path(module.replace("Solution.", "LeanResearchProofs.", 1))).stat().st_size


def plan(root: pathlib.Path, base: str | None) -> list[dict[str, str]]:
    every = sorted(p.relative_to(root).as_posix() for p in (root / "comparator").glob("*.json"))
    if not every:
        raise SystemExit("error: no comparator/*.json")
    chosen = every
    if base is not None:
        diff = subprocess.run(["git", "diff", "--name-only", "--no-renames", "-z", base, "HEAD"],
                              cwd=root, check=True, capture_output=True, encoding="utf-8").stdout
        chosen = affected(root, every, set(diff.split("\0")) - {""})
    print(f"{len(chosen)} of {len(every)} configurations", *chosen, sep="\n  ", file=sys.stderr)
    chosen = sorted(chosen, key=lambda c: (-proof_size(root, c), c))
    of = min(MAX_SHARDS, -(-len(chosen) // PER_SHARD))
    return [{"name": f"{i + 1} of {of}", "configs": " ".join(chosen[i::of])} for i in range(of)]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--changed-since", metavar="REF")
    print(json.dumps(plan(pathlib.Path(__file__).resolve().parents[1], ap.parse_args().changed_since)))
