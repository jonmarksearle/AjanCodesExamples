from __future__ import annotations
import sys
import types
from dataclasses import dataclass


if "invoices" not in sys.modules:
    invoices_stub = types.ModuleType("invoices")

    @dataclass
    class InvoiceData:  # pragma: no cover - simple test stub
        contact_id: str = ""
        invoice_date: str | None = None
        currency: str = ""
        description: str = ""
        amount: float = 0.0
        stripe_payment_intent_id: str = ""
        application_fee: float = 0.0
        prices_are_incl_tax: bool = True

    invoices_stub.InvoiceData = InvoiceData
    sys.modules["invoices"] = invoices_stub

from processing import can_process_pi


def test_can_process_pi_success() -> None:
    payment_intent = {"status": "succeeded", "id": "pi_123"}
    assert can_process_pi(payment_intent) is True
