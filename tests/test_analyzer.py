import unittest
import tempfile
import os
from src.analyzer import extract_skills_from_file, determine_eligibility, validate_skills, categorize_skills

class TestAnalyzer(unittest.TestCase):

    def test_extract_skills_comma(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("python, java, sql")
            f_name = f.name

        try:
            skills = extract_skills_from_file(f_name)
            self.assertEqual(len(skills), 3)
            self.assertIn("python", skills)
        finally:
            if os.path.exists(f_name):
                os.remove(f_name)

    def test_extract_skills_newline(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("python\njava\nsql")
            f_name = f.name

        try:
            skills = extract_skills_from_file(f_name)
            self.assertEqual(len(skills), 3)
            self.assertIn("python", skills)
        finally:
            if os.path.exists(f_name):
                os.remove(f_name)

    def test_eligibility_rejected(self):
        result = determine_eligibility([])
        self.assertEqual(result['status'], "REJECTED")

    def test_eligibility_not_eligible(self):
        result = determine_eligibility(["python"])
        self.assertEqual(result['status'], "NOT ELIGIBLE")

    def test_eligibility_eligible(self):
        skills = ["python", "java", "sql"]
        result = determine_eligibility(skills)
        self.assertEqual(result['status'], "ELIGIBLE")

    def test_eligibility_highly_eligible(self):
        skills = ["python", "java", "sql", "git", "docker", "aws", "react"]
        result = determine_eligibility(skills)
        self.assertEqual(result['status'], "HIGHLY ELIGIBLE")

    def test_validate_skills(self):
        raw = ["python", "na", "null", "java", "a"]
        validated = validate_skills(raw)
        self.assertEqual(len(validated), 2)
        self.assertIn("python", validated)
        self.assertIn("java", validated)
        self.assertNotIn("na", validated)

    def test_categorize_skills(self):
        skills = ["python", "react", "communication", "unknown_skill"]
        categories = categorize_skills(skills)
        self.assertIn("python", categories["Programming"])
        self.assertIn("react", categories["Frameworks"])
        self.assertIn("communication", categories["Soft Skills"])
        self.assertIn("unknown_skill", categories["Uncategorized"])

    def test_batch_analyze(self):
        with tempfile.TemporaryDirectory() as temp_dir:
             with open(os.path.join(temp_dir, "resume1.txt"), "w") as f:
                 f.write("python, java")
             with open(os.path.join(temp_dir, "resume2.txt"), "w") as f:
                 f.write("sql")

             from src.analyzer import batch_analyze_resumes
             results = batch_analyze_resumes(temp_dir)
             self.assertEqual(len(results), 2)
