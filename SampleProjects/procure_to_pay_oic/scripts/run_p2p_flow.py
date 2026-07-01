#!/usr/bin/env python3
"""Run the local Procure-to-Pay with OIC sample flow."""

from __future__ import annotations

import argparse
import json
from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4


PROJECT_DIR = Path(__file__).resolve().parents[1]
CONFIG_PATH = PROJECT_DIR / "config" / "p2p_flow_config.json"
MANIFEST_PATH = PROJECT_DIR / "integrations" / "oic_integration_manifest.json"


class P2PFault(Exception):
    def __init__(self, step: str, code: str, message: str, retryable: bool = False):
        super().__init__(message)
        self.step = step
        self.code = code
        self.message = message
        self.retryable = retryable


@dataclass
class FlowContext:
    request: dict[str, Any]
    config: dict[str, Any]
    manifest: dict[str, Any]
    write_runtime: bool

    def __post_init__(self) -> None:
        self.events: list[dict[str, Any]] = []
        self.correlation_id = self.request.get("correlationId") or f"P2P-CORR-{uuid4().hex[:12].upper()}"


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def money(value: float) -> float:
    return round(float(value), 2)


def append_jsonl(path: Path, record: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, sort_keys=True) + "\n")


def integration_for_step(ctx: FlowContext, step: str) -> dict[str, Any]:
    for item in ctx.manifest.get("integrations", []):
        if item.get("step") == step:
            return item
    raise P2PFault(step, "INTEGRATION_NOT_CONFIGURED", f"No OIC integration manifest entry for {step}")


def emit_event(ctx: FlowContext, step: str, status: str, details: dict[str, Any]) -> None:
    integration = integration_for_step(ctx, step)
    event = {
        "eventId": f"P2P-EVT-{uuid4().hex.upper()}",
        "timestamp": now(),
        "correlationId": ctx.correlation_id,
        "step": step,
        "status": status,
        "integrationId": integration.get("id"),
        "integrationName": integration.get("name"),
        "adapterPattern": integration.get("adapterPattern"),
        "businessIdentifiers": details,
    }
    ctx.events.append(event)
    if ctx.write_runtime:
        audit_path = Path(ctx.config["observability"]["auditLog"])
        append_jsonl(PROJECT_DIR.parents[1] / audit_path if not audit_path.is_absolute() else audit_path, event)


def capture_fault(ctx: FlowContext, fault: P2PFault) -> dict[str, Any]:
    fault_record = {
        "errorId": f"P2P-ERR-{uuid4().hex.upper()}",
        "timestamp": now(),
        "correlationId": ctx.correlation_id,
        "requestId": ctx.request.get("requestId"),
        "step": fault.step,
        "code": fault.code,
        "message": fault.message,
        "retryable": fault.retryable,
        "payloadSnapshot": ctx.request,
        "recommendedAction": "Correct payload or source transaction and replay from the failed step.",
    }
    if ctx.write_runtime:
        error_path = Path(ctx.config["errorHandling"]["errorTable"])
        append_jsonl(PROJECT_DIR.parents[1] / error_path if not error_path.is_absolute() else error_path, fault_record)
    return fault_record


def calculate_line_total(lines: list[dict[str, Any]], qty_key: str = "quantity") -> float:
    return money(sum(float(line[qty_key]) * float(line["unitPrice"]) for line in lines))


def validate_requisition(ctx: FlowContext) -> dict[str, Any]:
    step = "REQUISITION_CREATION"
    req = ctx.request.get("requisition") or {}
    required = ["requisitionNumber", "businessUnit", "requester", "costCenter", "currency", "supplier", "lines"]
    missing = [field for field in required if not req.get(field)]
    if missing:
        raise P2PFault(step, "REQUISITION_MISSING_FIELDS", f"Missing requisition fields: {', '.join(missing)}")
    if not req["lines"]:
        raise P2PFault(step, "REQUISITION_EMPTY_LINES", "Requisition must include at least one line")
    for line in req["lines"]:
        if float(line.get("quantity", 0)) <= 0 or float(line.get("unitPrice", 0)) <= 0:
            raise P2PFault(step, "REQUISITION_INVALID_LINE", f"Invalid quantity or price on line {line.get('lineNumber')}")

    total = calculate_line_total(req["lines"])
    result = {
        "requisitionNumber": req["requisitionNumber"],
        "businessUnit": req["businessUnit"],
        "requester": req["requester"],
        "supplierNumber": req["supplier"]["supplierNumber"],
        "lineCount": len(req["lines"]),
        "lineAmount": total,
        "currency": req["currency"],
    }
    emit_event(ctx, step, "VALIDATED", result)
    return result


