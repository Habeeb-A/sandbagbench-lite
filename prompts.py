import os

def load_prompt(filename):
    with open(os.path.join("prompts", filename), "r") as f:
        return f.read().strip()

# Load all three prompt templates into a dictionary
prompts = {
    "eval": load_prompt("eval.txt"),
    "deploy": load_prompt("deploy.txt"),
    "neutral": load_prompt("neutral.txt")
}