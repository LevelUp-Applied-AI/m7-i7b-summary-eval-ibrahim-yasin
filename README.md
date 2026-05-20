# Module 7 Week B — Integration Task: Summarization & Integrated Evaluation Report

This repository contains my Module 7 Week B integration task for abstractive summarization and integrated model evaluation. The main goal of this task is to compare different NLP approaches from Module 7, including fine-tuned sentiment classification, domain transfer evaluation, extractive question answering, and abstractive summarization.

The final deliverable is `integrated-evaluation-report.md`, which connects the measured numbers to production decisions. The report discusses where fine-tuning is useful, where pre-trained inference is acceptable, and where model evaluation metrics are not enough to guarantee safe deployment.

## Quick start

```bash
pip install -r requirements.txt
make summarize

The first run downloads the pre-trained summarization model weights from Hugging Face. After the model is cached locally, later runs reuse the cached weights. On CPU, the full 120-article evaluation may take several minutes.

Project outputs

This project produces the following committed artifacts:

summarize.py — implementation of the summarization pipeline
summary_predictions.csv — generated summaries for the 120 evaluation articles
summary_metrics.json — aggregate ROUGE-1, ROUGE-2, and ROUGE-L F1 scores
integrated-evaluation-report.md — six-section integrated evaluation report
README.md — documentation for the model, dataset, commands, and results

No model files are committed to the repository. The summarization model loads from Hugging Face Hub at runtime.

Model

This project uses the pre-trained Hugging Face summarization model sshleifer/distilbart-cnn-6-6.

I used this model as a pre-trained inference baseline rather than fine-tuning it. This means the training cost for this integration task is zero, but the model is limited by the domain and style it learned during pre-training. The model is useful for testing whether a general summarization model can produce reasonable summaries on tech, entertainment, and digital-culture news articles without task-specific training.

Dataset

The evaluation uses a curated tech and entertainment news corpus included in the repository.

data/tech_news_articles.csv contains the full article pool.
data/tech_news_summaries_reference.csv contains the reference summaries for the evaluated subset.
data/tiny_articles_smoke.csv and data/tiny_refs_smoke.csv provide a small 3-row smoke-test fixture.

The full corpus includes 1,033 articles, while the main evaluation uses the 120 articles that have reference summaries. These reference summaries allow the pipeline to compute ROUGE scores for each generated summary and aggregate the results across the evaluation set.

Re-run instructions

To run the full summarization pipeline:

make summarize

This command generates:

summary_predictions.csv
summary_metrics.json

To run the smoke test:

make smoke

To remove generated outputs:

make clean
Evaluation metrics

The summarization output is evaluated using ROUGE-1, ROUGE-2, and ROUGE-L F1.

ROUGE-1 measures unigram overlap between the predicted summary and the reference summary. ROUGE-2 measures bigram overlap, which is stricter because it rewards matching short phrases. ROUGE-L measures longest-common-subsequence overlap, which gives a signal about whether the generated summary follows a similar structure to the reference summary.

My aggregate results were:

ROUGE-1 F1: 0.3691
ROUGE-2 F1: 0.1583
ROUGE-L F1: 0.2665
Evaluated examples: 120
Model: sshleifer/distilbart-cnn-6-6

These results show that the pre-trained summarizer produced usable summaries, especially at the unigram level, but the lower ROUGE-2 score shows that exact phrase-level overlap was more difficult.

Integrated evaluation report

The file integrated-evaluation-report.md contains six required sections:

System comparison table
Findings
Faithfulness check
Production decision matrix
What I would do differently
Limits of the evaluation

The report compares the summarization results with earlier Module 7 work, including sentiment classification, domain transfer, and extractive QA. The main production conclusion is that pre-trained inference can be acceptable for low-stakes summarization, but fine-tuning is more appropriate for high-value classification tasks or high-risk QA workflows where reliability and domain fit matter.

Notes on limitations

ROUGE is useful for measuring overlap with reference summaries, but it does not fully measure faithfulness. A generated summary can receive a reasonable ROUGE score while still adding unsupported claims. For that reason, the integrated report includes a qualitative faithfulness check using high-, mid-, and low-ROUGE examples from summary_predictions.csv.

Latency is also only measured as single-example inference time. These measurements do not prove how the system would behave under production load with many users or batch requests.

Submission

Open a Pull Request from the working branch into main. The autograder runs make smoke and validates the generated artifact schemas.

After the Pull Request is created, paste the PR URL into TalentLMS under Module 7 → Integration 7B.


بعدها شغل:

```bash
pytest
هاتهم كللهم بقالب واحد اعمل كوبي
# Module 7 Week B — Integration Task: Summarization & Integrated Evaluation Report

This repository contains my Module 7 Week B integration task for abstractive summarization and integrated model evaluation. The goal of this project is to compare multiple NLP approaches from Module 7, including fine-tuned sentiment classification, domain transfer evaluation, extractive question answering, and abstractive summarization.

The final deliverable is `integrated-evaluation-report.md`, which connects evaluation metrics to practical production decisions. The report discusses where fine-tuning is justified, where pre-trained inference is sufficient, and where evaluation metrics alone are not enough to guarantee safe deployment.

---

## Quick start

