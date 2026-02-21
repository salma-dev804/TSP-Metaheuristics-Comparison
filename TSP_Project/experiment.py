import time
import statistics


def lancer_experience(nom_algo, fonction_algo, cities, runs=30):
    
    print(f"\n--- {nom_algo} ---")

    results = []  # Liste pour stocker les distances trouvées à chaque run
    times = []    # Liste pour stocker le temps d'exécution de chaque run

    for r in range(runs):
        # Enregistrement de l'heure de début
        start_time = time.time()

        # Appel de l'algorithme  sur la liste des villes
        solution, cost = fonction_algo(cities)

        # Enregistrement de l'heure de fin
        end_time = time.time()

        # Sauvegarde du coût (distance) et du temps passé
        results.append(cost)
        times.append(end_time - start_time)

    # --- Calcul des statistiques finales ---
    
    # Récupère la meilleure solution sur les 30 essais
    best_cost = min(results)
    
    # Calcule la moyenne des distances
    mean_cost = statistics.mean(results)
    
    # Calcule l'écart-type (pour mesurer la stabilité de l'algorithme)
    std_dev = statistics.stdev(results) if len(results) > 1 else 0
    
    # Calcule le temps d'exécution moyen
    mean_time = statistics.mean(times)

    # Affichage des résultats formatés dans la console
    print(f"Meilleur coût      : {best_cost:.2f}")
    print(f"Coût moyen         : {mean_cost:.2f}")
    print(f"Écart-type         : {std_dev:.2f}")
    print(f"Temps moyen (sec)  : {mean_time:.4f}")

    # Retourne les résultats sous forme de dictionnaire pour exploitation ultérieure
    return {
        "best": best_cost,
        "mean": mean_cost,
        "std": std_dev,
        "time": mean_time
    }