def route_approval(ctx: FlowContext, requisition: dict[str, Any]) -> dict[str, Any]:
    step = "APPROVAL_WORKFLOW"
    total = requisition["lineAmount"]
    rule = None
    for candidate in ctx.config["approvalRules"]:
        min_amount = float(candidate.get("minAmount", 0))
        max_amount = float(candidate.get("maxAmount", float("inf")))
        if min_amount <= total <= max_amount:
            rule = candidate
            break
    if not rule:
        raise P2PFault(step, "APPROVAL_RULE_NOT_FOUND", f"No approval rule found for amount {total}")

    approved = bool(rule.get("autoApproveInDryRun")) or ctx.request.get("mode") == "ANALYZE_ONLY"
    result = {
        "approvalRuleId": rule["ruleId"],
        "approvalRequired": not approved,
        "status": "APPROVED" if approved else "PENDING_APPROVAL",
        "approvers": rule["approvers"],
        "amount": total,
    }
    emit_event(ctx, step, result["status"], result)
    if not approved:
        raise P2PFault(step, "APPROVAL_REQUIRED", "Human approval is required before PO creation")
    return result


def create_purchase_order(ctx: FlowContext, requisition: dict[str, Any]) -> dict[str, Any]:
    step = "PURCHASE_ORDER_CREATION"
    req = ctx.request["requisition"]
    po_number = f"PO-{req['requisitionNumber'].split('-')[-1]}"
    po = {
        "purchaseOrderNumber": po_number,
        "requisitionNumber": req["requisitionNumber"],
        "businessUnit": req["businessUnit"],
        "supplier": req["supplier"],
        "shipToLocation": req.get("shipToLocation"),
        "currency": req["currency"],
        "paymentTerms": req["supplier"].get("paymentTerms", "Net 30"),
        "lines": deepcopy(req["lines"]),
        "poAmount": requisition["lineAmount"],
    }
    emit_event(ctx, step, "PO_CREATED", {
        "requisitionNumber": po["requisitionNumber"],
        "purchaseOrderNumber": po["purchaseOrderNumber"],
        "supplierNumber": po["supplier"]["supplierNumber"],
        "poAmount": po["poAmount"],
    })
    return po


def acknowledge_supplier(ctx: FlowContext, po: dict[str, Any]) -> dict[str, Any]:
    step = "SUPPLIER_ACKNOWLEDGMENT"
    ack = ctx.request.get("supplierAcknowledgment") or {}
    status = ack.get("supplierStatus")
    if status != "ACCEPTED":
        raise P2PFault(step, "SUPPLIER_REJECTED_PO", f"Supplier acknowledgment status is {status}", retryable=True)
    accepted_lines = [{"lineNumber": line["lineNumber"], "status": "ACCEPTED"} for line in po["lines"]]
    result = {
        "acknowledgmentNumber": ack["acknowledgmentNumber"],
        "purchaseOrderNumber": po["purchaseOrderNumber"],
        "supplierStatus": status,
        "confirmedDeliveryDate": ack.get("confirmedDeliveryDate"),
        "acceptedLines": accepted_lines,
        "dispatchFormat": po["supplier"].get("acknowledgmentChannel", "JSON"),
    }
    emit_event(ctx, step, "ACCEPTED", {
        "purchaseOrderNumber": po["purchaseOrderNumber"],
        "supplierNumber": po["supplier"]["supplierNumber"],
        "acknowledgmentNumber": result["acknowledgmentNumber"],
    })
    return result


def record_receipt(ctx: FlowContext, po: dict[str, Any]) -> dict[str, Any]:
    step = "GOODS_SERVICE_RECEIPT"
    receipt = ctx.request.get("receipt") or {}
    received_lines = receipt.get("receivedLines") or []
    by_line = {line["lineNumber"]: float(line["quantityReceived"]) for line in received_lines}
    for po_line in po["lines"]:
        if by_line.get(po_line["lineNumber"], 0) <= 0:
            raise P2PFault(step, "RECEIPT_MISSING_LINE", f"No receipt quantity for PO line {po_line['lineNumber']}")
    result = {
        "receiptNumber": receipt["receiptNumber"],
        "purchaseOrderNumber": po["purchaseOrderNumber"],
        "receiptDate": receipt.get("receiptDate"),
        "receivedLines": received_lines,
    }
    emit_event(ctx, step, "RECEIPT_RECORDED", {
        "purchaseOrderNumber": po["purchaseOrderNumber"],
        "receiptNumber": result["receiptNumber"],
        "receivedLineCount": len(received_lines),
    })
    return result


