"""
Main script to run the Evolutionary Algorithm for Sphere Function Optimization

This script demonstrates the EA prototype by:
1. Initializing the EA with specified parameters
2. Running the optimization process
3. Generating visualizations (3D plots and tables)
4. Displaying results
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.evolutionary_algorithm import EvolutionaryAlgorithm
from src.visualization import (
    plot_fitness_3d,
    plot_fitness_evolution,
    create_fitness_table,
    plot_convergence_analysis
)


def main():
    """
    Main function to run the EA prototype.
    """
    print("="*70)
    print("EVOLUTIONARY ALGORITHM - SPHERE FUNCTION OPTIMIZATION")
    print("="*70)
    print()
    
    # Configuration
    config = {
        'dimension': 10,
        'population_size': 50,
        'max_generations': 100,
        'crossover_rate': 0.8,
        'mutation_rate': 0.1,
        'mutation_scale': 0.5,
        'tournament_size': 3,
        'elitism_count': 2,
        'lower_bound': -5.12,
        'upper_bound': 5.12,
        'seed': 42
    }
    
    print("Configuration:")
    for key, value in config.items():
        print(f"  {key}: {value}")
    print()
    
    # Create output directory if it doesn't exist
    os.makedirs('output', exist_ok=True)
    
    # Initialize EA
    print("Initializing Evolutionary Algorithm...")
    ea = EvolutionaryAlgorithm(**config)
    print("Population initialized with", ea.population_size, "individuals")
    print("Optimizing Sphere function with", ea.dimension, "dimensions")
    print()
    
    # Run EA
    print("Running Evolutionary Algorithm...")
    print("-"*70)
    results = ea.run()
    print("-"*70)
    print()
    
    # Display results
    print("="*70)
    print("RESULTS")
    print("="*70)
    print(f"Best Individual: {results['best_individual']}")
    print(f"Best Fitness: {results['best_fitness']:.10e}")
    print(f"Global Minimum (expected): 0.0")
    print(f"Error: {abs(results['best_fitness'] - 0.0):.10e}")
    print()
    
    # Generate visualizations
    print("Generating visualizations...")
    plot_fitness_3d(
        results['fitness_history'],
        results['best_fitness_history'],
        'output/fitness_3d.png'
    )
    plot_fitness_evolution(
        results['fitness_history'],
        results['best_fitness_history'],
        'output/fitness_evolution.png'
    )
    plot_convergence_analysis(
        results['fitness_history'],
        results['best_fitness_history'],
        'output/convergence_analysis.png'
    )
    
    # Create fitness table
    print("Creating fitness table...")
    df = create_fitness_table(
        results['best_fitness_history'],
        'output/fitness_table.csv'
    )
    
    print()
    print("="*70)
    print("Optimization completed successfully!")
    print("="*70)
    print("Output files saved in the 'output' directory:")
    print("  - fitness_3d.png")
    print("  - fitness_evolution.png")
    print("  - convergence_analysis.png")
    print("  - fitness_table.csv")
    print("="*70)


if __name__ == '__main__':
    main()

