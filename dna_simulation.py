
import random

def generate_dna_sequence(length):
    """Generates a random DNA sequence of a given length."""
    return ''.join(random.choice('ATGC') for _ in range(length))

def calculate_fitness(dna_sequence, target_sequence):
    """Calculates the fitness of a DNA sequence based on its similarity to a target sequence."""
    fitness = 0
    for i in range(min(len(dna_sequence), len(target_sequence))):
        if dna_sequence[i] == target_sequence[i]:
            fitness += 1
    return fitness

def genetic_algorithm(target_sequence, population_size, generations, mutation_rate):
    """
    Implements a basic genetic algorithm to evolve DNA sequences towards a target.
    """
    population = [generate_dna_sequence(len(target_sequence)) for _ in range(population_size)]

    for generation in range(generations):
        # Calculate fitness for each individual in the population
        fitness_scores = [(individual, calculate_fitness(individual, target_sequence)) for individual in population]

        # Sort by fitness (higher is better)
        fitness_scores.sort(key=lambda x: x[1], reverse=True)

        # Elitism: Keep the best individuals
        new_population = [individual for individual, _ in fitness_scores[:int(0.1 * population_size)]]

        # Crossover and Mutation
        while len(new_population) < population_size:
            parent1 = random.choice(population)
            parent2 = random.choice(population)

            # Crossover
            crossover_point = random.randint(0, len(target_sequence))
            child = parent1[:crossover_point] + parent2[crossover_point:]

            # Mutation
            mutated_child = list(child)
            for i in range(len(mutated_child)):
                if random.random() < mutation_rate:
                    mutated_child[i] = random.choice('ATGC')
            new_population.append("".join(mutated_child))

        population = new_population

        # Optional: Print best individual of current generation
        # print(f"Generation {generation}: Best fitness = {fitness_scores[0][1]}, Sequence = {fitness_scores[0][0]}")

    return fitness_scores[0][0], fitness_scores[0][1]

if __name__ == "__main__":
    target = "ATGCGTACGT"
    pop_size = 50
    gens = 100
    mut_rate = 0.01

    print(f"Target sequence: {target}")
    best_sequence, best_fitness = genetic_algorithm(target, pop_size, gens, mut_rate)
    print(f"Evolved sequence: {best_sequence}")
    print(f"Best fitness: {best_fitness}")
