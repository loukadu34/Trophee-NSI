# Documentation de la grille

La classe `Grid`, disponible dans `sources/grid.py`, gere l'affichage et
l'etat des cases du jeu. Elle est independante des modules de personnages et
de gestion de partie : les autres developpeurs peuvent utiliser son API sans
modifier son implementation.

## Principe

La grille est composee de lignes et de colonnes.

- La premiere position represente la ligne : `row`.
- La seconde position represente la colonne : `column`.
- Une position est donc notee `(row, column)`.
- Les positions commencent a `0`.

Chaque case contient :

```python
{
    "type": "free",
    "warrior": None
}
```

Valeurs possibles pour `type` :

| Valeur | Constante | Signification |
| --- | --- | --- |
| `free` | `FREE` | Case disponible pour une defense |
| `path` | `PATH` | Case empruntee par les ennemis |

Le champ `warrior` peut contenir un objet personnage ou un dictionnaire. Il vaut
`None` lorsqu'aucun personnage n'occupe la case.

## Import

Depuis la racine du projet :

```python
from sources.grid import Grid, FREE, PATH
```

Depuis `sources/main.py`, le module peut etre importe ainsi :

```python
from grid import Grid, FREE, PATH
```

## Creer une grille

```python
grille = Grid(
    nb_columns=10,
    nb_rows=10,
    path=[
        (2, 0),
        (2, 1),
        (2, 2),
    ],
    cell_size=25,
)
```

Parametres du constructeur :

| Parametre | Defaut | Description |
| --- | --- | --- |
| `nb_columns` | `10` | Nombre de colonnes |
| `nb_rows` | `10` | Nombre de lignes |
| `path` | `None` | Positions du chemin |
| `cell_size` | `25` | Taille d'une case en pixels |

Une fonction pratique est egalement disponible :

```python
from sources.grid import create_grid

grille = create_grid(nb_columns=10, nb_rows=10)
```

## Definir un chemin

Le chemin est une liste de couples `(ligne, colonne)`. Avec une grille de
10 colonnes, par exemple :

```python
chemin = []
for column in range(10):
    chemin.append((5, column))
grille.set_path(chemin)
```

On peut aussi ecrire les positions une par une :

```python
grille.set_path([
    {"row": 5, "column": 0},
    {"row": 5, "column": 1},
    {"x": 2, "y": 6},
])
```

`row` et `column` sont recommandes. La forme `x`/`y` est aussi disponible :

- `x` correspond a la colonne.
- `y` correspond a la ligne.

Une position hors grille provoque une exception `IndexError`.

## Lire une case

```python
case = grille.get_cell(row=2, column=3)

print(case["type"])
print(case["warrior"])
```

La grille peut aussi etre parcourue comme une liste a deux dimensions :

```python
case = grille[2][3]
```

## Modifier le type d'une case

```python
grille.set_cell_type(row=2, column=3, cell_type=FREE)
grille.set_cell_type(row=2, column=4, cell_type=PATH)
```

Une valeur differente de `FREE` ou `PATH` provoque une exception `ValueError`.

## Integrer les personnages joueurs

### Ajouter une defense

La classe du personnage est creee dans le module des personnages. La grille
recoit simplement l'objet deja cree :

```python
def placer_personnage(grille, row, column, personnage):
    return grille.set_warrior(row, column, personnage)
```

`set_warrior` refuse les cases du chemin et les cases deja occupees.

### Lire une defense

```python
defense = grille.get_warrior(row=1, column=3)
```

### Retirer une defense

```python
defense_retiree = grille.remove_warrior(row=1, column=3)
```

La methode retourne le personnage retire.

## Integrer les personnages ennemis

Les ennemis sont egalement crees par le module des personnages. Le module de
gestion de partie peut les placer et les deplacer avec `update`.

```python
def deplacer_ennemi(grille, row, column, ennemi):
    grille.update([{"row": row, "column": column, "warrior": ennemi}])
```

Pour vider une case :

```python
grille.update([
    {
        "row": 5,
        "column": 0,
        "warrior": None,
    }
])
```

`update` n'impose pas que la case soit un chemin. Le module de gestion de
partie reste responsable des mouvements autorises.

## Convertir un clic souris en position

```python
position = grille.pixel_to_cell(x=event.pos[0], y=event.pos[1])

if position is not None:
    row, column = position
    case = grille.get_cell(row, column)
```

Si le clic est en dehors de la grille, la methode retourne `None`.

Des decalages peuvent etre utilises si la grille n'est pas dessinee a `(0, 0)` :

```python
position = grille.pixel_to_cell(
    x=event.pos[0],
    y=event.pos[1],
    offset_x=20,
    offset_y=10,
)
```

## Afficher la grille avec Pygame

La methode `draw` dessine les cases libres, le chemin et les guerriers. Elle
peut aussi entourer la case choisie sans y creer de personnage.

```python
import pygame
from sources.grid import Grid

pygame.init()
fenetre = pygame.display.set_mode((250, 250))

chemin = []
for column in range(20):
    chemin.append((5, column))

grille = Grid(
    nb_columns=20,
    nb_rows=12,
    path=chemin,
)
selected_position = None

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            position = grille.pixel_to_cell(*event.pos)

            if position is not None:
                row, column = position
                case = grille.get_cell(row, column)

                if case["type"] == "free" and case["warrior"] is None:
                    selected_position = position

    fenetre.fill((30, 30, 30))
    grille.draw(fenetre, selected_position=selected_position)
    pygame.display.flip()

pygame.quit()
```

Pour dessiner la grille avec un decalage :

```python
grille.draw(fenetre, offset_x=20, offset_y=10)
```

Pour entourer une case choisie :

```python
grille.draw(fenetre, selected_position=(3, 4))
```

Les guerriers sous forme d'objet peuvent fournir un attribut `color`.
Les guerriers sous forme de dictionnaire peuvent contenir la cle `color`.

## Contrat pour les developpeurs

Les developpeurs integrant les personnages ou l'IHM peuvent utiliser ces
methodes comme interface stable :

| Besoin | Methode |
| --- | --- |
| Lire une case | `get_cell(row, column)` |
| Modifier le type | `set_cell_type(row, column, cell_type)` |
| Lire un guerrier | `get_warrior(row, column)` |
| Ajouter une defense | `set_warrior(row, column, warrior)` |
| Retirer un guerrier | `remove_warrior(row, column)` |
| Modifier plusieurs cases | `update(updates)` |
| Convertir un clic | `pixel_to_cell(x, y)` |
| Dessiner la grille | `draw(surface, offset_x, offset_y, selected_position)` |

La grille ne decide pas quelles defenses peuvent etre achetees, ni quel ennemi
doit bouger. Ces regles appartiennent aux modules de personnages et de gestion
de partie.
