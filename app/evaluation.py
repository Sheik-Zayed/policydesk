"""Evaluation metrics for retrieval quality, classification, and latency."""

import math


def recall_at_k(expected: list[str], results: list[list[str]], k: int) -> float:
    """Share of queries whose expected doc appears in the top k returned doc IDs."""
    if not expected:
        return 0.0
    hits = sum(doc in got[:k] for doc, got in zip(expected, results, strict=True))
    return hits / len(expected)


def mean_reciprocal_rank(expected: list[str], results: list[list[str]]) -> float:
    """Average 1/rank of the first matching expected doc across all queries."""
    if not expected:
        return 0.0
    total = 0.0
    for doc, got in zip(expected, results, strict=True):
        if doc in got:
            total += 1 / (got.index(doc) + 1)
    return total / len(expected)


def precision_recall_f1(
    truth: list[str], guess: list[str], label: str
) -> tuple[float, float, float]:
    """Compute per-class precision, recall, and F1 score."""
    pairs = list(zip(truth, guess, strict=True))
    tp = sum(t == label and g == label for t, g in pairs)
    fp = sum(t != label and g == label for t, g in pairs)
    fn = sum(t == label and g != label for t, g in pairs)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return precision, recall, f1


def percentile(values: list[float], percent: float) -> float:
    """Return the nearest-rank percentile (or 0.0 when empty)."""
    if not values:
        return 0.0
    ordered = sorted(values)
    rank = math.ceil(percent / 100 * len(ordered))
    return ordered[max(0, min(len(ordered) - 1, rank - 1))]
