from beelianalyse.data.foodplants import binomial_key


def test_binomial_key():
    assert binomial_key("Fragaria x ananassa") == "fragaria ananassa"
    assert binomial_key("Fragaria ×ananassa") == "fragaria ananassa"
    assert binomial_key("Brassica oleracea var. capitata") == "brassica oleracea"
    assert binomial_key("Rosa") is None
