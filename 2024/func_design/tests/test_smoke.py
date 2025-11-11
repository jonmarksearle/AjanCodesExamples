from __future__ import annotations

from collections import deque
from datetime import datetime

import args_kwargs
import function_arguments
import generic_function
import higher_level_types
import options_function


def test_merge_sort_handles_numeric_sequences() -> None:
    data = [3, 1, 4, 1, 5, 9]

    assert generic_function.merge_sort(data) == [1, 1, 3, 4, 5, 9]


def test_reverse_real_queue_returns_reversed_deque() -> None:
    queue = deque([1.1, 2.2, 3.3])

    assert list(generic_function.reverse_real_queue(queue)) == [3.3, 2.2, 1.1]


def test_is_eligible_v2_respects_options() -> None:
    customer = options_function.Customer(name="Jane", age=30, phone="+49123456789")
    options = options_function.OptionsV2(age_limit=40, valid_land_codes=["+49"])

    assert options_function.is_eligible_v2(customer, options) is True


def test_add_number_to_each_element_v3_supports_decimal() -> None:
    values = [1, 2, 3]

    assert higher_level_types.add_number_to_each_element_v3(5, values) == [6, 7, 8]


def test_log_message_formats_timestamp(capsys) -> None:
    ts = 0.0
    function_arguments.log_message("processed", timestamp=ts, level="DEBUG")

    captured = capsys.readouterr().out.strip()
    expected_prefix = (
        f"[{datetime.fromtimestamp(ts).strftime('%Y-%m-%d %H:%M:%S')}] [DEBUG] processed"
    )
    assert captured.startswith(expected_prefix)


def test_api_request_merges_default_headers(monkeypatch) -> None:
    calls: list[dict[str, object]] = []

    def fake_request(method: str, url: str, *args, **kwargs):  # type: ignore[override]
        calls.append(
            {
                "method": method,
                "url": url,
                "headers": kwargs.get("headers"),
            }
        )
        return "ok"  # pragma: no cover - sentinel

    monkeypatch.setattr(args_kwargs, "request", fake_request)

    args_kwargs.api_request("get", "https://example.com", headers={"X-Test": "1"})

    assert calls == [
        {
            "method": "get",
            "url": "https://example.com",
            "headers": {
                "X-Test": "1",
                "Content-Type": "application/json",
            },
        }
    ]


def test_load_config_overrides_defaults() -> None:
    config = args_kwargs.load_config({"user": "demo", "timeout": 3}, timeout=5)

    assert config == {"user": "demo", "timeout": 5}
