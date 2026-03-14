import pygame
from random import randint

WIND_SIZE = (800, 500)
BUTTON_SIZE = (200, 80)
BG_COLOR = (34, 4, 57)
NIG = (20, 20, 20)
PEE = (255, 255, 0)

pygame.init()
window = pygame.display.set_mode(WIND_SIZE)
clock = pygame.time.Clock()
class Sprite:
    def __init__(self, x, y, img):
        self.img = pygame.image.load(img)
        self.rect = pygame.Rect(x, y, 24, 24)
        
    def draw(self, surface):
        surface.blit(self.img, (self.rect.x, self.rect.y))  
class Button(pygame.Rect):
    def __init__(self, x, y, width, height,colors_text,colors_background,text):
        super().__init__(x, y, width, height)
        self.colors = colors_background
        self.colors_text = colors_text
        self.color = self.colors[0]
        self.font = pygame.font.SysFont("Robotic", 40)
        self.text = self.font.render(text,True, self.colors_text[0])
        self.clicked = False
        self.calm = False
        self.hover = False

    def draw(self, window):
        if self.calm:
            self.color = self.colors[0]
            self.calm = False
        elif self.hover:
            self.color = self.colors[1]
            self.hover = False
        if self.clicked:
            self.color = self.colors[2]
            self.clicked = False
        pygame.draw.rect(window, self.color, self)
        window.blit(self.text,
                    (self.centerx - self.text.get_width() // 2,
                     self.centery - self.text.get_height() // 2))


    def active(self):
        if self.collidepoint(pygame.mouse.get_pos()):
            self.hover = True
            if pygame.mouse.get_pressed()[0]:
                self.clicked = True
                return True
            else:
                return False
        else:
            self.hover = False
            self.clicked = False
            self.calm = False
            return False

class Bird(pygame.Rect):
    def __init__(self, x, y, img):
        super().__init__(x, y, 40, 40)

        self.img = pygame.transform.scale(pygame.image.load('bird.png'),(self.width, self.height))
        self.jump = False
        self.in_air = False
        self.gravity = 6
        self.jump_power = 16
        self.jump_power_static = 16
        self.static_cords = 200
    
    def draw(self, surface):
        surface.blit(self.img, (self.x, self.y))


    def animate(self):
        pass

    def update(self):
        pass

    def jump(self):
        events = pygame.key.get_pressed()
        if (events[pygame.K_w] or events[pygame.K_SPACE]) and not self.in_air:
            self.jump = True
            self.jump_power = self.jump_power_static
        if self.jump:
            self.y -= self.jump_power
            self.jump_power -= 4
            if self.jump_power <= self.gravity:
                self.jump = False
            

    def collide(self, wall):
        if self.collidelist(wall) != -1:
            return True
        return False

        

    def move(self, window):
        events = pygame.key.get_pressed()
        self.y += self.gravity
        if (events[pygame.K_w] or events[pygame.K_SPACE]) and not self.in_air:
            self.jump = True
            self.jump_power = self.jump_power_static
        if self.jump:
            self.y -= self.jump_power
            self.jump_power -= 2
            if self.jump_power <= self.gravity:
                self.jump = False


class Wall:
    def __init__(self):
        self.rects = []
        self.img = pygame.transform.scale(pygame.image.load('wall copy.png'),(157 // 2.2, 972 // 2.2))
        self.img_bot = pygame.transform.rotate(pygame.transform.scale(pygame.image.load('wall.png'),(157 // 2.2, 972 // 2.2)),180)



        self.add_pipe_pair()


    def add_pipe_pair(self):
        y = randint(-300, -100)
        top = pygame.Rect(WIND_SIZE[0], y, 157 // 2.2, 972 // 2.2)
        bottom = pygame.Rect(WIND_SIZE[0], y +580, 157 // 2.2, 972 // 2.2)
        self.rects.extend([top, bottom])

    def draw(self, surface):
        i = 0
        for rect in self.rects:
            if i % 2 == 0:
                surface.blit(self.img_bot, (rect.x, rect.y))
            else:
                surface.blit(self.img, (rect.x, rect.y))
            i += 1



    def update(self):
        for rect in self.rects:
            rect.x -= 2







    


play_button = Button(WIND_SIZE[0] // 2 - BUTTON_SIZE[0] // 2, 100, BUTTON_SIZE[0], BUTTON_SIZE[1],
                      ((70, 53, 126),(47, 30, 101),(25, 11, 71)), ((255),(255),(255),(70, 53, 126),(47, 30, 101)), "PLAY")
epstein_button = Button(WIND_SIZE[0] // 2 - BUTTON_SIZE[0] // 2,
                         200, BUTTON_SIZE[0], BUTTON_SIZE[1],
                      ((70, 53, 126),(47, 30, 101),(25, 11, 71)),
                        ((255),(255),(255),(70, 53, 126),(47, 30, 101)), "EXIT")

birb = Bird(80, 50, 'bird.jpg')
wall = Wall()
game = True
which_window = "MENU"
while game:
    events = pygame.event.get()
    if which_window == "MENU":
        window.fill(BG_COLOR)
        play_button.draw(window)
        epstein_button.draw(window)

        if play_button.active():
            wall.rects.clear()
            which_window = "GAME"
            time_start = pygame.time.get_ticks()
            time_start1 = pygame.time.get_ticks()
        if epstein_button.active():
            which_window = "EXIT"
    elif which_window == "GAME":
            window.fill((255,255,255))
            birb.draw(window)
            birb.move(window)
            if birb.collide(wall.rects):
                which_window = "MENU"
            wall.update()
            wall.draw(window)
            if pygame.time.get_ticks() - time_start > 3000:
                wall.add_pipe_pair()
                time_start = pygame.time.get_ticks()
            

    elif epstein_button.draw(window):
            game = False
    for event in events:
        if event.type == pygame.QUIT:
            game = False
        

    clock.tick(60)
    pygame.display.flip()
