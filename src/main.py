import pygame
import random

class HealthBar():
    def __init__(self, x, y, healthValue):
        self.x = x
        self. y = y
        self.load_frames()
        timmy.current_health = healthValue 
        self.current_frame = self.heart1
        #self.current_image = self.hearts[0]
        self.rect= self.heart1.get_rect()


    def drawBar(self, display):
        if timmy.current_health > timmy.max_health * 3/4:
            display.blit(self.heart1, self.rect)
        if timmy.current_health > timmy.max_health * 1/2:
            display.blit(self.heart2, self.rect)
        if timmy.current_health > timmy.max_health * 1/4:
            display.blit(self.heart3, self.rect)
        if timmy.current_health > 0:
            display.blit(self.heart4, self.rect)
        else:
            display.blit(self.heart5, self.rect)
        
            

    def load_frames(self):
        self.heart1 = pygame.image.load("Sprites/Health1.png").convert_alpha()
        self.heart2 = pygame.image.load("Sprites/Health2.png").convert_alpha()
        self.heart3 = pygame.image.load("Sprites/Health3.png").convert_alpha()
        self.heart4 = pygame.image.load("Sprites/Health4.png").convert_alpha()
        self.heart5 = pygame.image.load("Sprites/Health5.png").convert_alpha()

class Item():
    def __init__(self, x, y, health, hunger, image_name):
        self.x = x
        self.y = y
        self.health = health
        self.hunger = hunger
        self.image = pygame.image.load(image_name)
        self.rect = self.image.get_rect()
        self.rect.midbottom = (x, y)
        

    def draw(self, display):
        display.blit(self.image, self.rect)

#create character class for timmy. he will have values such as health and hunger. if they reach 0 the game ends.
class Pet(pygame.sprite.Sprite):

    def __init__(self, health, hunger):
        #self.size = size
        #self.health = health
        #self.hunger = hunger
        #starting health and hunger at 16 (max), hunger bar shows its lower by every 1/4. 0 is game over. 
        #hunger and health have to go down naturally. Or if hunger is 0 health goes down quicker. 
        self.LEFT_KEY, self.RIGHT_KEY, self.FACING_LEFT, self.MOUSE_DOWN = False, False, False, False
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
        self.current_hunger = self.max_hunger
        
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



def capMaxHealth(Item_Health):
    if timmy.current_health >= timmy.max_health:
        timmy.current_health == timmy.max_health
    else:
        timmy.current_health += Item_Health

def capMaxHunger(Item_Hunger):
    if timmy.current_hunger >= timmy.max_hunger:
        timmy.current_hunger == timmy.max_hunger
    else:
        timmy.current_hunger += Item_Hunger

#def statsDown():
    
##Load pet
timmy = Pet(20,20)

#Load starting Items
food = Item(200, 1000, 0, 2, "Sprites/Steak_Full.png")
yarn = Item(500, 900, 2, 0, "Sprites/Yarn.png")


#load health and hunger bar
health = HealthBar(100, 200, timmy.current_health)

#custom timer for health to lower
health_event = pygame.event.custom_type()
pygame.time.set_timer(health_event, random.randrange(2500, 4000))

hunger_event = pygame.event.custom_type()
pygame.time.set_timer(hunger_event, random.randrange(2000, 3500))

velocity = pygame.math.Vector2(0,0)
##Game Loop
running = True
while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()
    
    
##Player input
    for event in pygame.event.get():
        if event.type == health_event:
                timmy.current_health += -1

        if event.type == hunger_event:
                timmy.current_hunger += -1
        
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


        #Debugging health stuff can remove this later
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_0:
                timmy.current_health -= 1
                timmy.current_hunger -= 2


        #testing mouse and health going down
        
        
        if event.type == pygame.MOUSEBUTTONDOWN:

            if timmy.rect.collidepoint(event.pos):
            
                print("timmy clicked")
                if timmy.current_health == timmy.max_health:
                    timmy.current_health += 0 #when timmy is clicked, max health wont go above set amount
                else:
                    timmy.current_health += 1

            #testing item interaction to health and hunger
            if food.rect.collidepoint(event.pos):
                capMaxHealth(food.health)
                capMaxHunger(food.hunger)
                
            if yarn.rect.collidepoint(event.pos):
                capMaxHealth(yarn.health)
                capMaxHunger(yarn.hunger)
        #elif event.type == pygame.MOUSEBUTTONUP:
            
    
            
                

##Update window & display
    screen.blit(house, (0,0))
    yarn.draw(screen)
    timmy.draw(screen)
    food.draw(screen)
    health.drawBar(screen)

    ##temp health and hunger values 
    font = pygame.font.SysFont("Arial", 40)
    text_color = (0, 255, 0)
    temp_text = font.render(f"Health: {timmy.current_health} Hunger: {timmy.current_hunger}", True, text_color)
    screen.blit(temp_text, (0,0))
    pygame.display.flip()

    
    
    
    
pygame.quit()

