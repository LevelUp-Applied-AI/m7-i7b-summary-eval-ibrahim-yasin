# Module 7 Integrated Evaluation Report — Fine-Tuning vs. Pre-Trained Inference

> The Module 7 deliverable. Synthesizes Lab 7A (fine-tuning), Integration 7A (domain shift), Lab 7B (QA), and Integration 7B (summarization).
>
> **Replace this template's placeholders with your numbers and analysis. Each of the six numbered sections below is required.** Section 7 (Challenge Extensions) is optional — only required if you complete one or more challenge tiers from the learner guide.

---

## 1. Comparison Table

```markdown
| Task | Approach | Model | Training Cost | Inference Cost | Quality Metric | Value |
|---|---|---|---|---|---|---|
| Sentiment Classification (Lab 7A) | Fine-tuning | DistilBERT | ~30 min CPU + 3K labels | ~50 ms / example | Macro-F1 | **0.635** |
| Domain Transfer of Fine-Tuned Classifier (Integration 7A) | Fine-tuned model on out-of-domain data | DistilBERT | Already trained | ~50 ms / example | Domain-shift judgment | Mean confidence: 0.619 with 54.11% predictions below 0.6 |
| Extractive QA (Lab 7B) | Pre-trained inference | DistilBERT-base-cased-distilled-squad | 0 | ~50 ms / example | EM / Token-F1 | EM: 0.34, Token-F1: 0.46 |
| Abstractive Summarization (Integration 7B) | Pre-trained inference | sshleifer/distilbart-cnn-6-6 | 0 | ~3 sec / example | ROUGE-1 / ROUGE-2 / ROUGE-L F1 | ROUGE-1: 0.3691, ROUGE-2: 0.1583, ROUGE-L: 0.2665 |
```

## 2. Findings

- Fine-tuning DistilBERT for sentiment classification achieved the strongest task-specific performance (Macro-F1 = 0.635), showing that supervised fine-tuning with labeled data significantly improves classification quality compared to zero-shot or pre-trained-only approaches.

- The fine-tuned sentiment model showed clear weakness under domain shift. Although predictions were still generated confidently in some cases, the mean confidence dropped to 0.619 and 54.11% of predictions fell below 0.6 confidence, indicating reduced reliability on out-of-domain text.

- Pre-trained extractive QA achieved moderate performance (EM = 0.34, Token-F1 = 0.46), suggesting the model could often identify partially correct answer spans even when exact span matching failed.

- Abstractive summarization produced semantically reasonable summaries without any fine-tuning, achieving ROUGE-1 = 0.3691 and ROUGE-L = 0.2665. However, the lower ROUGE-2 score (0.1583) showed difficulty preserving exact phrase-level overlap with reference summaries.

- Inference efficiency varied significantly across tasks. DistilBERT-based classification and QA pipelines were fast (~50 ms/example), while generative summarization with DistilBART was substantially slower (~3 sec/example), highlighting the computational cost of autoregressive text generation.
```


## 3. Faithfulness Check

### Example A — high ROUGE

> **Article excerpt:**  
> "Celebrities, statesmen gather in London to celebrate Mandela's 90th birthday. Mandela at outdoor concert in his honor in London's Hyde Park. Crowd of 46,664 sing "Happy Birthday" led by Will Smith."

> **Predicted summary:**  
> "Will Smith led crowd of 46,664 in chorus of "Happy Birthday" to Nelson Mandela. London concert held 20 years ago to celebrate Mandela's 70th birthday. Proceeds from concert will go toward 46664 Campaign, which Mandela founded in 2003."

> **ROUGE-1:** 0.4578; **ROUGE-2:** 0.1975; **ROUGE-L:** 0.2169

> **Faithful?**  
> Mostly yes. The summary correctly captures the birthday celebration, Will Smith leading the crowd, and the concert context. Some details such as the 46664 Campaign were not explicitly stated in the short article excerpt shown here, but they may have appeared in the full article. ROUGE successfully captured the strong lexical overlap between the article and generated summary.

---

### Example B — mid ROUGE

> **Article excerpt:**  
> "A hacker allegedly broke into a Twitter administrator's personal e-mail account. The hacker stole Twitter financial documents and leaked them to several blogs. Twitter says it is seeking legal counsel on the matter."

> **Predicted summary:**  
> "A Twitter employee's personal e-mail account was hacked by a hacker, Twitter says. Security experts say it's best for users to create new passwords for each of their online accounts. Twitter co-founder says passwords should be complicated, combining letters, numbers and symbols."

> **ROUGE-1:** 0.3673; **ROUGE-2:** 0.1667; **ROUGE-L:** 0.2653

> **Faithful?**  
> Partially. The first sentence is faithful to the article, but the password-security advice was not mentioned in the provided excerpt. The model introduced additional generalized cybersecurity commentary that was not directly supported by the source text. ROUGE still rewarded the overlap around the hacking topic even though factual grounding weakened.

---

### Example C — low ROUGE

> **Article excerpt:**  
> "Some people who became famous tried their hand at teaching first. President Lyndon Johnson taught public speaking. Art Garfunkel was teaching math when "Bridge Over Troubled Water" became a hit. Authors Stephen King and J.K. Rowling and singer Sting all taught English."

> **Predicted summary:**  
> "Gene Simmons taught English, music, and soccer at St. Catherine's Convent School in Harlem. Robert Frost worked as a farmer and teacher at the Pinkerton Academy in Derry, New Hampshire. Andy Griffith taught English at Goldsboro High School in North Carolina."

> **ROUGE-1:** 0.1591; **ROUGE-2:** 0.0233; **ROUGE-L:** 0.1136

> **Faithful?**  
> Mostly no. Although the generated summary stayed on the general topic of celebrities who once taught, it introduced entirely different people not mentioned in the article excerpt. This demonstrates a hallucination-style failure where the model generated plausible but unsupported content. ROUGE correctly reflected the weak overlap through very low scores, especially ROUGE-2.
```

