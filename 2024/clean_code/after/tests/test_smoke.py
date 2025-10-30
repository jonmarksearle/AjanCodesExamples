from __future__ import annotations

import main
import stripe_api_helpers
from invoices import InvoiceDelivery


def test_create_invoice_happy_path(monkeypatch) -> None:
    payment_intent = {"id": "pi_123"}
    sentinel_invoice_data = object()
    send_calls: list[tuple[object, InvoiceDelivery]] = []
    booked: list[object] = []

    # Patch helper functions so we can assert orchestration without touching IO.
    monkeypatch.setattr(
        main,
        "construct_invoice_data_from_stripe",
        lambda pi: sentinel_invoice_data,
    )

    def fake_create_and_send(data: object, delivery: InvoiceDelivery) -> dict[str, str]:
        send_calls.append((data, delivery))
        return {"id": "inv-123"}

    monkeypatch.setattr(main, "create_and_send_invoice", fake_create_and_send)
    monkeypatch.setattr(main, "book_invoice", lambda invoice: booked.append(invoice))

    main.create_invoice(payment_intent)  # type: ignore[arg-type]

    assert send_calls == [(sentinel_invoice_data, InvoiceDelivery.EMAIL)]
    assert booked == [{"id": "inv-123"}]


def test_get_successful_payment_intents_filters(monkeypatch) -> None:
    monkeypatch.setattr(stripe_api_helpers, "compute_timestamp", lambda hours: 123)

    def fake_list(cls: type, **kwargs):
        assert kwargs == {"created": {"gte": 123}}
        return [
            {"status": "succeeded", "id": "pi_good"},
            {"status": "processing", "id": "pi_skip"},
        ]

    monkeypatch.setattr(
        stripe_api_helpers.stripe.PaymentIntent,
        "list",
        classmethod(fake_list),
    )

    result = stripe_api_helpers.get_successful_payment_intents(6)

    assert result == [{"status": "succeeded", "id": "pi_good"}]
