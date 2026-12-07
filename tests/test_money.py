from shared_lib.money import cents, format_cents


def test_round_trip():
    assert cents("12.34") == 1234 and cents("7") == 700 and format_cents(1234) == "12.34"
