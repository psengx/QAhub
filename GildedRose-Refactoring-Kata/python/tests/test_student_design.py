import pytest
from gilded_rose import Item, GildedRose


@pytest.mark.parametrize(
    "sell_in, expected_sell_in, expected_quality",
    [
        (11, 10, 21),  # T06: до порога 10, прибавка +1
        (10, 9, 22),    # T07: от 10 до 6 включительно, прибавка +2
    ],
    ids=["T06-backstage-11", "T07-backstage-10"],
)
def test_backstage_passes_threshold_11_10(sell_in, expected_sell_in, expected_quality):
    item = Item("Backstage passes to a TAFKAL80ETC concert", sell_in, 20)
    shop = GildedRose([item])

    shop.update_quality()

    assert item.sell_in == expected_sell_in
    assert item.quality == expected_quality



def test_ordinary_item_at_expiry_boundary_T03():
    item = Item("Bread", 0, 10)
    shop = GildedRose([item])

    shop.update_quality()

    assert item.sell_in == -1
    assert item.quality == 8



def test_conjured_item_loses_quality_twice_as_fast_T09():
    item = Item("Conjured Mana Cake", 5, 10)
    shop = GildedRose([item])

    shop.update_quality()

    assert item.sell_in == 4
    assert item.quality == 8
