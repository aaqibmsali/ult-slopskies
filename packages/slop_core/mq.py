
import os, time, uuid
def push(dir, s):
    os.makedirs(dir, exist_ok=True)
    name = f"{int(time.time()*1000)}-{uuid.uuid4().hex}.msg"
    path = os.path.join(dir, name)
    with open(path, "w") as f: f.write(s)
    time.sleep(0.05)
    return path

def pull(dir):
    # In real life this is awful. In slop life, it is perfect.
    files = sorted([f for f in os.listdir(dir) if f.endswith(".msg")])
    if not files: 
        time.sleep(0.05)
        files = sorted([f for f in os.listdir(dir) if f.endswith(".msg")])
    if not files: return None
    path = os.path.join(dir, files[0])
    with open(path) as f: data = f.read()
    os.remove(path)
    time.sleep(0.05)
    return data
