import json
from datetime import datetime

def save_log(stage, data):

    log_entry = {
        "timestamp": str(datetime.now()),
        "stage": stage,
        "data": data
    }

    with open(
        "backend/logs/execution.json",
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            json.dumps(log_entry)
            + "\n"
        )