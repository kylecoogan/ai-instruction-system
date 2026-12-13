"""Print the current US Pacific time (PST or PDT) for agents that have no clock.

Usage: python scripts/pacific_time.py [--iso]
"""

import argparse
from datetime import datetime, timedelta, timezone

PST = timezone(timedelta(hours=-8), "PST")
PDT = timezone(timedelta(hours=-7), "PDT")


def _nth_sunday(year: int, month: int, n: int) -> datetime:
    first = datetime(year, month, 1)
    first_sunday = first + timedelta(days=(6 - first.weekday()) % 7)
    return first_sunday + timedelta(weeks=n - 1)


def pacific(now_utc: datetime) -> datetime:
    """Convert an aware UTC time to Pacific time, using the US daylight-saving rule.

    The rule is computed here because Windows Python has no tz database unless
    the optional tzdata package is installed.
    """
    year = now_utc.year
    # Daylight time starts at 02:00 PST (10:00 UTC) on the second Sunday of March
    # and ends at 02:00 PDT (09:00 UTC) on the first Sunday of November.
    dst_start = _nth_sunday(year, 3, 2).replace(hour=10, tzinfo=timezone.utc)
    dst_end = _nth_sunday(year, 11, 1).replace(hour=9, tzinfo=timezone.utc)
    zone = PDT if dst_start <= now_utc < dst_end else PST
    return now_utc.astimezone(zone)


def format_time(local: datetime, iso: bool = False) -> str:
    if iso:
        return local.isoformat(timespec="seconds")
    return local.strftime("%A %Y-%m-%d %I:%M:%S %p %Z")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--iso", action="store_true", help="print ISO 8601 with offset")
    args = parser.parse_args()
    print(format_time(pacific(datetime.now(timezone.utc)), args.iso))


if __name__ == "__main__":
    main()
