import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PREFIX = "Al1ranger/length-budget-codebook/" + "a" * 40 + "/fixtures/"
ALPHA = [10, 5, 2, 1, 3]
BETA = [5, 10, 2, 1, 3]
MESSAGE = "ALPHA,ALPHA,ALPHA,BETA,DELTA"


@pytest.fixture
def index(direct_deploy):
    instance = direct_deploy(str(ROOT / "contracts/LengthBudgetCodebook.py"))
    return instance, sys.modules[type(instance._instance).__module__]


def mock(vm, name, counts, tamper=False, max_bits=None):
    body = (ROOT / "fixtures" / (name + ".json")).read_bytes()
    if max_bits is not None:
        body = json.dumps({**json.loads(body), "max_bits": max_bits}).encode()
    path = PREFIX + name + ".json"
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + path) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {}, "body": body + (b" " if tamper else b"")},
    })
    vm.mock_llm(r".*LENGTH BUDGET FREQUENCY EXTRACTION.*", json.dumps({"counts": counts}))
    return path, hashlib.sha256(body).hexdigest()


@pytest.mark.parametrize(("name", "counts", "expected"), [
    ("alpha-heavy", ALPHA, "000100101"),
    ("beta-heavy", BETA, "1001001000101"),
])
def test_report_controls_canonical_round_trip(index, direct_vm, name, counts, expected):
    contract, _ = index
    args = mock(direct_vm, name, counts)
    key = contract.index_report(*args)
    assert key == args[1]
    assert direct_vm.run_validator()
    assert contract.get_report(key)["codebook"]["weighted_bits"] == 43
    assert contract.encode(key, MESSAGE) == expected
    assert contract.decode(key, expected) == MESSAGE.split(",")
    with direct_vm.expect_revert("Invalid codeword sequence"):
        contract.decode(key, "1")
    with direct_vm.expect_revert("Invalid codeword sequence"):
        contract.decode(key, "0" * 25)


def test_validator_checks_counts_and_full_source(index, direct_vm):
    contract, _ = index
    args = mock(direct_vm, "alpha-heavy", ALPHA)
    contract.index_report(*args)
    mock(direct_vm, "alpha-heavy", BETA)
    assert not direct_vm.run_validator()
    mock(direct_vm, "alpha-heavy", ALPHA, tamper=True)
    assert not direct_vm.run_validator()
    assert contract.index_report(*args) == args[1]


def test_unresolved_and_infeasible_reports_do_not_encode(index, direct_vm):
    contract, _ = index
    unknown = contract.index_report(*mock(direct_vm, "alpha-heavy", None))
    infeasible = contract.index_report(*mock(direct_vm, "beta-heavy", BETA, max_bits=2))
    assert contract.get_report(unknown)["codebook"] == {"status": "UNKNOWN"}
    assert contract.get_report(infeasible)["codebook"] == {"status": "INFEASIBLE"}
    with direct_vm.expect_revert("Codebook unavailable"):
        contract.encode(unknown, MESSAGE)


def test_codebooks_match_exhaustive_labelled_length_search(index):
    _, module = index
    for size in range(2, 5):
        symbols = list("ABCD"[:size])
        for limit in range(1, 4):
            lengths = [
                candidate for candidate in product(range(1, limit + 1), repeat=size)
                if sum(2**-length for length in candidate) <= 1
            ]
            for counts in product(range(1, 4), repeat=size):
                actual = module.compile_codebook(symbols, counts, limit)
                if not lengths:
                    assert actual == {"status": "INFEASIBLE"}
                    continue
                expected = min(sum(n * l for n, l in zip(counts, candidate)) for candidate in lengths)
                words = [actual["codes"][symbol] for symbol in symbols]
                assert expected == actual["weighted_bits"] == sum(n * len(word) for n, word in zip(counts, words))
                assert max(map(len, words)) <= limit
                assert all(not second.startswith(first) for i, first in enumerate(words)
                           for j, second in enumerate(words) if i != j)
