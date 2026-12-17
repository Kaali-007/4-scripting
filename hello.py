import sys
from datetime import datetime
from zoneinfo import ZoneInfo

if len(sys.argv) < 2:
    print("Usage: python3 hello.py <name>")
    sys.exit(1)

name = sys.argv[1]

current_time = datetime.now(ZoneInfo("Asia/Kolkata"))

print(f"Hello {name}, right now the time is {current_time.strftime('%Y-%m-%d %H:%M:%S %Z')}")
