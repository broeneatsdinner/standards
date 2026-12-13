import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("selector_multi", ROOT / "python/selector_multi.py")
SM = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SM)


class ReorderTests(unittest.TestCase):
	def test_marks_and_cursor_follow_their_rows(self):
		state = SM.MultiSelect(["c", "a", "b"])
		state.marked = {0}
		state.cursor = 2
		state.reorder([1, 2, 0])
		self.assertEqual(state.rows, ["a", "b", "c"])
		self.assertEqual(state.marked, {2})
		self.assertEqual(state.rows[state.current()], "b")

	def test_cursor_counts_only_rows_the_filter_shows(self):
		state = SM.MultiSelect(["apple", "kiwi", "avocado"])
		state.query = "a"
		state.cursor = 1
		state.reorder([2, 1, 0])
		self.assertEqual(state.rows[state.current()], "avocado")

	def test_order_must_name_each_row_once(self):
		with self.assertRaises(ValueError):
			SM.MultiSelect(["a", "b"]).reorder([0, 0])


if __name__ == "__main__":
	unittest.main()
