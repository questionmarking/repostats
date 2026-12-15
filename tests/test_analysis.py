from repostats.analysis import activity_matrix, churn_by_file, commits_by_author
from repostats.git import parse_log

SAMPLE = (
    "@@@aaa\x1fAlice\x1f1700000000\n"
    "10\t2\tsrc/app.py\n"
    "1\t0\tREADME.md\n"
    "\n"
    "@@@bbb\x1fBob\x1f1700003600\n"
    "-\t-\tlogo.png\n"
    "5\t5\tsrc/app.py\n"
    "\n"
    "@@@ccc\x1fAlice\x1f1700007200\n"
    "3\t1\tsrc/app.py\n"
)


def test_parse_log_reads_commits_and_files():
    commits = parse_log(SAMPLE)
    assert [c.author for c in commits] == ["Alice", "Bob", "Alice"]
    assert commits[1].files[0] == ("logo.png", 0, 0)  # binary file


def test_commits_by_author():
    assert commits_by_author(parse_log(SAMPLE))[0] == ("Alice", 2)


def test_churn_by_file():
    assert churn_by_file(parse_log(SAMPLE))[0] == ("src/app.py", 26)


def test_activity_matrix_totals():
    matrix = activity_matrix(parse_log(SAMPLE))
    assert sum(sum(row) for row in matrix) == 3
