import numpy as np
import random
from itertools import permutations

# Define the number of cities and distances between them
num_cities = 5

distance_matrix = np.random.randint(10, 100, size=(num_cities, num_cities))
np.fill_diagonal(distance_matrix, 0)  # Distance from a city to itself is zero

# Generate an initial population
def generate_population(size, num_cities):
    population = [list(np.random.permutation(num_cities)) for _ in range(size)]
    return population

# Fitness function (total distance of the route)
def fitness(route):
    total_distance = sum(distance_matrix[route[i], route[i+1]] for i in range(len(route) - 1))
    total_distance += distance_matrix[route[-1], route[0]]  # Return to start
    return 1 / total_distance  # Minimize distance, so inverse

# Selection (Tournament Selection)
def selection(population, fitness_scores):
    selected = random.choices(population, weights=fitness_scores, k=2)
    return selected

# Crossover (Order Crossover)
def crossover(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))
    child = [None] * size
    child[start:end] = parent1[start:end]
    fill_values = [gene for gene in parent2 if gene not in child]
    idx = 0
    for i in range(size):
        if child[i] is None:
            child[i] = fill_values[idx]
            idx += 1
    return child

# Mutation (Swap Mutation)
def mutate(route, mutation_rate=0.1):
    if random.random() < mutation_rate:
        i, j = random.sample(range(len(route)), 2)
        route[i], route[j] = route[j], route[i]
    return route

# Genetic Algorithm main loop
def genetic_algorithm(pop_size=10, generations=100, mutation_rate=0.1):
    population = generate_population(pop_size, num_cities)
    
    for generation in range(generations):
        fitness_scores = [fitness(ind) for ind in population]
        new_population = []
        
        for _ in range(pop_size // 2):
            parent1, parent2 = selection(population, fitness_scores)
            child1, child2 = crossover(parent1, parent2), crossover(parent2, parent1)
            child1, child2 = mutate(child1, mutation_rate), mutate(child2, mutation_rate)
            new_population.extend([child1, child2])
        
        population = new_population
        
        # Print best solution of the generation
        best_index = np.argmax(fitness_scores)
        print(f"Generation {generation}: Best Route: {population[best_index]}, Distance: {1/fitness_scores[best_index]:.2f}")
    
    return population[np.argmax(fitness_scores)]

# Run Genetic Algorithm
best_solution = genetic_algorithm()
print("Best found route:", best_solution)