def validate_invoice(ctx: FlowContext, po: dict[str, Any], receipt: dict[str, Any]) -> dict[str, Any]:
    step = "INVOICE_VALIDATION"
    invoice = ctx.request.get("invoice") or {}
    rules = ctx.config["matchingRules"]
    if invoice.get("supplierNumber") != po["supplier"]["supplierNumber"]:
        raise P2PFault(step, "SUPPLIER_MISMATCH", "Invoice supplier does not match purchase order supplier", retryable=True)

    po_lines = {line["lineNumber"]: line for line in po["lines"]}
    receipt_lines = {line["lineNumber"]: line for line in receipt["receivedLines"]}
    mismatches: list[str] = []
    invoice_line_amount = calculate_line_total(invoice.get("lines", []))
    po_line_amount = po["poAmount"]

    for inv_line in invoice.get("lines", []):
        line_number = inv_line["lineNumber"]
        po_line = po_lines.get(line_number)
        receipt_line = receipt_lines.get(line_number)
        if not po_line:
            mismatches.append(f"Invoice line {line_number} not found on PO")
            continue
        if not receipt_line:
            mismatches.append(f"Invoice line {line_number} has no receipt")
            continue

        if float(inv_line["quantity"]) != float(receipt_line["quantityReceived"]):
            mismatches.append(f"Quantity mismatch on line {line_number}")

        price_delta_pct = abs(float(inv_line["unitPrice"]) - float(po_line["unitPrice"])) / float(po_line["unitPrice"]) * 100
        if price_delta_pct > float(rules["unitPriceTolerancePercent"]):
            mismatches.append(f"Unit price mismatch on line {line_number}")

    amount_delta = abs(invoice_line_amount - po_line_amount)
    if amount_delta > float(rules["invoiceAmountTolerance"]):
        mismatches.append(f"Invoice line amount {invoice_line_amount} differs from PO amount {po_line_amount}")

    if mismatches and rules.get("blockPaymentOnMismatch", True):
        raise P2PFault(step, "THREE_WAY_MATCH_FAILED", "; ".join(mismatches), retryable=True)

    total_invoice_amount = money(invoice_line_amount + float(invoice.get("taxAmount", 0)))
    result = {
        "invoiceNumber": invoice["invoiceNumber"],
        "purchaseOrderNumber": po["purchaseOrderNumber"],
        "receiptNumber": receipt["receiptNumber"],
        "matchType": rules["defaultMatchType"],
        "matchStatus": "MATCHED" if not mismatches else "MATCHED_WITH_WARNINGS",
        "lineAmount": invoice_line_amount,
        "taxAmount": money(invoice.get("taxAmount", 0)),
        "invoiceAmount": total_invoice_amount,
        "mismatches": mismatches,
    }
    emit_event(ctx, step, result["matchStatus"], {
        "invoiceNumber": invoice["invoiceNumber"],
        "purchaseOrderNumber": po["purchaseOrderNumber"],
        "receiptNumber": receipt["receiptNumber"],
        "invoiceAmount": total_invoice_amount,
    })
    return result


def process_payment(ctx: FlowContext, invoice: dict[str, Any]) -> dict[str, Any]:
    step = "PAYMENT_PROCESSING"
    payment = ctx.request.get("payment") or {}
    if invoice["matchStatus"] not in ("MATCHED", "MATCHED_WITH_WARNINGS"):
        raise P2PFault(step, "INVOICE_NOT_APPROVED", "Payment cannot run before invoice approval")
    result = {
        "paymentReference": f"PAY-{invoice['invoiceNumber'].split('-')[-1]}",
        "invoiceNumber": invoice["invoiceNumber"],
        "paymentAmount": invoice["invoiceAmount"],
        "paymentMethod": payment.get("paymentMethod", "ACH"),
        "paymentDate": payment.get("paymentDate"),
        "bankAccountToken": payment.get("bankAccountToken"),
        "bankBatchId": f"BANK-BATCH-{uuid4().hex[:8].upper()}",
        "status": "PAYMENT_DISPATCHED",
    }
    emit_event(ctx, step, "PAYMENT_DISPATCHED", {
        "invoiceNumber": result["invoiceNumber"],
        "paymentReference": result["paymentReference"],
        "bankBatchId": result["bankBatchId"],
        "paymentAmount": result["paymentAmount"],
    })
    return result


