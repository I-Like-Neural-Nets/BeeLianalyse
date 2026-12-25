from beelianalyse.network.build import records
from beelianalyse.network.spec import REJI_CHACKO
from beelianalyse.pipeline.variants import VARIANTS
from tests.helpers import toy_interactions


def test_only_the_sensitivity_variant_uses_reji_chacko():
    d, food = toy_interactions()
    for spec, _, _ in VARIANTS:
        if spec.region is not None:
            assert REJI_CHACKO in spec.drop_databases
            continue
        used = set(records(d, food, spec)["database"])
        assert (REJI_CHACKO in used) == (spec.name == "reji_chacko_dahil"), spec.name
