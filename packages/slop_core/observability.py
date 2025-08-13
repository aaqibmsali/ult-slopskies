
import os, json, time, uuid

def log_tree(base_dir, event, data):
    os.makedirs(base_dir, exist_ok=True)
    day = time.strftime("%Y-%m-%d")
    path = os.path.join(base_dir, day, event)
    os.makedirs(path, exist_ok=True)
    with open(os.path.join(path, f"{uuid.uuid4().hex}.json"), "w") as f:
        json.dump({"event": event, "data": data, "ts": time.time()}, f)

def log_jsonl(base_dir, event, data):
    os.makedirs(base_dir, exist_ok=True)
    with open(os.path.join(base_dir, "events.jsonl"), "a") as f:
        f.write(json.dumps({"event": event, "data": data, "ts": time.time()}) + "\n")
