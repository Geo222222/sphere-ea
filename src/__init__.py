"""
Evolutionary Algorithm for Sphere Function Optimization

This package implements an Evolutionary Algorithm (EA) to optimize
the Sphere function, a classic benchmark for optimization algorithms.

Packages all EA components (algorithm, fitness function, visualization)
into a single importable module. Enables clean separation of concerns while
providing a unified interface for using the evolutionary algorithm.
"""

from .evolutionary_algorithm import EvolutionaryAlgorithm
from .sphere_function import sphere_function, evaluate_population, get_bounds
from .visualization import (
    plot_fitness_3d,
    plot_fitness_evolution,
    create_fitness_table,
    plot_convergence_analysis
)

__all__ = [
    'EvolutionaryAlgorithm',
    'sphere_function',
    'evaluate_population',
    'get_bounds',
    'plot_fitness_3d',
    'plot_fitness_evolution',
    'create_fitness_table',
    'plot_convergence_analysis'
]


