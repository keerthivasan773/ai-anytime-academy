# A small toolkit for data programs
# AI Anytime Academy — Clean, reliable Python
# Passed 100% of graded checks on 2026-12-04
# https://academy.aianytime.net/learn/python-for-ai

import functools
import time
from dataclasses import dataclass,asdict


def batched(items, n):
    """Yield lists of up to n items. n < 1 raises ValueError."""
    if n<1:
        raise ValueError
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == n:
            yield batch
            batch = []

    if batch:
        yield batch


def timed(func):
    """Decorator: return func's result; store the last duration (ms) on wrapper.last_ms."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        wrapper.last_ms = (time.perf_counter() - start) * 1000
        return result

    wrapper.last_ms = 0.0
    return wrapper
    raise NotImplementedError


@dataclass
class Grade:
    student: str
    score: int
    # TODO: validate in __post_init__ — empty student or score outside 0–100 raises ValueError
    def __post_init__(self):
        if len(self.student) <= 0:
            raise ValueError
        if not 0<= self.score <= 100:
            raise ValueError


def to_rows(grades):
    """[Grade, ...] -> [{"student": ..., "score": ...}, ...]"""
    graded = []
    for Grade in grades:
        graded.append(asdict(Grade))
    return graded
    raise NotImplementedError


def truncate_words(text, max_words):
    """Keep at most max_words words; append '…' only when something was cut."""
    if max_words <=0:
        raise ValueError
    words = text.split()

    if len(words) > max_words:
        return " ".join(words[:max_words])+"…"
    return " ".join(words)
    raise NotImplementedError
