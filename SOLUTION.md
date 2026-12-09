
# Gilded Rose : ma solution, expliquée simplement

Ce document explique **ce que j'ai fait**, **pourquoi**, et **comment le vérifier**.
Il est écrit pour être compris par n'importe qui, même sans être développeur.
Le code se trouve dans le dossier [`python/`](python/).

> Le README d'origine du kata n'a pas été modifié. Tout ce qui concerne ma solution est ici.

## Sommaire

1. [L'histoire : une auberge et des objets qui vieillissent](#1-lhistoire--une-auberge-et-des-objets-qui-vieillissent)
2. [Les règles, dans un tableau](#2-les-règles-dans-un-tableau)
3. [Le problème de départ](#3-le-problème-de-départ)
4. [Quatre mots à connaître (avec des images simples)](#4-quatre-mots-à-connaître-avec-des-images-simples)
5. [Ce que j'ai fait, étape par étape](#5-ce-que-jai-fait-étape-par-étape)
6. [Comment le code fonctionne maintenant](#6-comment-le-code-fonctionne-maintenant)
7. [Lancer les tests (Windows)](#7-lancer-les-tests-windows)
8. [Contraintes respectées](#8-contraintes-respectées)
9. [Ce que je ferais ensuite](#9-ce-que-je-ferais-ensuite)
10. [Temps passé](#10-temps-passé)

## 1. L'histoire : une auberge et des objets qui vieillissent

Imagine une petite auberge, la **Gilded Rose**, tenue par une aubergiste nommée Allison.
Elle vend des objets magiques : des épées, des fromages, des billets de concert...

Chaque objet a deux nombres collés dessus, comme une étiquette :

| Étiquette | Ce que ça veut dire | Exemple |
|---|---|---|
| `sell_in` | Le nombre de **jours qu'il reste** pour vendre l'objet | `sell_in = 3` : il reste 3 jours |
| `quality` | La **valeur** de l'objet (plus c'est haut, mieux c'est) | `quality = 20` |

Chaque soir, quand l'auberge ferme, un programme passe sur tous les objets et met à jour
ces deux nombres : c'est la méthode `update_quality()`. C'est exactement comme si,
chaque nuit, quelqu'un passait dans les rayons avec un crayon pour corriger les étiquettes.

## 2. Les règles, dans un tableau

La règle de base : chaque jour, **`sell_in` baisse de 1** (il reste un jour de moins).
Ensuite, la `quality` change différemment selon le type d'objet :

| Objet | Avant la date de vente | Après la date de vente | Limites |
|---|---|---|---|
| **Objet normal** (ex. une épée) | perd **1** | perd **2** (il s'abîme deux fois plus vite) | jamais en dessous de **0** |
| **Aged Brie** (fromage affiné) | gagne **1** | gagne **2** (comme un bon fromage, il s'améliore en vieillissant) | jamais au-dessus de **50** |
| **Backstage passes** (billets de concert) | gagne **1** si le concert est dans plus de 10 jours, **2** si 10 jours ou moins, **3** si 5 jours ou moins | tombe à **0** (le concert est passé, le billet ne vaut plus rien) | jamais au-dessus de **50** |
| **Sulfuras** (objet légendaire) | **ne change jamais** | **ne change jamais** | sa qualité vaut toujours **80** |
| **Conjured** (objet invoqué, *nouveau*) | perd **2** | perd **4** (deux fois plus vite qu'un objet normal) | jamais en dessous de **0** |

Deux règles valent pour tout le monde (sauf Sulfuras) : la qualité ne descend **jamais sous 0**
et ne monte **jamais au-dessus de 50**.

**Ma mission** : ajouter les objets *Conjured*, qui n'existaient pas encore.
**Interdit** : modifier la classe `Item` (les étiquettes) et la liste `items`,
car elles appartiennent à un gobelin très colérique qui ne partage pas son code.

## 3. Le problème de départ

Le code d'origine fonctionnait, mais il était **très difficile à lire** : une seule grande fonction
avec des `if` imbriqués les uns dans les autres, sur plusieurs niveaux, et des noms d'objets
recopiés partout.

Une image : c'est comme une recette de cuisine où toutes les recettes du livre seraient
mélangées dans un seul paragraphe. « Si c'est un gâteau, mais pas un gâteau au chocolat, sauf si
c'est dimanche, alors... ». Ça marche peut-être, mais si on veut ajouter une nouvelle recette,
on a très peur de casser les autres.

Ajouter *Conjured* directement dans ce code aurait ajouté encore un niveau de `if`.
J'ai donc décidé de **d'abord ranger le code**, puis d'ajouter la nouveauté.

## 4. Quatre mots à connaître (avec des images simples)

### Un test

Un **test** est un petit programme qui vérifie automatiquement qu'un autre programme fait
la bonne chose. C'est comme une **question d'interrogation avec la réponse attendue** :
« Si je donne une épée avec qualité 10 et qu'un jour passe, la qualité doit être 9 ».
L'ordinateur pose la question, regarde la réponse, et dit vert (✅ correct) ou rouge (❌ faux).

### Un golden master (le « maître en or »)

Quand on ne comprend pas encore bien un vieux code, on peut quand même le protéger.
On le fait tourner sur beaucoup d'objets pendant 30 jours, et on **enregistre tout ce qu'il
affiche** dans un fichier. Ce fichier devient la **photo de référence**.

Ensuite, après chaque modification, on refait la même photo et on compare avec la référence.
Si une seule ligne a changé, le test devient rouge : on a cassé quelque chose.

C'est comme prendre en photo une pièce avant de ranger : après le rangement, on compare
pour être sûr que rien n'a disparu.

### Le refactoring (« réusiner » le code)

**Refactoriser**, c'est **ranger le code sans changer ce qu'il fait**.
Comme ranger sa chambre : à la fin, ce sont les mêmes jouets, mais on retrouve tout
facilement. Le comportement reste exactement le même (les tests le prouvent),
seule l'organisation change.

### Le TDD (Test-Driven Development, « développement piloté par les tests »)

Le **TDD**, c'est écrire **le test d'abord**, avant le code. Le cycle s'appelle
**Rouge → Vert → Refactor** :

1. 🔴 **Rouge** : j'écris un test pour une chose que le code ne sait pas encore faire. Il échoue (normal !).
2. 🟢 **Vert** : j'écris le minimum de code pour que le test passe.
3. 🔧 **Refactor** : je range si besoin, en gardant tous les tests verts.

C'est comme écrire d'abord la consigne d'un exercice et la réponse attendue,
puis seulement ensuite apprendre à le résoudre.

## 5. Ce que j'ai fait, étape par étape

Chaque étape correspond à un commit sur la branche `refactoring`. On peut les voir avec
`git log --oneline`.

### Étape 1 : poser le filet de sécurité (golden master)

*Commit : « Fix test_foo and approve golden master of current behaviour »*

- Le kata fournit un test `test_foo` volontairement faux : je l'ai corrigé.
- J'ai lancé le test d'approbation (`tests/test_gilded_rose_approvals.py`), qui simule
  **30 jours** sur l'inventaire de `texttest_fixture.py`, et j'ai **approuvé** la sortie.
  Elle est enregistrée dans `tests/approved_files/...approved.txt` (373 lignes).

**Pourquoi d'abord ?** Avant de toucher à un code qu'on ne connaît pas, on installe un filet,
comme un trapéziste. Si je fais une erreur ensuite, le golden master me le dit tout de suite.

### Étape 2 : écrire les règles sous forme de tests unitaires

*Commit : « Add unit tests documenting business rules per item type »*

Le golden master dit **si** quelque chose a changé, mais pas **quoi**. J'ai donc écrit
**13 tests unitaires**, un par règle, regroupés en **une classe de test par type d'objet**
(`NormalItemTest`, `AgedBrieTest`, `SulfurasTest`, `BackstagePassTest`).

J'ai créé une petite fonction d'aide, `update_one_day(nom, sell_in, quality)`, qui crée un objet,
fait passer un jour et le renvoie. Chaque test tient ainsi en une ou deux lignes.

J'ai choisi les valeurs **aux frontières**, là où les bugs se cachent :
`sell_in = 0` (dernier jour avant la date), qualité à `0` ou à `50`, billets à `11`, `10` et `5` jours.

**Pourquoi ?** Ces tests servent aussi de **documentation vivante** : en lisant leurs noms
(`test_quality_degrades_twice_as_fast_after_sell_date`...), on comprend les règles sans lire le code.

### Étape 3 : ranger le code (refactoring)

*Commit : « Refactor update_quality into per-item quality rules »*

Avec les deux filets en place, j'ai réécrit `gilded_rose.py` :

1. **Des constantes au lieu de textes répétés** : `AGED_BRIE`, `BACKSTAGE_PASSES`, `SULFURAS`,
   `MIN_QUALITY = 0`, `MAX_QUALITY = 50`. Une faute de frappe dans un nom devient impossible
   à rater, et les nombres « magiques » ont un nom.
2. **Une petite fonction par règle** : `normal_change`, `aged_brie_change`, `backstage_change`.
   Chacune répond à une seule question : *« de combien la qualité change-t-elle aujourd'hui ? »*
   Elle renvoie juste un nombre (`-1`, `+2`...) et ne modifie rien.
3. **Un dictionnaire comme annuaire** : `QUALITY_RULES` associe chaque nom d'objet à sa règle.
   Si un objet n'est pas dans l'annuaire, on utilise la règle normale.
4. **Les limites 0 et 50 appliquées à un seul endroit**, après le calcul, au lieu d'être
   vérifiées dans chaque branche.
5. **Sulfuras traité tout de suite** (« early return ») : s'il s'agit de Sulfuras, on sort de la
   fonction immédiatement, puisqu'il ne change jamais.

Après chaque petit changement, je relançais les tests : toujours verts ✅.

### Étape 4 : ajouter Conjured en TDD

*Commits : « Add failing tests for Conjured items » puis « Add Conjured items degrading twice as fast »*

- 🔴 J'ai d'abord écrit 3 tests `ConjuredItemTest` (perd 2 par jour, perd 4 après la date,
  jamais négatif). Ils **échouaient**, ce qui prouve qu'ils testent vraiment quelque chose.
- 🟢 J'ai ajouté une fonction d'une ligne, `conjured_change` = `2 × normal_change`, et je l'ai
  inscrite dans l'annuaire `QUALITY_RULES`. Les tests sont passés au vert.
- J'ai mis à jour le golden master : **seules les lignes du « Conjured Mana Cake » ont changé**,
  ce qui est exactement attendu (avant, il était traité comme un objet normal).

**C'est la preuve que le rangement a servi** : ajouter une fonctionnalité n'a demandé
qu'une fonction de 1 ligne et 1 ligne dans le dictionnaire, sans toucher au reste.

### Étape 5 : documenter

Ajout de commentaires et de docstrings dans le code et les tests, et de ce document.

## 6. Comment le code fonctionne maintenant

Voici ce qui se passe pour **un objet**, chaque jour (méthode `_update_item`) :

---
```
         ┌──────────────────────────┐
         │ Est-ce Sulfuras ?        │── oui ──► on ne touche à rien, fini.
         └──────────────────────────┘
                     │ non
                     ▼
         ┌──────────────────────────┐
         │ sell_in = sell_in - 1    │   (un jour passe)
         └──────────────────────────┘
                     │
                     ▼
         ┌──────────────────────────┐
         │ On cherche la règle dans │   (Aged Brie ? Backstage ? Conjured ?
         │ l'annuaire QUALITY_RULES │    sinon : règle normale)
         └──────────────────────────┘
                     │
                     ▼
         ┌──────────────────────────┐
         │ nouvelle qualité =       │
         │ qualité + variation      │
         └──────────────────────────┘
                     │
                     ▼
         ┌──────────────────────────┐
         │ on la garde entre 0 et 50│
         └──────────────────────────┘
```
---

**Un exemple concret** : une épée normale, `sell_in = 0`, `quality = 10`.

1. Ce n'est pas Sulfuras, on continue.
2. `sell_in` passe à `-1` : la date est dépassée.
3. L'épée n'est pas dans l'annuaire, on prend `normal_change` : comme `sell_in < 0`, la variation est `-2`.
4. Nouvelle qualité : `10 - 2 = 8`.
5. `8` est bien entre 0 et 50, on garde `8`.

**Un détail important** : comme `sell_in` est diminué **avant** le calcul, « la date est dépassée »
s'écrit `sell_in < 0`. Pour la même raison, les seuils des billets s'écrivent `< 10` et `< 5` :
un billet qui avait 10 jours avant la nuit en a 9 après, et `9 < 10` donne bien le bonus de +2.

**Le dernier jour du concert** : la règle renvoie `-quality` (moins la qualité actuelle),
donc `qualité + (-qualité) = 0`. Le billet tombe à zéro.

## 7. Lancer les tests (Windows)

Dans un terminal (PowerShell), depuis le dossier du dépôt :

---
```powershell
cd python

# 1. Créer un environnement virtuel (une seule fois)
#    = une boîte isolée qui contient les outils du projet, sans polluer l'ordinateur
python -m venv venv

# 2. L'activer (à chaque nouveau terminal)
.\venv\Scripts\Activate.ps1
#    Si PowerShell bloque le script :  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
#    Avec l'invite cmd.exe classique :  venv\Scripts\activate.bat

# 3. Installer les dépendances (une seule fois)
python -m pip install -r requirements.txt

# 4. Lancer tous les tests
python -m pytest
```
---

Résultat attendu : **17 tests passent** (16 tests unitaires + 1 golden master).

Commandes utiles en plus :

---
```powershell
python -m pytest -v                          # affiche le nom de chaque test
python -m pytest tests/test_gilded_rose.py   # seulement les tests unitaires
python -m coverage run -m pytest             # mesure la couverture...
python -m coverage report                    # ...et l'affiche
```
---

Sur macOS / Linux, l'activation se fait avec `source venv/bin/activate`, le reste est identique.

## 8. Contraintes respectées

- ✅ La classe `Item` n'a **pas été modifiée** (ni ses attributs, ni `__repr__`).
- ✅ La liste `items` de `GildedRose` n'a **pas été modifiée** (même attribut, même usage).
- ✅ Le comportement des objets existants est **identique** : le golden master le prouve.
- ✅ La seule différence de comportement est **voulue** : les objets Conjured se dégradent deux fois plus vite.
- ✅ Le README d'origine du kata n'a pas été touché.

## 9. Ce que je ferais ensuite

Pistes d'amélioration, volontairement laissées de côté pour rester simple et dans le temps imparti :

- **Reconnaître tous les objets « Conjured »**, pas seulement « Conjured Mana Cake ».
  Aujourd'hui la règle se base sur le nom exact. On pourrait tester `name.startswith("Conjured")`.
  Je ne l'ai pas fait car la consigne ne précise pas le format des noms ; c'est une question
  que je poserais au métier.
- **Tests basés sur des propriétés** (avec la bibliothèque `hypothesis`) : générer des milliers
  d'objets au hasard et vérifier que la qualité reste toujours entre 0 et 50.
- **Tests paramétrés** (`pytest.mark.parametrize`) pour regrouper les cas similaires
  et rendre les tableaux de valeurs encore plus lisibles.
- **Annotations de type** (`def normal_change(item: Item) -> int`) et un vérificateur comme `mypy`.
- **Intégration continue** : lancer les tests automatiquement à chaque push (GitHub Actions).
- **Valider les données d'entrée** (ex. un Sulfuras dont la qualité n'est pas 80), si le métier le demande.

## 10. Temps passé

Environ **2h30** pour le travail sur le code (golden master, tests, refactoring, Conjured),
plus le temps de rédaction de cette documentation.

| Étape | Résumé |
|---|---|
| 1 | Correction de `test_foo` + golden master approuvé |
| 2 | 13 tests unitaires sur les règles existantes |
| 3 | Refactoring : constantes, une fonction par règle, dictionnaire, bornage unique |
| 4 | Conjured en TDD (3 tests rouges → verts) + mise à jour du golden master |
| 5 | Commentaires, docstrings et ce document |
