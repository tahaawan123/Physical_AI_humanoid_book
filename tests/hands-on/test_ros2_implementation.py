#!/usr/bin/env python3
"""
Hands-on validation test for ROS 2 implementation in tests/hands-on/test_ros2_implementation.py
"""
import unittest
import os

class TestROS2Implementation(unittest.TestCase):
    """
    Hands-on validation test for ROS 2 implementation
    """

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.docs_path = "docs/modules/module-2"
        self.required_code_examples_path = os.path.join(self.docs_path, "code-examples")

    def test_ros2_tutorials_described(self):
        """Test that ROS 2 tutorials are properly described in the content"""
        hc_file = os.path.join(self.docs_path, "humanoid-control.mdx")

        with open(hc_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check that the content describes how to follow ROS 2 tutorials
        self.assertIn("tutorial", content.lower(),
                     "Content should include tutorials for ROS 2 implementation")
        self.assertIn("example", content.lower(),
                     "Content should include practical examples")
        self.assertIn("implementation", content.lower(),
                     "Content should describe implementation approaches")

    def test_practical_examples_exist(self):
        """Test that practical examples are included in the content"""
        examples_file = os.path.join(self.docs_path, "humanoid-control.mdx")

        with open(examples_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Look for code snippets or examples
        self.assertIn("```", content,
                     "Content should include code examples using markdown code blocks")
        self.assertIn("code", content.lower(),
                     "Content should include code examples")

    def test_simulation_environment_mentioned(self):
        """Test that simulation environment for testing is mentioned"""
        hc_file = os.path.join(self.docs_path, "humanoid-control.mdx")

        with open(hc_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for simulation environment references
        simulation_terms = ["gazebo", "simulation", "simulator", "isaac", "unity"]
        has_simulation_reference = any(term in content.lower() for term in simulation_terms)

        self.assertTrue(has_simulation_reference,
                       "Content should mention simulation environments for testing")

    def test_hardware_abstraction_layer_described(self):
        """Test that hardware abstraction is discussed for transfer from sim to real"""
        nta_file = os.path.join(self.docs_path, "nodes-topics-actions.mdx")

        with open(nta_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for hardware abstraction concepts
        hal_terms = ["hardware abstraction", "ros control", "controllers", "drivers", "middleware"]
        has_hal_reference = any(term in content.lower() for term in hal_terms)

        self.assertTrue(has_hal_reference,
                       "Content should discuss hardware abstraction concepts")

    def test_ros2_architecture_patterns_covered(self):
        """Test that proper ROS 2 architecture patterns are covered"""
        overview_file = os.path.join(self.docs_path, "ros2-overview.mdx")

        with open(overview_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for architectural patterns
        arch_terms = ["architecture", "design pattern", "best practice", "component", "modular"]
        has_arch_reference = any(term in content.lower() for term in arch_terms)

        self.assertTrue(has_arch_reference,
                       "Content should cover ROS 2 architectural patterns")

    def test_content_enables_practical_implementation(self):
        """Test that content enables practical implementation as specified"""
        # The content should enable readers to follow ROS 2 tutorials and control a simulated humanoid robot
        hc_file = os.path.join(self.docs_path, "humanoid-control.mdx")

        with open(hc_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Verify content discusses practical implementation
        practical_terms = ["implement", "practice", "apply", "execute", "build", "create"]
        has_practical_reference = any(term in content.lower() for term in practical_terms)

        self.assertTrue(has_practical_reference,
                       "Content should enable practical implementation of ROS 2 concepts")

if __name__ == '__main__':
    print("Running hands-on validation test for ROS 2 implementation...")
    unittest.main(verbosity=2)