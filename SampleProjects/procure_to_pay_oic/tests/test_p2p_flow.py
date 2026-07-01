#!/usr/bin/env python3
"""Smoke tests for the Procure-to-Pay OIC sample flow."""

from __future__ import annotations

import importlib.util
import json
import sys
from copy import deepcopy
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
RUNNER_PATH = PROJECT_DIR / "scripts" / "run_p2p_flow.py"
PAYLOAD_PATH = PROJECT_DIR / "payloads" / "requisition_to_payment_success.json"
EXPECTED_PATH = PROJECT_DIR / "tests" / "expected_success_response.json"


def load_runner():
    spec = importlib.util.spec_from_file_location("run_p2p_flow", RUNNER_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    sys.modules["run_p2p_flow"] = module
    spec.loader.exec_module(module)
    return module


def assert_equal(actual, expected, message):
    if actual != expected:
        raise AssertionError(f"{message}: expected {expected!r}, got {actual!r}")


def test_success_flow():
    runner = load_runner()
    payload = json.loads(PAYLOAD_PATH.read_text(encoding="utf-8"))
    expected = json.loads(EXPECTED_PATH.read_text(encoding="utf-8"))
    response = runner.run_flow(payload)

    assert_equal(response["status"], expected["status"], "status")
    assert_equal(response["stepResults"]["approval"]["status"], expected["approvalStatus"], "approval status")
    assert_equal(response["stepResults"]["supplierAcknowledgment"]["supplierStatus"], expected["supplierStatus"], "supplier status")
    assert_equal(response["stepResults"]["invoiceValidation"]["matchStatus"], expected["matchStatus"], "match status")
    assert_equal(response["stepResults"]["payment"]["status"], expected["paymentStatus"], "payment status")
    assert_equal(response["stepResults"]["accounting"]["status"], expected["accountingStatus"], "accounting status")
    assert_equal(response["approvalRequired"], expected["approvalRequired"], "approval required")
    assert_equal(response["financials"]["invoiceAmount"], expected["totalAmount"], "invoice amount")
    assert_equal(len(response["auditEvents"]), 8, "audit event count")


def test_three_way_match_fault():
    runner = load_runner()
    payload = json.loads(PAYLOAD_PATH.read_text(encoding="utf-8"))
    bad_payload = deepcopy(payload)
    bad_payload["requestId"] = "P2P-REQ-MISMATCH"
    bad_payload["invoice"]["lines"][0]["quantity"] = 3

    response = runner.run_flow(bad_payload)
    assert_equal(response["status"], "P2P_FAILED", "mismatch status")
    assert_equal(response["failedStep"], "INVOICE_VALIDATION", "failed step")
    assert_equal(response["fault"]["code"], "THREE_WAY_MATCH_FAILED", "fault code")


def main() -> int:
    test_success_flow()
    test_three_way_match_fault()
    print("P2P OIC sample tests passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
