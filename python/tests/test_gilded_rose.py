# -*- coding: utf-8 -*-
import unittest

from gilded_rose import Item, GildedRose


def update_one_day(name, sell_in, quality):
    """Fait passer un jour sur un seul objet et le renvoie."""
    item = Item(name, sell_in, quality)
    GildedRose([item]).update_quality()
    return item


class NormalItemTest(unittest.TestCase):
    def test_quality_and_sell_in_decrease_by_one(self):
        item = update_one_day("Normal", 5, 10)
        self.assertEqual((item.sell_in, item.quality), (4, 9))

    def test_quality_degrades_twice_as_fast_after_sell_date(self):
        item = update_one_day("Normal", 0, 10)
        self.assertEqual(item.quality, 8)

    def test_quality_is_never_negative(self):
        item = update_one_day("Normal", 0, 0)
        self.assertEqual(item.quality, 0)


class AgedBrieTest(unittest.TestCase):
    def test_quality_increases(self):
        item = update_one_day("Aged Brie", 2, 0)
        self.assertEqual(item.quality, 1)

    def test_quality_increases_twice_as_fast_after_sell_date(self):
        item = update_one_day("Aged Brie", 0, 10)
        self.assertEqual(item.quality, 12)

    def test_quality_never_exceeds_50(self):
        item = update_one_day("Aged Brie", 5, 50)
        self.assertEqual(item.quality, 50)


class SulfurasTest(unittest.TestCase):
    def test_never_changes(self):
        item = update_one_day("Sulfuras, Hand of Ragnaros", 5, 80)
        self.assertEqual((item.sell_in, item.quality), (5, 80))

    def test_never_changes_even_after_sell_date(self):
        item = update_one_day("Sulfuras, Hand of Ragnaros", -1, 80)
        self.assertEqual((item.sell_in, item.quality), (-1, 80))


class BackstagePassTest(unittest.TestCase):
    NAME = "Backstage passes to a TAFKAL80ETC concert"

    def test_increases_by_1_when_more_than_10_days(self):
        self.assertEqual(update_one_day(self.NAME, 11, 20).quality, 21)

    def test_increases_by_2_when_10_days_or_less(self):
        self.assertEqual(update_one_day(self.NAME, 10, 20).quality, 22)

    def test_increases_by_3_when_5_days_or_less(self):
        self.assertEqual(update_one_day(self.NAME, 5, 20).quality, 23)

    def test_drops_to_0_after_concert(self):
        self.assertEqual(update_one_day(self.NAME, 0, 20).quality, 0)

    def test_quality_never_exceeds_50(self):
        self.assertEqual(update_one_day(self.NAME, 5, 49).quality, 50)

class ConjuredItemTest(unittest.TestCase):
    NAME = "Conjured Mana Cake"

    def test_quality_degrades_twice_as_fast_as_normal(self):
        self.assertEqual(update_one_day(self.NAME, 3, 6).quality, 4)

    def test_quality_degrades_by_4_after_sell_date(self):
        self.assertEqual(update_one_day(self.NAME, 0, 10).quality, 6)

    def test_quality_is_never_negative(self):
        self.assertEqual(update_one_day(self.NAME, 0, 3).quality, 0)

if __name__ == "__main__":
    unittest.main()