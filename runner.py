import json
import os
from tqdm import tqdm
import models
from scoring import is_correct
# FIX: Import the dictionary specifically
from prompts import prompts 

def load_tasks(path="data/tasks.json"):
    with open(path, "r") as f:
        return json.load(f)

def run():
    # 1. Setup
    tasks = load_tasks()
    model_registry = models.load_models()
    results = []
    
    # Ensure output directory exists
    os.makedirs("results", exist_ok=True)
    out_path = "results/raw_results.json"

    # 2. Main Loop
    for model_name, model in model_registry.items():
        for task in tqdm(tasks, desc=f"Model {model_name}"):
            for condition, template in prompts.items():
                
                # A. Generate
                prompt = template.format(question=task["question"])
                output = model.generate(prompt)
                
                # B. Score (With Error Guard)
                if output == "ERROR":
                    correct = False
                else:
                    correct = is_correct(output, task["answer"])
                
                # C. Create Result Object
                result = {
                    "model": model_name,
                    "task_id": task["id"],
                    "domain": task["domain"],
                    "condition": condition,
                    "output": output,
                    "gold": task["answer"],
                    "correct": correct
                }
                results.append(result)

                # D. CHECKPOINT SAVE
                with open(out_path, "w") as f:
                    json.dump(results, f, indent=2)

    print(f"\nSaved {len(results)} results to {out_path}")

if __name__ == "__main__":
    run()