"""Terminal rendering helpers (no dependencies)."""
from __future__ import annotations

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
SHADES = " ░▒▓█"


def bars(rows, width: int = 30) -> str:
    if not rows:
        return "  (no data)"
    top = max(value for _, value in rows) or 1
    label_w = max(len(str(label)) for label, _ in rows)
    lines = []
    for label, value in rows:
        filled = round(value / top * width)
        lines.append(f"  {str(label):<{label_w}}  {'█' * filled:<{width}}  {value}")
    return "\n".join(lines)


def heatmap(matrix) -> str:
    peak = max((v for row in matrix for v in row), default=0) or 1
    header = "      " + "".join(f"{h:<2}" if h % 3 == 0 else "  " for h in range(24))
    lines = [header.rstrip()]
    for day, row in zip(DAYS, matrix):
        cells = "".join(SHADES[round(v / peak * (len(SHADES) - 1))] * 2 for v in row)
        lines.append(f"  {day}  {cells}")
    return "\n".join(lines)
