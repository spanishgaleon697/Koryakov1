import unittest
from lab42 import find_common_elements


class TestFindCommonElements(unittest.TestCase):
    def test_common_elements_and_order(self) -> None:
        list1 = [10, 20, 30, 40, 50]
        list2 = [50, 20, 60, 10]
        # Порядок определяется первым списком: 10, затем 20, затем 50
        self.assertEqual(find_common_elements(list1, list2), [10, 20, 50])

    def test_completely_different_lists(self) -> None:
        self.assertEqual(find_common_elements([1, 2, 3], [4, 5, 6]), [])
        self.assertEqual(find_common_elements(["a", "b"], ["c", "d"]), [])

    def test_empty_lists(self) -> None:
        self.assertEqual(find_common_elements([], []), [])
        self.assertEqual(find_common_elements([1, 2, 3], []), [])
        self.assertEqual(find_common_elements([], [1, 2, 3]), [])

    def test_duplicates_in_lists(self) -> None:
        list1 = [3, 1, 2, 3, 2, 4, 1]
        list2 = [2, 2, 3, 3, 5]
        # Первое появление общих элементов в list1: сначала 3, потом 2
        self.assertEqual(find_common_elements(list1, list2), [3, 2])

    def test_mixed_hashable_types(self) -> None:
        list1 = ["apple", 42, (1, 2), "banana", 42]
        list2 = [(1, 2), "cherry", 42]
        self.assertEqual(find_common_elements(list1, list2), [42, (1, 2)])


if __name__ == "__main__":
    unittest.main()
