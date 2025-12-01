import pygame
import random
pygame.init()

WIDTH,HEIGHT=600,400
screen=pygame.display.set_mode((WIDTH,HEIGHT))
clock=pygame.time.Clock()

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.Surface((40,40))
        self.image.fill((0,200,255))
        self.rect=self.image.get_rect(center=(WIDTH//2,HEIGHT//2))
        self.speed=5
    def update(self):
        keys=pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x-=self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x+=self.speed
        if keys[pygame.K_UP]:
            self.rect.y-=self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y+=self.speed

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x,y):
        super().__init__()
        self.image=pygame.Surface((54,60))
        self.image.fill((255,0,0))
        self.rect=self.image.get_rect(center=(x,y))

player=Player()
enemy=Enemy(200,200)

all_sprites=pygame.sprite.Group(player,enemy)
enemies=pygame.sprite.Group(enemy)

running=True
while(running):
    for event in pygame.event.get():
       if event.type==pygame.QUIT:
            running=False
    all_sprites.update()
    if pygame.sprite.spritecollide(player,enemies,False):
        player.image.fill((255,255,0))
    else:
        player.image.fill((0,200,255))
    screen.fill((30,30,30))
    all_sprites.draw(screen)
    pygame.display.update()
    clock.tick(50)
pygame.quit()

