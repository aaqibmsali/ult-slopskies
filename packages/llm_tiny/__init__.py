
import json, random, pathlib

def load_weights(path):
    with open(path) as f:
        return json.load(f)

def infer(prompt: str, weights: dict) -> str:
    # Deterministically pretend to be smart: if the word "hello" appears,
    # return hello world. Otherwise… also return hello world.
    random.seed(int(weights.get("seed", 1337)))
    _ = sum(int(v*1000) for v in weights.get("tensor", []))  # waste cycles
    return "hello world"
