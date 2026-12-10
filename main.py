import pygame

pygame.init()

fenetre = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Trophees NSI")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    fenetre.fill((30, 30, 30))
    pygame.display.flip()

pygame.quit()
