import pandas as pd

from beelianalyse.analysis.label_variants import LABELS, label_variants


def test_label_variants_move_only_intended_plants():
    p = pd.DataFrame({
        "plant": ["elma", "ot", "kayitsiz", "sus", "bogurtlen", "cicek", "nane"],
        "food_class": ["gida", "gida", "diger", "diger", "diger", "gida", "belirsiz"],
        "food_uses": ["fruit", "vegetable", None, None, None, "fruit;vegetable", "flavoring"],
        "other_uses": [None, None, None, "ENVIRON", "WEED", None, None],
    })
    audit = pd.DataFrame({"plant": ["bogurtlen", "cicek", "sus"],
                          "degerlendirme": ["yanlis", "yanlis", "sinirda"],
                          "oneri": ["gida", "belirsiz", "gida"]})
    kind = pd.DataFrame({"plant": ["elma", "ot", "cicek"],
                         "tur": ["urun", "yabani_az", "yabani_az"]})
    t = label_variants(p, audit, kind)
    t.index = p["plant"]
    assert list(t.columns) == list(LABELS)

    def groups(col):
        s = t[col]
        return set(s.index[s.fillna(False)]), set(s.index[s.eq(False).fillna(False)])

    others = {"kayitsiz", "sus", "bogurtlen"}
    assert groups("ana") == ({"elma", "ot", "cicek"}, others)
    assert groups("denetim") == ({"elma", "ot", "bogurtlen"}, {"kayitsiz", "sus"})
    assert groups("kayitsiz_disarida") == ({"elma", "ot", "cicek"}, {"sus", "bogurtlen"})
    assert groups("yalniz_sebze_disarida") == ({"elma", "cicek"}, others)
    assert groups("urun") == ({"elma"}, others)
    assert groups("urun_kayitsiz_disarida") == ({"elma"}, {"sus", "bogurtlen"})
    assert groups("yabani") == ({"ot", "cicek"}, others)
    assert t.loc["nane"].isna().all()
