import pytest

from haki_eval.metrics import (
    character_error_rate,
    precision_recall_f1,
    word_error_rate,
)


def test_precision_recall_f1():
    result = precision_recall_f1(8, 2, 2)
    assert result["precision"] == pytest.approx(0.8)
    assert result["recall"] == pytest.approx(0.8)
    assert result["f1"] == pytest.approx(0.8)


def test_zero_counts_are_zero():
    assert precision_recall_f1(0, 0, 0) == {"precision": 0.0, "recall": 0.0, "f1": 0.0}


def test_negative_counts_raise():
    with pytest.raises(ValueError):
        precision_recall_f1(1, -1, 0)


def test_exact_word_match_has_zero_wer():
    assert word_error_rate("hello world", "hello world") == 0.0


def test_character_error_rate():
    assert character_error_rate("cat", "car") == pytest.approx(1 / 3)


def test_empty_reference_handling():
    assert word_error_rate("", "") == 0.0
    assert word_error_rate("", "new words") == 1.0
