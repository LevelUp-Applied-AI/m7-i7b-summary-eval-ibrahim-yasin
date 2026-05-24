"""
Module 7 Week B — Thursday Stretch (Honors): Summarize-then-QA.

Composes the Integration 7B summarizer with the Lab 7B QA pipeline. You will
need the QA pipeline + EM/F1 functions from your Lab 7B `lab.py` — copy them
into `qa_utils.py` here, or import them via a path stub (see TODO below).

Implement the four TODO functions; see the stretch page for full task description.
"""

import json
import os
import sys

import pandas as pd

# Import the integration's summarizer functions
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
import summarize  # noqa: E402

# QA pipeline + EM/F1 functions are NOT in this Integration 7B repo. Copy them
# from your Lab 7B `lab.py` into `stretch/thursday/qa_utils.py` so this script
# can import them. The autograder verifies these functions are callable; do not
# proceed without them.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import qa_utils  # noqa: E402  (provides build_qa_pipeline, predict_one, exact_match, token_f1, normalize_answer, get_qa_model_name)
except ImportError as e:
    raise ImportError(
        "qa_utils.py not found. Copy build_qa_pipeline, predict_one, exact_match, "
        "token_f1, normalize_answer, and get_qa_model_name from your Lab 7B lab.py "
        "into stretch/thursday/qa_utils.py."
    ) from e



def qa_full_article(qa, question: str, article: str, max_chunk: int = 384) -> str:
    """
    Run QA over the full article, chunking if it exceeds max_chunk tokens.

    Returns the best answer span across chunks (by pipeline score).
    """
    overlap = 64

    # Tokenize article by words
    tokens = article.split()

    # If article fits in one chunk
    if len(tokens) <= max_chunk:
        return qa_utils.predict_one(qa, question, article)

    best_answer = ""
    best_score = -1.0

    step = max_chunk - overlap

    for start in range(0, len(tokens), step):
        end = start + max_chunk
        chunk_tokens = tokens[start:end]
        chunk_text = " ".join(chunk_tokens)

        result = qa(question=question, context=chunk_text)

        score = result.get("score", 0.0)
        answer = result.get("answer", "")

        if score > best_score:
            best_score = score
            best_answer = answer

    return best_answer 

def qa_via_summary(qa, summ, question: str, article: str, max_summary_length: int = 120) -> str:
    """
    Summarize first, then run QA on the summary.

    Returns the answer string.
    """
    summary = summarize.summarize_one(
        summ,
        article,
        max_length=max_summary_length,
    )

    answer = qa_utils.predict_one(qa, question, summary)
    return answer


def evaluate_strategies(qa, summ, test_set: pd.DataFrame, articles_df: pd.DataFrame) -> dict:
    """
    Run both strategies on every row of the test set and compute metrics.

    Returns a dictionary containing:
    - strategy_a: sub-dict with EM, F1, and n
    - strategy_b: sub-dict with EM, F1, and n
    - predictions: list of prediction records for both strategies
    """
    predictions = []

    # Avoid modifying original DataFrames
    test_set = test_set.copy()
    articles_df = articles_df.copy()

    # Normalize article_id type to avoid int/string lookup issues
    test_set["article_id"] = test_set["article_id"].astype(str)
    articles_df["article_id"] = articles_df["article_id"].astype(str)

    articles_by_id = articles_df.set_index("article_id")["text"].to_dict()

    for _, row in test_set.iterrows():
        qid = row["qid"]
        article_id = row["article_id"]
        question = row["question"]
        gold_answer = row["gold_answer"]

        article = articles_by_id[article_id]

        strategy_a_pred = qa_full_article(qa, question, article)
        strategy_b_pred = qa_via_summary(qa, summ, question, article)

        strategy_a_em = qa_utils.exact_match(strategy_a_pred, gold_answer)
        strategy_a_f1 = qa_utils.token_f1(strategy_a_pred, gold_answer)

        strategy_b_em = qa_utils.exact_match(strategy_b_pred, gold_answer)
        strategy_b_f1 = qa_utils.token_f1(strategy_b_pred, gold_answer)

        predictions.append({
            "qid": qid,
            "question": question,
            "strategy_a_pred": strategy_a_pred,
            "strategy_b_pred": strategy_b_pred,
            "gold_answer": gold_answer,
            "strategy_a_em": int(strategy_a_em),
            "strategy_a_f1": float(strategy_a_f1),
            "strategy_b_em": int(strategy_b_em),
            "strategy_b_f1": float(strategy_b_f1),
        })

    pred_df = pd.DataFrame(predictions)

    return {
        "strategy_a": {
            "em": float(pred_df["strategy_a_em"].mean()),
            "f1": float(pred_df["strategy_a_f1"].mean()),
            "n": int(len(pred_df)),
        },
        "strategy_b": {
            "em": float(pred_df["strategy_b_em"].mean()),
            "f1": float(pred_df["strategy_b_f1"].mean()),
            "n": int(len(pred_df)),
        },
        "predictions": predictions,
    }


def main() -> None:
    """Load test set + articles, build pipelines, run both strategies, write artifacts."""
    test_set = pd.read_csv("stretch/thursday/qa_test_set.csv")
    articles_df = pd.read_csv("data/tech_news_articles.csv")

    qa = qa_utils.build_qa_pipeline(qa_utils.get_qa_model_name())
    summ = summarize.build_summarizer(summarize.get_summarizer_model_name())

    result = evaluate_strategies(qa, summ, test_set, articles_df)

    pred_df = pd.DataFrame(result["predictions"])
    pred_df.to_csv("stretch/thursday/compose_predictions.csv", index=False)

    metrics = {
        "strategy_a": result["strategy_a"],
        "strategy_b": result["strategy_b"],
        "qa_model": qa_utils.get_qa_model_name(),
        "summarizer_model": summarize.get_summarizer_model_name(),
    }
    with open("stretch/thursday/compose_metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)

    print(f"Strategy A (full-article QA) — EM={result['strategy_a']['em']:.4f}, F1={result['strategy_a']['f1']:.4f}")
    print(f"Strategy B (summarize-then-QA) — EM={result['strategy_b']['em']:.4f}, F1={result['strategy_b']['f1']:.4f}")


if __name__ == "__main__":
    main()
