import subprocess

from repostats.cli import main


def test_cli_on_fresh_repo(tmp_path, capsys):
    run = lambda *a: subprocess.run(a, cwd=tmp_path, check=True, capture_output=True)
    run("git", "init", "-q")
    run("git", "config", "user.email", "dev@example.com")
    run("git", "config", "user.name", "Dev")
    (tmp_path / "a.txt").write_text("hello\n")
    run("git", "add", ".")
    run("git", "commit", "-q", "-m", "init")

    assert main([str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "1 commits" in out and "Dev" in out


def test_cli_outside_repo(tmp_path, capsys):
    assert main([str(tmp_path)]) == 1
    assert "error" in capsys.readouterr().err
