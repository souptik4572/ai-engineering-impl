#!/usr/bin/env python3
"""
A basic terminal calendar app.

Examples:
    python calendar_app.py                        # show the current month
    python calendar_app.py show -m 3 -y 2025      # show March 2025
    python calendar_app.py year 2025              # show the whole year
    python calendar_app.py add 2025-03-14 "Pi day party"
    python calendar_app.py events 2025-03-14      # list events on one day
    python calendar_app.py events 2025-03         # list events in a month
    python calendar_app.py remove 2025-03-14 1    # remove event #1 on that day

Events are saved to ~/.terminal_calendar.json.
Days with events are marked with a '*' in the month view.
"""

import argparse
import calendar
import json
import sys
from datetime import date, datetime
from pathlib import Path

DATA_FILE = Path.home() / ".terminal_calendar.json"
CELL_WIDTH = 4
GRID_WIDTH = CELL_WIDTH * 7
WEEKDAY_NAMES = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]


# ---------- storage helpers ----------

def load_events():
    """Return a dict mapping 'YYYY-MM-DD' -> list of event strings."""
    if not DATA_FILE.exists():
        return {}
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print(f"Warning: could not read {DATA_FILE}; starting with no events.",
              file=sys.stderr)
        return {}


def save_events(events):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(events, f, indent=2, sort_keys=True)


def parse_date(text):
    """Parse a YYYY-MM-DD string, raising ValueError if invalid."""
    return datetime.strptime(text, "%Y-%m-%d").date()


def date_key(d):
    return d.strftime("%Y-%m-%d")


# ---------- rendering ----------

def render_month_lines(year, month, events):
    """Return the lines of a month calendar as a list of strings."""
    title = f"{calendar.month_name[month]} {year}"
    lines = [title.center(GRID_WIDTH).rstrip(),
             "".join(f" {name} " for name in WEEKDAY_NAMES).rstrip()]

    today = date.today()
    for week in calendar.Calendar(firstweekday=0).monthdayscalendar(year, month):
        cells = []
        for day in week:
            if day == 0:
                cells.append(" " * CELL_WIDTH)
                continue
            has_event = bool(events.get(f"{year:04d}-{month:02d}-{day:02d}"))
            mark = "*" if has_event else " "
            text = f"{day:>2}{mark}"
            # Highlight today by wrapping the day number in brackets.
            if date(year, month, day) == today:
                text = f"[{day:>2}]" if not has_event else f"[{day:>2}*"
                text = text[:3] + (text[3:] or " ")
            cells.append(f" {text} "[:CELL_WIDTH].ljust(CELL_WIDTH))
        lines.append("".join(cells).rstrip())
    return lines


def render_month(year, month, events):
    return "\n".join(render_month_lines(year, month, events))


def render_year(year, events):
    """Render 12 months in a 3-column grid."""
    blocks = [render_month_lines(year, m, events) for m in range(1, 13)]
    block_height = max(len(b) for b in blocks)
    for b in blocks:
        b.extend([" " * GRID_WIDTH] * (block_height - len(b)))
        for i, line in enumerate(b):
            b[i] = line.ljust(GRID_WIDTH)

    out = [f"{'Calendar for ' + str(year):^{3 * GRID_WIDTH + 4}}".rstrip(), ""]
    for row in range(0, 12, 3):
        group = blocks[row:row + 3]
        for line_idx in range(block_height):
            out.append("  ".join(b[line_idx] for b in group).rstrip())
        out.append("")
    return "\n".join(out)


# ---------- commands ----------

def cmd_show(args, events, today):
    year = args.year or today.year
    month = args.month or today.month
    if not 1 <= month <= 12:
        raise ValueError("month must be between 1 and 12")
    print(render_month(year, month, events))


def cmd_year(args, events, today):
    print(render_year(args.year, events))


def cmd_add(args, events, today):
    d = parse_date(args.date)
    key = date_key(d)
    events.setdefault(key, []).append(args.text)
    save_events(events)
    print(f"Added event on {key}: {args.text}")


def cmd_events(args, events, today):
    query = args.when
    if len(query) == 7:  # YYYY-MM
        datetime.strptime(query, "%Y-%m")  # validate
        keys = sorted(k for k in events if k.startswith(query))
    else:
        parse_date(query)  # validate
        keys = [query] if query in events else []

    if not keys:
        print("No events found.")
        return
    for key in keys:
        for i, text in enumerate(events[key], start=1):
            print(f"{key}  #{i}  {text}")


def cmd_remove(args, events, today):
    key = date_key(parse_date(args.date))
    items = events.get(key, [])
    if not items:
        print(f"No events on {key}.")
        return
    if not 1 <= args.index <= len(items):
        raise ValueError(f"event number must be between 1 and {len(items)}")
    removed = items.pop(args.index - 1)
    if not items:
        del events[key]
    save_events(events)
    print(f"Removed from {key}: {removed}")


# ---------- CLI setup ----------

def build_parser():
    parser = argparse.ArgumentParser(
        prog="calendar_app",
        description="A basic terminal calendar app.",
    )
    sub = parser.add_subparsers(dest="command", metavar="COMMAND")

    p_show = sub.add_parser("show", help="show a month (default: current month)")
    p_show.add_argument("-m", "--month", type=int, help="month number (1-12)")
    p_show.add_argument("-y", "--year", type=int, help="year, e.g. 2025")
    p_show.set_defaults(func=cmd_show)

    p_year = sub.add_parser("year", help="show a full year")
    p_year.add_argument("year", type=int, help="year, e.g. 2025")
    p_year.set_defaults(func=cmd_year)

    p_add = sub.add_parser("add", help="add an event")
    p_add.add_argument("date", help="date in YYYY-MM-DD format")
    p_add.add_argument("text", help="event description")
    p_add.set_defaults(func=cmd_add)

    p_events = sub.add_parser("events", help="list events for a day or month")
    p_events.add_argument("when", help="YYYY-MM-DD or YYYY-MM")
    p_events.set_defaults(func=cmd_events)

    p_remove = sub.add_parser("remove", help="remove an event from a day")
    p_remove.add_argument("date", help="date in YYYY-MM-DD format")
    p_remove.add_argument("index", type=int, help="event number (see 'events')")
    p_remove.set_defaults(func=cmd_remove)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    # No subcommand given: behave like "show" for the current month.
    if args.command is None:
        args.func = cmd_show
        args.month = None
        args.year = None

    events = load_events()
    try:
        args.func(args, events, date.today())
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
