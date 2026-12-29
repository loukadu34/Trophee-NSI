# Trophée-NSI

## Équipe

Mathis Preaux / Max Boyer / Célestin Dusseau-Ferté / Louka Flandin

Avant de modifier le projet, faites toujours :

```bash
git pull
```

Pour enregistrer vos modifications :

```bash
git add .
git commit -m "Description de ce qui a été fait"
git push
```

Pensez à enregistrer le fichier avec `Ctrl+S` avant de lancer les commandes.

## Pygame

Pour coder et afficher une fenêtre, il faut installer Pygame :

```bash
python -m pip install pygame
```

Ouvrez ensuite `main.py` et cliquez sur le triangle en haut à droite. Une fenêtre grise devrait s'ouvrir.

Si cela ne fonctionne pas, demandez de l'aide.

# PRESENTATION DU JEU
# BIODEFENSE — Tower Defense dans le corps humain

## Concept

**BIODEFENSE** est un jeu de type *tower defense* dans lequel le joueur incarne le système immunitaire humain. Son objectif est de protéger les organes vitaux contre différentes menaces en plaçant des cellules immunitaires sur le chemin des ennemis.

Le jeu se déroule dans plusieurs parties du corps humain. Chaque niveau représente un organe différent et propose des ennemis et des difficultés spécifiques.

## Niveaux

### Niveau 1 — Le cerveau

### Niveau 2 — Le cœur

### Niveau 3 — Les poumons

### Niveau 4 — Le foie

### Niveau 5 — Les cellules 




## Mécaniques du jeu

### Défenses

| Défense | Fonction |
| --- | --- |
| Macrophage | Attaque les ennemis proches |
| Lymphocyte T | Inflige de gros dégâts |
| Anticorps | Ralentit les ennemis |
| Lymphocyte B | Produit des anticorps |

### Ennemis

| Ennemi | Particularité |
| --- | --- |
| Virus | Rapide, mais peu résistant |
| Bactérie | Lente, mais plus résistante |
| Cellule anormale | Peut se multiplier |
| Super-bactérie | Résiste davantage aux attaques |

### Ressources

- **ADN** : monnaie utilisée pour acheter des défenses
- **Énergie** : ressource utilisée pour améliorer les unités
- **Santé de l'organe** : points de vie de l'objectif à protéger

## Apparence et interface

Le jeu sera développé en **2D avec Python et Pygame**, en vue du dessus.

L'interface comportera :

- Un chemin emprunté par les ennemis
- Des emplacements pour placer les défenses
- Une barre de vie de l'organe
- Un compteur de ressources
- Un compteur de vagues

Le joueur pourra cliquer sur un emplacement, choisir une défense et la placer afin d'empêcher les ennemis d'atteindre l'organe.

## Codex médical

Pour ajouter une dimension pédagogique, le jeu intégrera un **Codex médical**.

À chaque ennemi éliminé ou niveau terminé, le joueur pourra débloquer des fiches explicatives sur :

- Le fonctionnement des virus et des bactéries
- Le rôle des anticorps
- Le fonctionnement des lymphocytes
- Le fonctionnement du système immunitaire
- La multiplication des cellules anormales
  
```bash
MODIFICATION DU CODE ET COMPRÉHENSION : 
- des commentaires ont été rédigé pour faciliter la compréhension.
- il est important de lire le code avant de le modifier pour ne pas faire d’erreur et ainsi le fausser.
- modifier uniquement les thermes généraux comme "warrior" qui devront être remplacer par les différentes variables qui seront créer.
```
