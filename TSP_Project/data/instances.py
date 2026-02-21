import random


# -------------------------------------------------
# Génération d'une instance TSP aléatoire
# -------------------------------------------------
def generer_instance(n, seed=None):
    if seed is not None:
        random.seed(seed)

    villes = []
    for _ in range(n):
        x = random.uniform(0, 100)
        y = random.uniform(0, 100)
        villes.append((x, y))

    return villes


# -------------------------------------------------
# Charger les instances du projet
# -------------------------------------------------
def charger_instances_projet():
    instances = {
        "A": generer_instance(20, seed=42),
        "B": generer_instance(50, seed=123),
        "C": generer_instance(80, seed=999)
    }

    return instances