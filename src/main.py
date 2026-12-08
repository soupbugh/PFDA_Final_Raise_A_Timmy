import pygame
import random

class HealthBar():
    def __init__(self, x, y, healthValue):
        self.load_frames()
        timmy.current_health = healthValue 
        self.current_frame = self.heart1
        self.rect= self.heart1.get_rect()
        self.rect.x = x
        self.rect.y = y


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

class HungerBar():
    def __init__(self, x, y, hungerValue):
        self.load_frames()
        timmy.current_health = hungerValue 
        self.current_frame = self.hunger1
        self.rect= self.hunger1.get_rect()
        self.rect.x = x
        self.rect.y = y
        
    def drawBar(self, display):
        if timmy.current_hunger > timmy.max_hunger * 3/4:
            display.blit(self.hunger1, self.rect)
        if timmy.current_hunger > timmy.max_hunger * 1/2:
                display.blit(self.hunger2, self.rect)
        if timmy.current_hunger > timmy.max_hunger * 1/4:
            display.blit(self.hunger3, self.rect)
        if timmy.current_hunger > 0:
            display.blit(self.hunger4, self.rect)
        else:
            display.blit(self.hunger5, self.rect)
                    
                        
            
    def load_frames(self):
        self.hunger1 = pygame.image.load("Sprites/Hunger1.png").convert_alpha()
        self.hunger2 = pygame.image.load("Sprites/Hunger2.png").convert_alpha()
        self.hunger3 = pygame.image.load("Sprites/Hunger3.png").convert_alpha()
        self.hunger4 = pygame.image.load("Sprites/Hunger4.png").convert_alpha()
        self.hunger5 = pygame.image.load("Sprites/Hunger5.png").convert_alpha()
    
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
font_small = pygame.font.SysFont("forte", 60)
font_med = pygame.font.SysFont("msgothic", 70)
font_big = pygame.font.SysFont("rockwellextra", 100)
text_color = (0, 0, 0)
screen = pygame.display.set_mode((resoultion), pygame.RESIZABLE)
clock = pygame.time.Clock()
switch_flip = -1
box_open = -1
current_day = 1
game_over = False
#pygame.mouse.set_cursor(*pygame.cursors.Cursor(pygame.SYSTEM_CURSOR_HAND))

##Load pet
timmy = Pet(20,20)

#Background Images 
house_day = pygame.image.load("backgrounds/Room_Day.png").convert() 
house_night = pygame.image.load("backgrounds/Room_Night.png").convert() 
over_screen = pygame.image.load("backgrounds/Game_Over_BG.png").convert()
night_overlay = pygame.image.load("backgrounds/Night_Overlay.png")

#Music and SFX
#pygame.mixer_music.load("music/timmy_happy_music.MP3")
#pygame.mixer_music.play(-1, 0.0)
happy_music = pygame.mixer.Sound("music/timmy_happy_music.MP3")
hurt_music = pygame.mixer.Sound("music/timmy_hurt_music.MP3")
switch_sfx = pygame.mixer.Sound("music/switch_sfx.MP3")
petting_sfx = pygame.mixer.Sound("music/petting_sfx.MP3")
eating_sfx = pygame.mixer.Sound("music/eating_sfx.MP3")
yarnball_sfx = pygame.mixer.Sound("music/yarn_sfx.MP3")
box_sfx = pygame.mixer.Sound("music/box_sfx.MP3")

happy_music.play(-1)
#hurt_music.play(-1)
volume_happy = 0.15
volume_hurt = 0.15
happy_music.set_volume(volume_happy)
hurt_music.set_volume(volume_hurt)
#if timmy.current_health < 5:
    #happy_music.set_volume(0)
    #happy_music.stop()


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
    

#Load starting Items
food = Item(200, 1000, 0, 2, "Sprites/Steak_Full.png")
yarn = Item(500, 900, 2, 0, "Sprites/Yarn.png")
light_switch = Item(120, 530, 0, 0, "Sprites/Light_On.png")
box = Item(1690,1080,0,0,"Sprites/Box_Shop.png")


#load health and hunger bar
health = HealthBar(20, 30, timmy.current_health)
hunger = HungerBar(200, 30, timmy.current_hunger)

