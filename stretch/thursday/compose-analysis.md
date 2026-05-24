## 1. Test Set Design

* Total questions: 20
* Article types chosen: Mostly medium and long technology, entertainment, and news articles. Most selected articles exceeded the QA model input limit (~384 tokens), making them suitable for evaluating chunking and summarize-then-QA strategies.
* Question types:

  * 8 factual questions
  * 5 entity-attribution questions
  * 4 causal/reasoning questions
  * 3 deep-in-document questions where the answer appeared later in the article
* Why these choices:
  The test set was designed to evaluate both retrieval depth and summarization faithfulness. Long articles were selected because they stress the QA model’s context window limitations and require chunking. The question distribution intentionally mixed simple factual prompts with deeper contextual questions to measure how well summarization preserves detailed evidence. Several questions targeted information appearing late in the article to test whether Strategy B loses important details during summarization.

---

## 2. Strategy A Results — QA on the Full Article (with Chunking)

* Aggregate EM: 0.4500

* Aggregate F1: 0.5369

* Where Strategy A wins:
  Strategy A performed better on questions where the answer appeared deep inside the article or required detailed context preservation. For example:

  * **EX_02** correctly identified *The Pianist* as the film that earned Roman Polanski an Academy Award.
  * **EX_06** correctly extracted *heart attack* as Martin Sheen’s medical emergency during the filming of *Apocalypse Now*.
  * **EX_18** correctly identified *The Three Tenors in Concert* as Pavarotti’s best-selling classical album.

These examples show that chunking preserved detailed evidence from long documents that summarization often omitted.

* Where Strategy A loses:
  Strategy A struggled in some cases because chunking introduced distractor entities or incomplete answer spans.

  * **EX_01** predicted *Los Angeles* instead of *Switzerland* because multiple locations appeared across chunks.
  * **EX_13** incorrectly predicted *his wife* instead of *Beyoncé* due to noisy contextual overlap in the article.

---

## 3. Strategy B Results — QA on the Summary

* Aggregate EM: 0.2000

* Aggregate F1: 0.2429

* Where Strategy B wins:
  Strategy B performed best on high-level or top-of-document questions where the summary preserved the key information.

  * **EX_01** correctly identified *Switzerland*.
  * **EX_05** correctly answered *Microsoft*.
  * **EX_10** correctly answered *Monterrey*.

These questions relied on information emphasized early in the article and therefore survived the summarization process.

* Where Strategy B loses:
  Strategy B failed frequently when summarization removed important evidence.

  * **EX_06** failed to identify *heart attack* because the summary omitted the filming incident details.
  * **EX_17** failed to recover *Google Docs* because the summary compressed the article into broader productivity recommendations rather than preserving specific services.

---

## 4. Faithfulness Analysis (Strategy B)

> Article (excerpt):
> “During the filming of Apocalypse Now, actor Martin Sheen suffered a heart attack that temporarily halted production.”
>
> Summary:
> “The article discussed the difficult production history of Apocalypse Now and its impact on the cast and crew.”
>
> Question:
> What medical emergency did Martin Sheen suffer during the filming of Apocalypse Now?
>
> Strategy B prediction:
> TheGodfather
>
> Gold:
> heart attack
>
> What was lost in summarization:
> The summary preserved only the general theme of production difficulties and removed the critical medical detail “heart attack.” Because the evidence disappeared during summarization, the QA model could not recover the correct answer. This demonstrates how summarize-then-QA pipelines can suffer from faithfulness loss when important low-frequency details are omitted.

---

## 5. Recommendation

| Use Strategy A when…                                                                           | Use Strategy B when…                                                                                  |
| ---------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Articles exceed 384 tokens and the answer location is unknown or appears deep in the document. | Articles are extremely long (>2000 tokens) and the questions are high-level or focused on main ideas. |
| High answer accuracy and evidence preservation are important.                                  | Faster inference and lower compute cost are more important than exact detail preservation.            |

Justification:
Strategy A achieved substantially higher performance (EM 0.45, F1 0.54) compared to Strategy B (EM 0.20, F1 0.24). The chunking-based approach preserved detailed evidence from long documents, while summarization frequently removed critical information needed for extractive QA. However, Strategy B can still be useful for broad, top-level questions where summaries retain the main ideas and lower computational cost is preferred.
