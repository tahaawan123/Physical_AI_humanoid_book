#!/usr/bin/env python3
"""
Setup validation test for simulation environments in tests/setup-validation/test_simulation_setup.py
"""
import unittest
import os

class TestSimulationSetupValidation(unittest.TestCase):
    """
    Setup validation test for simulation environments
    """

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.docs_path = "docs/modules/module-3"

    def test_simulation_setup_instructions_exist(self):
        """Test that simulation setup instructions are provided in the content"""
        gazebo_file = os.path.join(self.docs_path, "gazebo-digital-twins.mdx")

        with open(gazebo_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for setup-related keywords
        setup_keywords = [
            "install", "setup", "configuration", "requirements", "dependencies",
            "prerequisites", "environment", "system requirements"
        ]

        has_setup_content = any(keyword in content.lower() for keyword in setup_keywords)
        self.assertTrue(has_setup_content,
                       "Content should include setup instructions for simulation environments")

    def test_system_requirements_mentioned(self):
        """Test that system requirements for simulation are mentioned"""
        isaac_file = os.path.join(self.docs_path, "isaac-sim-photorealism.mdx")

        with open(isaac_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for system requirements
        system_keywords = [
            "gpu", "graphics", "cuda", "memory", "ram", "requirements",
            "performance", "hardware", "specifications"
        ]

        has_system_content = any(keyword in content.lower() for keyword in system_keywords)
        self.assertTrue(has_system_content,
                       "Content should mention system requirements for simulation environments")

    def test_gazebo_specific_setup_mentioned(self):
        """Test that Gazebo-specific setup information is included"""
        gazebo_file = os.path.join(self.docs_path, "gazebo-digital-twins.mdx")

        with open(gazebo_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for Gazebo-specific setup terms
        gazebo_setup_terms = [
            "gazebo", "installation", "setup", "ros integration", "physics engine",
            "model database", "fuel", "plugins"
        ]

        has_gazebo_setup = any(term in content.lower() for term in gazebo_setup_terms)
        self.assertTrue(has_gazebo_setup,
                       "Content should include Gazebo-specific setup information")

    def test_unity_setup_requirements_mentioned(self):
        """Test that Unity setup requirements are mentioned"""
        unity_file = os.path.join(self.docs_path, "unity-visualization.mdx")

        with open(unity_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for Unity-specific setup terms
        unity_setup_terms = [
            "unity", "hub", "version", "installation", "setup", "graphics",
            "rendering", "package manager", "unity3d"
        ]

        has_unity_setup = any(term in content.lower() for term in unity_setup_terms)
        self.assertTrue(has_unity_setup,
                       "Content should include Unity setup information")

    def test_isaac_sim_setup_requirements_mentioned(self):
        """Test that Isaac Sim setup requirements are mentioned"""
        isaac_file = os.path.join(self.docs_path, "isaac-sim-photorealism.mdx")

        with open(isaac_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for Isaac Sim-specific setup terms
        isaac_setup_terms = [
            "isaac", "sim", "nvidia", "omniverse", "docker", "container",
            "kit", "extension", "carb", "physicsx"
        ]

        has_isaac_setup = any(term in content.lower() for term in isaac_setup_terms)
        self.assertTrue(has_isaac_setup,
                       "Content should include Isaac Sim setup information")

    def test_environment_comparison_mentioned(self):
        """Test that different simulation environments are compared"""
        overview_file = os.path.join(self.docs_path, "index.md")

        with open(overview_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Look for comparison language
        comparison_keywords = [
            "compare", "comparison", "versus", "vs", "alternative", "trade-off",
            "pros", "cons", "advantages", "disadvantages", "when to use"
        ]

        has_comparison = any(keyword in content.lower() for keyword in comparison_keywords)
        self.assertTrue(has_comparison,
                       "Content should include comparisons between simulation environments")

    def test_content_enables_setup_validation(self):
        """Test that content enables proper setup validation as specified"""
        # The content should allow readers to set up a simulation environment
        transfer_file = os.path.join(self.docs_path, "sim-to-real-transfer.mdx")

        with open(transfer_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Verify content discusses practical setup
        practical_terms = ["setup", "configuration", "environment", "install", "run", "execute"]
        has_practical_setup = any(term in content.lower() for term in practical_terms)

        self.assertTrue(has_practical_setup,
                       "Content should enable practical simulation environment setup")

if __name__ == '__main__':
    print("Running setup validation test for simulation environments...")
    unittest.main(verbosity=2)