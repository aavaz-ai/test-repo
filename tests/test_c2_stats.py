import pytest

from c2_wk.stats import mean


def test_mean_raises_value_error_for_empty_list():
    with pytest.raises(ValueError):
        mean([])
