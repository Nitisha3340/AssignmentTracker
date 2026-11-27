import unittest
from app import add_assignment, assignments

class TestAssignment(unittest.TestCase):

    def setUp(self):
        assignments.clear()

    def test_add_assignment(self):
        add_assignment("DBMS")
        self.assertIn("DBMS", assignments)

    def test_assignment_count(self):
        add_assignment("Python")
        self.assertEqual(len(assignments), 1)

if __name__ == "__main__":
    unittest.main()