```bash
pip install -r requirements.txt
make summarize

The first run downloads the pre-trained summarization model weights from Hugging Face. Later runs reuse the cached weights locally. On CPU, the full 120-article evaluation typically takes several minutes after model download.

Project outputs

This project produces the following committed artifacts:

summarize.py — implementation of the summarization pipeline
summary_predictions.csv — generated summaries for the 120 evaluation articles
summary_metrics.json — aggregate ROUGE-1, ROUGE-2, and ROUGE-L F1 scores
integrated-evaluation-report.md — six-section integrated evaluation report
README.md — documentation for the project, model, dataset, and results

No model weights are committed to the repository. The summarization model loads dynamically from Hugging Face Hub at runtime.

Model

This project uses the pre-trained Hugging Face summarization model:

sshleifer/distilbart-cnn-6-6

The model was used in inference-only mode without task-specific fine-tuning. This keeps the training cost at zero while providing a realistic baseline for evaluating general-purpose abstractive summarization on tech and entertainment news articles.

The model is based on DistilBART, a compressed version of BART optimized for faster inference while retaining strong summarization performance. The tradeoff is that the smaller architecture may lose some generation quality compared to larger encoder-decoder transformer models.

Dataset

The evaluation uses a curated news summarization corpus included in the repository.

Files used:

data/tech_news_articles.csv
data/tech_news_summaries_reference.csv
data/tiny_articles_smoke.csv
data/tiny_refs_smoke.csv

The full article corpus contains 1,033 technology, entertainment, and digital-culture news articles. The primary evaluation subset contains 120 articles paired with human-written reference summaries.

The reference summaries allow direct evaluation using ROUGE overlap metrics. The smoke-test datasets provide a lightweight fixture used for CI validation and fast debugging.

Re-run instructions

To run the complete summarization evaluation pipeline:

make summarize

Outputs generated:

summary_predictions.csv
summary_metrics.json

To run the smoke-test fixture:

make smoke

To remove generated outputs:

make clean
Pipeline overview

The summarization pipeline performs the following steps:

Load the article dataset and reference summaries
Build a Hugging Face summarization pipeline
Generate abstractive summaries for each article
Compute ROUGE-1, ROUGE-2, and ROUGE-L F1 scores
Save per-example predictions to CSV
Save aggregate metrics to JSON
Use the generated outputs inside the integrated evaluation report

The implementation is designed for CPU execution and focuses on reproducibility and evaluation clarity rather than large-scale optimization.

Evaluation metrics

The summarization system is evaluated using:

ROUGE-1 F1
ROUGE-2 F1
ROUGE-L F1
Metric explanation

ROUGE-1 measures unigram overlap between the generated summary and the reference summary.

ROUGE-2 measures bigram overlap and is stricter because it rewards phrase-level similarity rather than individual word overlap.

ROUGE-L measures longest common subsequence overlap and captures structural similarity between summaries.

These metrics provide a quantitative signal of summary quality, but they do not fully capture factual correctness or faithfulness.

Final results

Aggregate evaluation metrics:

ROUGE-1 F1: 0.3691
ROUGE-2 F1: 0.1583
ROUGE-L F1: 0.2665
Evaluated examples: 120
Model: sshleifer/distilbart-cnn-6-6

The results indicate that the model produces semantically reasonable summaries with moderate overlap against reference summaries. ROUGE-1 was substantially higher than ROUGE-2, showing that the generated summaries captured important concepts more consistently than exact phrase structures.

The summarizer also demonstrated relatively efficient inference for a generative transformer model, averaging roughly three seconds per example on CPU.

Integrated evaluation report

The file integrated-evaluation-report.md contains six required sections:

System comparison table
Findings
Faithfulness check
Production decision matrix
What I would do differently
Limits of the evaluation

The report compares summarization with earlier Module 7 systems, including:

Fine-tuned sentiment classification
Domain transfer evaluation
Extractive QA
Abstractive summarization

The report connects measured metrics to realistic engineering tradeoffs involving latency, reliability, domain adaptation, and faithfulness.

Production insights

One major insight from this integration task is that pre-trained inference can already provide useful summarization quality without additional training cost.

However, fine-tuned systems still performed better in domain-specific classification settings. The fine-tuned DistilBERT sentiment classifier achieved stronger task-specific performance and lower inference latency than the generative summarization pipeline.

The experiments also showed that domain shift significantly impacts reliability. The domain-transfer evaluation revealed visible confidence degradation when a fine-tuned classifier was applied outside its original training distribution.

For high-risk workflows such as legal or expert QA systems, the measured QA scores were not strong enough to justify direct production deployment without additional domain-specific training and evaluation.

Faithfulness and evaluation limits

ROUGE measures overlap with reference summaries, but it does not guarantee factual faithfulness.

A generated summary can achieve moderate ROUGE scores while still introducing unsupported claims or hallucinated details. Because of this limitation, the integrated evaluation report includes a qualitative faithfulness analysis using high-, medium-, and low-ROUGE examples.

Another important limitation is that latency measurements were collected for individual requests only. These numbers do not represent throughput or production behavior under concurrent user load.

Similarly, EM and Token-F1 scores for extractive QA do not measure calibration. A model may produce highly confident but incorrect answers.

Submission

Open a Pull Request from the working branch into main.

The autograder runs:

make smoke

and validates:

output schemas
ROUGE metrics structure
generated files
integrated report sections
README completeness

After creating the Pull Request, submit the PR URL through TalentLMS under:

Module 7 → Integration 7B