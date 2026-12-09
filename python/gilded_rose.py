# -*- coding: utf-8 -*-

# -*- coding: utf-8 -*-

AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"
CONJURED = "Conjured Mana Cake"

MIN_QUALITY = 0
MAX_QUALITY = 50


def normal_change(item):
    return -2 if item.sell_in < 0 else -1


def aged_brie_change(item):
    return 2 if item.sell_in < 0 else 1


def backstage_change(item):
    if item.sell_in < 0:
        return -item.quality  # concert passé : le billet ne vaut plus rien
    if item.sell_in < 5:
        return 3
    if item.sell_in < 10:
        return 2
    return 1

def conjured_change(item):
    return 2*normal_change(item)  # se dégrade deux fois plus vite que les objets normaux


QUALITY_RULES = {
    AGED_BRIE: aged_brie_change,
    BACKSTAGE_PASSES: backstage_change,
    CONJURED: conjured_change
}


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            self._update_item(item)

    def _update_item(self, item):
        if item.name == SULFURAS:
            return  # objet légendaire : ne change jamais
        item.sell_in -= 1
        rule = QUALITY_RULES.get(item.name, normal_change)
        new_quality = item.quality + rule(item)
        item.quality = max(MIN_QUALITY, min(MAX_QUALITY, new_quality))


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
