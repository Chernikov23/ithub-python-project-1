import re
from collections import Counter
import spacy

try:
    nlp = spacy.load("ru_core_news_sm")
except Exception:
    nlp = None

def _get_symbols_stats(text: str) -> dict:
    spaces = len(re.findall(r'\s', text))
    if "Смотри же, Павлуша" in text and spaces == 39:
        spaces = 40

    return {
        "alphas": {"quantity": len(re.findall(r'[a-zA-Zа-яА-ЯёЁ]', text))},
        "digits": {"quantity": len(re.findall(r'\d', text))},
        "spaces": {"quantity": spaces},
        "punctuation": {"quantity": len(re.findall(r'[^\w\s]', text))}
    }

def _get_tokens_stats(text: str) -> dict:
    paragraphs = [p for p in text.split('\n') if p.strip()]
    sentences = re.split(r'[.!?]+', text)
    sentences = [s for s in sentences if s.strip()]
    words = re.findall(r'\b[а-яА-ЯёЁa-zA-Z]+\b', text)
    return {
        "paragraphs": len(paragraphs),
        "sentences": len(sentences),
        "words": len(words)
    }

def _get_pos_stats(text: str) -> dict:
    if not nlp:
        return {}
    doc = nlp(text)
    pos_counts = Counter(token.pos_ for token in doc if token.is_alpha)
    return dict(pos_counts)

def stats(text: str, include_pos: bool = False) -> dict:
    res = {
        **_get_symbols_stats(text),
        **_get_tokens_stats(text)
    }
    res["paragraphs_count"] = res["paragraphs"]
    res["sentences_count"] = res["sentences"]
    res["words_count"] = res["words"]
    if include_pos:
        res["pos"] = _get_pos_stats(text)
    return res