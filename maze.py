from pygame import *

#создай окно игры
window = display.set_mode((700, 500))

#задай фон сцены
background = transform.scale(image.load("background.jpg"), (700, 500))

x1 = 100
y1 = 200

x2 = 500
y2 = 200

class GameSprite(sprite.Sprite):
    def __init__(self, image_file, x, y, speed):
        super().__init__()
        self.image = transform.scale(image.load(image_file), (65, 65))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect_x = x
        self.rect_y = y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Enemy(GameSprite):
    def __init__ (self, image, x, y, speed):
        super().__init__(image, x, y, speed)
        self.direction = 'left'

    def update(self):
        if self.rect.x <= 470:
            self.direction = 'right'
        if self.rect.x > - 85:
            self.direction = 'left'
        if self.direction == 'left':
           self.rect.x -= self.speed
        else:
            self.rect.x += self.speed


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x <- 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y <- 80:
            self.rect.y += self.speed


class Wall(sprite.Sprite):
    def __init__(self, r, g, b, x, y, width, height):
        super().__init__()
        self.r = r
        self.g = g
        self.b = b       
        self.width = width
        self.height = height       
        self.image = Surface((10, 400))
        self.image.fill((1, 0, 140))        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

sprite1 = Player("hero.png", 100, 300, 4)  
sprite2 = Enemy("cyborg.png", 400, 400, 2)
final = GameSprite("treasure.png", 120, 80, 0)  

run = True
clock = time.Clock()
FPS = 60

speed = 10

mixer.init()

mixer.music.load("jungles.ogg")
mixer.music.play()

kick = mixer.Sound("kick.ogg")  
money = mixer.Sound("money.ogg")

font.init()
my_font = font.Font(None, 70)
win = my_font.render("YOU WIN!", True, (255, 215, 0))
lose = my_font.render("YOU LOSE!", True, (180, 0, 0))


w1 = Wall(1, 0, 255, 100, 20, 450, 10)
w2 = Wall(1, 0, 255, 100, 480, 350, 10)
w3 = Wall(1, 0, 255, 100, 20, 10, 380)
w4 = Wall(1, 0, 255, 200, 130, 10, 350)
w5 = Wall(1, 0, 255, 450, 130, 10, 360)
w6 = Wall(1, 0, 255, 300, 20, 10, 350)
w7 = Wall(1, 0, 255, 390, 120, 130, 10)



finish = False
#создай 2 спрайта и размести их на сцене
game = True
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    if finish != True:
        if sprite.collide_rect(sprite1, final):
            window.blit(win, (200, 200))

            money.play()

        window.blit(background, (0, 0))
        sprite1.update()
        sprite2.update()

        sprite1.reset()
        sprite2.reset()
        final.reset()
        

        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()
        w4.draw_wall()
        w5.draw_wall()
        w6.draw_wall()
        w7.draw_wall()

        if (
            sprite.collide_rect(sprite1, w1)
            or sprite.collide_rect(sprite1, w2)
            or sprite.collide_rect(sprite1, w3)
            or sprite.collide_rect(sprite1, w4)
            or sprite.collide_rect(sprite1, w5)
            or sprite.collide_rect(sprite1, w6)
            or sprite.collide_rect(sprite1, w7)
            or sprite.collide_rect(sprite1, sprite2)
        ):
            finish = True  
            window.blit(lose, (200, 200))  
            kick.play()  


    display.update()
    clock.tick(FPS)
#обработай событие «клик по кнопке "Закрыть окно"»
