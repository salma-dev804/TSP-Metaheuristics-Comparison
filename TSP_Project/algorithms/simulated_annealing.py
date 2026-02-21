

import random
import math
from .utils import tour_length, random_solution, swap


def simulated_annealing(
    cities,
    T0=1000,
    alpha=0.995,
    Tmin=1e-3,
    max_iter=10000
):
    n = len(cities)

    # Solution initiale
    current = random_solution(n)
    current_cost = tour_length(current, cities)

    best = current.copy()
    best_cost = current_cost

    T = T0
    iteration = 0

    while T > Tmin and iteration < max_iter:
        iteration += 1

        # Choisir 2 indices aléatoires
        i, j = random.sample(range(n), 2)
        neighbor = swap(current, i, j)
        neighbor_cost = tour_length(neighbor, cities)

        delta = neighbor_cost - current_cost

        # Cas amélioration
        if delta <= 0:
            current = neighbor
            current_cost = neighbor_cost

        # Cas dégradation (acceptation probabiliste)
        else:
            probability = math.exp(-delta / T)
            if random.random() < probability:
                current = neighbor
                current_cost = neighbor_cost

        # Mise à jour meilleure solution globale
        if current_cost < best_cost:
            best = current.copy()
            best_cost = current_cost

        # Refroidissement
        T *= alpha

    return best, best_cost

