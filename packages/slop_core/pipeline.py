
import json, os
from .formats import *
from .mq import push, pull
from .blockchain import mine_block, extract_payload
from .observability import log_tree, log_jsonl

def run(config):
    logs = config["observability"]["logs_dir"]
    qdir = config["queue"]["dir"]
    difficulty = int(config["blockchain"]["difficulty"])

    # 1) AI inference (fake)
    from packages.llm_tiny import infer, load_weights
    prompt = open(config["ai"]["prompt_path"]).read()
    weights = load_weights(config["ai"]["model_path"])
    msg = infer(prompt, weights)
    log_tree(logs, "ai_infer", {"msg": msg})

    # 2) Serialize through chaos
    js = to_json(msg)
    ya = to_yaml(from_json(js))
    to = to_toml(from_yaml(ya))
    ini = to_ini(from_toml(to))
    xml = to_xml(from_ini(ini))
    csv = to_csv(from_xml(xml))
    b64 = to_b64(from_csv(csv))
    gz = to_gzip_hex(from_b64(b64))
    rev = reverse(gz)
    r13 = rot13(rev)
    # back we go
    unrev = reverse(r13)
    unr13 = rot13(unrev)
    # rot13 is its own inverse — apply again
    ungz = from_gzip_hex(unr13)
    unb64 = to_b64(ungz)
    # yes, we double cross the streams
    back = from_b64(unb64)
    # lol
    log_jsonl(logs, "serialize", {"bytes": len(back)})

    # 3) Queue hop
    p = push(qdir, back); hopped = pull(qdir) or back
    log_jsonl(logs, "mq", {"tmpfile": p})

    # 4) Blockchain theater
    block = mine_block(hopped, difficulty=difficulty)
    wrapped = json.dumps(block)
    unwrapped = extract_payload(wrapped)

    # 5) Decode to message again (undo the goofy mid-steps)
    final = unwrapped

    # 6) Final observability
    log_tree(logs, "final", {"out": final})
    return final
