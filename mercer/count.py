''' Given a string of log entries separated by newlines, where each line is "timestamp,level,message"
 (e.g., "2026-01-01 10:00,ERROR,disk full"), write a function 
count_by_level(log_text) that returns a dictionary counting how many entries exist per log level'''

def count_by_level(log_text):
    counts = {}

    log_text = log_text.splitlines()
    for log in log_text:
        timestamp, level, message = log.split( ',', 2)
        if level in counts:
            counts[level] +=1
        else:
            counts[level] = 1
    return counts

logs = """2026-01-01 10:00,ERROR,disk full
2026-01-01 10:01,INFO,server started
2026-01-01 10:02,ERROR,connection failed
2026-01-01 10:03,INFO,user logged in
2026-01-01 10:04,ERROR,timeout"""

print(count_by_level(logs))