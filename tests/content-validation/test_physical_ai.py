#!/usr/bin/env python3
"""
Content validation test for Physical AI fundamentals in tests/content-validation/test_physical_ai.py
"""
import unittest
import os

class TestPhysicalAIFundamentals(unittest.TestCase):
    """
    Content validation test for Physical AI fundamentals
    """

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.docs_path = "docs/modules/module-1"
        self.required_files = [
            "physical-ai-foundations.mdx",
            "embodied-intelligence.mdx",
            "physical-ai-challenges.mdx",
            "index.md"
        ]

    def test_module_1_files_exist(self):
        """Test that all required module 1 files exist"""
        for file in self.required_files:
            file_path = os.path.join(self.docs_path, file)
            self.assertTrue(os.path.exists(file_path), f"File {file_path} does not exist")

    def test_physical_ai_concepts_covered(self):
        """Test that key Physical AI concepts are covered in the content"""
        foundations_file = os.path.join(self.docs_path, "physical-ai-foundations.mdx")

        with open(foundations_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for key concepts that should be in Physical AI fundamentals
        key_concepts = [
            "embodied intelligence",
            "physical interaction",
            "sensorimotor learning",
            "embodied cognition"
        ]

        for concept in key_concepts:
            self.assertIn(concept.lower(), content.lower(),
                         f"Key concept '{concept}' not found in Physical AI fundamentals")

    def test_embodied_intelligence_content(self):
        """Test that embodied intelligence chapter covers required topics"""
        ei_file = os.path.join(self.docs_path, "embodied-intelligence.mdx")

        with open(ei_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "embodied cognition",
            "perception-action loops",
            "environment interaction"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in embodied intelligence chapter")

    def test_content_meets_specification(self):
        """Test that content meets the original specification requirements"""
        # This test validates against the original spec requirements
        # The content should bridge the gap between digital AI models and physical robots
        foundations_file = os.path.join(self.docs_path, "physical-ai-foundations.mdx")

        with open(foundations_file, 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn("digital AI", content.lower() or "traditional AI",
                     "Content should address the relationship between digital AI and physical robots")
        self.assertIn("physical robot", content.lower() or "embodied system",
                     "Content should discuss physical implementations")

if __name__ == '__main__':
    print("Running content validation test for Physical AI fundamentals...")
    unittest.main(verbosity=2)