#custom timer for health to lower
health_event = pygame.event.custom_type()
pygame.time.set_timer(health_event, random.randrange(2500, 4000))

hunger_event = pygame.event.custom_type()
pygame.time.set_timer(hunger_event, random.randrange(2000, 3500))

days_event = pygame.event.custom_type()
pygame.time.set_timer(days_event, 20000) #20 secs = 1 day

def check_game_over(health, hunger, game_over):
    if (health <= 0 or hunger <= 0) and game_over == False:
        game_over = True
        happy_music.stop()
        hurt_music.play()
    return game_over
#velocity = pygame.math.Vector2(0,0)

##Game Loop
running = True
while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()
    game_over = check_game_over(timmy.current_health, timmy.current_hunger, game_over)
    
##Player input
    for event in pygame.event.get():
        if event.type == health_event:
                timmy.current_health += -1

        if event.type == hunger_event:
                timmy.current_hunger += -1

        if event.type == days_event:
                current_day += 1
        
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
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


        #Press 9 to lower health
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_9:
                timmy.current_health -= 1

        #Press 0 to lower hunger
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_0:
                timmy.current_hunger -= 1

        
        if event.type == pygame.MOUSEBUTTONDOWN:

            if timmy.rect.collidepoint(event.pos):
                petting_sfx.play()
                if timmy.current_health == timmy.max_health:
                    timmy.current_health += 0 #when timmy is clicked, max health wont go above set amount
                else:
                    timmy.current_health += 1

            #testing item interaction to health and hunger
            if food.rect.collidepoint(event.pos):
                eating_sfx.play()
                pygame.mouse.set_cursor(*pygame.cursors.Cursor(pygame.SYSTEM_CURSOR_HAND))
                capMaxHealth(food.health)
                capMaxHunger(food.hunger)
                
            if yarn.rect.collidepoint(event.pos):
                yarnball_sfx.play()
                capMaxHealth(yarn.health)
                capMaxHunger(yarn.hunger)

            if light_switch.rect.collidepoint(event.pos):
                switch_flip *= -1
                switch_sfx.play()

            if box.rect.collidepoint(event.pos):
                box_open *= -1
                box_sfx.play()

        #elif event.type == pygame.MOUSEBUTTONUP:

        
            
    
            
                

##Update window & display
    def current_bg(x): 
        screen.blit(x, (0,0))
    current_bg(house_day)
    if switch_flip == 1:
        current_bg(house_night)
    #screen.blit(house, (0,0))
    light_switch.draw(screen)
    yarn.draw(screen)
    timmy.draw(screen)
    food.draw(screen)
    box.draw(screen)
    health.drawBar(screen)
    hunger.drawBar(screen)
    #screen.blit(night_overlay, (0,0),None,3)

    ##temp health and hunger values 
    day_text = font_small.render(f"Day {current_day}", True, text_color)
    screen.blit(day_text, (1700,20))


    if switch_flip == 1:
        switch_off = pygame.image.load("Sprites/Light_Off.png").convert_alpha()
        screen.blit(switch_off, light_switch.rect.topleft)
        screen.blit(night_overlay, (0,0),None,3)

    if box_open == 1:
        shop_note = pygame.image.load("Sprites/Shop_Note.png").convert_alpha()
        screen.blit(shop_note)
    
    if game_over:
        pygame.time.wait(100)
        switch_sfx.set_volume(0)
        petting_sfx.set_volume(0)
        eating_sfx.set_volume(0)
        yarnball_sfx.set_volume(0)
        box_sfx.set_volume(0)
        screen.blit(over_screen, (0,0))
        game_over_text = font_big.render("GAME OVER", True, (255,0,0))
        message_list = ["Don't ForgEt T!mmY", "D0n'T forGet tiMmy", "doN't foRgET TImMy", "dOn'T FOrgeT timMy"]
        message_text = font_med.render(message_list[random.randrange(0, len(message_list))], True, (255,0,0))
        message_text2 = font_med.render("Press ESC \n to quit", True, (255,0,0))
        screen.blit(game_over_text, (580,5))
        screen.blit(message_text, (580,950))
        screen.blit(message_text2, (20,920))

    pygame.display.flip()

pygame.quit()