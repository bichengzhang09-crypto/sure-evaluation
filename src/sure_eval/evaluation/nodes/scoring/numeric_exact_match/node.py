"""Strict final-line numeric exact match for GSM8K generation."""

import re
from decimal import Decimal
from sure_eval.evaluation.text_verifier import read_rows as read_rows, scored_items

NUMBER = r"[+-]?(?:(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?|\.[0-9]+)"


def normalize(value):
    match = re.fullmatch(NUMBER, value.strip())
    return Decimal(match.group().replace(",", "")) if match else None


def score_item(ref, text):
    gold = normalize(ref["answer"])
    if gold is None:
        raise ValueError(f"Invalid gold number: {ref['instance_id']}")
    line = text.splitlines()[-1].strip() if text else ""
    result = normalize(line.removeprefix("####").strip())
    return {"gold": str(gold), "extracted": str(result) if result is not None else None, "correct": result == gold}


def score(ref_file, hyp_file):
    return scored_items(ref_file, hyp_file, "numeric_exact_match", score_item)
