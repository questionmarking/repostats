"""Command line entry point."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__, analysis, render
from .git import GitError, read_history


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="repostats", description="Insights for a git repository.")
    p.add_argument("path", nargs="?", default=".", help="path to the repository (default: .)")
    p.add_argument("--since", help='only consider commits after this date, e.g. "6 months ago"')
    p.add_argument("--top", type=int, default=5, help="number of rows per ranking (default: 5)")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        commits = read_history(Path(args.path), args.since)
    except GitError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if not commits:
        print("No commits found.")
        return 0

    print(f"\n{len(commits)} commits\n")
    print("Top authors")
    print(render.bars(analysis.commits_by_author(commits)[: args.top]))
    print("\nMost changed files (lines added + deleted)")
    print(render.bars(analysis.churn_by_file(commits)[: args.top]))
    print("\nActivity by weekday and hour (UTC)")
    print(render.heatmap(analysis.activity_matrix(commits)))
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
