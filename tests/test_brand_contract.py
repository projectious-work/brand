"""The contract rules, without MCP."""

from __future__ import annotations

from pathlib import Path

import pytest
from brand_contract import MAX_FINDINGS, MAX_TEXT_LENGTH, BrandContract, ContractError
from hypothesis import given
from hypothesis import strategies as st

contract = BrandContract(Path(__file__).resolve().parents[1])


def test_token_has_value_role_and_appearance() -> None:
    answer = contract.lookup_token("--focus-ring-strong-navy")
    assert (answer.found, answer.value, answer.appearance) == (True, "#c5daf0", "navy")


def test_unknown_token_suggests_similar_names() -> None:
    answer = contract.lookup_token("--color-bg-nav")
    assert not answer.found
    assert answer.value is None
    assert "--color-bg-navy" in answer.suggestions


def test_every_listed_resource_can_be_read() -> None:
    resources = contract.list_resources()
    assert resources
    for entry in resources:
        assert contract.read_resource(contract.version, entry.id).strip(), entry.id


@pytest.mark.parametrize(
    ("version", "resource"),
    [
        (contract.version, "../../.env"),
        (contract.version, "/etc/passwd"),
        (contract.version, ""),
        ("v0.0.0", "identity"),
    ],
)
def test_anything_outside_the_allowlist_is_refused(version: str, resource: str) -> None:
    with pytest.raises(ContractError):
        contract.read_resource(version, resource)


@pytest.mark.parametrize(
    ("term", "status", "instead"),
    [
        ("AI-powered", "replaced", "agent-first"),
        ("agent-first", "preferred", "agent-first"),
        ("Agent-First", "replaced", "agent-first"),
        ("Projectious", "replaced", "projectious.work"),
        ("lockup", "defined", None),
        ("nonsense", "unknown", None),
    ],
)
def test_term_status(term: str, status: str, instead: str | None) -> None:
    answer = contract.lookup_term(term)
    assert (answer.status, answer.write_instead) == (status, instead)
    assert answer.found == (status != "unknown")


def test_draft_findings_have_positions_and_no_overlap() -> None:
    check = contract.check_text(
        "Projectious.work builds AI-powered tools.\n"
        "Our cutting\nedge platform is SEAMLESS, for people at\n"
        "projectious.work who are agent-first and unleashed-ish."
    )
    assert [(item.text, item.line, item.column) for item in check.findings] == [
        ("Projectious.work", 1, 1),
        ("AI-powered", 1, 25),
        ("cutting\nedge", 2, 5),
        ("SEAMLESS", 3, 18),
    ]
    assert check.findings[0].instead == "projectious.work"
    assert not check.clean


def test_long_results_are_cut_and_counted() -> None:
    check = contract.check_text("leverage " * (MAX_FINDINGS + 5))
    assert (len(check.findings), check.total) == (MAX_FINDINGS, MAX_FINDINGS + 5)
    assert check.truncated


def test_too_long_text_is_refused() -> None:
    with pytest.raises(ContractError, match="send it in parts"):
        contract.check_text("a" * (MAX_TEXT_LENGTH + 1))


@given(st.text(alphabet=st.sampled_from("AIai-powered leverage\n\t.·&é"), max_size=400))
def test_findings_always_point_at_the_found_text(text: str) -> None:
    check = contract.check_text(text)
    lines = text.split("\n")
    for item in check.findings:
        first_line = item.text.split("\n")[0]
        assert lines[item.line - 1][item.column - 1 :].startswith(first_line)
    assert check.clean == (check.total == 0)
