import unittest

from dsa_project.sorting import bubble_sort, merge_sort
from dsa_project.search import linear_search, binary_search


class TestDsaProject(unittest.TestCase):
    def test_bubble_sort(self):
        self.assertEqual(bubble_sort([3, 1, 2]), [1, 2, 3])

    def test_merge_sort(self):
        self.assertEqual(merge_sort([3, 1, 2]), [1, 2, 3])

    def test_linear_search(self):
        self.assertEqual(linear_search([1, 2, 3], 2), 1)
        self.assertIsNone(linear_search([1, 2, 3], 4))

    def test_binary_search(self):
        self.assertEqual(binary_search([1, 2, 3], 2), 1)
        self.assertIsNone(binary_search([1, 2, 3], 4))


if __name__ == "__main__":
    unittest.main()
