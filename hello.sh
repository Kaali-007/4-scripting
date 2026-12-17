
#!/bin/bash

if [ $# -eq 0 ]; then
    echo "Usage: ./hello.sh <name>"
    exit 1
fi

name="$1"
current_time=$(TZ="Asia/Kolkata" date '+%Y-%m-%d %H:%M:%S %Z')

echo "Hello $name, right now the time is $current_time"
