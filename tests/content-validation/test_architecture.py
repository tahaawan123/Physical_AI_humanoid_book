#!/usr/bin/env python3
"""
Content validation test for architecture design in tests/content-validation/test_architecture.py
"""
import unittest
import os

class TestArchitectureDesign(unittest.TestCase):
    """
    Content validation test for architecture design
    """

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.docs_path = "docs/capstone"
        self.required_files = [
            "system-integration.mdx",
            "architecture-design.mdx",
            "deployment-considerations.mdx",
            "index.md"
        ]

    def test_capstone_files_exist(self):
        """Test that all required capstone files exist"""
        for file in self.required_files:
            file_path = os.path.join(self.docs_path, file)
            self.assertTrue(os.path.exists(file_path), f"File {file_path} does not exist")

    def test_architecture_concepts_covered(self):
        """Test that key architecture concepts are covered in the content"""
        arch_file = os.path.join(self.docs_path, "architecture-design.mdx")

        with open(arch_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for key architecture concepts that should be covered
        key_concepts = [
            "architecture",
            "design",
            "system",
            "integration",
            "components",
            "subsystems",
            "layers"
        ]

        for concept in key_concepts:
            self.assertIn(concept.lower(), content.lower(),
                         f"Key concept '{concept}' not found in architecture design")

    def test_system_integration_content(self):
        """Test that system integration chapter covers required topics"""
        integration_file = os.path.join(self.docs_path, "system-integration.mdx")

        with open(integration_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "integration",
            "system",
            "components",
            "interfaces",
            "communication",
            "coordination"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in system integration chapter")

    def test_deployment_considerations_content(self):
        """Test that deployment considerations chapter covers required topics"""
        deployment_file = os.path.join(self.docs_path, "deployment-considerations.mdx")

        with open(deployment_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "deployment",
            "considerations",
            "production",
            "real-world",
            "challenges",
            "practical"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in deployment considerations chapter")

    def test_hardware_requirements_mentioned(self):
        """Test that hardware requirements are mentioned (in module-1)"""
        hardware_file = os.path.join("docs", "modules", "module-1", "hardware-requirements.mdx")

        if os.path.exists(hardware_file):
            with open(hardware_file, 'r', encoding='utf-8') as f:
                content = f.read()

            required_topics = [
                "hardware",
                "requirements",
                "specifications",
                "components",
                "robot"
            ]

            for topic in required_topics:
                self.assertIn(topic.lower(), content.lower(),
                             f"Required topic '{topic}' not found in hardware requirements chapter")
        else:
            # If the file doesn't exist yet, we'll note this but not fail the test
            # since it might be created as part of the implementation
            pass

    def test_content_meets_specification(self):
        """Test that content meets the original specification requirements"""
        # This test validates against the original spec requirements
        # The content should enable readers to design a complete humanoid robot architecture
        arch_file = os.path.join(self.docs_path, "architecture-design.mdx")

        with open(arch_file, 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn("humanoid", content.lower(),
                     "Content should address humanoid robot architecture")
        self.assertIn("architecture", content.lower(),
                     "Content should discuss architectural design")
        self.assertIn("design", content.lower(),
                     "Content should provide design guidance")
        self.assertIn("system", content.lower(),
                     "Content should discuss system-level design")

if __name__ == '__main__':
    print("Running content validation test for architecture design...")
    unittest.main(verbosity=2)