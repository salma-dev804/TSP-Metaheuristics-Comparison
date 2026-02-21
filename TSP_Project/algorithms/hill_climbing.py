import random
from .utils import tour_length, random_solution, swap


# -------------------------------------------------
# Hill Climbing (First ou Best Improvement)
# -------------------------------------------------
def hill_climbing(cities, type_hc="first", max_iter=1000, initial_solution=None):
    n = len(cities)

    # Gestion solution initiale
    if initial_solution is None:
        current = random_solution(n)
    else:
        current = initial_solution.copy()

    current_cost = tour_length(current, cities)

    improved = True
    iteration = 0

    while improved and iteration < max_iter:
        improved = False
        iteration += 1

        best_neighbor = None
        best_cost = current_cost

        for i in range(n):
            for j in range(i + 1, n):
                neighbor = swap(current, i, j)
                neighbor_cost = tour_length(neighbor, cities)

                # FIRST IMPROVEMENT
                if type_hc == "first":
                    if neighbor_cost < current_cost:
                        current = neighbor
                        current_cost = neighbor_cost
                        improved = True
                        break

                # BEST IMPROVEMENT
                elif type_hc == "best":
                    if neighbor_cost < best_cost:
                        best_neighbor = neighbor
                        best_cost = neighbor_cost

            if type_hc == "first" and improved:
                break

        # Mise à jour Best
        if type_hc == "best" and best_neighbor is not None:
            current = best_neighbor
            current_cost = best_cost
            improved = True

    return current, current_cost


# -------------------------------------------------
# Multi-Start Hill Climbing
# -------------------------------------------------
def multi_start_hill_climbing(cities, type_hc="first", n_starts=10):
    best_global = None
    best_cost_global = float("inf")

    for _ in range(n_starts):
        solution, cost = hill_climbing(cities, type_hc=type_hc)

        if cost < best_cost_global:
            best_global = solution
            best_cost_global = cost

    return best_global, best_cost_global