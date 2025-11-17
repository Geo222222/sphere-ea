"""
Evolutionary Algorithm for Sphere Function Optimization

This module implements a standard evolutionary algorithm with:
- Population initialization
- Fitness evaluation
- Selection (tournament selection)
- Crossover (arithmetic crossover)
- Mutation (Gaussian mutation)
- Elitism
"""

import numpy as np
from typing import Tuple, List
try:
    from .sphere_function import sphere_function, evaluate_population
except ImportError:
    from sphere_function import sphere_function, evaluate_population


class EvolutionaryAlgorithm:
    """
    Evolutionary Algorithm for optimizing the Sphere function.
    
    Implements a population-based search algorithm that mimics natural
    selection to find optimal solutions. Uses genetic operators (crossover, mutation)
    and selection pressure to explore and exploit the solution space.
    """
    
    def __init__(
        self,
        dimension: int = 10,
        population_size: int = 50,
        max_generations: int = 100,
        crossover_rate: float = 0.8,
        mutation_rate: float = 0.1,
        mutation_scale: float = 0.5,
        tournament_size: int = 3,
        elitism_count: int = 2,
        lower_bound: float = -5.12,
        upper_bound: float = 5.12,
        seed: int = None
    ):
        """
        Initialize the Evolutionary Algorithm.
        
        Centralizes all EA parameters and sets up the population and
        history tracking needed for the evolutionary process.
        
        Args:
            dimension: Number of dimensions for the Sphere function
            population_size: Size of the population
            max_generations: Maximum number of generations
            crossover_rate: Probability of crossover
            mutation_rate: Probability of mutation
            mutation_scale: Standard deviation for Gaussian mutation
            tournament_size: Size of tournament for selection
            elitism_count: Number of best individuals to keep
            lower_bound: Lower bound for each dimension
            upper_bound: Upper bound for each dimension
            seed: Random seed for reproducibility
        """
        self.dimension = dimension
        self.population_size = population_size
        self.max_generations = max_generations
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.mutation_scale = mutation_scale
        self.tournament_size = tournament_size
        self.elitism_count = elitism_count
        self.lower_bound = lower_bound
        self.upper_bound = upper_bound
        
        if seed is not None:
            np.random.seed(seed)
        
        # Initialize population
        self.population = self._initialize_population()
        self.fitness_history = []
        self.best_fitness_history = []
        self.best_individual_history = []
    
    def _initialize_population(self) -> np.ndarray:
        """
        Initialize a random population within bounds.
        
        Creates starting diversity in the solution space, allowing the
        algorithm to explore different regions and avoid premature convergence.
        
        Returns:
            np.ndarray: Random population of shape (population_size, dimension)
        """
        return np.random.uniform(
            self.lower_bound,
            self.upper_bound,
            size=(self.population_size, self.dimension)
        )
    
    def _tournament_selection(self, fitness: np.ndarray) -> int:
        """
        Tournament selection to choose a parent.
        
        Provides selection pressure by favoring better individuals while
        maintaining randomness. Balances exploitation of good solutions with
        exploration through occasional selection of weaker individuals.
        
        Args:
            fitness: Array of fitness values
            
        Returns:
            int: Index of selected parent
        """
        tournament_indices = np.random.choice(
            len(fitness),
            size=self.tournament_size,
            replace=False
        )
        tournament_fitness = fitness[tournament_indices]
        winner_index = tournament_indices[np.argmin(tournament_fitness)]
        return winner_index
    
    def _arithmetic_crossover(
        self,
        parent1: np.ndarray,
        parent2: np.ndarray
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Arithmetic crossover between two parents.
        
        Combines genetic material from two parents to create offspring
        that inherit beneficial traits. Arithmetic crossover is suitable for
        continuous optimization problems like the Sphere function.
        
        Args:
            parent1: First parent vector
            parent2: Second parent vector
            
        Returns:
            tuple: Two offspring vectors
        """
        alpha = np.random.random()
        offspring1 = alpha * parent1 + (1 - alpha) * parent2
        offspring2 = (1 - alpha) * parent1 + alpha * parent2
        return offspring1, offspring2
    
    def _gaussian_mutation(self, individual: np.ndarray) -> np.ndarray:
        """
        Apply Gaussian mutation to an individual.
        
        Introduces small random perturbations to maintain population
        diversity and enable local search around existing solutions. Prevents
        getting stuck in local optima.
        
        Args:
            individual: Individual vector to mutate
            
        Returns:
            np.ndarray: Mutated individual
        """
        mutation_mask = np.random.random(self.dimension) < self.mutation_rate
        noise = np.random.normal(0, self.mutation_scale, size=self.dimension)
        mutated = individual.copy()
        mutated[mutation_mask] += noise[mutation_mask]
        
        # Clip to bounds
        mutated = np.clip(mutated, self.lower_bound, self.upper_bound)
        return mutated
    
    def _create_offspring(
        self,
        population: np.ndarray,
        fitness: np.ndarray
    ) -> np.ndarray:
        """
        Create new offspring through selection, crossover, and mutation.
        
        Orchestrates the core evolutionary cycle (selection -> crossover
        -> mutation) to generate the next generation. This drives the search
        toward better solutions over time.
        
        Args:
            population: Current population
            fitness: Fitness values for current population
            
        Returns:
            np.ndarray: New offspring population
        """
        offspring = []
        
        while len(offspring) < self.population_size - self.elitism_count:
            # Selection
            parent1_idx = self._tournament_selection(fitness)
            parent2_idx = self._tournament_selection(fitness)
            
            parent1 = population[parent1_idx]
            parent2 = population[parent2_idx]
            
            # Crossover
            if np.random.random() < self.crossover_rate:
                child1, child2 = self._arithmetic_crossover(parent1, parent2)
            else:
                child1, child2 = parent1.copy(), parent2.copy()
            
            # Mutation
            child1 = self._gaussian_mutation(child1)
            child2 = self._gaussian_mutation(child2)
            
            offspring.extend([child1, child2])
        
        # Trim to exact size needed
        return np.array(offspring[:self.population_size - self.elitism_count])
    
    def run(self) -> dict:
        """
        Run the evolutionary algorithm.
        
        Executes the main EA loop across generations, tracking progress
        and applying elitism to preserve the best solutions. Provides complete
        results for analysis and visualization.
        
        Returns:
            dict: Results containing best individual, best fitness, and history
        """
        for generation in range(self.max_generations):
            # Evaluate fitness
            fitness = evaluate_population(self.population)
            
            # Track history
            avg_fitness = np.mean(fitness)
            best_fitness = np.min(fitness)
            best_idx = np.argmin(fitness)
            best_individual = self.population[best_idx].copy()
            
            self.fitness_history.append(avg_fitness)
            self.best_fitness_history.append(best_fitness)
            self.best_individual_history.append(best_individual.copy())
            
            # Print progress
            if generation % 10 == 0 or generation == self.max_generations - 1:
                print(f"Generation {generation:4d} | "
                      f"Best Fitness: {best_fitness:.6e} | "
                      f"Avg Fitness: {avg_fitness:.6e}")
            
            # Elitism: Keep best individuals
            elite_indices = np.argsort(fitness)[:self.elitism_count]
            elite_population = self.population[elite_indices].copy()
            
            # Create offspring
            offspring = self._create_offspring(self.population, fitness)
            
            # Combine elite and offspring
            self.population = np.vstack([elite_population, offspring])
        
        # Final evaluation
        final_fitness = evaluate_population(self.population)
        best_idx = np.argmin(final_fitness)
        best_individual = self.population[best_idx]
        best_fitness = final_fitness[best_idx]
        
        return {
            'best_individual': best_individual,
            'best_fitness': best_fitness,
            'fitness_history': self.fitness_history,
            'best_fitness_history': self.best_fitness_history,
            'best_individual_history': self.best_individual_history,
            'final_population': self.population,
            'final_fitness': final_fitness
        }

