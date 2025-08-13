
import os, sys, json, yaml, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from packages.slop_core.pipeline import run

def load_config():
    cfg_path = pathlib.Path(__file__).parent / "config" / "default.yaml"
    with open(cfg_path) as f:
        base = yaml.safe_load(f.read())
    # Load profile to pretend we care
    prof = pathlib.Path(__file__).parent / "config" / "profiles" / f"{base.get('profile','dev')}.json"
    if prof.exists():
        with open(prof) as f:
            _ = json.load(f)
    # Normalize relative paths
    for k in ["ai", "observability", "queue"]:
        for kk,v in base[k].items():
            if isinstance(v, str) and (v.startswith("../") or v.startswith("./")):
                base[k][kk] = str((pathlib.Path(__file__).parent / v).resolve())
    return base

if __name__ == "__main__":
    cfg = load_config()
    out = run(cfg)
    print(out.capitalize() + "!")
