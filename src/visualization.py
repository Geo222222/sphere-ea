"""
Visualization module for EA results

Creates 3D plots of fitness over generations and tables of best fitness values.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
from typing import List


def plot_fitness_3d(fitness_history: List[float], best_fitness_history: List[float], 
                    output_path: str = 'output/fitness_3d.png'):
    """
    Create a 3D plot showing fitness over generations with surface visualization.
    
    Provides a visual comparison between average and best fitness trends
    in a single 3D view. Helps identify convergence patterns and the gap between
    population average and best performer.
    
    Args:
        fitness_history: List of average fitness values per generation
        best_fitness_history: List of best fitness values per generation
        output_path: Path to save the plot
    """
    gen_range = np.arange(len(fitness_history))
    fitness_arr = np.array(fitness_history)
    best_fitness_arr = np.array(best_fitness_history)
    
    fig = plt.figure(figsize=(14, 10))
    ax = fig.add_subplot(111, projection='3d')
    
    # Create mesh for surface plot
    # X: Generation, Y: Fitness type index, Z: Fitness value
    gen_mesh = np.array([gen_range, gen_range])
    type_mesh = np.array([[0]*len(gen_range), [1]*len(gen_range)])
    fitness_mesh = np.array([fitness_arr, best_fitness_arr])
    
    # Plot surface connecting average and best fitness
    ax.plot_surface(gen_mesh, type_mesh, fitness_mesh, 
                    alpha=0.4, cmap='viridis', edgecolor='gray', linewidth=0.5)
    
    # Plot lines for better visibility
    ax.plot(gen_range, np.zeros(len(gen_range)), fitness_arr, 
            label='Average Fitness', linewidth=3, color='blue', alpha=0.9, marker='o', markersize=4)
    ax.plot(gen_range, np.ones(len(gen_range)), best_fitness_arr, 
            label='Best Fitness', linewidth=3, color='red', alpha=0.9, marker='s', markersize=4)
    
    # Add scatter points for key generations
    key_indices = [0, len(gen_range)//4, len(gen_range)//2, 
                   3*len(gen_range)//4, len(gen_range)-1]
    ax.scatter(gen_range[key_indices], np.zeros(len(key_indices)), 
               fitness_arr[key_indices],
               color='blue', s=150, marker='o', alpha=0.9, edgecolors='black', linewidths=2)
    ax.scatter(gen_range[key_indices], np.ones(len(key_indices)), 
               best_fitness_arr[key_indices],
               color='red', s=150, marker='s', alpha=0.9, edgecolors='black', linewidths=2)
    
    ax.set_xlabel('Generation', fontsize=12, labelpad=10)
    ax.set_ylabel('Fitness Type\n(0=Average, 1=Best)', fontsize=12, labelpad=10)
    ax.set_zlabel('Fitness Value', fontsize=12, labelpad=10)
    ax.set_title('Fitness Evolution Over Generations (3D View)', fontsize=14, pad=20)
    ax.legend(loc='upper left', fontsize=10)
    ax.grid(True, alpha=0.3)
    
    # Set viewing angle for better visualization
    ax.view_init(elev=25, azim=45)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"3D plot saved to {output_path}")
    plt.close()


def plot_fitness_evolution(fitness_history: List[float], best_fitness_history: List[float],
                           output_path: str = 'output/fitness_evolution.png'):
    """
    Create a 2D plot showing fitness evolution over generations.
    
    Standard 2D visualization for analyzing convergence trends over time.
    Log scale reveals improvements across orders of magnitude, essential for
    understanding EA performance across many generations.
    
    Args:
        fitness_history: List of average fitness values per generation
        best_fitness_history: List of best fitness values per generation
        output_path: Path to save the plot
    """
    generations = np.arange(len(fitness_history))
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    ax.plot(generations, fitness_history, label='Average Fitness', 
            linewidth=2, color='blue', alpha=0.7)
    ax.plot(generations, best_fitness_history, label='Best Fitness', 
            linewidth=2, color='red', alpha=0.7)
    
    ax.set_xlabel('Generation', fontsize=12)
    ax.set_ylabel('Fitness Value (log scale)', fontsize=12)
    ax.set_yscale('log')
    ax.set_title('Fitness Evolution Over Generations', fontsize=14)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"2D plot saved to {output_path}")
    plt.close()


def create_fitness_table(best_fitness_history: List[float], 
                        output_path: str = 'output/fitness_table.csv'):
    """
    Create a table of best fitness values over generations.
    
    Enables quantitative analysis through numerical data export.
    Improvement metrics help quantify convergence rate and algorithm effectiveness
    for reporting and comparison purposes.
    
    Args:
        best_fitness_history: List of best fitness values per generation
        output_path: Path to save the table
    """
    df = pd.DataFrame({
        'Generation': range(len(best_fitness_history)),
        'Best_Fitness': best_fitness_history
    })
    
    # Add improvement column
    df['Improvement'] = df['Best_Fitness'].diff().fillna(0)
    df['Cumulative_Improvement'] = df['Best_Fitness'].iloc[0] - df['Best_Fitness']
    
    df.to_csv(output_path, index=False)
    print(f"Fitness table saved to {output_path}")
    
    # Also print a summary table
    print("\n" + "="*60)
    print("FITNESS SUMMARY TABLE")
    print("="*60)
    print(df.to_string(index=False))
    print("="*60)
    
    return df


def plot_convergence_analysis(fitness_history: List[float], best_fitness_history: List[float],
                              output_path: str = 'output/convergence_analysis.png'):
    """
    Create convergence analysis plots.
    
    Combines fitness trends and improvement rates in one view to diagnose
    convergence behavior. Identifies when the algorithm plateaus or if it's still
    actively improving.
    
    Args:
        fitness_history: List of average fitness values per generation
        best_fitness_history: List of best fitness values per generation
        output_path: Path to save the plot
    """
    fig, axes = plt.subplots(2, 1, figsize=(12, 10))
    
    generations = np.arange(len(fitness_history))
    
    # Plot 1: Fitness over generations
    axes[0].plot(generations, fitness_history, label='Average Fitness', 
                 linewidth=2, color='blue', alpha=0.7)
    axes[0].plot(generations, best_fitness_history, label='Best Fitness', 
                 linewidth=2, color='red', alpha=0.7)
    axes[0].set_xlabel('Generation', fontsize=11)
    axes[0].set_ylabel('Fitness Value', fontsize=11)
    axes[0].set_yscale('log')
    axes[0].set_title('Fitness Convergence', fontsize=12)
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Plot 2: Improvement rate
    improvement = np.diff(best_fitness_history)
    axes[1].plot(generations[1:], improvement, 
                 linewidth=2, color='green', alpha=0.7)
    axes[1].axhline(y=0, color='black', linestyle='--', linewidth=1)
    axes[1].set_xlabel('Generation', fontsize=11)
    axes[1].set_ylabel('Fitness Improvement', fontsize=11)
    axes[1].set_title('Improvement Rate Over Generations', fontsize=12)
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Convergence analysis saved to {output_path}")
    plt.close()

