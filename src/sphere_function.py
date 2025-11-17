"""
Sphere Function for Optimization

The Sphere function is a classic benchmark for optimization algorithms.
It is defined as: f(x) = Σ(x_i^2) for i=1 to n
The global minimum is at x = (0, 0, ..., 0) where f(x) = 0.
"""

import numpy as np


def sphere_function(x):
    """
    Calculate the Sphere function value for a given vector.
    
    Standard benchmark function with known optimum (zero at origin).
    Used to validate and compare optimization algorithm performance. Provides
    a simple, well-understood test case for evolutionary algorithms.
    
    Args:
        x (np.ndarray): Input vector of dimension n
        
    Returns:
        float: The Sphere function value f(x) = Σ(x_i^2)
    """
    return np.sum(x ** 2)


def evaluate_population(population):
    """
    Evaluate fitness for all individuals in the population.
    
    Batch evaluation improves efficiency by processing the entire
    population at once. Separates fitness calculation from EA logic for
    modularity and reusability.
    
    Args:
        population (np.ndarray): Array of shape (population_size, dimension)
        
    Returns:
        np.ndarray: Array of fitness values for each individual
    """
    return np.array([sphere_function(individual) for individual in population])


def get_bounds(dimension, lower_bound=-5.12, upper_bound=5.12):
    """
    Get the bounds for the Sphere function optimization.
    Standard bounds are [-5.12, 5.12] for each dimension.
    
    Provides consistent boundary configuration across the codebase.
    Standard bounds allow fair comparison with published results and help
    constrain the search space appropriately.
    
    Args:
        dimension (int): Number of dimensions
        lower_bound (float): Lower bound for each dimension
        upper_bound (float): Upper bound for each dimension
        
    Returns:
        tuple: (lower_bounds, upper_bounds) arrays
    """
    return (np.full(dimension, lower_bound), np.full(dimension, upper_bound))


