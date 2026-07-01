from app.services.pricing import calculate_total


def test_calculate_total_without_discount() -> None:
    assert calculate_total(10.0, 2) == 20.0


def test_calculate_total_with_discount() -> None:
    assert calculate_total(100.0, 1, "WELCOME10") == 90.0


def test_negative_quantity_is_rejected() -> None:
    try:
        calculate_total(10.0, -1)
    except ValueError as exc:
        assert "quantity" in str(exc)
    else:
        raise AssertionError("negative quantity should fail")


def test_zero_quantity_current_demo_behavior() -> None:
    """Current behavior is intentionally wrong and documented for the demo.

    A real fix should change this test to expect a ValueError.
    """
    assert calculate_total(10.0, 0, "WELCOME10") == 0.0
