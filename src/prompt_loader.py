import os
import json

PROMPT_DIR = os.path.join(os.path.dirname(__file__), '..', 'prompts')

def load_prompt(name):
    path = os.path.join(PROMPT_DIR, f"{name}.json")
    if not os.path.exists(path):
        return None
    with open(path, 'r') as f:
        return json.load(f)
