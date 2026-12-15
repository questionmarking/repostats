# repostats

[![CI](https://github.com/questionmarking/repostats/actions/workflows/ci.yml/badge.svg)](https://github.com/questionmarking/repostats/actions)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Terminal insights for any git repository: who commits the most, which files change the most, and when the team is active. Zero dependencies, just Python and git.

## Install

```bash
pip install git+https://github.com/questionmarking/repostats.git
```

## Usage

```bash
repostats                       # analyse the current repository
repostats ~/code/my-project     # analyse another one
repostats --since "6 months ago" --top 10
```

Example output:

```
42 commits

Top authors
  Alice  ██████████████████████████████  27
  Bob    ███████████████                 15

Activity by weekday and hour (UTC)
        0    3    6    9    12   15   18   21
  Mon                ▒▒▓▓██▓▓▒▒
  ...
```

## Development

```bash
git clone https://github.com/questionmarking/repostats.git
cd repostats
pip install -e ".[dev]"
pytest
```

## Project layout

| Path | Role |
| --- | --- |
| `src/repostats/git.py` | runs `git log` and parses it |
| `src/repostats/analysis.py` | pure statistics functions |
| `src/repostats/render.py` | bar charts and heatmap for the terminal |
| `src/repostats/cli.py` | argument parsing and entry point |

## Roadmap

- [ ] JSON / CSV export
- [ ] Timezone option for the heatmap
- [ ] Per-author file ownership

## License

MIT
