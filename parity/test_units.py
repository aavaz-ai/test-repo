from units import celsius_to_fahrenheit, fahrenheit_to_celsius


def test_round_trip():
    for c in (-40, 0, 37, 100):
        assert abs(fahrenheit_to_celsius(celsius_to_fahrenheit(c)) - c) < 1e-9


def test_known_points():
    assert celsius_to_fahrenheit(100) == 212
    assert fahrenheit_to_celsius(32) == 0
