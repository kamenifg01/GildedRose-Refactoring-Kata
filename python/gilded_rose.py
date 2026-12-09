# -*- coding: utf-8 -*-
"""Gestion de l'inventaire de l'auberge Gilded Rose.

Chaque jour, `GildedRose.update_quality()` fait vieillir les objets :
  - `sell_in` (jours restants pour vendre l'objet) diminue de 1 ;
  - `quality` (valeur de l'objet) évolue selon le type d'objet.

Organisation du module :
  - une fonction `*_change(item)` par règle métier, qui renvoie la
    *variation* de qualité du jour (ex. -1, +2), sans modifier l'objet ;
  - le dictionnaire `QUALITY_RULES` associe un nom d'objet à sa règle ;
    tout objet absent du dictionnaire suit la règle normale ;
  - `GildedRose._update_item` applique la règle puis borne la qualité
    entre MIN_QUALITY et MAX_QUALITY, à un seul endroit.

Ajouter un nouveau type d'objet = écrire une fonction `*_change` et
l'enregistrer dans `QUALITY_RULES`, sans toucher à la boucle principale.
"""

# Noms exacts des objets ayant une règle particulière.
AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"
CONJURED = "Conjured Mana Cake"

# Bornes de la qualité pour tous les objets sauf Sulfuras (fixé à 80).
MIN_QUALITY = 0
MAX_QUALITY = 50


# ---------------------------------------------------------------------------
# Règles de variation de qualité
#
# Ces fonctions sont appelées APRÈS la décrémentation de `sell_in`.
# « sell_in < 0 » signifie donc « la date de vente est dépassée ».
# Elles ne s'occupent pas des bornes 0..50 : le bornage est fait une seule
# fois dans `GildedRose._update_item`.
# ---------------------------------------------------------------------------

def normal_change(item):
    """Objet normal : perd 1 par jour, 2 une fois la date dépassée."""
    return -2 if item.sell_in < 0 else -1


def aged_brie_change(item):
    """Aged Brie : se bonifie avec le temps (+1, puis +2 après la date)."""
    return 2 if item.sell_in < 0 else 1


def backstage_change(item):
    """Backstage passes : prennent de la valeur à l'approche du concert.

    +1 quand le concert est à plus de 10 jours, +2 à 10 jours ou moins,
    +3 à 5 jours ou moins, puis la qualité tombe à 0 après le concert.
    Les seuils sont `< 10` et `< 5` car `sell_in` a déjà été décrémenté
    (« 10 jours ou moins » avant la décrémentation = « < 10 » après).
    """
    if item.sell_in < 0:
        return -item.quality  # concert passé : le billet ne vaut plus rien
    if item.sell_in < 5:
        return 3
    if item.sell_in < 10:
        return 2
    return 1


def conjured_change(item):
    """Conjured : se dégrade deux fois plus vite qu'un objet normal."""
    return 2 * normal_change(item)


# Table de correspondance nom d'objet -> règle de qualité.
# Les objets qui n'y figurent pas utilisent `normal_change`.
# Sulfuras n'y figure pas : il est traité à part car il ne change jamais.
QUALITY_RULES = {
    AGED_BRIE: aged_brie_change,
    BACKSTAGE_PASSES: backstage_change,
    CONJURED: conjured_change,
}


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        """Fait passer un jour sur tous les objets de l'inventaire."""
        for item in self.items:
            self._update_item(item)

    def _update_item(self, item):
        """Fait passer un jour sur un seul objet."""
        if item.name == SULFURAS:
            return  # objet légendaire : ni sell_in ni quality ne changent

        # 1. Un jour passe.
        item.sell_in -= 1

        # 2. On choisit la règle de l'objet (règle normale par défaut)
        #    et on calcule la nouvelle qualité.
        rule = QUALITY_RULES.get(item.name, normal_change)
        new_quality = item.quality + rule(item)

        # 3. On garde la qualité entre 0 et 50, quelle que soit la règle.
        item.quality = max(MIN_QUALITY, min(MAX_QUALITY, new_quality))


# La classe Item n'est pas modifiée : elle appartient au gobelin (consigne).
class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
