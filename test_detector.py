from detector import parse_line

LINE = "2026-12-28 09:00:01 FAILED root 203.0.113.5"

def test_ip():
    assert parse_line(LINE)["ip"] == "203.0.113.5"

def test_seconds():
    assert parse_line(LINE)["time"].second == 1

def test_status():
    assert parse_line(LINE)["status"] == "FAILED"

def test_user():
    assert parse_line(LINE)["user"] == "root"