from datetime import datetime
from datetime import datetime, timedelta

now = datetime.now()
print(now)
print(type(now))

print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)

# datetime to string
now = datetime.now()
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print(formatted)

# make a filename
filename = now.strftime("report_%Y%m%d_%H%M%S.txt")
print(filename)

# string to datetime
date_string = "2026-03-18 22:10:29"
parsed = datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")
print(parsed)
print(type(parsed))

from datetime import datetime, timedelta

now = datetime.now()
tomorrow = now + timedelta(days=1)
last_week = now - timedelta(days=7)
in_two_hours = now + timedelta(hours=2)

print(tomorrow.strftime("%Y-%m-%d"))
print(last_week.strftime("%Y-%m-%d"))
print(in_two_hours.strftime("%H:%M"))

def make_report_filename(report_name:str) ->str:
    now = datetime.now()
    formatted = f"{report_name}_{now.strftime('%Y%m%d_%H%M%S')}.txt"
    return formatted
print(make_report_filename("sales_report"))

def parse_log_date(log_entries: list) -> list:
    results = []
    now = datetime.now()
    for entry in log_entries:
        date_part = entry[:19]
        parsed = datetime.strptime(date_part,"%Y-%m-%d %H:%M:%S")
        seven_days_ago = now - timedelta(days=7)
        if parsed >= seven_days_ago:
            results.append(parsed)
    return results

log_entries = [
    "2026-03-18 22:10:29 | INFO | Server started",
    "2026-03-15 10:05:11 | ERROR | Database timeout",
    "2026-03-10 08:23:11 | WARNING | Low memory",
    "2026-02-01 14:30:00 | INFO | Backup completed",
    "2026-03-17 09:15:33 | ERROR | Request failed",
]
print(parse_log_date(log_entries))

def days_until(target_date: str) -> str:
    parsed_date = datetime.strptime(target_date,"%Y-%m-%d")
    now = datetime.now()
    delta = parsed_date - now
    if delta.days < 0:
        return "Date has passed"
    else:
        return f"{delta.days} days until {parsed_date.strftime('%Y-%m-%d')}"
    

print(make_report_filename("sales_report"))
print(days_until("2026-12-31"))
print(days_until("2025-01-01"))

