import pygame 

#create character class for timmy. he will have values such as health and hunger. if they reach 0 the game ends.
class Timmy():
    def __init__(self, size, health=16, hunger=16):
        self.size = size
        self.health = health
        self.hunger = hunger
        #starting health and hunger at 16 (max), hunger bar shows its lower by every 1/4. 0 is game over. 
        #hunger and health have to go down naturally. Or if hunger is 0 health goes down quicker. 
        self.image = pygame.image.load("temp_timmy.png")
        self.rect = self.image.get_rect()
        self.center = (960,540)


#create food class, for now only one kind of food will be available. Hunger goes up by 2-4.
class Food():
    def __init__(self, health, hunger):
        self.health = health
        self.hunger = hunger
        
#health and hunger bar class that will take timmy's values and display the correct bar 


timmy_group = pygame.sprite.Group()
for i in range(1):
    timmy_group.add(Timmy)


#below is the  display
pygame.init()

resoultion = (1980, 1080)
screen = pygame.display.set_mode((resoultion), pygame.RESIZABLE)

background = pygame.image.load("temp_menu_bg.png") #change to final asset
screen.blit(background, (0,0))

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #testing out timmy stuff below
    timmy_group.draw(screen)

    pygame.display.set_caption("Raise Timmy!")
    pygame.display.flip()
    
pygame.quit()

#I need to create different classes such as 
#Timmy(health,hunger)
#Buttons
#Items?
