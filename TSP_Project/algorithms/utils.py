
import random
import math


# ---------------------------
# Distance euclidienne
# ---------------------------
def euclidean_distance(a, b):
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)


# ---------------------------
# Calcul de la longueur totale d’un tour
# ---------------------------
def tour_length(tour, cities):
    total = 0
    n = len(tour)

    for i in range(n):
        total += euclidean_distance(
            cities[tour[i]],
            cities[tour[(i + 1) % n]]
        )

    return total


# ---------------------------
# Générer solution aléatoire
# ---------------------------
def random_solution(n):
    tour = list(range(n))
    random.shuffle(tour)
    return tour


# ---------------------------
# Swap de deux villes
# ---------------------------
def swap(tour, i, j):
    new_tour = tour.copy()
    new_tour[i], new_tour[j] = new_tour[j], new_tour[i]
    return new_tour