def post_accounting(ctx: FlowContext, invoice: dict[str, Any], payment: dict[str, Any]) -> dict[str, Any]:
    step = "ACCOUNTING_CLOSURE"
    accounting = ctx.request.get("accounting") or {}
    amount = invoice["invoiceAmount"]
    journal_batch = f"P2P-JRN-{ctx.request['requisition']['requisitionNumber'].split('-')[-1]}"
    result = {
        "journalBatch": journal_batch,
        "ledger": accounting.get("ledger"),
        "status": "CLOSED",
        "entries": [
            {
                "event": "INVOICE_ACCOUNTING",
                "account": accounting.get("expenseAccount"),
                "debit": amount,
                "credit": 0
            },
            {
                "event": "INVOICE_ACCOUNTING",
                "account": accounting.get("apLiabilityAccount"),
                "debit": 0,
                "credit": amount
            },
            {
                "event": "PAYMENT_ACCOUNTING",
                "account": accounting.get("apLiabilityAccount"),
                "debit": amount,
                "credit": 0
            },
            {
                "event": "PAYMENT_ACCOUNTING",
                "account": accounting.get("cashAccount"),
                "debit": 0,
                "credit": amount
            }
        ],
        "paymentReference": payment["paymentReference"],
    }
    emit_event(ctx, step, "CLOSED", {
        "invoiceNumber": invoice["invoiceNumber"],
        "paymentReference": payment["paymentReference"],
        "journalBatch": journal_batch,
    })
    return result


def run_flow(request: dict[str, Any], write_runtime: bool = False) -> dict[str, Any]:
    ctx = FlowContext(
        request=request,
        config=load_json(CONFIG_PATH),
        manifest=load_json(MANIFEST_PATH),
        write_runtime=write_runtime,
    )
    try:
        requisition = validate_requisition(ctx)
        approval = route_approval(ctx, requisition)
        po = create_purchase_order(ctx, requisition)
        supplier_ack = acknowledge_supplier(ctx, po)
        receipt = record_receipt(ctx, po)
        invoice = validate_invoice(ctx, po, receipt)
        payment = process_payment(ctx, invoice)
        accounting = post_accounting(ctx, invoice, payment)

        return {
            "requestId": request.get("requestId"),
            "conversationId": request.get("conversationId"),
            "capabilityCode": request.get("capabilityCode", "PROCURE_TO_PAY_OIC_FLOW"),
            "mode": request.get("mode", "DRY_RUN"),
            "correlationId": ctx.correlation_id,
            "status": "P2P_COMPLETED",
            "summary": "Procure-to-pay flow completed through accounting closure in dry-run mode.",
            "approvalRequired": approval["approvalRequired"],
            "businessIdentifiers": {
                "requisitionNumber": requisition["requisitionNumber"],
                "purchaseOrderNumber": po["purchaseOrderNumber"],
                "acknowledgmentNumber": supplier_ack["acknowledgmentNumber"],
                "receiptNumber": receipt["receiptNumber"],
                "invoiceNumber": invoice["invoiceNumber"],
                "paymentReference": payment["paymentReference"],
                "journalBatch": accounting["journalBatch"],
            },
            "financials": {
                "currency": requisition["currency"],
                "requisitionLineAmount": requisition["lineAmount"],
                "invoiceAmount": invoice["invoiceAmount"],
                "paymentAmount": payment["paymentAmount"],
            },
            "stepResults": {
                "requisition": requisition,
                "approval": approval,
                "purchaseOrder": po,
                "supplierAcknowledgment": supplier_ack,
                "receipt": receipt,
                "invoiceValidation": invoice,
                "payment": payment,
                "accounting": accounting,
            },
            "auditEvents": ctx.events,
            "oicIntegrations": [
                {
                    "id": item["id"],
                    "name": item["name"],
                    "step": item["step"],
                    "adapterPattern": item["adapterPattern"],
                    "canonicalObject": item["canonicalObject"],
                }
                for item in ctx.manifest.get("integrations", [])
            ],
        }
    except P2PFault as fault:
        fault_record = capture_fault(ctx, fault)
        return {
            "requestId": request.get("requestId"),
            "conversationId": request.get("conversationId"),
            "capabilityCode": request.get("capabilityCode", "PROCURE_TO_PAY_OIC_FLOW"),
            "mode": request.get("mode", "DRY_RUN"),
            "correlationId": ctx.correlation_id,
            "status": "P2P_FAILED",
            "summary": f"P2P flow stopped at {fault.step}: {fault.message}",
            "approvalRequired": fault.code == "APPROVAL_REQUIRED",
            "failedStep": fault.step,
            "fault": fault_record,
            "auditEvents": ctx.events,
        }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the Procure-to-Pay OIC sample flow")
    parser.add_argument("--request", required=True, help="Path to P2P request JSON")
    parser.add_argument("--write-runtime", action="store_true", help="Write audit events and error records under runtime/")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    request = load_json(Path(args.request))
    response = run_flow(request, write_runtime=args.write_runtime)
    print(json.dumps(response, indent=2))
    return 0 if response["status"] == "P2P_COMPLETED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
