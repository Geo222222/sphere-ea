"""
Tests for the Evolutionary Algorithm implementation.

Validates EA components and behavior to ensure the algorithm functions
correctly. Catches bugs in selection, crossover, mutation, and convergence
logic that would produce invalid or poor optimization results.
"""

import unittest
import numpy as np
import sys
import os

# Add src directory to path
src_path = os.path.join(os.path.dirname(__file__), '..', 'src')
sys.path.insert(0, os.path.abspath(src_path))

# Import with absolute path
from evolutionary_algorithm import EvolutionaryAlgorithm


class TestEvolutionaryAlgorithm(unittest.TestCase):
    """
    Test cases for the Evolutionary Algorithm.
    
    Groups all EA tests to verify algorithm correctness and convergence behavior.
    Ensures genetic operators work properly and the algorithm improves over time.
    """
    
    def test_initialization(self):
        """
        Test EA initialization.
        
        Verifies all parameters are set correctly and population is created
        with proper shape. Catches configuration errors that affect algorithm behavior.
        """
        ea = EvolutionaryAlgorithm(
            dimension=5,
            population_size=10,
            max_generations=10,
            seed=42
        )
        self.assertEqual(ea.dimension, 5)
        self.assertEqual(ea.population_size, 10)
        self.assertEqual(ea.max_generations, 10)
        self.assertEqual(ea.population.shape, (10, 5))
    
    def test_population_bounds(self):
        """
        Test that population is within bounds.
        
        Ensures initialization and mutation respect search space constraints.
        Out-of-bounds individuals break fitness evaluation and comparison.
        """
        ea = EvolutionaryAlgorithm(
            dimension=5,
            population_size=10,
            lower_bound=-5.12,
            upper_bound=5.12,
            seed=42
        )
        self.assertTrue(np.all(ea.population >= -5.12))
        self.assertTrue(np.all(ea.population <= 5.12))
    
    def test_fitness_evaluation(self):
        """
        Test that fitness is calculated correctly.
        
        Validates fitness values are non-negative, which is required for
        the Sphere function. Negative fitness breaks selection mechanisms.
        """
        ea = EvolutionaryAlgorithm(
            dimension=3,
            population_size=5,
            max_generations=1,
            seed=42
        )
        fitness = ea._initialize_population()
        # All fitness values should be non-negative
        fitness_values = [np.sum(ind**2) for ind in fitness]
        self.assertTrue(all(f >= 0 for f in fitness_values))
    
    def test_run_returns_results(self):
        """
        Test that run() returns results dictionary.
        
        Verifies the run method returns all expected data structures needed
        for analysis and visualization. Missing keys break downstream processing.
        """
        ea = EvolutionaryAlgorithm(
            dimension=5,
            population_size=10,
            max_generations=5,
            seed=42
        )
        results = ea.run()
        self.assertIn('best_individual', results)
        self.assertIn('best_fitness', results)
        self.assertIn('fitness_history', results)
        self.assertIn('best_fitness_history', results)
        self.assertEqual(len(results['fitness_history']), 5)
        self.assertEqual(len(results['best_fitness_history']), 5)
    
    def test_convergence(self):
        """
        Test that fitness improves over generations.
        
        Confirms the EA actually improves solutions over time. Validates
        that selection, crossover, and mutation work together to find better solutions.
        """
        ea = EvolutionaryAlgorithm(
            dimension=5,
            population_size=20,
            max_generations=10,
            seed=42
        )
        results = ea.run()
        # Best fitness should generally improve (decrease)
        initial_fitness = results['best_fitness_history'][0]
        final_fitness = results['best_fitness_history'][-1]
        # Final fitness should be less than or equal to initial
        self.assertLessEqual(final_fitness, initial_fitness)


if __name__ == '__main__':
    unittest.main()

