"""
Tests for the Sphere function implementation.

Validates core fitness function correctness to ensure EA operates on
accurate fitness evaluations. Without correct fitness calculations,
optimization results are meaningless.
"""

import unittest
import numpy as np
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from sphere_function import sphere_function, evaluate_population, get_bounds


class TestSphereFunction(unittest.TestCase):
    """
    Test cases for the Sphere function.
    
    Groups all Sphere function tests together to verify mathematical correctness
    and edge cases. Ensures the foundation of the EA is reliable before testing
    higher-level algorithm components.
    """
    
    def test_sphere_function_zero(self):
        """
        Test that the Sphere function returns 0 at the origin.
        
        Verifies the known global optimum (zero) is correctly identified.
        Critical for validating EA convergence to the correct solution.
        """
        x = np.zeros(10)
        result = sphere_function(x)
        self.assertAlmostEqual(result, 0.0, places=10)
    
    def test_sphere_function_one(self):
        """
        Test that the Sphere function returns n for all ones.
        
        Validates mathematical correctness with a simple, predictable case
        where each dimension contributes equally to the fitness value.
        """
        x = np.ones(5)
        result = sphere_function(x)
        self.assertAlmostEqual(result, 5.0, places=10)
    
    def test_sphere_function_values(self):
        """
        Test Sphere function with specific values.
        
        Confirms the sum-of-squares formula works correctly for arbitrary
        input values. Catches calculation errors in implementation.
        """
        x = np.array([1.0, 2.0, 3.0])
        result = sphere_function(x)
        expected = 1.0 + 4.0 + 9.0  # 1^2 + 2^2 + 3^2 = 14
        self.assertAlmostEqual(result, expected, places=10)
    
    def test_evaluate_population(self):
        """
        Test population evaluation.
        
        Ensures batch evaluation processes multiple individuals correctly.
        Critical for EA efficiency since population evaluation happens every generation.
        """
        population = np.array([
            [0.0, 0.0, 0.0],
            [1.0, 1.0, 1.0],
            [2.0, 2.0, 2.0]
        ])
        fitness = evaluate_population(population)
        expected = np.array([0.0, 3.0, 12.0])
        np.testing.assert_array_almost_equal(fitness, expected, decimal=10)
    
    def test_get_bounds(self):
        """
        Test bounds generation.
        
        Validates boundary configuration to ensure search space constraints
        are properly defined. Incorrect bounds affect initialization and mutation.
        """
        lower, upper = get_bounds(5, -5.12, 5.12)
        self.assertEqual(len(lower), 5)
        self.assertEqual(len(upper), 5)
        self.assertTrue(np.all(lower == -5.12))
        self.assertTrue(np.all(upper == 5.12))


if __name__ == '__main__':
    unittest.main()


