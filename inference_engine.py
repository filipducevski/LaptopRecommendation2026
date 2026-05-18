
from knowledge_base import KNOWLEDGE_BASE, DEFAULT_RECOMMENDATION


def run_inference(budget: str, purpose: str, ram: str,
                  processor: str, screen: str) -> dict:
    """
    Forward chaining inference:
    Проверува секое правило и го бира она со
    највисок број на задоволени услови (best-match).
    Ако нема совпаѓање → DEFAULT препорака.
    """
    user_facts = {
        "budget":    budget,
        "purpose":   purpose,
        "ram":       ram,
        "processor": processor,
        "screen":    screen,
    }

    matched_rule = None
    best_score   = -1

    for rule in KNOWLEDGE_BASE:
        conditions = rule["conditions"]
        all_match = all(
            user_facts.get(key) == value
            for key, value in conditions.items()
        )
        if all_match:
            score = len(conditions)
            if score > best_score:
                best_score   = score
                matched_rule = rule

    return matched_rule if matched_rule else DEFAULT_RECOMMENDATION
