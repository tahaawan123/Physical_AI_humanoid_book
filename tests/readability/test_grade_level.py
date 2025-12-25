#!/usr/bin/env python3
"""
Readability test to ensure Grade 10-12 level in tests/readability/test_grade_level.py
"""
import unittest
import os
import re
from collections import Counter

def calculate_flesch_kincaid_grade_level(text):
    """
    Calculate the Flesch-Kincaid Grade Level for the given text.
    Formula: 0.39 * (total_words / total_sentences) + 11.8 * (total_syllables / total_words) - 15.59
    """
    # Remove special formatting characters for accurate count
    clean_text = re.sub(r'[^\w\s\.\!\?]', ' ', text)

    # Count sentences (end with . ! or ?)
    sentences = re.split(r'[.!?]+', clean_text)
    sentences = [s.strip() for s in sentences if s.strip()]
    total_sentences = len(sentences)

    # Count words
    words = re.findall(r'\b\w+\b', clean_text.lower())
    total_words = len(words)

    # Count syllables
    total_syllables = 0
    for word in words:
        syllable_count = count_syllables(word)
        total_syllables += syllable_count

    if total_words == 0 or total_sentences == 0 or total_syllables == 0:
        return 0

    # Calculate Flesch-Kincaid Grade Level
    avg_words_per_sentence = total_words / total_sentences
    avg_syllables_per_word = total_syllables / total_words

    grade_level = 0.39 * avg_words_per_sentence + 11.8 * avg_syllables_per_word - 15.59
    return grade_level

def count_syllables(word):
    """Count the number of syllables in a word."""
    word = word.lower()
    vowels = "aeiouy"
    syllable_count = 0
    prev_was_vowel = False

    for i, char in enumerate(word):
        is_vowel = char in vowels
        if is_vowel and not prev_was_vowel:
            syllable_count += 1
        prev_was_vowel = is_vowel

    # Handle silent 'e' at the end
    if word.endswith('e') and syllable_count > 1:
        syllable_count -= 1

    # Handle words that end with 'ed' - sometimes doesn't create a syllable
    if word.endswith('ed') and not any(c in vowels for c in word[-3:-2]):
        # If the letter before 'ed' is not a vowel, 'ed' might not be a syllable
        pass

    # Ensure at least one syllable for any word
    if syllable_count == 0 and len(word) > 0:
        syllable_count = 1

    return syllable_count

class TestReadabilityGradeLevel(unittest.TestCase):
    """
    Readability test to ensure Grade 10-12 level
    """

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.docs_path = "docs"
        self.modules_path = os.path.join(self.docs_path, "modules")
        self.grade_min = 10.0
        self.grade_max = 12.0

    def get_all_markdown_files(self):
        """Get all markdown and MDX files from docs directory."""
        md_files = []
        for root, dirs, files in os.walk(self.modules_path):
            for file in files:
                if file.endswith(('.md', '.mdx')):
                    md_files.append(os.path.join(root, file))
        return md_files

    def test_readability_grade_level(self):
        """Test that all content maintains Flesch-Kincaid Grade 10-12 readability."""
        md_files = self.get_all_markdown_files()

        if not md_files:
            self.fail("No markdown files found to test readability")

        readability_results = {}

        for file_path in md_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Skip short files or files that are mostly metadata
            if len(content) < 100:
                continue

            grade_level = calculate_flesch_kincaid_grade_level(content)
            readability_results[file_path] = grade_level

            # Test that grade level is within acceptable range
            self.assertGreaterEqual(
                grade_level,
                self.grade_min,
                f"File {file_path} has readability grade level {grade_level:.2f}, "
                f"which is below the minimum required level of {self.grade_min}"
            )

            self.assertLessEqual(
                grade_level,
                self.grade_max,
                f"File {file_path} has readability grade level {grade_level:.2f}, "
                f"which is above the maximum required level of {self.grade_max}"
            )

        print(f"Readability test passed for {len(readability_results)} files")
        print("Grade level ranges:")
        if readability_results:
            grades = list(readability_results.values())
            print(f"  Min: {min(grades):.2f}")
            print(f"  Max: {max(grades):.2f}")
            print(f"  Average: {sum(grades)/len(grades):.2f}")

    def test_sample_text_readability(self):
        """Test readability calculation with known sample texts."""
        # Simple text that should be low grade level
        simple_text = "The cat sat on the mat. It was a good cat."
        grade_level = calculate_flesch_kincaid_grade_level(simple_text)
        self.assertGreaterEqual(grade_level, 0)  # Should be positive

        # More complex text
        complex_text = (
            "The implementation of sophisticated embodied intelligence systems "
            "requires comprehensive understanding of perception-action coupling mechanisms. "
            "These complex architectures must effectively integrate multimodal sensory "
            "processing with adaptive motor control systems."
        )
        complex_grade = calculate_flesch_kincaid_grade_level(complex_text)
        self.assertGreaterEqual(complex_grade, grade_level)  # Should be higher grade level

if __name__ == '__main__':
    print("Running readability test to ensure Grade 10-12 level...")
    unittest.main(verbosity=2)