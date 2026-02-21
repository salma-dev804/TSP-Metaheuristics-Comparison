from data.instances import charger_instances_projet
from algorithms.hill_climbing import hill_climbing, multi_start_hill_climbing
from algorithms.simulated_annealing import simulated_annealing
from algorithms.grasp import grasp
from experiment import lancer_experience


def main():
    # 1. Chargement des données (Instances A, B et C)
    instances = charger_instances_projet()

    # 2. Définition des algorithmes avec leurs paramètres spécifiques
    algorithmes_a_tester = [
        # Hill Climbing avec amélioration "First Improvement"
        ("HC First", lambda v: hill_climbing(v, type_hc="first")),
        
        # Hill Climbing avec amélioration "Best Improvement"
        ("HC Best", lambda v: hill_climbing(v, type_hc="best")),
        
        # Multi-Start Hill Climbing (10 redémarrages pour éviter les optima locaux)
        ("Multi-Start HC", lambda v: multi_start_hill_climbing(v, type_hc="first", n_starts=10)),
        
        # Recuit Simulé (Paramètres de température et de refroidissement)
        ("Recuit Simulé", lambda v: simulated_annealing(v, T0=1000, alpha=0.995, Tmin=1e-3)),
        
        # GRASP (Construction gloutonne randomisée suivie d'une recherche locale)
        ("GRASP", lambda v: grasp(v, n_iterations=30, alpha=0.3))
    ]

    # 3. Boucle principale pour tester chaque instance de villes
    for nom_inst, villes in instances.items():
        print(f"\n==============================")
        print(f"INSTANCE {nom_inst} ({len(villes)} villes)")
        print(f"==============================")

        # 4. Lancement de chaque algorithme 30 fois pour obtenir des statistiques fiables
        for nom_algo, fonction in algorithmes_a_tester:
            lancer_experience(nom_algo, fonction, villes, runs=30)


if __name__ == "__main__":
    main()