```markdown
## 4. Production Decision Matrix

| Scenario | Recommendation | Justification |
|---|---|---|
| Real-time app store review triage dashboard for a product team | Fine-tuning | The fine-tuned DistilBERT classifier is fast enough for real-time use (~50 ms/example) and achieved the strongest task-specific score in this comparison (Macro-F1 = 0.635). |
| Daily tech / entertainment news summary digest for an internal newsroom | Pre-trained inference | The pre-trained DistilBART summarizer required no training cost and produced usable summary quality (ROUGE-1 = 0.3691, ROUGE-L = 0.2665), even though inference was slower at ~3 sec/example. |
| Domain-expert QA on legal contracts | Fine-tuning | The pre-trained QA model only achieved EM = 0.34 and Token-F1 = 0.46, which is not reliable enough for high-stakes legal QA without domain-specific fine-tuning and evaluation. |

## 5. What You Would Do Differently

If I had a labeled summarization dataset for the tech/entertainment news domain, I would fine-tune the summarization model on that dataset instead of relying only on pre-trained inference. The biggest investment would be creating high-quality article-summary pairs from the same domain and tuning generation settings such as max length, min length, beam search, and repetition penalties. This would likely improve ROUGE-2 and ROUGE-L because the model would learn the specific style, phrasing, and information structure of tech and entertainment summaries, instead of depending only on general CNN-style summarization behavior.

## 6. Limits of the Evaluation

These numbers do not fully measure production readiness. ROUGE scores measure text overlap, but they do not guarantee faithfulness, factual correctness, or whether the summary avoids unsupported claims. The QA EM and Token-F1 scores show span-matching quality, but they do not measure legal risk, confidence calibration, or whether the model knows when to abstain. The latency numbers were also measured per example, so they do not show performance under real production load with many simultaneous users.
```


<!--
Section 7 below is **optional** — only required if you complete one or more challenge tiers (see the integration's learner guide → "Challenge Extensions").
- Tier 1 — Cross-Modal Speech-to-Text → fill in Section 7.1
- Tier 3 — Summarizer Pareto Frontier → fill in Section 7.2
- Tier 2 — Faithfulness Audit at Scale → rewrites Section 3 above (does NOT add to Section 7)
Delete this Section 7 block if you are not completing any challenge tier.
-->

## 7. Challenge Extensions (optional)

### 7.1 — Cross-Modal Observation (Tier 1, if completed)

_(your paragraph + 3-clip "what the model heard wrong" table; also add a new row to the Section 1 comparison table using your corpus WER from `asr_metrics.json`)_

### 7.2 — Multi-Model Production Selection (Tier 3, if completed)

_(your Pareto-plot embed or precise prose description + per-scenario model recommendations grounded in measured ROUGE-L / latency from `model_comparison.csv`)_
