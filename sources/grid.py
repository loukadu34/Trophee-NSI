


"""Gestion et affichage de la grille."""

from typing import Iterable, Optional


FREE = "free"
PATH = "path"
PLAYER = "player"
ENEMY = "enemy"


class Grid:
    """Une grille de cases indexees par ligne et par colonne."""

    def __init__(
        self,
        nb_columns: int = 10,
        nb_rows: int = 10,
        path: Optional[Iterable] = None,
        cell_size: int = 25,
    ) -> None:
        if nb_columns <= 0 or nb_rows <= 0:
            raise ValueError("Le nombre de colonnes et de lignes doit etre positif.")
        if cell_size <= 0:
            raise ValueError("La taille d'une case doit etre positive.")

        self.nb_columns = nb_columns
        self.nb_rows = nb_rows
        self.cell_size = cell_size
        self.grid = []
        for row in range(nb_rows):
            line = []
            for column in range(nb_columns):
                line.append({"type": FREE, "warrior": None})
            self.grid.append(line)

        self.path = []
        if path is not None:
            self.set_path(path)

    def __getitem__(self, row):
        return self.grid[row]

    def __iter__(self):
        return iter(self.grid)

    def __len__(self):
        return self.nb_rows

    def get_cell(self, row: int, column: int) -> dict:
        self._check_position(row, column)
        return self.grid[row][column]

    def set_cell_type(self, row: int, column: int, cell_type: str) -> dict:
        self._check_position(row, column)
        if cell_type not in (FREE, PATH):
            raise ValueError("Le type d'une case doit etre 'free' ou 'path'.")
        cell = self.get_cell(row, column)
        if cell_type == PATH and cell["warrior"] is not None:
            raise ValueError("Une case occupee ne peut pas devenir un chemin.")
        cell["type"] = cell_type
        return cell

    def set_path(self, path: Iterable) -> None:
        """Marque les cases indiquees comme chemin.

        Une position peut etre un couple (ligne, colonne), ou un dictionnaire
        avec les clefs row/column ou x/y.
        """
        positions = []
        for position in path:
            if isinstance(position, dict):
                if "row" in position and "column" in position:
                    row = position["row"]
                    column = position["column"]
                elif "x" in position and "y" in position:
                    row = position["y"]
                    column = position["x"]
                else:
                    raise ValueError(
                        "Une position de chemin doit contenir row/column ou x/y."
                    )
            else:
                try:
                    row, column = position
                except (TypeError, ValueError):
                    raise ValueError("Une position de chemin doit etre une paire.") from None

            self._check_position(row, column)
            positions.append((row, column))

        for row, column in positions:
            cell = self.grid[row][column]
            if cell["type"] != PATH and cell["warrior"] is not None:
                raise ValueError("Une case occupee ne peut pas devenir un chemin.")

        for row in range(self.nb_rows):
            for column in range(self.nb_columns):
                if self.grid[row][column]["type"] == PATH:
                    self.grid[row][column]["type"] = FREE

        for row, column in positions:
            self.grid[row][column]["type"] = PATH

        self.path = []
        for row, column in positions:
            self.path.append({"row": row, "column": column})

    def set_warrior(self, row: int, column: int, warrior) -> dict:
        """Place un guerrier sur une case libre."""
        cell = self.get_cell(row, column)
        if cell["type"] != FREE:
            raise ValueError("Un guerrier ne peut etre place que sur une case libre.")
        if cell["warrior"] is not None:
            raise ValueError("Cette case contient deja un guerrier.")
        cell["warrior"] = warrior
        return cell

    def remove_warrior(self, row: int, column: int):
        """Retire le guerrier d'une case et retourne celui qui a ete retire."""
        cell = self.get_cell(row, column)
        warrior = cell["warrior"]
        cell["warrior"] = None
        return warrior

    def get_warrior(self, row: int, column: int):
        return self.get_cell(row, column)["warrior"]

    def update(self, updates: Iterable) -> None:
        """Met a jour plusieurs cases.

        Chaque mise a jour peut contenir ``row``, ``column`` et ``warrior``.
        Si ``warrior`` vaut ``None``, la case est vidée.
        """
        for update in updates:
            row = update["row"]
            column = update["column"]
            warrior = update.get("warrior")
            cell = self.get_cell(row, column)
            cell["warrior"] = warrior

    def pixel_to_cell(self, x: int, y: int, offset_x: int = 0, offset_y: int = 0):
        """Convertit une position pixel en (row, column), ou retourne None."""
        column = (x - offset_x) // self.cell_size
        row = (y - offset_y) // self.cell_size
        if 0 <= row < self.nb_rows and 0 <= column < self.nb_columns:
            return row, column
        return None

    def draw(
        self,
        surface,
        offset_x: int = 0,
        offset_y: int = 0,
        selected_position=None,
    ) -> None:
        """Dessine la grille sur une surface Pygame."""
        try:
            import pygame
        except ImportError as error:
            raise RuntimeError("Pygame est necessaire pour afficher la grille.") from error

        free_color = (195, 105, 127)
        path_color = (181, 44, 73)
        grid_color = (88, 26, 48)

        for row in range(self.nb_rows):
            for column in range(self.nb_columns):
                cell = self.grid[row][column]
                left = offset_x + column * self.cell_size
                top = offset_y + row * self.cell_size
                color = path_color if cell["type"] == PATH else free_color
                rectangle = pygame.Rect(left, top, self.cell_size, self.cell_size)
                pygame.draw.rect(surface, color, rectangle)

                border_color = grid_color
                border_width = 1
                if selected_position == (row, column):
                    border_color = (255, 242, 199)
                    border_width = 3
                pygame.draw.rect(surface, border_color, rectangle, border_width)

                warrior = cell["warrior"]
                if warrior is not None:
                    center = rectangle.center
                    warrior_color = getattr(warrior, "color", (50, 80, 170))
                    if isinstance(warrior, dict):
                        warrior_color = warrior.get("color", (50, 80, 170))
                    radius = max(8, self.cell_size // 3)
                    pygame.draw.circle(surface, warrior_color, center, radius)

    def _check_position(self, row: int, column: int) -> None:
        if not isinstance(row, int) or not isinstance(column, int):
            raise IndexError("La ligne et la colonne doivent etre des nombres entiers.")
        if not 0 <= row < self.nb_rows or not 0 <= column < self.nb_columns:
            raise IndexError("Position hors de la grille.")


def create_grid(
    nb_columns: int = 10,
    nb_rows: int = 10,
    path=None,
    cell_size: int = 25,
) -> Grid:
    """Fonction pratique pour créer une grille."""
    return Grid(
        nb_columns=nb_columns,
        nb_rows=nb_rows,
        path=path,
        cell_size=cell_size,
    )
