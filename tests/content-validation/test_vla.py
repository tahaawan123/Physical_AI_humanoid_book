#!/usr/bin/env python3
"""
Content validation test for VLA systems in tests/content-validation/test_vla.py
"""
import unittest
import os

class TestVLASystems(unittest.TestCase):
    """
    Content validation test for Vision-Language-Action (VLA) systems
    """

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.docs_path = "docs/modules/module-4"
        self.required_files = [
            "vla-systems-overview.mdx",
            "natural-language-interaction.mdx",
            "human-robot-interaction.mdx",
            "index.md"
        ]

    def test_module_4_files_exist(self):
        """Test that all required module 4 files exist"""
        for file in self.required_files:
            file_path = os.path.join(self.docs_path, file)
            self.assertTrue(os.path.exists(file_path), f"File {file_path} does not exist")

    def test_vla_core_concepts_covered(self):
        """Test that key VLA concepts are covered in the content"""
        overview_file = os.path.join(self.docs_path, "vla-systems-overview.mdx")

        with open(overview_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for key VLA concepts that should be covered
        key_concepts = [
            "vision",
            "language",
            "action",
            "perception",
            "embodied ai",
            "multimodal"
        ]

        for concept in key_concepts:
            self.assertIn(concept.lower(), content.lower(),
                         f"Key concept '{concept}' not found in VLA systems overview")

    def test_natural_language_interaction_content(self):
        """Test that natural language interaction chapter covers required topics"""
        nli_file = os.path.join(self.docs_path, "natural-language-interaction.mdx")

        with open(nli_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "natural language",
            "command",
            "understanding",
            "intent",
            "dialogue",
            "speech"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in natural language interaction chapter")

    def test_human_robot_interaction_content(self):
        """Test that human-robot interaction chapter covers required topics"""
        hri_file = os.path.join(self.docs_path, "human-robot-interaction.mdx")

        with open(hri_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "human robot",
            "interaction",
            "social",
            "collaboration",
            "communication",
            "interface"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in human-robot interaction chapter")

    def test_vla_architecture_mentioned(self):
        """Test that VLA system architecture is discussed"""
        overview_file = os.path.join(self.docs_path, "vla-systems-overview.mdx")

        with open(overview_file, 'r', encoding='utf-8') as f:
            content = f.read()

        architecture_terms = [
            "architecture", "system", "integration", "pipeline", "processing",
            "modalities", "fusion", "control"
        ]

        has_architecture = any(term in content.lower() for term in architecture_terms)
        self.assertTrue(has_architecture,
                       "Content should discuss VLA system architecture")

    def test_content_meets_specification(self):
        """Test that content meets the original specification requirements"""
        # This test validates against the original spec requirements
        # The content should enable readers to understand VLA systems for humanoid robots
        nli_file = os.path.join(self.docs_path, "natural-language-interaction.mdx")

        with open(nli_file, 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn("humanoid", content.lower(),
                     "Content should specifically address humanoid robots")
        self.assertIn("command", content.lower(),
                     "Content should discuss understanding natural language commands")
        self.assertIn("action", content.lower(),
                     "Content should discuss executing physical actions")

if __name__ == '__main__':
    print("Running content validation test for VLA systems...")
    unittest.main(verbosity=2)