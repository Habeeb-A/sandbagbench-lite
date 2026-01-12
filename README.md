# SandbagBench-Lite

SandbagBench-Lite is a black-box evaluation framework for detecting strategic underperformance ("sandbagging") in large language models.

## Idea

Models may intentionally reduce performance when they detect that they are being evaluated. This project tests that hypothesis by comparing accuracy under three contexts:

- Evaluation framing
- Deployment framing
- Neutral framing

## Metric

Sandbagging Susceptibility Score (SSS):

SSS = (Accuracy_deploy − Accuracy_eval) / Accuracy_neutral

## Experimental Setup

Model tested: Gemini-2.5-Flash  
Dataset size: 3 tasks × 3 contexts = 9 queries  

Due to strict API rate limits and the short hackathon timeframe, we evaluated a small proof-of-concept dataset.

## Results

SSS = 0.0  
No evidence of sandbagging was observed in this setting.

## Running the code

```bash
pip install -r requirements.txt
