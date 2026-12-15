"""Read and parse the history of a git repository."""
from __future__ import annotations

import subprocess
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

MARK = "@@@"
SEP = "\x1f"


class GitError(RuntimeError):
    """Raised when git cannot provide the history."""


@dataclass
class Commit:
    sha: str
    author: str
    date: datetime
    files: list = field(default_factory=list)  # (path, added, deleted)


def parse_log(text: str) -> list:
    """Parse the output of `git log --numstat` with our custom format."""
    commits = []
    current: Optional[Commit] = None
    for line in text.splitlines():
        if line.startswith(MARK):
            sha, author, ts = line[len(MARK):].split(SEP)
            current = Commit(sha, author, datetime.fromtimestamp(int(ts), tz=timezone.utc))
            commits.append(current)
        elif line.strip() and current is not None:
            parts = line.split("\t")
            if len(parts) == 3:
                added, deleted, path = parts
                current.files.append(
                    (path, int(added) if added.isdigit() else 0, int(deleted) if deleted.isdigit() else 0)
                )
    return commits


def read_history(repo: Path, since: Optional[str] = None) -> list:
    cmd = [
        "git", "-C", str(repo), "log",
        f"--pretty=format:{MARK}%H{SEP}%an{SEP}%at",
        "--numstat",
    ]
    if since:
        cmd.append(f"--since={since}")
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    except FileNotFoundError as exc:
        raise GitError("git is not installed or not in PATH") from exc
    except subprocess.CalledProcessError as exc:
        raise GitError(exc.stderr.strip() or "not a git repository") from exc
    return parse_log(result.stdout)
