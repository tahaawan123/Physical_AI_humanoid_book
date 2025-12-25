#!/usr/bin/env python3
"""
Content validation test for simulation environments in tests/content-validation/test_simulation.py
"""
import unittest
import os

class TestSimulationEnvironments(unittest.TestCase):
    """
    Content validation test for simulation environments
    """

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.docs_path = "docs/modules/module-3"
        self.required_files = [
            "gazebo-digital-twins.mdx",
            "unity-visualization.mdx",
            "isaac-sim-photorealism.mdx",
            "sim-to-real-transfer.mdx",
            "index.md"
        ]

    def test_module_3_files_exist(self):
        """Test that all required module 3 files exist"""
        for file in self.required_files:
            file_path = os.path.join(self.docs_path, file)
            self.assertTrue(os.path.exists(file_path), f"File {file_path} does not exist")

    def test_simulation_environments_covered(self):
        """Test that key simulation environments are covered in the content"""
        gazebo_file = os.path.join(self.docs_path, "gazebo-digital-twins.mdx")

        with open(gazebo_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for key simulation environments that should be covered
        key_environments = [
            "gazebo",
            "digital twin",
            "simulation",
            "physics engine"
        ]

        for env in key_environments:
            self.assertIn(env.lower(), content.lower(),
                         f"Key environment/concept '{env}' not found in Gazebo chapter")

    def test_unity_content_covered(self):
        """Test that Unity visualization chapter covers required topics"""
        unity_file = os.path.join(self.docs_path, "unity-visualization.mdx")

        with open(unity_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "unity",
            "visualization",
            "rendering",
            "3d",
            "simulation"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in Unity visualization chapter")

    def test_isaac_sim_content_covered(self):
        """Test that Isaac Sim photorealism chapter covers required topics"""
        isaac_file = os.path.join(self.docs_path, "isaac-sim-photorealism.mdx")

        with open(isaac_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "isaac sim",
            "photorealism",
            "synthetic data",
            "rendering",
            "simulation"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in Isaac Sim chapter")

    def test_sim_to_real_transfer_content(self):
        """Test that sim-to-real transfer chapter covers required topics"""
        transfer_file = os.path.join(self.docs_path, "sim-to-real-transfer.mdx")

        with open(transfer_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "sim to real",
            "domain randomization",
            "transfer",
            "simulation to reality",
            "domain adaptation"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in sim-to-real transfer chapter")

    def test_content_meets_specification(self):
        """Test that content meets the original specification requirements"""
        # This test validates against the original spec requirements
        # The content should enable readers to set up simulation environments and train humanoid robots
        transfer_file = os.path.join(self.docs_path, "sim-to-real-transfer.mdx")

        with open(transfer_file, 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn("simulation", content.lower(),
                     "Content should discuss simulation environments")
        self.assertIn("training", content.lower(),
                     "Content should discuss training in simulation")
        self.assertIn("reality", content.lower() or "real",
                     "Content should discuss transfer to real robots")

if __name__ == '__main__':
    print("Running content validation test for simulation environments...")
    unittest.main(verbosity=2)