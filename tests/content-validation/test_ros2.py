#!/usr/bin/env python3
"""
Content validation test for ROS 2 fundamentals in tests/content-validation/test_ros2.py
"""
import unittest
import os

class TestROS2Fundamentals(unittest.TestCase):
    """
    Content validation test for ROS 2 fundamentals
    """

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.docs_path = "docs/modules/module-2"
        self.required_files = [
            "ros2-overview.mdx",
            "nodes-topics-actions.mdx",
            "humanoid-control.mdx",
            "index.md"
        ]

    def test_module_2_files_exist(self):
        """Test that all required module 2 files exist"""
        for file in self.required_files:
            file_path = os.path.join(self.docs_path, file)
            self.assertTrue(os.path.exists(file_path), f"File {file_path} does not exist")

    def test_ros2_core_concepts_covered(self):
        """Test that key ROS 2 concepts are covered in the content"""
        overview_file = os.path.join(self.docs_path, "ros2-overview.mdx")

        with open(overview_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for key ROS 2 concepts that should be covered
        key_concepts = [
            "nodes",
            "topics",
            "services",
            "actions",
            "packages",
            "launch files"
        ]

        for concept in key_concepts:
            self.assertIn(concept.lower(), content.lower(),
                         f"Key concept '{concept}' not found in ROS 2 overview")

    def test_nodes_topics_actions_content(self):
        """Test that nodes-topics-actions chapter covers required topics"""
        nta_file = os.path.join(self.docs_path, "nodes-topics-actions.mdx")

        with open(nta_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "node",
            "topic",
            "publisher",
            "subscriber",
            "service",
            "action"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in nodes-topics-actions chapter")

    def test_humanoid_control_content(self):
        """Test that humanoid control chapter covers required topics"""
        hc_file = os.path.join(self.docs_path, "humanoid-control.mdx")

        with open(hc_file, 'r', encoding='utf-8') as f:
            content = f.read()

        required_topics = [
            "control systems",
            "humanoid",
            "robot",
            "motion",
            "actuators"
        ]

        for topic in required_topics:
            self.assertIn(topic.lower(), content.lower(),
                         f"Required topic '{topic}' not found in humanoid control chapter")

    def test_content_meets_specification(self):
        """Test that content meets the original specification requirements"""
        # This test validates against the original spec requirements
        # The content should enable readers to learn ROS 2 fundamentals for humanoid control
        hc_file = os.path.join(self.docs_path, "humanoid-control.mdx")

        with open(hc_file, 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn("humanoid", content.lower(),
                     "Content should specifically address humanoid robot control")
        self.assertIn("control", content.lower(),
                     "Content should discuss control systems")
        self.assertIn("ros", content.lower(),
                     "Content should discuss ROS 2 concepts")

if __name__ == '__main__':
    print("Running content validation test for ROS 2 fundamentals...")
    unittest.main(verbosity=2)