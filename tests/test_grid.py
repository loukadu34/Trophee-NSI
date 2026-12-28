import unittest

from sources.grid import FREE, PATH, Grid


class GridTests(unittest.TestCase):
    def test_path_marks_only_the_given_cells(self):
        grid = Grid(3, 2, [(0, 0), {"x": 2, "y": 0}])

        self.assertEqual(grid.get_cell(0, 0)["type"], PATH)
        self.assertEqual(grid.get_cell(0, 2)["type"], PATH)
        self.assertEqual(grid.get_cell(1, 0)["type"], FREE)

    def test_external_character_can_be_placed_and_removed(self):
        grid = Grid(2, 2)
        character = object()

        grid.set_warrior(1, 1, character)

        self.assertIs(grid.get_warrior(1, 1), character)
        self.assertIs(grid.remove_warrior(1, 1), character)
        self.assertIsNone(grid.get_warrior(1, 1))

    def test_character_cannot_be_placed_on_path_or_occupied_cell(self):
        grid = Grid(2, 2, [(0, 0)])
        character = object()

        with self.assertRaises(ValueError):
            grid.set_warrior(0, 0, character)

        grid.set_warrior(1, 1, character)
        with self.assertRaises(ValueError):
            grid.set_warrior(1, 1, object())

    def test_invalid_new_path_does_not_change_the_current_path(self):
        grid = Grid(2, 2, [(0, 0)])

        with self.assertRaises(IndexError):
            grid.set_path([(1, 1), (5, 5)])

        self.assertEqual(grid.get_cell(0, 0)["type"], PATH)
        self.assertEqual(grid.get_cell(1, 1)["type"], FREE)
        self.assertEqual(grid.path, [{"row": 0, "column": 0}])

    def test_path_cannot_use_an_occupied_free_cell(self):
        grid = Grid(2, 2, [(0, 0)])
        character = object()
        grid.set_warrior(1, 1, character)

        with self.assertRaises(ValueError):
            grid.set_path([(1, 1)])
        with self.assertRaises(ValueError):
            grid.set_cell_type(1, 1, PATH)

        self.assertIs(grid.get_warrior(1, 1), character)
        self.assertEqual(grid.get_cell(1, 1)["type"], FREE)

    def test_path_position_must_use_integer_coordinates(self):
        grid = Grid(2, 2, [(0, 0)])

        with self.assertRaises(IndexError):
            grid.set_path([(1.5, 1)])

        self.assertEqual(grid.path, [{"row": 0, "column": 0}])
        self.assertEqual(grid.get_cell(0, 0)["type"], PATH)

    def test_pixel_position_and_offsets(self):
        grid = Grid(2, 2, cell_size=10)

        self.assertEqual(grid.pixel_to_cell(10, 10), (1, 1))
        self.assertEqual(grid.pixel_to_cell(15, 15, 5, 5), (1, 1))
        self.assertIsNone(grid.pixel_to_cell(20, 0))


if __name__ == "__main__":
    unittest.main()
