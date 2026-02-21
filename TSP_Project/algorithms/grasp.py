import random
from .utils import tour_length
from .hill_climbing import hill_climbing


# -------------------------------------------------
# Construction gloutonne randomisée (RCL)
# -------------------------------------------------
def greedy_randomized_construction(cities, alpha=0.3):
    n = len(cities)

    # Ville de départ aléatoire
    start = random.randint(0, n - 1)
    tour = [start]

    remaining = set(range(n))
    remaining.remove(start)

    while remaining:
        last = tour[-1]

        distances = []
        for city in remaining:
            dx = cities[last][0] - cities[city][0]
            dy = cities[last][1] - cities[city][1]
            dist = (dx**2 + dy**2) ** 0.5
            distances.append((city, dist))

        distances.sort(key=lambda x: x[1])

        # Taille de la RCL
        rcl_size = max(1, int(alpha * len(distances)))
        rcl = distances[:rcl_size]

        chosen_city = random.choice(rcl)[0]

        tour.append(chosen_city)
        remaining.remove(chosen_city)

    return tour


# -------------------------------------------------
# GRASP principal
# -------------------------------------------------
def grasp(cities, n_iterations=30, alpha=0.3):
    best_global = None
    best_cost_global = float("inf")

    for _ in range(n_iterations):

        # Phase 1 : Construction
        initial_solution = greedy_randomized_construction(cities, alpha)

        # Phase 2 : Amélioration locale
        improved_solution, improved_cost = hill_climbing(
            cities,
            type_hc="first",
            initial_solution=initial_solution
        )

        if improved_cost < best_cost_global:
            best_global = improved_solution
            best_cost_global = improved_cost

    return best_global, best_cost_global