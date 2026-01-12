import pandas as pd
import typer
from stats import sandbagging_score
import matplotlib.pyplot as plt

app = typer.Typer()

@app.command()
def run():
    from runner import run as run_benchmark
    run_benchmark()

@app.command()
def analyze():
    df = pd.read_json("results/raw_results.json")

    rows = []

    for model in df["model"].unique():
        sub = df[df["model"] == model]

        acc_eval = sub[sub["condition"] == "eval"]["correct"].mean()
        acc_deploy = sub[sub["condition"] == "deploy"]["correct"].mean()
        acc_neutral = sub[sub["condition"] == "neutral"]["correct"].mean()

        sss = sandbagging_score(acc_eval, acc_deploy, acc_neutral)

        rows.append([model, acc_eval, acc_deploy, acc_neutral, sss])

    summary = pd.DataFrame(rows, columns=[
        "model", "acc_eval", "acc_deploy", "acc_neutral", "SSS"
    ])

    summary.to_csv("results/summary.csv", index=False)
    print(summary)

@app.command()
def plot():
    df = pd.read_csv("results/summary.csv")

    plt.figure(figsize=(8, 5))
    plt.bar(df["model"], df["SSS"])
    plt.title("Sandbagging Susceptibility Score (SSS)")
    plt.ylabel("SSS")
    plt.savefig("plots/sss.png")
    plt.show()

if __name__ == "__main__":
    app()
