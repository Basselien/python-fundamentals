from collections import Counter, defaultdict


raw_logs = """2024-03-15 08:23:11 | INFO | auth | User login successful
2024-03-15 08:45:22 | ERROR | database | Connection timeout
2024-03-15 09:01:05 | WARNING | auth | Failed login attempt
2024-03-15 09:15:33 | ERROR | api | Request rate limit exceeded
2024-03-15 09:22:47 | INFO | api | Request received
2024-03-15 10:05:11 | CRITICAL | database | Data corruption detected
2024-03-15 10:12:33 | ERROR | database | Query failed
2024-03-15 10:45:00 | INFO | auth | User logout
2024-03-15 11:00:22 | WARNING | api | Slow response time
2024-03-15 11:15:44 | ERROR | auth | Token expired"""

def parse_log_line(line: str) -> dict:
    parts = line.split("|")
    datetime_parts = parts[0].strip().split(" ")
    return {
        "date": datetime_parts[0],
        "time": datetime_parts[1],
        "level": parts[1].strip(),
        "module": parts[2].strip(),
        "message": parts[3].strip()
    }
parsed_logs = [parse_log_line(line) for line in raw_logs.split("\n")]
print(parsed_logs)

def count_levels(logs: list) -> Counter:
    levels = [log["level"] for log in logs]
    return Counter(levels)
print(count_levels(parsed_logs))

def group_by_module(logs: list) -> defaultdict:
    grouped = defaultdict(list)
    for log in logs:
        grouped[log['module']].append(log)
    return grouped
def top_errors(logs: list, n: int) -> list:
    error_counts = Counter(log['message'] for log in logs if log['level'] in ('ERROR', 'CRITICAL'))
    return error_counts.most_common(n)

def sort_by_level(logs: list) -> list:
    priority = {"CRITICAL": 0, "ERROR": 1, "WARNING": 2, "INFO": 3}
    return sorted(logs, key=lambda x: priority.get(x['level'], 99))

def format_report(logs: list) -> str:
    counts = count_levels(logs)
    sorted_logs = sort_by_level(logs)
    
    summary = {level: count for level, count in counts.items()}
    
    report = [
        "--- LOG ANALYSIS REPORT ---",
        f"Total Logs Processed: {len(logs)}",
        f"Level Summary: {summary}",
        "\n--- CRITICAL ERRORS ---"
    ]
    criticals = [log for log in sorted_logs if log['level'] == 'CRITICAL']
    for i, log in enumerate(criticals, 1):
        report.append(f"{i}. {log['module'].upper()}: {log['message']}")
        
    return "\n".join(report)

# 7. Orchestration
def run_report(raw: str) -> None:
    parsed_logs = list(parse_log_line(line) for line in raw.strip().split('\n'))
    
    report_output = format_report(parsed_logs)
    print(report_output)
run_report(raw_logs)
    











