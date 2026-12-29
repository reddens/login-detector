from datetime import datetime

def parse_line(line):
    parts = line.split()
    text = parts[0] + " " + parts[1]
    time = datetime.strptime(text, "%Y-%m-%d %H:%M:%S")
    return {"time": time, "status": parts[2], "user": parts[3], "ip": parts[4]}
