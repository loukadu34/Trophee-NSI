import pygame

from sources.grid import FREE, Grid


pygame.init()

fenetre = pygame.display.set_mode((250, 250))
pygame.display.set_caption("Trophee NSI")

chemin = [
    (8, 0), (8, 1), (8, 2), (8, 3),
    (7, 3), (6, 3), (5, 3), (4, 3),
    (4, 4), (4, 5), (4, 6),
    (3, 6), (2, 6), (2, 7), (2, 8), (2, 9),
]
grille = Grid(nb_columns=10, nb_rows=10, path=chemin, cell_size=25)
selected_position = None

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            position = grille.pixel_to_cell(*event.pos)
            if position is not None:
                row, column = position
                cell = grille.get_cell(row, column)
                if cell["type"] == FREE and cell["warrior"] is None:
                    selected_position = position

    fenetre.fill((30, 30, 30))
    grille.draw(fenetre, selected_position=selected_position)
    pygame.display.flip()

pygame.quit()


