"""Pure functions computing statistics from a list of commits."""
from __future__ import annotations

from collections import Counter


def commits_by_author(commits) -> list:
    return Counter(c.author for c in commits).most_common()


def activity_matrix(commits) -> list:
    """7 rows (Monday..Sunday) x 24 columns (hours, UTC) of commit counts."""
    matrix = [[0] * 24 for _ in range(7)]
    for c in commits:
        matrix[c.date.weekday()][c.date.hour] += 1
    return matrix


def churn_by_file(commits) -> list:
    """Files ranked by number of lines added + deleted."""
    churn = Counter()
    for c in commits:
        for path, added, deleted in c.files:
            churn[path] += added + deleted
    return churn.most_common()
