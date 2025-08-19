#implement genetic algorithm to estimate the optimal value of a and b which satisfy the expression 2a square + b equals to 57 such that the value of the objective function gets minimized to 0 use roulette wheel procedure for this and let mutation rate be 10% 
import random

# Parameters
POPULATION_SIZE = 20
GENERATIONS = 100
MUTATION_RATE = 0.1
ELITISM = 1  # Number of best individuals to carry over to the next generation

# Objective function
def objective_function(a, b):
    return abs(2 * a**2 + b - 57)

# Generate initial population
def generate_population(size):
    population = []
    for _ in range(size):
        a = random.uniform(-10, 10)  # Random value for a
        b = random.uniform(-10, 10)  # Random value for b
        population.append((a, b))
    return population

# Fitness function (inverse of the objective function)
def fitness(a, b):
    return 1 / (1 + objective_function(a, b))

# Roulette wheel selection
def roulette_wheel_selection(population, fitness_scores):
    total_fitness = sum(fitness_scores)
    pick = random.uniform(0, total_fitness)
    current = 0
    for i, individual in enumerate(population):
        current += fitness_scores[i]
        if current > pick:
            return individual

# Crossover (single-point crossover)
def crossover(parent1, parent2):
    a1, b1 = parent1
    a2, b2 = parent2
    child_a = (a1 + a2) / 2  # Average of parents' a values
    child_b = (b1 + b2) / 2  # Average of parents' b values
    return (child_a, child_b)

# Mutation
def mutate(individual):
    a, b = individual
    if random.random() < MUTATION_RATE:
        a += random.uniform(-1, 1)  # Small random change to a
    if random.random() < MUTATION_RATE:
        b += random.uniform(-1, 1)  # Small random change to b
    return (a, b)

# Genetic Algorithm
def genetic_algorithm():
    # Generate initial population
    population = generate_population(POPULATION_SIZE)

    for generation in range(GENERATIONS):
        # Evaluate fitness of each individual
        fitness_scores = [fitness(a, b) for a, b in population]

        # Select the best individuals (elitism)
        sorted_population = [x for _, x in sorted(zip(fitness_scores, population), reverse=True)]
        new_population = sorted_population[:ELITISM]

        # Generate new population
        while len(new_population) < POPULATION_SIZE:
            # Select parents using roulette wheel
            parent1 = roulette_wheel_selection(population, fitness_scores)
            parent2 = roulette_wheel_selection(population, fitness_scores)

            # Crossover
            child = crossover(parent1, parent2)

            # Mutate
            child = mutate(child)

            # Add to new population
            new_population.append(child)

        # Replace old population with new population
        population = new_population

        # Print best individual in this generation
        best_individual = sorted_population[0]
        best_fitness = fitness(best_individual[0], best_individual[1])
        print(f"Generation {generation + 1}: Best Individual = {best_individual}, Fitness = {best_fitness}")

        # Check if solution is found
        if objective_function(best_individual[0], best_individual[1]) == 0:
            print("Solution found!")
            break

    return population[0]

# Run the genetic algorithm
best_solution = genetic_algorithm()
print(f"Optimal Solution: a = {best_solution[0]}, b = {best_solution[1]}")