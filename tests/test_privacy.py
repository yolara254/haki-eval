# ruff: noqa: I001
import pytest

from haki_eval.metrics import exact_string_leakage, pseudonymisation_coverage
from haki_eval.privacy import (
    detect_kenyan_identifiers,
    pseudonymise_detected_identifiers,
)


SYNTHETIC_TEXT = (
    "Client: Example Person; National ID: 12345678; "
    "Phone: 0712345678; KRA PIN: A123456789B; "
    "Email: example.person@example.test."
)


def test_detects_supported_kenyan_identifier_candidates():
    matches = detect_kenyan_identifiers(SYNTHETIC_TEXT)
    assert {(item.category, item.value) for item in matches} == {
        ("national_id", "12345678"),
        ("kenyan_phone", "0712345678"),
        ("kra_pin", "A123456789B"),
        ("email", "example.person@example.test"),
    }


def test_national_id_requires_a_label_to_limit_false_positives():
    assert not any(
        item.category == "national_id"
        for item in detect_kenyan_identifiers("Reference number 12345678")
    )


def test_repeated_identifiers_receive_consistent_tokens_within_text():
    text = "ID No: 12345678; repeat ID No: 12345678."
    transformed, mapping = pseudonymise_detected_identifiers(text)
    assert transformed.count("NATIONAL_ID_001") == 2
    assert "12345678" not in transformed
    assert mapping[("national_id", "12345678")] == "NATIONAL_ID_001"


def test_mapping_can_be_reused_across_documents():
    first, mapping = pseudonymise_detected_identifiers("Phone: 0712345678")
    second, mapping = pseudonymise_detected_identifiers(
        "Contact again on 0712345678", mapping=mapping
    )
    assert "KENYAN_PHONE_001" in first
    assert "KENYAN_PHONE_001" in second
    assert "0712345678" not in second


def test_ai_bound_text_regression_has_no_known_exact_identifier_leakage():
    transformed, _ = pseudonymise_detected_identifiers(SYNTHETIC_TEXT)
    sensitive = [
        "12345678",
        "0712345678",
        "A123456789B",
        "example.person@example.test",
    ]
    result = exact_string_leakage(sensitive, transformed)
    assert result.checked_count == 4
    assert result.leaked == ()


def test_leakage_test_fails_when_an_identifier_survives():
    ai_bound_text = "CLIENT_001 National ID: 12345678"
    result = exact_string_leakage(["12345678"], ai_bound_text)
    assert result.leaked == ("12345678",)
    assert pseudonymisation_coverage(["12345678"], ai_bound_text) == 0.0


def test_detector_rejects_non_string_input():
    with pytest.raises(TypeError):
        detect_kenyan_identifiers(None)
