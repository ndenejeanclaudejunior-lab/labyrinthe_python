# 🧩 Labyrinthe Python - Algorithme Custom

Ce programme trouve le ou les chemins les plus courts dans un labyrinthe défini par l'utilisateur. 

## 💡 Ma démarche
Plutôt que d'implémenter des méthodes classiques comme le **BFS (Breadth-First Search)**, j'ai choisi de concevoir ma propre logique de recherche de A à Z. 

L'objectif de ce projet est double :
1. Comprendre en profondeur les problématiques de parcours de graphes.
2. Améliorer itérativement cet algorithme "maison" pour atteindre, puis dépasser, les performances des standards actuels.

## 🛠️ Comment ça marche ?
Le programme utilise une approche inspirée du raisonnement humain, mais optimisée par la puissance de calcul :

- **Exploration dynamique :** À partir du point de départ, le programme analyse les déplacements possibles.
- **Mémorisation :** Chaque déplacement valide est enregistré dans une structure de données pour cartographier les chemins.
- **Élagage :** Dès qu'un chemin est bloqué, il est abandonné pour concentrer les ressources sur les pistes viables.
- **Optimisation du résultat :** Dès qu'une solution atteint la sortie, le programme recense tous les chemins de longueur équivalente pour garantir l'affichage des solutions les plus courtes, puis s'arrête.

## 🚀 État du projet
- [x] Conception de la logique de base.
- [x] Gestion des impasses (backtracking).
- [ ] Optimisation de la vitesse d'exécution (en cours).
