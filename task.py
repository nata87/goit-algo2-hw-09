import random
import math
from colorama import Fore, init

init(autoreset=True)

def sphere_function(x):
    return sum(xi**2 for xi in x)


def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6):
    dim = len(bounds)
    current = [random.uniform(*bounds[i]) for i in range(dim)]
    current_value = func(current)
    history = [current]

    for _ in range(iterations):
        neighbor = [current[i] + random.uniform(-epsilon, epsilon) for i in range(dim)]
        neighbor = [ max(min(neighbor[i], bounds[i][1]), bounds[i][0]) for i in range(dim)]
        neighbor_value = func(neighbor)

        if neighbor_value < current_value:
            current, current_value = neighbor, neighbor_value
            history.append(current)
        else:
            break

    return current, current_value, history


def random_local_search(func, bounds, iterations=1000, epsilon=1e-6,
                        patience=200, local=False, step_ratio=0.2):
    best = [random.uniform(*b) for b in bounds]
    best_fx = func(best)
    history = [best[:]]

    spans = [hi - lo for lo, hi in bounds]
    steps = [s * step_ratio for s in spans] 
    no_improve = 0

    for _ in range(iterations):
        if local:
            cand = []
            for i, (lo, hi) in enumerate(bounds):
                cand.append(max(lo, min(hi, best[i] + random.uniform(-steps[i], steps[i]))))
        else:
            cand = [random.uniform(*b) for b in bounds]

        f = func(cand)
        if f + epsilon < best_fx:
            best, best_fx = cand, f
            history.append(best[:])
            no_improve = 0
        else:
            no_improve += 1
            if no_improve >= patience:
                break

    return best, best_fx, history


def simulated_annealing(
    func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6
):
    dim = len(bounds)
    current = [random.uniform(*bounds[i]) for i in range(dim)]
    current_value = func(current)
    history = [current]

    for _ in range(iterations):
        temp *= cooling_rate
        if temp < epsilon:
            break

        neighbor = [current[i] + random.uniform(-temp, temp) for i in range(dim)]
        neighbor = [
            max(min(neighbor[i], bounds[i][1]), bounds[i][0]) for i in range(dim)
        ]
        neighbor_value = func(neighbor)

        delta = neighbor_value - current_value
        if delta < 0 or random.random() < math.exp(-delta / temp):
            current, current_value = neighbor, neighbor_value
            history.append(current)

    return current, current_value, history


if __name__ == "__main__":
    bounds = [(-5, 5), (-5, 5)]

    print(Fore.YELLOW + "Hill Climbing:")
    hc_solution, hc_value, hc_history = hill_climbing(sphere_function, bounds)
    print(Fore.GREEN + "Розв'язок:", hc_solution, Fore.CYAN + "Значення:", hc_value)

    print(Fore.YELLOW + "\nRandom Local Search:")
    rls_solution, rls_value, rls_history = random_local_search(sphere_function, bounds)
    print(Fore.GREEN + "Розв'язок:", rls_solution, Fore.CYAN + "Значення:", rls_value)

    print(Fore.YELLOW + "\nSimulated Annealing:")
    sa_solution, sa_value, sa_history = simulated_annealing(sphere_function, bounds)
    print(Fore.GREEN + "Розв'язок:", sa_solution, Fore.CYAN + "Значення:", sa_value)

