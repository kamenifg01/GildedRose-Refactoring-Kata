# -*- coding: utf-8 -*-
"""Tests unitaires des règles métier de Gilded Rose.

Une classe de test par type d'objet. Chaque test suit le même schéma :
on crée un objet (nom, sell_in, quality), on fait passer UN jour,
puis on vérifie le résultat. Les valeurs choisies ciblent les cas
limites : date de vente atteinte (sell_in = 0), bornes 0 et 50,
seuils des Backstage passes (11, 10, 5 jours).
"""
import unittest

from gilded_rose import Item, GildedRose


def update_one_day(name, sell_in, quality):
    """Fait passer un jour sur un seul objet et le renvoie."""
    item = Item(name, sell_in, quality)
    GildedRose([item]).update_quality()
    return item


class NormalItemTest(unittest.TestCase):
    """Objet normal : -1 par jour, -2 après la date, jamais négatif."""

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
    """Aged Brie : +1 par jour, +2 après la date, jamais plus de 50."""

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
    """Sulfuras (légendaire) : ni sell_in ni quality ne changent."""

    def test_never_changes(self):
        item = update_one_day("Sulfuras, Hand of Ragnaros", 5, 80)
        self.assertEqual((item.sell_in, item.quality), (5, 80))

    def test_never_changes_even_after_sell_date(self):
        item = update_one_day("Sulfuras, Hand of Ragnaros", -1, 80)
        self.assertEqual((item.sell_in, item.quality), (-1, 80))


class BackstagePassTest(unittest.TestCase):
    """Backstage passes : +1, +2 (<= 10 j), +3 (<= 5 j), 0 après le concert."""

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
    """Conjured : se dégrade deux fois plus vite qu'un objet normal.

    Tests écrits avant le code (TDD) pour la nouvelle fonctionnalité.
    """

    NAME = "Conjured Mana Cake"

    def test_quality_degrades_twice_as_fast_as_normal(self):
        self.assertEqual(update_one_day(self.NAME, 3, 6).quality, 4)

    def test_quality_degrades_by_4_after_sell_date(self):
        self.assertEqual(update_one_day(self.NAME, 0, 10).quality, 6)

    def test_quality_is_never_negative(self):
        self.assertEqual(update_one_day(self.NAME, 0, 3).quality, 0)


if __name__ == "__main__":
    unittest.main()
