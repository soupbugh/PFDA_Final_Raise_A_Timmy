import pygame


class Item():
    def __init__(self, x, y, health, hunger, image_name):
        self.x = x
        self.y = y
        self.health = health
        self.hunger = hunger
        self.image = pygame.image.load(image_name)
        

    def draw(self, display):
        display.blit(self.current_image,)

    def load_frames(self):
        self.steak = [pygame.image.load("Sprites/Steak_Full.png").convert_alpha()]
        self.yarn = [pygame.image.load("Sprites/Yarn.png").convert_alpha()]
        #in the list, item 0 is full health, last frame is no health 

#create character class for timmy. he will have values such as health and hunger. if they reach 0 the game ends.
class Pet(pygame.sprite.Sprite):

    def __init__(self, health, hunger):
        #self.size = size
        #self.health = health
        #self.hunger = hunger
        #starting health and hunger at 16 (max), hunger bar shows its lower by every 1/4. 0 is game over. 
        #hunger and health have to go down naturally. Or if hunger is 0 health goes down quicker. 
        self.LEFT_KEY, self.RIGHT_KEY, self.FACING_LEFT = False, False, False
        self.load_frames()
        self.rect = self.idle_frames_left[0].get_rect() #gets rect of one of the sprites
        self.rect.midbottom = (900, 900) #start position 
        self.current_frame = 0
        self.last_updated = 0
        self.velocity = 0
        self.state = "idle"
        self.current_image = self.idle_frames_left[0]

        self.max_health = health
        self.current_health = self.max_health

        self.max_hunger = hunger
        self.curennt_hunger = self.max_hunger
        
    def draw(self, display):
        display.blit(self.current_image, self.rect)

        self.velocity = 0
        if self.LEFT_KEY: #curently set to when left key is touched, Timmy moves
            self.velocity = -2 #Maybe I need a counter that makes him move, idle, and move again
        elif self.RIGHT_KEY:
            self.velocity = 2 #changing number increases or decreases walk speed
        self.rect.x += self.velocity
        self.set_state()
        self.animate()

    def set_state(self):
        self.state = "idle"
        if self.velocity > 0:
            self.state = "moving_right"
        elif self.velocity < 0:
            self.state = "moving_left"

    def animate(self):
        now = pygame.time.get_ticks() #current amount in milliseconds that passed since game started running
        if self.state == "idle":
            if now - self.last_updated > 200: #number can be changed to make anim slow or fast
                self.last_updated = now
                self.current_frame = (self.current_frame + 1) % len(self.idle_frames_left)
                if self.FACING_LEFT:
                    self.current_image = self.idle_frames_left[self.current_frame]
                elif not self.FACING_LEFT:
                    self.current_image = self.idle_frames_right[self.current_frame]
        else:
            if now - self.last_updated > 100: #number can be changed to make anim slow or fast
                self.last_updated = now
                self.current_frame = (self.current_frame + 1) % len(self.walking_frames_left)
                if self.state == "moving_left":
                    self.current_image = self.walking_frames_left[self.current_frame]
                elif self.state == "moving_right":
                    self.current_image = self.walking_frames_right[self.current_frame]
        


    def load_frames(self):

        self.idle_frames_left = [pygame.image.load("Sprites/Timmy_Idle1.png").convert_alpha(),  
                                 pygame.image.load("Sprites/Timmy_Idle2.png").convert_alpha(), 
                                 pygame.image.load("Sprites/Timmy_Idle3.png").convert_alpha()]

        self.walking_frames_left = [pygame.image.load("Sprites/Timmy_Walk1.png").convert_alpha(), 
                                    pygame.image.load("Sprites/Timmy_Walk2.png").convert_alpha(), 
                                    pygame.image.load("Sprites/Timmy_Walk3.png").convert_alpha(), 
                                    pygame.image.load("Sprites/Timmy_Walk4.png").convert_alpha()]
        
        self.idle_frames_right = []
        for frame in self.idle_frames_left:
            self.idle_frames_right.append(pygame.transform.flip(frame, True, False,))

        self.walking_frames_right = []
        for frame in self.walking_frames_left:
            self.walking_frames_right.append(pygame.transform.flip(frame, True, False,))
        


 
#health and hunger bar class that will take timmy's values and display the correct bar 

#below is the  display
pygame.init()

pygame.display.set_caption("Raise Timmy!")
resoultion = (1920, 1080)
#canvas = pygame.Surface(resoultion)
screen = pygame.display.set_mode((resoultion), pygame.RESIZABLE)
clock = pygame.time.Clock()
house = pygame.image.load("backgrounds/Room_Day.png").convert() #change to final asset





##Load pet
timmy = Pet(16,16)

#Load starting Items
food = Item(200,200,5,5,)
yarn = Item(500, 200, 2, 0,)

##Game Loop
running = True
while running:
    clock.tick(60)
    
##Player input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_TAB:
                running = False #press Tab to quit 

            ##might remove the below code to move timmy w/ keys, using it to test out sprites
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                timmy.LEFT_KEY, timmy.FACING_LEFT = True, True
                #print("left key pressed")
            elif event.key == pygame.K_RIGHT:
                timmy.RIGHT_KEY, timmy.FACING_LEFT = True, False
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                timmy.LEFT_KEY = False
            elif event.key == pygame.K_RIGHT:
                timmy.RIGHT_KEY = False
    
            
                

##Update window & display
    screen.blit(house, (0,0))
    timmy.draw(screen)
    pygame.display.flip()

    
    
    
    
pygame.quit()

