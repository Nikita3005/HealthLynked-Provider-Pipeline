import json
from datetime import datetime

def save_audit(record):

    record["timestamp"] = str(datetime.now())

    with open(
        "../outputs/audit_log.jsonl",
        "a"
    ) as f:

        f.write(
            json.dumps(record)
            + "\n"
        )