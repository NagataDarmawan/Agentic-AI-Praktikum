from datetime import date, timedelta
from app.agent.guardrails import evaluate_booking_guardrail


def test_booking_guardrail_flags_over_seven_days():
    future_date = (date.today() + timedelta(days=10)).isoformat()
    need_hitl, reason = evaluate_booking_guardrail(
        {"nim": "2301001", "name": "Raka", "fine_amount": 0},
        start_hour=9,
        end_hour=11,
        booking_date=future_date,
    )
    assert need_hitl is True
    assert "7 hari" in reason


def test_booking_guardrail_allows_within_seven_days():
    near_date = (date.today() + timedelta(days=3)).isoformat()
    need_hitl, reason = evaluate_booking_guardrail(
        {"nim": "2301001", "name": "Raka", "fine_amount": 0},
        start_hour=9,
        end_hour=11,
        booking_date=near_date,
    )
    assert need_hitl is False
    assert reason == ""