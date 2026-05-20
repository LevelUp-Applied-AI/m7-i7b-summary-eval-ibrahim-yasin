
# Module 7 Week B — Integration Task: Summarization & Integrated Evaluation Report

This project implements abstractive summarization using the pre-trained Hugging Face model `sshleifer/distilbart-cnn-6-6`. The pipeline generates summaries for the 120-article evaluation subset and evaluates them using ROUGE-1, ROUGE-2, and ROUGE-L F1.

The evaluation corpus contains tech, entertainment, and digital-culture news articles from `data/tech_news_articles.csv`, with reference summaries from `data/tech_news_summaries_reference.csv`.

## Quick start

```bash
pip install -r requirements.txt
make summarize
````

The first run downloads the pre-trained model weights. Later runs use the cached model.

## Outputs

* `summarize.py` — implementation of the summarization pipeline
* `summary_predictions.csv` — 120 rows with reference, predicted summary, and per-summary ROUGE scores
* `summary_metrics.json` — aggregate ROUGE-1, ROUGE-2, and ROUGE-L F1 scores
* `integrated-evaluation-report.md` — six-section integrated evaluation report

## Model

This project uses the pre-trained summarization model `sshleifer/distilbart-cnn-6-6` from Hugging Face.

## Dataset

The evaluation corpus contains 120 tech and entertainment news articles with reference summaries.

## Re-run

```bash
make summarize
```

## Smoke test

```bash
make smoke
```

## Clean generated outputs

```bash
make clean
```

## Submission

Open a Pull Request from your working branch into `main`. The autograder runs `make smoke` and validates the generated artifact schemas.

```
```
