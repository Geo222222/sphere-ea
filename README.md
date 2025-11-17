# Evolutionary Algorithm for Sphere Function Optimization

This project implements an Evolutionary Algorithm (EA) prototype to optimize the Sphere function, a classic benchmark for optimization algorithms.

## Overview

The Sphere function is a simple mathematical optimization benchmark defined as:

\[
f(x) = \sum_{i=1}^{n} x_i^2
\]

**Goal:** Find the vector \(x\) that minimizes \(f(x)\).

**Global Minimum:** The global minimum is at \(x = (0, 0, ..., 0)\) where \(f(x) = 0\).

## Features

- **Evolutionary Algorithm Implementation** with:
  - Population initialization
  - Fitness evaluation
  - Tournament selection
  - Arithmetic crossover
  - Gaussian mutation
  - Elitism
  
- **Visualization Tools**:
  - 3D plots of fitness over generations
  - 2D fitness evolution plots
  - Convergence analysis
  - Fitness tables with CSV export

## Installation

1. Clone the repository or navigate to the Sphere directory
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the main script:

```bash
python main.py
```

This will:
1. Initialize the EA with default parameters
2. Run the optimization process
3. Generate visualizations (3D plots, 2D plots, convergence analysis)
4. Create a fitness table (CSV)
5. Save all outputs to the `output/` directory

## Configuration

You can modify the EA parameters in `main.py`:

```python
config = {
    'dimension': 10,           # Number of dimensions
    'population_size': 50,     # Population size
    'max_generations': 100,    # Maximum generations
    'crossover_rate': 0.8,     # Crossover probability
    'mutation_rate': 0.1,      # Mutation probability
    'mutation_scale': 0.5,     # Mutation scale (std dev)
    'tournament_size': 3,      # Tournament size
    'elitism_count': 2,        # Number of elite individuals
    'lower_bound': -5.12,      # Lower bound
    'upper_bound': 5.12,       # Upper bound
    'seed': 42                 # Random seed
}
```

## Project Structure

```
Sphere/
├── src/
│   ├── __init__.py
│   ├── sphere_function.py      # Sphere function implementation
│   ├── evolutionary_algorithm.py  # EA implementation
│   └── visualization.py        # Visualization tools
├── tests/
│   └── (test files)
├── docs/
│   └── (documentation)
├── output/                     # Generated outputs
│   ├── fitness_3d.png
│   ├── fitness_evolution.png
│   ├── convergence_analysis.png
│   └── fitness_table.csv
├── main.py                     # Main script
├── requirements.txt
└── README.md
```

## Output Files

After running the script, the following files will be generated in the `output/` directory:

- **fitness_3d.png**: 3D visualization of fitness evolution
- **fitness_evolution.png**: 2D plot of fitness over generations
- **convergence_analysis.png**: Convergence analysis plots
- **fitness_table.csv**: Table of best fitness values per generation

## Algorithm Details

### EA Steps

1. **Initialize Population**: Create a random set of candidate solutions
2. **Evaluate Fitness**: Compute the Sphere function for each individual
3. **Select Parents**: Choose parents using tournament selection
4. **Crossover**: Combine parents using arithmetic crossover
5. **Mutation**: Apply Gaussian mutation to offspring
6. **Elitism**: Keep the best individuals for the next generation
7. **Repeat**: Continue until convergence or max generations

### Selection

- **Tournament Selection**: Randomly select k individuals and choose the best

### Crossover

- **Arithmetic Crossover**: 
  \[
  child_1 = \alpha \cdot parent_1 + (1 - \alpha) \cdot parent_2
  \]
  \[
  child_2 = (1 - \alpha) \cdot parent_1 + \alpha \cdot parent_2
  \]

### Mutation

- **Gaussian Mutation**: Add random noise from a normal distribution
  \[
  x_i' = x_i + \mathcal{N}(0, \sigma^2)
  \]

## References

See the explanation paper in `docs/` for detailed information, flowcharts, equations, and citations.

## License

This project is part of an academic assignment.


