# Résolution du Problème du Voyageur de Commerce (TSP)
**Master SDIA 1 – Module Optimisation et Métaheuristiques**

##  Binôme
* **Massane Fatima-Zahra**
* **Majri Salma**

---

##  Présentation du projet
Ce projet vise à implémenter et comparer plusieurs métaheuristiques afin de résoudre le **Travelling Salesman Problem (TSP)** sur trois instances de tailles différentes : **20, 50 et 80 villes**.

L’objectif est de déterminer un circuit fermé de distance minimale visitant chaque ville exactement une seule fois. L'étude analyse :
* La qualité des solutions.
* La stabilité des algorithmes.
* Le compromis performance/temps.

##  Algorithmes implémentés
* **Hill Climbing** (First & Best Improvement)
* **Multi-Start Hill Climbing** (Exploration renforcée)
* **Recuit Simulé** (Gestion des minima locaux par refroidissement)
* **GRASP** (Phase gloutonne randomisée + Recherche locale)

##  Protocole expérimental
Pour chaque test :
* **30 exécutions** indépendantes.
* **Indicateurs :** Best, Mean, Std (Écart-type), Temps moyen.

##  Instructions d’exécution


Vérifier l'installation des bibliothèques : numpy, matplotlib et statistics.

Lancement de l'expérimentation :

Étape 1 : Exécuter main.py pour lancer les 30 runs par algorithme et générer les données statistiques brutes.

Étape 2 : Ouvrir fichier visualisation_des_corb.ipynb pour voir les resultat pour charger ces résultats et générer :

Les Histogrammes comparatifs des performances.

Les Courbes de convergence.

La Visualisation des tours (le tracé avec les points rouges et les coordonnées X/Y).