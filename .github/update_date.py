from datetime import datetime, timedelta, timezone
from pathlib import Path
import re


def update_date(svg, day):
    fields = {
        "date": f"{day.year}年{day.month}月{day.day}日",
        "weekday": "周" + "一二三四五六日"[day.weekday()],
    }
    for key, value in fields.items():
        svg, count = re.subn(rf'(<text id="{key}"[^>]*>)[^<]*', rf'\g<1>{value}', svg)
        if count != 1:
            raise ValueError(f"Expected one {key} field")
    return svg


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "assets/daily-note.svg"
    today = datetime.now(timezone(timedelta(hours=8))).date()
    original = path.read_text(encoding="utf-8")
    updated = update_date(original, today)
    if updated != original:
        path.write_text(updated, encoding="utf-8")
