import pytest

from haki_eval.metrics import (
    cer,
    exact_string_leakage,
    identifier_detection_metrics,
    pseudonymisation_coverage,
    wer,
)


def test_wer():
    assert wer("a b c", "a b c") == 0
    assert wer("a b c", "a x c") == pytest.approx(1 / 3)
    assert wer("a b", "a b c") == pytest.approx(0.5)
    assert wer("", "") == 0
    assert wer("", "extra") == 1


def test_cer():
    assert cer("cat", "cat") == 0
    assert cer("cat", "cut") == pytest.approx(1 / 3)
    assert cer("", "x") == 1


def test_identifier_metrics():
    m = identifier_detection_metrics({"name", "id", "phone"}, {"name", "id", "address"})
    assert (m.true_positive, m.false_positive, m.false_negative) == (2, 1, 1)
    assert m.precision == pytest.approx(2 / 3)
    assert m.recall == pytest.approx(2 / 3)
    assert m.f1 == pytest.approx(2 / 3)
    assert identifier_detection_metrics(set(), set()).f1 == 1


def test_pseudonymisation_coverage():
    assert pseudonymisation_coverage(["Jane", "1234"], "CLIENT_001 [REDACTED]") == 1
    assert pseudonymisation_coverage(["Jane", "1234"], "Jane [REDACTED]") == 0.5
    assert pseudonymisation_coverage([], "text") == 1


def test_exact_string_leakage():
    result = exact_string_leakage(["Jane Example", "12345678", ""], "Jane Example: CLIENT_001")
    assert result.checked_count == 2
    assert result.leaked == ("Jane Example",)
    assert result.leakage_rate == 0.5


def test_type_validation():
    with pytest.raises(TypeError):
        wer(None, "text")
    with pytest.raises(TypeError):
        exact_string_leakage(["x"], None)
