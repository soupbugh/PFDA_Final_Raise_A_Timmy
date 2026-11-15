import pygame 

#Create the display, can just be a test background asset

pygame.init()

resoultion = (500, 500)
screen = pygame.display.set_mode((resoultion), pygame.RESIZABLE)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.set_caption("Raise Timmy!")
    pygame.display.flip()
pygame.quit()

